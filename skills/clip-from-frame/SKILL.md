---
name: clip-from-frame
description: Turns an approved still into a video clip. Chooses the video model and mode (first frame, first and last frame, loop), takes the format from the still, lip-syncs a character's line, quotes the price and waits for confirmation before submitting, then checks the finished file. Use when a still or a character sheet is already approved and a clip is needed, or when someone asks to "bring a picture to life". Not for breaking a series into shots (model-limits-and-unit-planning), for model-specific prompt text (prompting-krea2-h3-ltx), or for the clip's sound (sound-and-lipsync-for-drama).
---

# Clip from a Still

## When to use
There is an approved still: a still of a character, a still with a product, or a character sheet, and a clip is needed. If there is no still yet, make one first (`product-ad` for ads, `imagine:generate_images` for a character). Do not submit video without an approved still.

## What holds the video together
- **Video keeps a person only through the first frame.** There is no trained character for video: draw the character as a still with `characterId` first, then give that still to the video model.
- **The model sees only the first frame** and invents whatever is not in it: hands beyond the edge, the back of the product, the other half of the room. Everything that matters for the shot must be in frame, or out of frame for the entire shot.
- **First and last frame** make one continuous shot. Generate both stills from one recipe: the same model, the same character, the same words about clothing, light and location; only the camera changes. Do not crop the first frame out of the last: a crop produces a zoom instead of a camera move. Before submitting, put the two stills side by side and compare color, light, body and face.
- **Loop**: pass the same still twice in `sourceAssetIds` with the `first_last_frame` mode, so the clip ends on the frame it started with.

## Format
- The clip's format is **the shape of the still**. The default is 9:16, and the still is vertical from the start: cropping a wide still to 9:16 loses two thirds of the picture and the character's head.
- Pass `aspectRatio` and `resolution` in every call. Valid combinations are in the model's `limits.resolutions`, `limits.durationsByResolution` and `limits.aspectRatiosByResolution` in `imagine:list_generation_capabilities`.
- The still is one size step above the clip's output. Confirm verticality by the finished file's pixel dimensions, not by the request field.

## Choosing the model and mode
1. Call `imagine:list_generation_capabilities` with `mediaType: video` and use only models with `available: true`. Each model lists its modes (`modes`), durations, sizes, sound (`limits.audio`) and price (`cost.byResolutionDuration`).
2. Modes: `image` takes one start frame; `first_last_frame` takes two; `references` uses images as references without a start frame; `text` uses no images and does not suit ads or a character.
3. **If someone speaks on screen, use only a model that accepts a recorded line** (`lineAudioAssetId` + `lineStartSeconds`), such as MiniMax H3. The voice is a clean recording of the line with no music or noise, and each character has their own voice. The line starts inside the clip and is no longer than the remaining clip time.
4. **The video model's own sound never goes into the final cut:** the model invents speech and music. If the model's sound can be turned off, request no sound (`audio: false`). The clip's sound is built separately (`sound-and-lipsync-for-drama`).
5. For liquid, macro or an object in a moving hand, use a model that holds shape; avoid models that deform a product. Limits are in `model-limits-and-unit-planning`.

## The clip prompt
- Describe what is visible in the still, in your own words: who, what they are wearing, what is in their hand, where the label is. A vague product description lets the model swap the product.
- Action: how the shot starts and how it ends. The product moves little. A hold with no movement longer than ~2 s looks frozen, so ask for breathing, blinking, a weight shift.
- For a shot with no line: "mouth closed, no talking, no speech".
- Camera: one move or static. For a speaker, the camera is static, the framing close, with headroom above.

## Price and submission
1. The price is `cost.byResolutionDuration[resolution][duration]` for the chosen model. If the tool in this connection's schema has `preflight`, confirm the price with it.
2. **Present the plan in one block:** clips, model, mode, duration, size, the price of each clip and of the whole batch. Submit only after a "yes" to this plan. "Rewrite it" or "fix the text" is not consent to shoot.
3. Call `imagine:generate_videos` with `model`, `mode`, `prompt`, `sourceAssetIds`, `aspectRatio`, `resolution`, `durationSeconds`, `expectedCreditCost` and a new `idempotencyKey` for each clip.
4. Video always returns `CONFIRMATION_REQUIRED`: state the price from the response and, after a "yes", repeat the same call with `confirmationToken`. On `PRICE_CHANGED`, nothing was charged: state the new price and ask again. If the request is refused for lack of credits, stop; do not retry.
5. Call `imagine:get_generation` with `waitSeconds`. Do not resubmit a clip that is already running: every submission is billed separately.

## Clip check before showing
- Pixel dimensions and duration match the order.
- Make a contact sheet at 1 frame per second across the full length and check every frame by eye: the product has not been swapped, the label and captions have not drifted, the product state has not reverted, nothing has merged into the clothing.
- Line: the lips move while the voice is heard and stay closed without it.
- With first and last frame: no jump in color or body at the join.
- A rejected take means reshooting the clip or redoing the still, not hiding it in the edit.

## Checklist
- [ ] Still approved and vertical from the start
- [ ] Model and mode taken from `list_generation_capabilities`; size and duration combination is valid
- [ ] Speaker: a model with a recorded line; shot without a line: mouth closed
- [ ] The model's own sound stays out of the final cut
- [ ] Plan with prices shown, "yes" to this plan, confirmation passed
- [ ] Clip checked by pixel dimensions and contact sheet

## Sources
`references/sources.md`.
