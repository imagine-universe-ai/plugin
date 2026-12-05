---
name: camera-shot-sizes-and-angles
description: Chooses shot sizes and camera angles for vertical 9:16 series — which size and camera position serve which meaning, how to write them into a still prompt, how to alternate adjacent shots, and how to keep the composition clear of TikTok, Reels and Shorts interface zones. Use when writing a start-frame prompt, laying out a shot list, and checking a series of stills for monotony.
---

# Shot sizes and angles for 9:16

## When to use
- You are writing a prompt for a start frame or a keyframe.
- You are breaking a scene into shots and choosing a shot size for each.
- You are checking a series of stills for a "stack of passport photos".

This does not replace deciding what the character does: a shot is an action, not a place and not a pose (see `editing-grammar-for-shots`).

## Shot size ladder
extreme close-up (ECU) · close-up (CU, shoulders and up) · medium close-up (MCU, chest) · medium shot (MS, waist) · medium wide (MWS / cowboy, knees to hip) · full shot (FS) · wide shot (WS, character in the environment) · extreme wide shot (EWS, character small, place large). An establishing shot is usually a WS or EWS at the start of a scene.

Meaning: closer = emotion and intimacy, wider = context and place. A sharp contrast in shot size signals a shift in emotional focus.

## Angles (height and direction)
ground level / worm's eye · low angle (the character "grows"; power) · knee or waist height · eye level (neutral) · shoulder height · high angle (vulnerability, pressure) · straight overhead (scale, blocking pattern) · crane / drone (aerial). Also: over the shoulder (OTS, for dialogue), point of view (POV, cutting between "looks" and "what they see"), Dutch angle (unease; use sparingly). The emotional readings of low and high angles are conventions, not laws; break them deliberately.

## Rules
1. **Verb before shot size.** First write the action (a step onto the supporting leg, a wind-up, a turn of the torso). Only then choose the shot size in which that action reads. In the start frame the body is already in motion, not posing: video models such as MiniMax H3 animate only what is in the frame.
2. **Shot size by meaning, not by habit.** A reaction or a small shift of emotion → close-up or medium close-up. A dialogue exchange → medium or OTS. Orientation in space, entering a location → wide. A clue object → extreme close-up.
3. **Alternate.** Adjacent shots differ by at least two steps on the ladder (ECU → medium, close-up → wide). Six shots in a row, six different sizes. Do not repeat the camera position either: mix ground level, low, waist, eye, high and crane.
4. **Lens follows shot size.** 16-35 mm for environments and wides; 85-135 mm for faces and compressed backgrounds. Everything at 24-50 mm from eye level is one shot repeated twenty times (more in `camera-lenses-and-depth`).
5. **Vertical 9:16.** The frame is tall and narrow: it holds a single figure well, plus verticals (doors, stairs, columns) and top-to-bottom contrast; it handles two people facing each other side by side in a wide shot poorly (the shoulders get small). For two-person dialogue, prefer two singles + OTS over a profile two-shot. Place the character's eyes between the upper third and the middle of the frame, with room for hands and objects below the face.
6. **Do not center by default.** Center is fine as a decision, not as the absence of one. Give a moving subject space ahead (lead room) and a static one space in the direction of the gaze (nose room). Too much headroom distances the character; too little crowds them.
7. **Interface zones.** The platform's caption and buttons cover the bottom of the frame, the header covers the top, the button column covers the right edge. As a guideline (approximate; platforms publish no official spec for organic content): Reels ≈ 14 % top, 35 % bottom, 6 % sides; Shorts bottom ≈ 35 %. Keep the face, the gaze, the key object and any titles in the central zone. Working boundary: face and titles no lower than 1248 px on a 1920 px height, and the right button column kept clear. Check by overlaying a mask on the finished file, not by eye.
8. **Closer shot: crop or a separate generation?** A crop of a finished 4K still to ~1500×2667 gives a closer shot for free, with no mismatch in folds or light, provided that (a) the size changes between different actions or moments, not as a straight cut at the same instant, (b) the crop edges are checked at 100 %, and (c) no body part or half a face is cut off. If a new angle is needed (a different position or pose), generate separately. A crop without a change of moment reads as a digital push-in.
9. **Small faces.** A face ~35 px tall is unusable; 230-270 px holds up. If the character is in a wide shot and the face matters, reshoot closer rather than relying on resolution.
10. **Format and resolution.** Always state 9:16 explicitly (`aspectRatio` in `imagine:generate_images`). A start frame for video is "4K" (2160×3840); a vertical "1K" on this platform is 720×1280, below MiniMax H3's input size (768×1344).

## How to write it in the prompt
Order: shot size → angle and camera height → lens and depth (briefly) → who does what (one action) → three depth planes → light from visible sources → "real photograph".
- Name the camera height in words: "the camera lies in the grass at ground level", "the camera at knee height, looking up", "the camera above the character, looking down".
- When a trained character is attached, do not name the character or the look: the server adds them. Describe pose, action and expression.
- Each still gets its own first line and its own facial expression; do not copy a template between stills.
- Do not ask for a push-in or zoom in a static still: write "the camera holds still".

## Checklist
- [ ] The shot names a verb; the body is in motion, not posing.
- [ ] Shot size chosen by meaning; it differs from its neighbor by ≥ 2 steps.
- [ ] The camera position does not repeat the neighbor's; the series includes a wide, a low and a high angle.
- [ ] Three depth planes named.
- [ ] Face and titles outside the interface zones; checked with a mask.
- [ ] 9:16 stated explicitly; the source resolution is at least one step above the output.
- [ ] Any crop comes from 4K, with edges checked at 100 %, and is not a straight cut on the same moment.

## Example prompt (keyframe, low position, medium wide)
> 9:16 vertical. Medium-wide shot from a low camera resting on wet asphalt, shot on a 35mm lens, camera tilted up. A woman in her thirties mid-stride, weight on the left foot, right hand lifting a transit card toward a turnstile, glancing back over her shoulder. Foreground: a blurred puddle edge and a yellow tactile strip filling the bottom fifth. Midground: the woman, placed right of centre with open space on her left. Background: a long metro hall with pale tiled walls and a distant platform light. Overhead tube lights, one flickering. Natural phone-camera look, real skin, no retouching. The camera holds still.

## Sources
See `references/sources.md`.
