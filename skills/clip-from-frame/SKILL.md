---
name: clip-from-frame
description: A clip from an approved frame — choosing the video model and mode (first frame, first and last, loop), format from the frame, the hero's line lip-synced, price and confirmation before launch, check of the finished file. Use when a frame or a hero sheet is already approved and a clip is needed, and when someone asks to "bring a picture to life". Do not use for breaking a series into shots (model-limits-and-unit-planning), for prompt text tailored to a model (prompting-krea2-h3-ltx), or for the clip's sound (sound-and-lipsync-for-drama).
---

# Clip from a Frame

## When to use
There is an approved frame: a frame with the hero, a frame with the product, a hero sheet. A clip is needed. No frame yet — make the frame first (`product-ad` for ads, `generate_images` for a hero). Don't launch video without an approved frame.

## What holds the video
- **Video holds a person only through the first frame.** There is no trained hero for video: the hero is first drawn as an image with `characterId`, then that image is given to the video.
- **The model sees only the first frame** and fills in whatever isn't in it: hands beyond the edge, the back of the product, the other half of the room. Everything important for the shot must be in frame, or out of frame for the entire shot.
- **First and last frame** — one continuous shot. Both frames from one recipe: the same model, the same hero, the same words about clothing, light and location; only the camera changes. Don't crop the first frame out of the last: a crop gives a zoom instead of a camera move. Before launch, put the frames side by side and compare color, light, body, face.
- **Loop** — the same frame twice in `sourceAssetIds` with the `first_last_frame` mode: the clip ends on the frame it started with.

## Format
- The clip's format is **the shape of the frame**. Default 9:16, and the frame is vertical from the start: cropping a wide frame to 9:16 loses two thirds of the picture and the hero's head.
- `aspectRatio` and `resolution` in every call. Allowed combinations — the model's `limits.resolutions`, `limits.durationsByResolution`, `limits.aspectRatiosByResolution` in `list_generation_capabilities`.
- The frame is one step above the clip's output. Verticality is confirmed by the finished file's size in pixels, not by the field in the request.

## Choosing the model and mode
1. `list_generation_capabilities`, `mediaType: video`, only `available: true`. Each model has modes (`modes`), durations, sizes, sound (`limits.audio`) and price (`cost.byResolutionDuration`).
2. Mode: `image` — one start frame; `first_last_frame` — two frames; `references` — images as references without a start frame; `text` — no images, not suitable for ads or a hero.
3. **Someone speaks in frame — only a model that takes a recorded line** (`lineAudioAssetId` + `lineStartSeconds`; currently that is MiniMax H3). The voice is a clean recording of the line without music or noise, each hero with their own voice. The line starts inside the clip and is no longer than the rest of the clip.
4. **The video model's own sound doesn't go into the final cut:** the model invents speech and music. If the model's sound can be turned off, request no sound (`audio: false`). The clip's sound is assembled separately (`sound-and-lipsync-for-drama`).
5. Liquid, macro, an object in a moving hand — a model that holds shape. Don't use models that crumple shape for a product. Limits — `model-limits-and-unit-planning`.

## The clip prompt
- Describe what is visible in the frame, in your own words, based on the frame: who, what they're wearing, what's in their hand, where the label is. A vague product description and the model will swap the product.
- Action — how the shot starts and how it ends. The product moves little. A hold without movement longer than ~2 s goes dead: ask for breathing, blinking, a weight shift.
- A shot without a line: "mouth closed, no talking, no speech".
- Camera: one move or static; for a speaker the camera is static, the frame close, headroom above.

## Price and launch
1. Price — from `cost.byResolutionDuration[resolution][duration]` of the chosen model. If the tool in this connection's schema has `preflight`, verify the price with it.
2. **Show the plan in one block:** clips, model, mode, duration, size, price of each and of the whole batch. Launch only after a "yes" to this plan. "Rewrite it" or "fix the text" is not consent to shoot.
3. `generate_videos` with `model`, `mode`, `prompt`, `sourceAssetIds`, `aspectRatio`, `resolution`, `durationSeconds`, `expectedCreditCost` and a new `idempotencyKey` for each clip.
4. `CONFIRMATION_REQUIRED` — video always asks for confirmation: state the price from the response and after a "yes" repeat the same call with `confirmationToken`. `PRICE_CHANGED` — nothing was charged, state the new price and ask again. A refusal over money — stop, no retries.
5. `get_generation` with `waitSeconds`. Don't resubmit a clip that is already running: every submission is billed separately.

## Clip check before showing
- File size in pixels and duration are what was ordered.
- A contact sheet at 1 frame per second across the full length, every frame by eye: the product isn't swapped, the label and captions haven't drifted, the product state hasn't reverted, nothing has merged with the clothing.
- Line: the lips move while the voice is heard and are closed without it.
- With first and last frame — no jump in color or body at the join.
- A defect means reshooting the clip or redoing the frame, not hiding it in the edit.

## Checklist
- [ ] Frame approved and vertical from the start
- [ ] Model and mode from `list_generation_capabilities`, size and duration combination allowed
- [ ] Speaker — a model with a recorded line; a shot without a line — mouth closed
- [ ] The model's own sound doesn't go into the final cut
- [ ] Plan with prices shown, "yes" to this plan, confirmation passed
- [ ] Clip checked by pixels and contact sheet

## Sources
`references/sources.md`.
