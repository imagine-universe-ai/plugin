---
name: sound-and-lipsync-for-drama
description: Plans sound and lip sync for vertical 9:16 series, covering the sound sheet, recorded lines, on-screen speakers in lip-sync video models, the mix, loudness targets and the final review. Use when planning an episode's sound, recording lines, staging a speaker on camera, mixing the track, or reviewing a finished video for sound and lip sync. Not for breaking a scene into shots (see editing-grammar-for-shots) or writing the lines themselves (see vertical-series-dialogue).
---

# Sound and lip sync for drama

## When to use
- You are writing a sound sheet or an episode storyboard. Plan sound before the shots are generated.
- You are putting a line into a shot: a voice-over, a lip-synced take, cutting the voice.
- You are building or checking the track, or reviewing a shot or an episode.

## Core rules
1. Treat sound as the larger half of the work: a working rule of thumb is that it accounts for 60–80 % of what makes a clip land. Two failures are never acceptable: a person speaks and there is no voice; something happens on screen and there is no sound.
2. Record on-screen speech separately, in the character's voice, with a voice or text-to-speech tool (ElevenLabs, for example). If your video model accepts an audio track for lip sync (MiniMax H3, for example), give it the finished line. A voice the video model invents from the text of the line is a rejected take: it does not match the character's voice from shot to shot. If you share a draft clip before its line is recorded, share it muted and say so.
3. The language comes from the recorded voice: a lip-sync model moves the mouth to the supplied track, whatever the language.
4. Generate on-screen speakers with a model that lip-syncs to a supplied track.
5. Do not use the audio that video models generate for each clip. Many compose their own music per clip, so the music jumps at every cut. In the edit, the sound is one music track for the whole episode, plus the voice from the recorded lines, plus the sound effects specified for each shot.

## Staging a line in a lip-sync take
The figures below are for MiniMax H3, as an example; check the equivalents for your model.
- The track enters at frame 12 (0.5 s at 24 fps), and the tail after the line is 0.4 s. That leaves this much room for speech in a take: 5 s → about 4.1 s; 8 s → 7.1 s; 10 s → 9.1 s; 12 s → 11.1 s; 15 s → about 14.1 s (see [references/sources.md](references/sources.md)).
- Cut a long voice-over into takes at pauses, with each seam in the middle of the latest suitable pause. No piece is shorter than 3 s, so no fragments are left over.
- Never cut a line mid-phrase; the picture changes only in a pause.
- Some generation modes drop the audio input; in MiniMax H3, the two-stage 1080p mode and the detail or sharpen passes do. Do not use such modes for speaking shots.
- Speaker prompt: describe the first frame as it is, say "one continuous shot", and lock the camera (otherwise the model pushes in and the object in hand leaves the frame). In MiniMax H3's prompt format, the words of the line go in `<d>[language] ...</d>` for the mouth, the supplied voice is locked, and `non_diegetic_music: N/A` is set.
- In the edit, place the clip with a 0.5 s offset against its piece of the voice track.

## Clean vocal at the input
A lip-sync model moves the mouth by the envelope of the whole track, so a music beat makes the mouth chew. Give it the voice only. Before running, check the 40 ms envelope and the band split (kick 40–130 Hz against voice 300–3400 Hz): a gap under about 15 dB, or low-end peaks on the beats, means filter first. Check word stress before recording, since text-to-speech voices stress some words their own way. After any voice processing, run speech recognition: intelligibility may drop.

## Sound sheet (before generating shots)
Name each row after the sound, not the picture, and give each one a reason.

| Layer | Rule |
|---|---|
| Voice | recorded separately, -16 LUFS, leveled before the mix |
| Music | one continuous bed, about -30 LUFS, 14–18 LU below the voice; 0.4 s fade-in, 1.5 s fade-out; sits in the midrange (at least about 25 % of its energy in 150 Hz–2 kHz), otherwise it disappears on a phone speaker |
| Location ambience | continuous, unchanged at cuts, never drops out under the speaker; in a pause, quieter than any event |
| Action | one action layer on top of the ambience; every event has a sound or a noted reason for silence |

- **Pre-lap:** the next scene's sound enters before the cut (a J-cut) and builds for at least 2 s; not on every cut, and never as a synthetic whoosh.
- No whooshes on transitions.
- For visible footsteps or rhythmic action, take the sound from the clip itself.
- Generate location ambience and individual sounds with a sound-effects model (ElevenLabs, for example), describing the place and the feeling rather than the object. Do not synthesize location ambience from noise.
- No repetition: crowd movement is one layer plus two to four accents, and the same accent appears no more than once or twice per scene.

## Timing
- Place a sound by the file's peak, not its start. For a grab or touch with a build-up, trim the file to about 50 ms before the peak.
- An event's sound ends on the event, and the picture changes on the same frame. If it does not fit into a pause in the line, change the line or the shot, not the timing of the sound.
- Tolerance: sound may lag picture by up to 125 ms and lead it by up to 45 ms (ITU-R BT.1359-1).
- Do not cut to the music beat.

## Final loudness
The finished episode sits at -14 to -16 LUFS (target -15), with true peaks no higher than -1 dBTP. A loud line (peak 12 dB or more above its LUFS) is compressed to a difference of about 10 dB, on that line only.

These numbers are working values; the ear makes the final call. Between versions, do not change anything a listener has already approved by ear.

## Review
Measurements are an entry gate, not acceptance.
1. **Measure.** No silence longer than 0.3 s; every line is present in the mix (check with speech recognition); every event produces a local peak in its band (a rustle above 3 kHz), with the event's energy at least 3–4 dB above the background in its window. Check the local peak with a 20–50 ms envelope, not the RMS of the whole mix.
2. **Do not trust correlation alone.** A high voice-to-track correlation does not prove lip sync: in one clip it read 0.98 while the mouth stood still for a second. A frame-by-frame review decides.
3. **Ask a targeted question.** Use a reviewing model that can hear the video's audio, and ask a targeted question ("does every action have a sound, does the mouth match the voice") rather than an open "find the flaws": an open question misses missing sound effects. Trust only findings that repeat; the model is a second opinion, not a judge.
4. **Review the delivered file.** A sound fix counts as done only after reviewing the exact file that was delivered. File duration proves nothing; look at the envelope.
5. **Listen to the master.** "Silence" in a model's review often means a dry voice with no room tone, not a missing background.

## Checklist
- [ ] The sound sheet exists before shots are generated; every movement has a sound or a reason for silence.
- [ ] Every line is a separately recorded voice supplied to the lip-sync model; no voice invented by the video model.
- [ ] The line fits the take (0.5 s + speech + 0.4 s in the H3 example) and is not cut mid-phrase.
- [ ] Clean voice at the lip-sync input.
- [ ] One music track for the whole episode; no per-clip generated audio in the mix.
- [ ] Location ambience is continuous; the background in pauses is quieter than any event.
- [ ] Events placed by peak, no whooshes; the next scene's sound enters early.
- [ ] Loudness -14 to -16 LUFS, true peaks no higher than -1 dBTP.
- [ ] A model review with a targeted question passed on the final file.

## Example (a woman at the door, 3.2 s line)
Sheet: voice, the recorded line "You're late." (3.2 s); ambience, a stairwell with elevator hum; action, a key in the lock 0.4 s before the line; music, a single bed fading out 0.6 s before the next scene.

Take (MiniMax H3 timings): 0.5 + 3.2 + 0.4 = 4.1 s, so the clip is 5 s. Prompt: the first frame as it is, camera locked, the line in `<d>[English] You're late.</d>`, the track locked from frame 12. The clip's own generated audio is discarded; the key in the lock is placed by the file's peak (the rustle trimmed to 50 ms before the click).

## Sources
See [references/sources.md](references/sources.md).
