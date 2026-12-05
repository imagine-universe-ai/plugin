---
name: model-limits-and-unit-planning
description: Limits of the studio's video models (MiniMax H3, LTX 2.5 and the long cloud models) and breaking a series into shots for the chosen model before shooting. Use when planning a series, choosing a model and shot length, when a scene or a line doesn't fit into a shot, and before sending video to generation. Do not use for prompts (prompting-krea2-h3-ltx) or sound (sound-and-lipsync-for-drama).
---

# Model Limits and Series Breakdown

## When to use
Before breaking a series into shots, before choosing a model, length and format, and before generating video. The numbers below were verified on 2026-12-05. Before planning, check them against the `list_generation_capabilities` response: it lists each model's durations, resolutions and frame shapes. If the response differs from the table, trust the response.

## Limits
| | MiniMax H3 | LTX 2.5 |
|---|---|---|
| Shot length | only 5, 8, 10, 12, 15 s | up to the ceiling for the resolution: 720p — 15 s, 1080p — 12, 1440p — 8, 2160p — 5 |
| Actual length | 5 s ≈ 5.17; 8 = 8.0; 10 ≈ 10.13; 12 ≈ 12.25; 15 ≈ 15.08 | 24 fps |
| Vertical 9:16 | 768×1344; 768p in a series | 720×1280 or 1080×1920 |
| 1080p | up to 8 s and no line | up to 12 s |
| First frame | required | required for "from an image" |
| First and last frame | both frames, one continuous shot | 5 s only |
| Line | a pinned ElevenLabs voice; speech = shot − 0.5 s lead-in − 0.4 s tail; in 15 s ≈ 14.1 s | don't plan lines |
| Native audio | don't use for speech | don't use for speech |

Long cloud models (availability — per `list_generation_capabilities`): Seedance 2.5 — 4–30 s, Wan 3.0 — 2–30 s, Kling 3.0 — 3–15 s, Omni 1.2 Flash — 3–15 s (with a first + last frame pair up to 10 s), Veo 3.1 Fast — only 4, 6, 8 s. All of them speak in their own voice. The hero's voice (ElevenLabs) is laid onto such a shot by visual dubbing after the shoot, up to 60 s; this has not yet been tested on generated video.

## Breakdown rules
1. **The shooting unit is a shot up to the model's limit.** On H3, up to 15 s. Inside a shot, 1–3 setups with cuts, lines and actions by the second. Short setups come from cuts inside the shot, not from separate clips.
2. **Model and format are chosen before the breakdown,** not after. Format is always 9:16, and the first frame is generated vertical.
3. **Cut the scene at pauses in speech.** Shot length is the nearest allowed length that fits 0.5 s + speech + 0.4 s. Don't cut the voice mid-phrase; a piece is no shorter than 3 s.
4. **The next shot of the same scene continues the previous one:** its first frame is the last frame of the previous shot; pose, clothing and the object in hand match the end of the previous shot.
5. **A speaker — H3 only.** Don't use LTX for speech. Liquid, macro, an object in motion — also H3: LTX crumples shape.
6. **H3 knows only the first frame** and fills in whatever isn't visible in it. Place cuts where hands and objects are out of frame. A hold without movement longer than ~2 s goes dead: ask for breathing, blinking, a weight shift.
7. **A speaker's frame is close,** with headroom above, and the camera is locked off within the shot.
8. **More expensive doesn't mean better.** On H3, 1080p doesn't work for lines; the working quality is 768p.

## Conflict: what to tell the person
Say what the limit is (the number), what is lost on each path, and give one recommendation. Don't decide contentious points for the person.
- **The scene is longer than the limit.** "The scene is 34 s, H3 holds 15": (a) cut at pauses into 15 + 12 + 7 and chain the shots from the last frame; (b) shoot it whole on a model with up to 30 s and lay the hero's voice by dubbing — slower and more expensive; (c) shorten the line.
- **A line longer than ~14 s.** (a) cut at a pause into two shots; (b) shorten it; (c) part of it as voice-over on a different setup.
- **1080p for a long speaking shot.** Up to 8 s and no line: (a) 768p; (b) split into 8 s shots.
- **Two people talk in a long setup and hand over an object.** H3 won't hold the hand, the object and the syllables: (a) setups inside the shot, hands out of frame at the cut; (b) one speaks in frame, the other reacts on a different setup; (c) drop the handover.
- **A two-person dialogue in one H3 shot** has not yet been tested with a live call. For now it is safer to have one line per setup.

## Before shooting
Show the plan in one block: shots, total length, model, price of each shot and of the whole batch — from the server's quote, not from memory. Launch only after a "yes" to this plan. "Rewrite it" is not consent to shoot.

## Checklist
- [ ] Model and 9:16 chosen before the breakdown, limits checked against `list_generation_capabilities`
- [ ] Every shot is an allowed length, speech + 0.9 s fits
- [ ] No speaking shots on LTX
- [ ] Shots of one scene start from the last frame of the previous one
- [ ] Conflicts shown to the person with 2–3 paths
- [ ] Plan with prices shown, "yes" received for this plan

## Example: a 30 s scene, two lines (6.5 and 12 s)
- Shot 1: 15 s, two setups. 0–7 s medium, a 6.5 s line; 7–15 s reaction close-up, no speech.
- Shot 2: 0.5 + 12 + 0.4 = 12.9 → 15 s, first frame is the last frame of shot 1, two setups: 0–8 s and 8–15 s.

## Sources
`references/sources.md`.
