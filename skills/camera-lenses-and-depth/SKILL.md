---
name: camera-lenses-and-depth
description: Explains focal length and its effect on faces and space, depth of field, crop factor, anamorphic lenses and the three depth planes of a shot, and shows how to phrase optics, focus and camera movement in prompts for image and video models. Use when choosing a lens for a still, writing the depth part of a prompt, or describing camera movement for a video model. Not for choosing shot sizes and camera angles (see camera-shot-sizes-and-angles).
---

# Lenses and depth

## When to use
- You are choosing the focal length and depth of field for a still.
- A still looks flat and needs a foreground, a midground and a background.
- You are describing camera movement for a video model.

> A generative model has no real lens. A named focal length is a stylistic cue, not a physical calculation, so judge the result by eye.

## Optics in brief
- **Focal length and angle of view are inversely related:** the longer the lens, the narrower the view. The "normal" lens on full frame is about 50 mm (a diagonal angle of about 53°).
- **Crop factor:** on a smaller sensor the same focal length gives a narrower angle, hence the "35 mm equivalent". In prompts, always mean the full-frame equivalent.
- **Facial distortion depends on distance, not on the lens.** A wide lens close up enlarges the nose relative to the ears; a long lens from further away keeps proportions and flatters. Long lenses also compress space, pulling the background toward the subject.
- **Depth of field** gets shallower with a wider aperture (a smaller f-number), a closer subject, a longer lens and a larger sensor. At the same shot size, different focal lengths give similar depth of field; the difference shows mostly in the background (compression and the size of the blur circles).
- **Anamorphic lenses** squeeze the image horizontally, usually 2×, so a 50 mm anamorphic has roughly the horizontal angle of a 25 mm and the vertical angle of a 50 mm. They give vertically stretched bokeh and horizontal bluish flares. Anamorphic is a widescreen aesthetic and adds little to 9:16; as a "look" in a prompt it is acceptable, but expect the effects to be imitated rather than reproduced.

## Focal lengths for prompts
| Full-frame equivalent | Effect | Use for |
|---|---|---|
| 14–24 mm | space stretched, distances exaggerated, edges distorted | environments, wides, dynamic action, interiors; never a face close up |
| 28–35 mm | reportage feel, natural perspective | action, walking, medium shots |
| 50 mm | neutral | default |
| 85 mm | clean face, soft background | close-ups, portraits |
| 100–135 mm | background compressed into soft vertical shapes, face sharp | intimate close-ups, emotion, a background wall seen from a distance |
| 200 mm and longer | strong compression, flat | detachment, observation, haze |

Do not shoot everything at 24–50 mm from eye level. Use 16–35 mm for environments and 85–135 mm for faces, and mix low and high camera positions. Long lenses carry a risk: in limited tests at 100 mm, about one still in three lost the intended eyeline, so review long-lens stills before committing to them.

## Three depth planes (in every prompt)
1. **Foreground, at the lens:** a specific object, not empty space: grass, palm leaves, a door frame, a wedge of light, a sleeve, dust. Usually out of focus and covering a fifth to a third of the frame.
2. **Midground:** the character and their action.
3. **Background:** the place, the light, the sky, the perspective.

Adjacent stills repeat neither the shot size nor the placement of the foreground.

## Rules
1. Decide what is in focus: the face, a hand, an object. Say it in words ("face sharp, background soft vertical blur").
2. Choose the focal length from the table and vary it within a sequence.
3. Name all three depth planes.
4. Light comes from visible sources, with one logical key source per still (see lighting-for-drama).
5. For video, set the lens and depth in the first frame: an image-to-video model animates what is already in the frame. The motion prompt carries only the action and, usually, "the camera holds still".
6. Dolly or zoom: a dolly moves the camera, so the perspective changes; a zoom changes the focal length and flattens space. If neither is needed, write "locked-off, the camera holds still".
7. If the camera must move, use one movement and state its speed and smoothness, the end position and distance, the camera height, and an explicit ban on competing moves ("dolly in, no zoom").

## Camera movement: limits
- Do not ask for a push-in or zoom by default. Many video models exaggerate any named move and drift: the camera pushes in on a talking head and distorts lettering or the object in hand.
- Use an emphasis push-in only on a face speaking to camera, never on an object and never under a voice-over.
- Movement that is genuinely needed (raising a phone, a step, a turn) is set up in the first frame: generate the still from the position the move starts at rather than cropping, and in the motion prompt write something like "hand trembles slightly, no zoom".
- To change shot size, crop the clip rather than asking for a push-in. Do not cut a wide and a crop of the same clip back to back, though: that reads as a digital push-in (see editing-grammar-for-shots).

## Checklist
- [ ] Focal length named as a full-frame equivalent and matched to the shot.
- [ ] No face close up at 14–24 mm.
- [ ] Foreground, midground and background named.
- [ ] What is in focus is written down.
- [ ] For video, camera movement is either absent ("holds still") or single, with an end point and a speed.
- [ ] Adjacent stills differ in focal length.
- [ ] Edges and face checked at 100 % zoom.

## Example prompt (close-up at 105 mm, shallow depth)
> 9:16 vertical. Close-up on a 105mm lens at f/2, camera at chest height of the subject, slightly below her eyeline looking up. A woman in her forties turns her head toward a window mid-sentence, eyes sharp, a single strand of hair crossing her cheek. Foreground: out-of-focus edge of a curtain in the left third, pale gray. Midground: her face and shoulder, face placed in the upper-middle of the frame. Background: the room compressed into soft vertical blur, a warm lamp as one round highlight, cold daylight from the window on her left cheek. Natural phone-camera look, real skin. The camera holds still.

## Sources
See [references/sources.md](references/sources.md).
