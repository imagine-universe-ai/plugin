---
name: camera-shot-sizes-and-angles
description: Chooses shot sizes and camera angles for vertical 9:16 series, covering which size and camera position serve which meaning, how to write them into a still prompt, how to vary adjacent shots, and how to keep faces and titles clear of the TikTok, Reels and Shorts interface. Use when writing a prompt for a start frame or keyframe, laying out a shot list, or checking a set of stills for monotony. Not for lens and depth-of-field choices (see camera-lenses-and-depth).
---

# Shot sizes and angles for 9:16

## When to use
- You are writing a prompt for a start frame or a keyframe.
- You are breaking a scene into shots and choosing a shot size for each.
- You are checking a set of stills that looks like a stack of passport photos.

This skill does not decide what the character does. A shot is an action, not a place and not a pose (see editing-grammar-for-shots).

## Shot sizes
Extreme close-up (ECU) · close-up (CU, shoulders and up) · medium close-up (MCU, chest up) · medium shot (MS, waist up) · medium wide or cowboy shot (MWS, from the knees or hips) · full shot (FS) · wide shot (WS, the character in the environment) · extreme wide shot (EWS, the character small, the place large). An establishing shot is usually a WS or EWS at the start of a scene.

Closer means emotion and intimacy; wider means context and place. A sharp jump in shot size signals a shift in emotional focus.

## Angles: height and direction
Ground level or worm's-eye · low angle (the character grows; power) · knee or waist height · eye level (neutral) · shoulder height · high angle (vulnerability, pressure) · overhead (scale, blocking patterns) · crane or drone (aerial). Also: over the shoulder (OTS, for dialogue), point of view (POV, cutting between a look and what is seen), Dutch angle (unease; use sparingly). The emotional readings of low and high angles are conventions, not laws; break them deliberately.

## Rules
1. **Verb before shot size.** Write the action first (a step onto the leading foot, a wind-up, a turn of the torso), then choose the shot size in which that action reads. In a start frame the body is already in motion, not posing: image-to-video models animate only what is already in the frame.
2. **Shot size by meaning, not habit.** A reaction or a small shift in emotion: close-up or medium close-up. A dialogue exchange: medium shot or OTS. Orientation, entering a location: wide. A clue object: extreme close-up.
3. **Vary adjacent shots.** Neighbors differ by at least two steps on the scale (ECU to medium, close-up to wide). Six shots in a row, six different sizes. Do not repeat the camera setup either: mix ground level, low, waist, eye level, high and crane.
4. **The lens follows the shot size.** 16–35 mm for environments and wides; 85–135 mm for faces and compressed backgrounds. Everything at 24–50 mm from eye level is one shot repeated twenty times (more in camera-lenses-and-depth).
5. **Compose for 9:16.** The frame is tall and narrow. It holds a single figure well, along with verticals (doors, stairs, columns) and top-to-bottom contrast. It handles two people facing each other side by side in a wide poorly: their shoulders become small. For two-person dialogue, prefer two singles plus an OTS over a profile two-shot. Place the character's eyes between the upper third and the middle of the frame, with room below the face for hands and objects.
6. **Do not center by default.** Center is fine as a decision, not as the absence of one. Give a moving subject space ahead (lead room) and a still one space in the direction of their gaze (nose room). Too much headroom distances the character; too little crowds them.
7. **Interface safe zones.** On social platforms the caption and buttons cover the bottom of the frame, the header covers the top, and the button column covers the right edge. As a guideline only (platforms publish no official spec for organic content): Reels about 14 % top, 35 % bottom and 6 % sides; Shorts about 35 % bottom. Keep the face, the gaze, the key object and any titles in the central area. A working boundary: face and titles no lower than 1248 px on a 1920 px height, with the right-hand button column kept clear. Check by overlaying a safe-zone mask on the finished file, not by eye.
8. **Closer shot: crop or new generation?** Cropping a finished 4K still to about 1500×2667 gives a closer shot without a new generation and with no mismatch in folds or light, provided that (a) the size changes between different actions or moments, not as a straight cut at the same instant, (b) the crop edges are checked at 100 %, and © no body part or half a face is cut off at the edge. If you need a new angle (a different position or pose), generate a new still. A crop without a change of moment reads as a digital push-in.
9. **Small faces.** A face about 35 px tall is unusable; 230–270 px holds up. If the face matters in a wide shot, generate a closer shot rather than relying on resolution.
10. **Format and resolution.** Always set 9:16 explicitly in your image tool's aspect-ratio setting, not only in the prompt text. Generate a start frame for video at the highest resolution available (for example, 4K at 2160×3840) and check it against the input size in the video model's documentation: a vertical "1K" still at 720×1280 can be smaller than the model expects.

## How to write it in the prompt
Order: shot size → angle and camera height → lens and depth (briefly) → who does what (one action) → three depth planes → light from visible sources → "real photograph".
- Name the camera height in words: "the camera lies in the grass at ground level", "the camera at knee height, looking up", "the camera above the character, looking down".
- If your tool attaches a trained character and adds their appearance itself, do not name the character or describe their face or outfit; describe pose, action and expression.
- Give each still its own opening line and its own facial expression; do not copy a template between stills.
- Do not ask for a push-in or zoom in a still: write "the camera holds still".

## Checklist
- [ ] The shot names a verb; the body is in motion, not posing.
- [ ] Shot size chosen by meaning and at least two steps away from its neighbor.
- [ ] The camera setup differs from its neighbor's; the sequence includes a wide, a low and a high angle.
- [ ] Three depth planes named.
- [ ] Face and titles outside the interface zones, checked with a mask.
- [ ] 9:16 set explicitly; the source resolution is at least one step above the delivery resolution.
- [ ] Any crop comes from 4K, has its edges checked at 100 %, and is not a straight cut on the same moment.

## Example prompt (keyframe, low camera, medium wide)
> 9:16 vertical. Medium-wide shot from a low camera resting on wet asphalt, shot on a 35mm lens, camera tilted up. A woman in her thirties mid-stride, weight on the left foot, right hand lifting a transit card toward a turnstile, glancing back over her shoulder. Foreground: a blurred puddle edge and a yellow tactile strip filling the bottom fifth. Midground: the woman, placed right of center with open space on her left. Background: a long metro hall with pale tiled walls and a distant platform light. Overhead tube lights, one flickering. Natural phone-camera look, real skin, no retouching. The camera holds still.

## Sources
See [references/sources.md](references/sources.md).
