---
name: sound-and-lipsync-for-drama
description: Sound and lip sync for 9:16 vertical series. Use when planning an episode's sound, voicing lines, staging a speaker in frame (MiniMax H3), mixing the track, and reviewing finished video. Rule number one - on-screen speech uses only an ElevenLabs voice locked into H3; the model's native voice is a defect.
---

# Sound and Lip Sync for Drama

## When to use
- You are writing a sound sheet or an episode storyboard (sound is planned BEFORE the shots are generated).
- You are putting a line into a shot: voice-over, an H3 take, cutting the voice.
- You are assembling or checking the track, or reviewing a shot or an episode.

## Core (studio rules, not up for debate)
1. Sound is 60-80% of success. Two unacceptable defects: a person speaks but there is no voice; an event happens in frame but there is no sound.
2. On-screen speech: the ElevenLabs (v4) voice is made separately, then locked into H3 as a finished track (the shot's line in the character's voice). H3's native voice (generated from the line's text) is always a defect, including in Russian. A clip where the line is not locked may only be shown muted and marked "ignore the sound".
3. H3's languages do not concern us: H3 moves the mouth to our track; the language is set by ElevenLabs.
4. The word to use with people: "lip sync", not "lips".
5. The speaker is H3 only. Do not offer InfiniteTalk, Kandinsky, FlashHead, or LTX as alternatives.
6. Do not take the sound of H3 shots themselves into the edit: the model composes its own music for each clip, and the bed jumps at the cuts. In the edit, sound = one music track for the whole episode + the voice from the original voice-over + explicitly specified sound effects.

## How a line is staged in H3
- The track enters at frame 12 (0.5 s at 24 fps); the tail after the line is 0.4 s. So the room left for speech in a take is: 5 s -> about 4.1 s; 8 -> 7.1; 10 -> 9.1; 12 -> 11.1; 15 -> about 14.1 (calculation, see `references/sources.md`).
- A long voice-over is cut into takes at pauses (the seam is the middle of the latest suitable pause); a piece is no shorter than 3 s, so no fragments are left. The board does not accept a voice longer than 90 s.
- Do not cut a line mid-phrase; the picture changes only in a pause.
- H3 modes that do not take a line: two-stage 1080p, detail/sharpen passes. Do not use them for speaking shots.
- Speaker prompt: the first frame described as it is, "one continuous shot", camera locked (otherwise Turbo pushes in and the object in hand leaves the frame), the words of the line in `<d>[language] ...</d>` for the mouth, the voice locked, `non_diegetic_music: N/A`.
- In the edit, the clip is placed with a 0.5 s offset against its piece of voice.

## Clean vocal at the input
The lip sync driver moves the mouth by the envelope of the whole track: a music beat turns the mouth into "chewing". Feed only the voice. Before running, check the 40 ms envelope and the band split (kick 40-130 Hz versus voice 300-3400 Hz); a gap of less than about 15 dB or low-end peaks on the beats means filter first. Check word stress before voicing (ElevenLabs inflects words its own way); after any voice processing, run speech recognition: intelligibility may drop.

## Sound sheet (before generating shots)
Each sheet row is named after the sound, not the picture, and each has a reason:
| Layer | Rule |
|---|---|
| Voice | ElevenLabs, -16 LUFS, leveled before the mix |
| Music | one continuous bed, about -30 LUFS, 14-18 LU below the voice; fade-in 0.4 s, fade-out 1.5 s; lives in the midrange (share of 150 Hz-2 kHz at least about 25%), otherwise it disappears on a phone |
| Location ambience | continuous, does not change at cuts, does not drop out under the speaker; in a pause quieter than any event |
| Action | one action layer on top of the ambience; an event with sound or a recorded reason for silence |

- Pre-lap: the next scene's sound enters before the cut (J-cut) and builds for at least 2 s; not on every cut and not with a synthetic whoosh.
- No whooshes on transitions.
- Visible footsteps or rhythmic action - the sound is taken from the clip itself.
- Location ambience and individual sounds - ElevenLabs via the platform's tools; the request describes the place and the feeling, not the object. Do not synthesize location ambience from noise.
- No repeats: crowd movement = one layer + 2-4 accents; the same accent no more than 1-2 times per scene.

## Timing
- Place by the file's peak, not its start. Grab/touch: trim a file with a build-up to about 50 ms before the peak.
- An event's sound ends on the event; the picture changes on the same frame. If it does not fit into a pause in the line, change the line or the shot, not the timing of the sound.
- Tolerance: picture may lead sound by up to 125 ms, sound may lead picture by up to 45 ms (ITU-R BT.1359-1).
- Do not fit cuts to the music beat.

## Final loudness
Finished episode -14 to -16 LUFS (target -15), peak no higher than -1 dBTP. A loud line (peak 12+ dB above its LUFS) is compressed to a difference of about 10 dB on that line only.
These numbers are working values: a human ear makes the final call. What the listener has approved by ear is not touched between versions.

## Checks
Measurements are an entry gate, not acceptance.
1. Measurements: no silence longer than 0.3 s; every line is present in the mix (speech recognition); an event produces a local peak in its band (rustle - above 3 kHz), the event's energy above the background in its window at least 3-4 dB; check the local peak with a 20-50 ms envelope, not the RMS of the whole mix.
2. Voice-to-track correlation does not prove lip sync (in a clip at 0.98 the mouth stood still for a second). A frame-by-frame review by a model decides.
3. Review by a model that hears the video's audio: a targeted question ("does every action have a sound, does the mouth match the voice"), not an open "find the flaws" — an open question does not catch missing foley. Trust the listener only on what repeats; the model is a second opinion, not a judge.
4. Consider a sound fix done only after a review of the same file that was delivered. File duration proves nothing - look at the envelope.
5. Listen to the master, not just the measurements: "silence" in a model's review often refers to a dry voice with no room tone, not to the background.

## Checklist
- [ ] The sound sheet exists before shots are generated; every movement has a sound or a reason for silence
- [ ] Every line is ElevenLabs, locked in H3, no native H3 voice
- [ ] The line fits the take (0.5 s + speech + 0.4 s), not cut mid-phrase
- [ ] Clean voice at the lip sync input
- [ ] One music track for the whole episode, no H3 shot sound in the mix
- [ ] Location ambience is continuous; background in pauses quieter than any event
- [ ] Events placed by peak, no whooshes; the next scene's sound enters early
- [ ] Loudness -14 to -16 LUFS, peak no higher than -1 dBTP
- [ ] Model review with a targeted question passed on the final file

## Example (shot: heroine at the door, 3.2 s line)
Sheet: voice - ElevenLabs "You're late." (3.2 s); ambience - stairwell, elevator hum; action - key in the lock 0.4 s before the line; music - single bed, fades out 0.6 s before the next scene.
Take: 0.5 + 3.2 + 0.4 = 4.1 s -> clip length 5 s. Prompt: first frame as it is, camera locked, line in `<d>[English] You're late.</d>`, track locked from frame 12. The H3 clip's own sound is discarded; the key in the lock is placed by the file's peak (the rustle trimmed 50 ms before the click).
