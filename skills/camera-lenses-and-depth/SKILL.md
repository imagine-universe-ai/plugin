---
name: camera-lenses-and-depth
description: Explains focal length and its effect on faces and space, depth of field, crop factor, anamorphic lenses and the three depth planes of a frame, and phrases optics, camera movement and focus in prompts for still and video generation. Use when choosing a "lens" for a still, writing the depth block of a prompt, and choosing words for camera movement.
---

# Lenses and depth

## When to use
- You are choosing the focal length and depth of field for a still.
- The still must not look flat: foreground, midground, background.
- You are phrasing camera movement for a video model.

Important: the model has no real lens. A named lens is a stylistic cue, not a physical calculation; check the result by eye.

## Optics in brief
- Focal length and angle of view are inversely related: the longer the lens, the narrower the frame. The "normal" lens on full frame is ≈ 50 mm (diagonal ~53°).
- **Crop factor**: on a smaller sensor the same focal length gives a narrower angle, hence "35 mm equivalent". Prompts always mean the full-frame equivalent.
- **Facial distortion depends on distance, not on the lens.** A wide lens up close enlarges the nose relative to the ears; a telephoto from further away keeps proportions and flatters. Long lenses also compress space, pulling the background toward the character.
- **Depth of field (DoF)** gets shallower with a wider aperture (smaller f-number), a closer subject, a longer lens and a larger sensor. At the same shot size, different focal lengths give similar DoF; the difference shows mostly in the background (compression, size of the blur circles).
- **Anamorphic**: a horizontal squeeze (usually 2×), so a 50 mm anamorphic has roughly the horizontal angle of a 25 mm and the vertical angle of a 50 mm; it gives vertically stretched bokeh and horizontal bluish flares. Its value in 9:16 is low (it is a widescreen aesthetic); as a "look" in a prompt it is acceptable, but expect the effects to be imitated rather than reproduced.

## Focal length scale for prompts
| Equivalent | Effect | Use for |
|---|---|---|
| 14–24 mm | space stretched, distances grow, edges stretch | environments, wides, dynamics, rooms; never a face up close |
| 28–35 mm | "reportage", natural perspective | action, walking, medium shots |
| 50 mm | neutral | fallback |
| 85 mm | clean face, soft background | close-ups, portraits |
| 100–135 mm | background compressed into soft vertical blobs, face sharp | intimate close-ups, emotion, a background wall from a distance |
| 200 mm+ | strong compression, flat | detachment, observation, haze |

Rule: do not keep everything at 24–50 mm from eye level. Use 16–35 mm for environments and 85–135 mm for faces, and mix low and high positions. Long lenses carry a risk: in tests at 100 mm, about one shot in three lost the intended eyeline, so the final choice rests with the director.

## Three depth planes (required in every prompt)
1. **Foreground (at the lens)**: a specific object, not empty space — grass, palms, a door frame, a wedge of light, a sleeve, dust. Usually out of focus, covering 1/5–1/3 of the frame.
2. **Midground**: the character and their action.
3. **Background**: place, light, sky, perspective.
Adjacent stills repeat neither the shot size nor the foreground placement.

## Rules
1. Decide what is in focus: face, hand, object. Say it in words ("face sharp, background soft vertical blobs").
2. Choose the equivalent from the table; vary focal lengths within a series.
3. Name the three planes.
4. Light comes from visible sources, with one logical key source per still.
5. For video (`imagine:generate_videos`), set the lens and depth in the first frame: the video model animates what is in the frame. The movement text carries only the action and "the camera holds" (see below).
6. Dolly versus zoom: a dolly moves the camera and the perspective changes; a zoom changes the focal length and flattens space. If neither is needed, write "locked-off, the camera holds still".
7. If camera movement is needed, use one movement and state its speed and smoothness, the end position and distance, the camera height, and an explicit ban on competing moves ("dolly, no zoom").

## Camera movement: limits
- Do not ask for a push-in or zoom by default: video models such as MiniMax H3 and LTX amplify any named move and drift (the camera pushes in on a talking head and breaks lettering or the object).
- An emphasis push-in only on a face speaking to camera, never on an object and never under a voice-over.
- Movement that is still needed (raising a phone, a step, a turn) comes from the first frame: a real shot from the required position, not a crop; in the text, "hand trembles slightly, no zoom".
- Change shot size by cropping the clip itself, not by feeding in a first frame with a push-in; cutting one clip into a "wide" and a "close" back to back reads as a digital push-in.

## Checklist
- [ ] Focal length named as a full-frame equivalent and matched to the shot type.
- [ ] No face up close at 14–24 mm.
- [ ] Foreground, midground and background named.
- [ ] What is in focus is written down.
- [ ] For video: camera movement is either absent ("holds still") or single, with an end point and a speed.
- [ ] Adjacent stills differ in focal length.
- [ ] Edges and face checked at 100 %.

## Example prompt (close-up at 105 mm, shallow depth)
> 9:16 vertical. Close-up on a 105mm lens at f/2, camera at chest height of the subject, slightly below her eyeline looking up. A woman in her forties turns her head toward a window mid-sentence, eyes sharp, a single strand of hair crossing her cheek. Foreground: out-of-focus edge of a curtain in the left third, pale grey. Midground: her face and shoulder, face placed in the upper-middle of the frame. Background: the room compressed into soft vertical blur, a warm lamp as one round highlight, cold daylight from the window on her left cheek. Natural phone-camera look, real skin. The camera holds still.

## Sources
See `references/sources.md`.
