---
name: model-limits-and-unit-planning
description: Summarizes the limits of the studio's video models (MiniMax H3, LTX 2.5 and the long-form cloud models) and breaks a series into shots that fit the chosen model before anything is shot. Use when planning a series, choosing a model and shot length, when a scene or a line does not fit into one shot, and before sending video to generation. Not for prompt writing (prompting-krea2-h3-ltx) or sound (sound-and-lipsync-for-drama).
---

# Model Limits and Shot Planning

## When to use
Before breaking a series into shots, before choosing a model, length and format, and before generating video. The numbers below can change: before planning, check them against the `imagine:list_generation_capabilities` response, which lists each model's durations, resolutions and frame shapes. If the response differs from the table, trust the response.

## Limits
| | MiniMax H3 | LTX 2.5 |
|---|---|---|
| Shot length | 5, 8, 10, 12 or 15 s only | up to the ceiling for the resolution: 720p — 15 s, 1080p — 12, 1440p — 8, 2160p — 5 |
| Actual length | 5 s ≈ 5.17; 8 = 8.0; 10 ≈ 10.13; 12 ≈ 12.25; 15 ≈ 15.08 | 24 fps |
| Vertical 9:16 | 768×1344; 768p for a series | 720×1280 or 1080×1920 |
| 1080p | up to 8 s, no line | up to 12 s |
| First frame | required | required for image-to-video |
| First and last frame | both frames, one continuous shot | 5 s only |
| Line | a pinned ElevenLabs voice; speech = shot − 0.5 s lead-in − 0.4 s tail; in 15 s ≈ 14.1 s | do not plan lines |
| Native audio | do not use for speech | do not use for speech |

Long-form cloud models (availability per `list_generation_capabilities`): Seedance 2.5 — 4–30 s, Wan 3.0 — 2–30 s, Kling 3.0 — 3–15 s, Omni 1.2 Flash — 3–15 s (up to 10 s with a first + last frame pair), Veo 3.1 Fast — 4, 6 or 8 s only. All of them speak in their own voice. The character's ElevenLabs voice can be laid onto such a shot by visual dubbing after the shoot, up to 60 s; results on generated video are not yet proven.

## Breakdown rules
1. **The unit of shooting is a shot up to the model's limit.** On H3 that is up to 15 s. Inside a shot, plan 1–3 setups with cuts, and lines and actions to the second. Short setups come from cuts inside the shot, not from separate clips.
2. **Choose the model and format before the breakdown,** not after. The format is always 9:16, and the first frame is generated vertical.
3. **Cut the scene at pauses in speech.** Shot length is the nearest allowed length that fits 0.5 s + speech + 0.4 s. Never cut the voice mid-phrase; no piece is shorter than 3 s.
4. **The next shot of the same scene continues the previous one:** its first frame is the previous shot's last frame, and pose, clothing and the object in hand match the end of the previous shot.
5. **Speakers go on H3 only.** Do not use LTX for speech. Liquid, macro and objects in motion also go on H3: LTX deforms them.
6. **H3 knows only the first frame** and invents whatever is not visible in it. Place cuts where hands and objects are out of frame. A hold with no movement longer than ~2 s looks frozen, so ask for breathing, blinking, a weight shift.
7. **A speaker's framing is close,** with headroom above, and the camera is locked off for the whole shot.
8. **More expensive is not better.** On H3, 1080p does not support lines; the working resolution is 768p.

## Conflicts: what to tell the person
State the limit (the number), what each option costs the scene, and give one recommendation. Leave contested choices to the person.
- **The scene is longer than the limit.** "The scene is 34 s, H3 holds 15": (a) cut at pauses into 15 + 12 + 7 and chain the shots from each last frame; (b) shoot it whole on a model that runs up to 30 s and dub the character's voice afterwards, which is slower and more expensive; (c) shorten the line.
- **A line longer than ~14 s.** (a) cut at a pause into two shots; (b) shorten it; (c) move part of it to voice-over on a different setup.
- **1080p for a long speaking shot.** 1080p allows up to 8 s and no line: (a) use 768p; (b) split into 8 s shots.
- **Two people talk in a long setup and hand over an object.** H3 will not hold the hand, the object and the syllables at once: (a) setups inside the shot, with hands out of frame at the cut; (b) one speaks on camera, the other reacts on a different setup; (c) drop the handover.
- **A two-person dialogue in one H3 shot** is unproven. For now, one line per setup is safer.

## Before shooting
Present the plan in one block: shots, total length, model, the price of each shot and of the whole batch, taken from the server's quote rather than from memory. Submit only after a "yes" to this plan. "Rewrite it" is not consent to shoot.

## Checklist
- [ ] Model and 9:16 chosen before the breakdown; limits checked against `list_generation_capabilities`
- [ ] Every shot has an allowed length, and speech + 0.9 s fits
- [ ] No speaking shots on LTX
- [ ] Shots in one scene start from the previous shot's last frame
- [ ] Conflicts presented to the person with 2–3 options
- [ ] Plan with prices shown and a "yes" received for this plan

## Example: a 30 s scene with two lines (6.5 s and 12 s)
- Shot 1: 15 s, two setups. 0–7 s medium shot with the 6.5 s line; 7–15 s reaction close-up, no speech.
- Shot 2: 0.5 + 12 + 0.4 = 12.9 → 15 s. The first frame is the last frame of shot 1; two setups, 0–8 s and 8–15 s.

## Sources
`references/sources.md`.
