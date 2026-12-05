---
name: camera-lenses-and-depth
description: Focal lengths and their effect on the face and space, depth of field, crop factor, anamorphic lenses, the three depth planes in a frame, and how to phrase optics, camera movement and focus in prompts for frame and video generation (Krea 2, GPT Image, H3, LTX). Use when choosing a "lens" for a frame, writing the depth block, and choosing words for camera movement.
---

# Lenses & depth

## When to use
- You are choosing the "focal length" and depth of field for a frame.
- The frame must not look flat: foreground/midground/background.
- You are phrasing camera movement for a video model.

Important: the model has no real lens. A named lens is a stylistic hint, not a physical calculation; check the result by eye.

## Optics facts (briefly)
- Focal length and angle of view are inversely related: longer — narrower frame. The "normal" lens on full frame is ≈ 50 mm (diagonal ~53°).
- **Crop factor**: on a smaller sensor the same number gives a narrower angle; hence "35 mm equivalent". In the prompt we always mean the full-frame equivalent.
- **Facial distortion is determined by distance, not by the lens.** A wide lens up close enlarges the nose relative to the ears; a telephoto from afar keeps proportions and "flatters". Long lenses also compress space: the background is "pulled" toward the character.
- **Depth of field (DoF)** is shallower with: a wide aperture (small f-number), a close subject, a long lens, a large sensor. At the same shot size, different focal lengths give similar DoF — the difference is more in the background (compression, size of blur circles).
- **Anamorphic**: horizontal squeeze (usually 2×), so a 50 mm anamorphic ≈ the horizontal angle of a 25 mm with the vertical angle of a 50; it gives vertically stretched bokeh and horizontal bluish flares. For 9:16 its value is low (widescreen aesthetic); as a "look" in a prompt it is acceptable, but it does not promise real effects — some effects are imitated.

## Scale for the prompt
| Equivalent | Effect | Where |
|---|---|---|
| 14–24 mm | space stretched, distance grows, edges stretch | environment, wides, dynamics, rooms; do not put a face up close |
| 28–35 mm | "reportage", natural perspective | action, walking, mediums |
| 50 mm | neutral | fallback |
| 85 mm | clean face, soft background | close-ups, portrait |
| 100–135 mm | background compressed into soft vertical blobs, face sharp | intimate close-ups, emotion, background wall from a distance |
| 200 mm+ | strong compression, flat | detachment, observation, haze |

Studio rule: do not keep everything at 24–50 mm from eye level; short 16–35 for environments, 85–135 for faces, low/high positions mixed. Long lenses are not free: at 100 mm, one of three measured shots lost the eyeline — the taste call belongs to the director.

## Three depth planes (mandatory in every prompt)
1. **Foreground (at the lens)** — a specific object, not emptiness: grass, palms, a door frame, a wedge of light, a sleeve, dust. Usually out of focus, covering 1/5–1/3 of the frame.
2. **Midground** — the character and their action.
3. **Background** — place, light, sky, perspective.
Adjacent frames repeat neither the shot size nor the foreground placement.

## Step-by-step rules
1. Decide what is in focus: face, hand, object. Say it in words ("face sharp, background soft vertical blobs").
2. Choose the equivalent from the table; within the same series — different focal lengths.
3. Name the three planes.
4. Light — from visible sources; one logical source per frame.
5. For video: fix the lens and depth in the first frame (H3 animates what is in the frame). In the movement text — only the action and "the camera holds" (see below).
6. Dolly vs zoom: dolly — the camera travels, perspective changes; zoom — the focal length changes, space flattens. If neither is needed, write "locked-off, the camera holds still".
7. If camera movement is needed — one movement, speed and smoothness, end position and distance, camera height, and an explicit ban on competing ones ("dolly, no zoom").

## Our limits on camera movement
- Do not ask the model for a push-in/zoom by default: H3/LTX amplify anything named and drift (the camera pushes in "to a talking head" and breaks lettering/the object).
- An accent push-in — only on a face speaking to camera, not on an object and not under a voice-over.
- Movement that is still needed (raising a phone, a step, a turn) — provide it through the first frame: a real shot from the needed position, not a crop; in the text — "hand trembles slightly, no zoom".
- Shot size changes by cropping the clip itself, not by inserting a first frame with a push-in; cutting one clip into a "wide" and a "close" back to back reads as a digital push-in.

## Checklist
- [ ] Focal length named as an equivalent and matches the shot type.
- [ ] A face up close is not shot at 14–24 mm.
- [ ] Foreground/midground/background named.
- [ ] What is in focus — written.
- [ ] For video: camera movement is either absent ("holds still") or single, with an end point and speed.
- [ ] Adjacent frames differ in focal length.
- [ ] Edges/face checked at 100 %.

## Example prompt (close-up at 105 mm, shallow depth)
> 9:16 vertical. Close-up on a 105mm lens at f/2, camera at chest height of the subject, slightly below her eyeline looking up. A woman in her forties turns her head toward a window mid-sentence, eyes sharp, a single strand of hair crossing her cheek. Foreground: out-of-focus edge of a curtain in the left third, pale grey. Midground: her face and shoulder, face placed in the upper-middle of the frame. Background: the room compressed into soft vertical blur, a warm lamp as one round highlight, cold daylight from the window on her left cheek. Natural phone-camera look, real skin. The camera holds still.

## Sources
See `references/sources.md`.
