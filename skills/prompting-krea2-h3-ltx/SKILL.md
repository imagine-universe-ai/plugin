---
name: prompting-krea2-h3-ltx
description: How to write a frame prompt for Krea 2 and a video prompt for MiniMax H3 and LTX 2.5, the structure of a drama shot prompt (Look / Scene / Characters / Location map / First frame / Framings / Action timing / Acting / Audio / Locks / End state), and checking it against what the code already does. Use when writing or reviewing shot prompts.
---

# Prompts for Krea 2, H3, LTX

## When to use
You are writing a prompt for an image (the first frame) or for a video clip; reviewing someone else's prompt; designing a shot template for a drama agent.

## General rules
- Prompts to models are in English. Exception: the line stays in the voice-over language (H3: `<d>[language] ...</d>`); don't translate it. Don't count on the server translating the description itself.
- Prompt quality first, conclusions about the model second: a weak prompt = a weak result, and a "the model can't do it" conclusion drawn from it is invalid. Found a flaw in the prompt — fix it before launch, not "I'll run it as is".
- No character names, LoRA keys, look/location names, UUIDs, service fields (`sceneHeading`, `bibleSnapshotId`) — they show up in the frame as lettering. The person doesn't write the character key into the prompt: the server adds it.
- Positive phrasing only. Don't write "Avoid:" lists. Frame format is 9:16, stated explicitly.
- Legible text in the frame is unreliable: a short, large caption at most (up to 4 words, 28 characters in our validator), the rest in the edit.

## Krea 2 (image, first frame)
What the official guide says: natural language, not a keyword list; the more detail the better, but short also works; the order in the examples is the main subject, its appearance/clothing/location, then style or medium, light, palette, camera/angle; text in the frame — words in quotes.
What our experience adds (measured in-house):
- One frozen second: one pose, one gaze, one angle. "Slowly turns around" yields two girls; replace motion with the most expressive pose.
- An item not in its usual place — say where it is and that the usual place is empty ("sunglasses resting on top of her head above the hairline, her bare eyes visible").
- Write the emotion and the face first if the emotion is strong (a scream, tears): otherwise the first words match the captions of the calm training set and the mouth stays closed. Dynamics (running, falling) — in the first phrase, not "stands in the center".
- Describe long lenses by what the lens does to the frame (background, depth, perspective), not just "85mm".
- One character — from text and the adapter; Krea 2 doesn't handle two heroes from text, it needs a hero pair with a plan. "Dances" with one hero = "dancing alone".
- "Replace the entire environment" and a ban on a studio background: without them you get a portrait in a neutral studio.
- The server prepares the text itself (prompt refinement, the lens, the style words); the person and the agent describe the action, the emotion, the framing. Exact text without preparation — `contextMode "off"`.

## MiniMax H3 (video, especially with a line)
Structure (official guide): for i2va, first an anchor line about Picture 1, a blank line, then three fields in a row:
1. `integrated_multimodal_description:` — a single timeline: `[Shot 1]` without a timestamp, then `At MM:SS.mmm,` with strictly increasing timestamps; visible action, camera in a natural phrase (type, amplitude, speed), speech, action sounds.
2. `overall_soundscape:` 1-4 sentences: ambience, action sounds, non-verbal human sounds; no dialogue or music. N/A only when silence is required.
3. `non_diegetic_music:` N/A if there is no music (in our pipeline music comes from the edit).
Dialogue: `<d>[language] line text</d>`, a stable speaker tag (S1), the speaker's description outside the tags, words verbatim. Voice-over: say that the mouth is closed. Don't add a tag for a speaker who doesn't speak.
Our speaking template: the first frame as is, one continuous shot with no cuts, camera locked off (no zoom, no push-in), the person looks into the lens and speaks naturally with small head movements, the line in `<d>`, quiet background, no music.
Add (our measurement): ask for life — breathing, blinking, a weight shift, passers-by walking, wind in the hair — and the line DURING the action, not after; otherwise only the mouth gets animated. The voice is pinned by an ElevenLabs track; the words in the text are needed only for the mouth (whether they are needed at all is untested).
Expressive power of the frame: state the shot size as a fact ("one face with shoulders"), otherwise H3 shoots two people full-length.
Don't use: a shot change for a small reframe (a camera move is better); descriptions of inner emotions; translating the line.

## LTX 2.5 (video without speech)
Lightricks guide: one paragraph in the present tense, 4-8 sentences per continuous shot; order — shot type and genre, the scene with light and textures, the action as a chain of verbs, characters (age, hair, clothing, distinguishing features; emotion through physical signs), camera (movement relative to the hero and how the hero looks afterwards), sound at the end. Multi-shot (2.5): one chronological paragraph, 2-4 shots; at each cut name the transition, re-establish the frame and say whether the sound continues. Write pauses and beats yourself. Avoid: other people's prompts without rewriting, crowds, mixed lighting, descriptions without action, chaotic motion, expecting exact text in the frame.
Our constraints: motion — up to 28 words, no "Avoid:" and no line breaks, up to 5000 characters in total; the first frame is referred to as the exact first frame.
LTX crumples the shape of an object in motion (liquid, macro) — shoot such frames on H3.

## Drama shot card
The shot prompt is assembled from blocks, in order. The person sees them as a card; the model receives English text.
| Block | What to write |
|---|---|
| Look | the series' look: style, light, lenses, palette; doesn't change the scene's time of day |
| Scene | location, time of day, what is visible |
| Characters | who is in frame; appearance and face come from the studio character, the text gives age, height and clothing from the approved look |
| Location map | where the camera is, who is left and right, where they look, where the entrance is |
| First frame | what is in the first frame; if the shot continues the previous one — its last frame |
| Framings | setups inside the shot: shot size and angle by meaning, not in rotation |
| Action timing | setups and lines by the second, with a 0.5 s lead-in and a 0.4 s tail for an H3 line |
| Acting | visible performance: gaze, tempo, micro-reactions; emotion through the body |
| Audio | location ambience, action sounds, speech; music comes from the edit |
| Locks | what doesn't change, only for those in frame: hairstyle, clothing, object in hand |
| End state | how the shot ends: pose, clothing, object in hand — the next shot starts from this |

Take clothing from the character's approved look. The shot text gives only the difference ("took off the scarf"). Don't write the clothing of a hero who isn't in the frame into the shot: the model will put it on whoever is in frame.

## Checklist
- [ ] English, except the line; no names, keys, UUIDs, "Avoid:"
- [ ] 9:16 format stated; first frame vertical
- [ ] Krea: one frozen second, one angle, location replaced entirely
- [ ] H3: anchor + 3 fields, timestamps increase, `<d>` with the language, camera locked off for a speaker, music N/A
- [ ] H3: motion of life (breathing, blinking, weight) and the line during the action
- [ ] LTX: one paragraph of 4-8 sentences, action in verbs, camera and sound specified
- [ ] The line fits the clip (0.5 + speech + 0.4 s)
- [ ] An object in motion/liquid — not LTX
- [ ] Prompt reread as a frame: no flaws to "fix later"

## Example (shot: heroine at the door, H3, 5 s, 3.2 s line)
```
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

integrated_multimodal_description: [Shot 1] One continuous shot with no cuts: framing, apartment corridor, clothes and light stay exactly as in <Picture 1>. Camera: locked-off, no zoom, no push-in. From 0.00 s she breathes in and glances at the door; her weight shifts to the left foot, hair moves in the draught. At 0.50 s the woman (S1) looks into the lens and says <d>[English] You're late.</d> A blink on the last word; her hand drops from the key to her side.

overall_soundscape: Low elevator hum far down the corridor, a faint metal click of a key.

non_diegetic_music: N/A
```
The voice for "You're late." is pinned as a separate ElevenLabs track.
