---
name: sound-and-lipsync-for-drama
description: Plans sound and lip sync for 9:16 vertical series, from the sound sheet and voiced lines to on-screen speakers in MiniMax H3, the mix, loudness and the final review. Use when planning an episode's sound, voicing lines, staging a speaker on camera, mixing the track, or reviewing finished video for sound and lip sync. Not for breaking a scene into shots (model-limits-and-unit-planning) or for writing the H3 prompt itself (prompting-krea2-h3-ltx).
---

# Sound and Lip Sync for Drama

## When to use
- You are writing a sound sheet or an episode storyboard (sound is planned BEFORE the shots are generated).
- You are putting a line into a shot: voice-over, an H3 take, cutting the voice.
- You are building or checking the track, or reviewing a shot or an episode.

## Core rules
1. Sound is 60–80% of what makes a clip work. Two failures are never acceptable: a person speaks and there is no voice; something happens on screen and there is no sound.
2. On-screen speech: the ElevenLabs (v4) voice is recorded separately, then locked into H3 as a finished track (the shot's line in the character's voice). H3's native voice, generated from the text of the line, is always a rejected take. A clip without a locked line may only be shown muted and labeled "ignore the sound".
3. The language comes from the ElevenLabs voice: H3 moves the mouth to the supplied track, whatever the language.
4. Speakers go on H3.
5. Do not use the sound of the H3 shots in the edit: the model composes its own music for each clip, and the music bed jumps at every cut. In the edit, sound is one music track for the whole episode, plus the voice from the original voice-over, plus the sound effects specified for each shot.

## Staging a line in H3
- The track enters at frame 12 (0.5 s at 24 fps), and the tail after the line is 0.4 s. That leaves this much room for speech in a take: 5 s → about 4.1 s; 8 → 7.1; 10 → 9.1; 12 → 11.1; 15 → about 14.1 (see `references/sources.md`).
- Cut a long voice-over into takes at pauses, with the seam in the middle of the latest suitable pause. No piece is shorter than 3 s, so no fragments are left over.
- Never cut a line mid-phrase; the picture changes only in a pause.
- H3 modes that do not accept a line: two-stage 1080p and detail/sharpen passes. Do not use them for speaking shots.
- Speaker prompt: the first frame described as it is, "one continuous shot", camera locked (otherwise the model pushes in and the object in hand leaves the frame), the words of the line in `<d>[language] ...</d>` for the mouth, the voice locked, `non_diegetic_music: N/A`.
- In the edit, place the clip with a 0.5 s offset against its piece of the voice track.

## Clean vocal at the input
The lip sync driver moves the mouth by the envelope of the whole track, so a music beat makes the mouth "chew". Feed it the voice only. Before running, check the 40 ms envelope and the band split (kick 40–130 Hz against voice 300–3400 Hz); a gap under about 15 dB, or low-end peaks on the beats, means filter first. Check word stress before voicing, since ElevenLabs stresses some words its own way. After any voice processing, run speech recognition: intelligibility may drop.

## Sound sheet (before generating shots)
Name each row after the sound, not the picture, and give each one a reason:
| Layer | Rule |
|---|---|
| Voice | ElevenLabs, -16 LUFS, leveled before the mix |
| Music | one continuous bed, about -30 LUFS, 14–18 LU below the voice; 0.4 s fade-in, 1.5 s fade-out; sits in the midrange (at least about 25% of its energy in 150 Hz–2 kHz), otherwise it disappears on a phone speaker |
| Location ambience | continuous, unchanged at cuts, never drops out under the speaker; in a pause, quieter than any event |
| Action | one action layer on top of the ambience; every event has a sound or a noted reason for silence |

- Pre-lap: the next scene's sound enters before the cut (J-cut) and builds for at least 2 s; not on every cut, and never with a synthetic whoosh.
- No whooshes on transitions.
- Visible footsteps or rhythmic action: take the sound from the clip itself.
- Location ambience and individual sounds: generate them with ElevenLabs through the studio's sound tools, describing the place and the feeling rather than the object. Do not synthesize location ambience from noise.
- No repeats: crowd movement is one layer plus 2–4 accents, and the same accent appears no more than 1–2 times per scene.

## Timing
- Place a sound by the file's peak, not its start. For a grab or touch with a build-up, trim the file to about 50 ms before the peak.
- An event's sound ends on the event, and the picture changes on the same frame. If it does not fit into a pause in the line, change the line or the shot, not the timing of the sound.
- Tolerance: picture may lead sound by up to 125 ms; sound may lead picture by up to 45 ms (ITU-R BT.1359-1).
- Do not cut to the music beat.

## Final loudness
The finished episode sits at -14 to -16 LUFS (target -15), with peaks no higher than -1 dBTP. A loud line (peak 12+ dB above its LUFS) is compressed to a difference of about 10 dB, on that line only.
These numbers are working values; the ear makes the final call. Do not change anything a listener has approved by ear between versions.

## Checks
Measurements are an entry gate, not acceptance.
1. Measurements: no silence longer than 0.3 s; every line present in the mix (speech recognition); every event produces a local peak in its band (a rustle above 3 kHz), with the event's energy at least 3–4 dB above the background in its window. Check the local peak with a 20–50 ms envelope, not the RMS of the whole mix.
2. Voice-to-track correlation does not prove lip sync (in one clip at 0.98, the mouth stood still for a second). A frame-by-frame review by a model decides.
3. Use a reviewing model that hears the video's audio, and ask a targeted question ("does every action have a sound, does the mouth match the voice"), not an open "find the flaws": an open question misses missing foley. Trust only findings that repeat; the model is a second opinion, not a judge.
4. A sound fix counts as done only after reviewing the exact file that was delivered. File duration proves nothing; look at the envelope.
5. Listen to the master, not just the measurements: "silence" in a model's review often means a dry voice with no room tone, not a missing background.

## Checklist
- [ ] The sound sheet exists before shots are generated; every movement has a sound or a reason for silence
- [ ] Every line is ElevenLabs, locked in H3, with no native H3 voice
- [ ] The line fits the take (0.5 s + speech + 0.4 s) and is not cut mid-phrase
- [ ] Clean voice at the lip sync input
- [ ] One music track for the whole episode; no H3 shot sound in the mix
- [ ] Location ambience is continuous; background in pauses quieter than any event
- [ ] Events placed by peak, no whooshes; the next scene's sound enters early
- [ ] Loudness -14 to -16 LUFS, peaks no higher than -1 dBTP
- [ ] Model review with a targeted question passed on the final file

## Example (a woman at the door, 3.2 s line)
Sheet: voice — ElevenLabs "You're late." (3.2 s); ambience — stairwell, elevator hum; action — key in the lock 0.4 s before the line; music — single bed, fading out 0.6 s before the next scene.
Take: 0.5 + 3.2 + 0.4 = 4.1 s → clip length 5 s. Prompt: first frame as it is, camera locked, line in `<d>[English] You're late.</d>`, track locked from frame 12. The H3 clip's own sound is discarded; the key in the lock is placed by the file's peak (the rustle trimmed to 50 ms before the click).

## Sources
See `references/sources.md`.
