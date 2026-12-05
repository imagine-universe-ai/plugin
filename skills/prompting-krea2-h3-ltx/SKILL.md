---
name: prompting-krea2-h3-ltx
description: Writes still prompts for Krea 2 and video prompts for MiniMax H3 and LTX 2.5, and lays out a drama shot prompt as a card (Look, Scene, Characters, Location map, First frame, Framings, Action timing, Acting, Audio, Locks, End state). Use when writing or reviewing prompts for stills, first frames or video shots, or when designing a shot template for a drama agent.
---

# Prompts for Krea 2, H3 and LTX

## When to use
You are writing a prompt for a still (the first frame) or for a video clip, reviewing someone else's prompt, or designing a shot template for a drama agent.

## General rules
- Prompts to models are in English. The exception is the line, which stays in the voice-over language (H3: `<d>[language] ...</d>`); do not translate it. Do not rely on the server to translate the description.
- Prompt quality first, conclusions about the model second: a weak prompt gives a weak result, and "the model can't do it" drawn from such a result does not hold. If you find a flaw in the prompt, fix it before submitting rather than running it as is.
- No character names, trigger words, look or location names, IDs or internal field names: they turn up in the frame as lettering. Do not write the character's trigger word into the prompt; the server adds it.
- Use positive phrasing only. Do not write "Avoid:" lists. State the 9:16 format explicitly.
- Legible text in the frame is unreliable: at most a short, large caption (up to 4 words, 28 characters); put the rest in the edit.

## Krea 2 (stills and first frames)
The official guide says: natural language, not a keyword list; more detail is better, but short prompts also work; the examples run main subject, its appearance, clothing and location, then style or medium, light, palette, camera and angle; text in the frame goes in quotes.
Practical additions:
- One frozen second: one pose, one gaze, one angle. "Slowly turns around" yields two women; replace motion with the most expressive pose.
- For an item out of its usual place, say where it is and that the usual place is empty ("sunglasses resting on top of her head above the hairline, her bare eyes visible").
- If the emotion is strong (a scream, tears), write the emotion and the face first; otherwise the opening words match calm training captions and the mouth stays closed. Put dynamics (running, falling) in the first phrase, not "stands in the center".
- Describe long lenses by what they do to the image (background, depth, perspective), not just "85mm".
- One character comes from text plus the trained character. Krea 2 cannot render two characters from text alone; it needs a character pair with a placement plan. "Dances" with one character yields "dancing alone".
- Write "Replace the entire environment" and rule out a studio background; without them you get a portrait in a neutral studio.
- The server prepares the text itself (prompt refinement, lens, style wording). The person and the agent describe the action, the emotion and the framing. To send exact text without preparation, use `contextMode "off"`.

## MiniMax H3 (video, especially with a line)
Structure (official guide): for image-to-video with audio (i2va), start with an anchor line about Picture 1, then a blank line, then three fields in order:
1. `integrated_multimodal_description:` a single timeline: `[Shot 1]` without a timestamp, then `At MM:SS.mmm,` with strictly increasing timestamps; visible action, the camera in a natural phrase (type, amplitude, speed), speech, action sounds.
2. `overall_soundscape:` 1–4 sentences: ambience, action sounds, non-verbal human sounds; no dialogue or music. Use N/A only when silence is required.
3. `non_diegetic_music:` N/A if there is no music (music is added in the edit).
Dialogue: `<d>[language] line text</d>`, a stable speaker tag (S1), the speaker's description outside the tags, the words verbatim. For voice-over, say that the mouth is closed. Do not tag a character who does not speak.
Speaking template: the first frame as is, one continuous shot with no cuts, camera locked off (no zoom, no push-in), the person looks into the lens and speaks naturally with small head movements, the line in `<d>`, quiet background, no music.
Ask for signs of life (breathing, blinking, a weight shift, passers-by, wind in the hair) and place the line DURING the action, not after it; otherwise only the mouth moves. The voice is pinned by an ElevenLabs track; the words in the text serve only the mouth movement.
State the shot size as a fact ("one face with shoulders"); otherwise H3 tends to frame two people full-length.
Do not use a shot change for a small reframe (a camera move works better), do not describe inner emotions, and do not translate the line.

## LTX 2.5 (video without speech)
Lightricks guide: one paragraph in the present tense, 4–8 sentences per continuous shot. Order: shot type and genre; the scene with light and textures; the action as a chain of verbs; characters (age, hair, clothing, distinguishing features, emotion through physical signs); camera (its movement relative to the character and how the character looks afterwards); sound at the end. Multi-shot (2.5): one chronological paragraph, 2–4 shots; at each cut name the transition, re-establish the frame and say whether the sound continues. Write pauses and beats yourself. Avoid copying other people's prompts unchanged, crowds, mixed lighting, descriptions without action, chaotic motion, and expecting exact text in the frame.
Studio limits: the motion description is up to 28 words, with no "Avoid:" and no line breaks; the whole prompt is up to 5000 characters; refer to the first frame as the exact first frame.
LTX deforms objects in motion (liquid, macro); shoot those on H3.

## Drama shot card
The shot prompt is assembled from blocks, in this order. The person sees them as a card; the model receives English text.
| Block | What to write |
|---|---|
| Look | the series' look: style, light, lenses, palette; does not change the scene's time of day |
| Scene | location, time of day, what is visible |
| Characters | who is in frame; appearance and face come from the studio character, the text gives age, height and clothing from the approved look |
| Location map | where the camera is, who is left and right, where they look, where the entrance is |
| First frame | what is in the first frame; if the shot continues the previous one, its last frame |
| Framings | setups inside the shot: shot size and angle chosen for meaning, not in rotation |
| Action timing | setups and lines to the second, with a 0.5 s lead-in and a 0.4 s tail for an H3 line |
| Acting | visible performance: gaze, tempo, micro-reactions; emotion through the body |
| Audio | location ambience, action sounds, speech; music comes from the edit |
| Locks | what does not change, only for those in frame: hairstyle, clothing, object in hand |
| End state | how the shot ends: pose, clothing, object in hand; the next shot starts from this |

Take clothing from the character's approved look; the shot text gives only the change ("took off the scarf"). Do not write the clothing of a character who is not in the frame into the shot: the model will put it on whoever is in frame.

## Checklist
- [ ] English, except the line; no names, trigger words, IDs or "Avoid:"
- [ ] 9:16 stated; first frame vertical
- [ ] Krea: one frozen second, one angle, environment replaced entirely
- [ ] H3: anchor + 3 fields, increasing timestamps, `<d>` with the language, camera locked off for a speaker, music N/A
- [ ] H3: signs of life (breathing, blinking, weight shift) and the line during the action
- [ ] LTX: one paragraph of 4–8 sentences, action in verbs, camera and sound specified
- [ ] The line fits the clip (0.5 + speech + 0.4 s)
- [ ] Objects in motion or liquid not on LTX
- [ ] Prompt reread as an image: no flaws left to "fix later"

## Example (a woman at the door, H3, 5 s, 3.2 s line)
```
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

integrated_multimodal_description: [Shot 1] One continuous shot with no cuts: framing, apartment corridor, clothes and light stay exactly as in <Picture 1>. Camera: locked-off, no zoom, no push-in. From 0.00 s she breathes in and glances at the door; her weight shifts to the left foot, hair moves in the draught. At 0.50 s the woman (S1) looks into the lens and says <d>[English] You're late.</d> A blink on the last word; her hand drops from the key to her side.

overall_soundscape: Low elevator hum far down the corridor, a faint metal click of a key.

non_diegetic_music: N/A
```
The voice for "You're late." is pinned as a separate ElevenLabs track.

## Sources
See `references/sources.md`.
