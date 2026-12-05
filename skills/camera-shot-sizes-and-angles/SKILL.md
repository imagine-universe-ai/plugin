---
name: camera-shot-sizes-and-angles
description: Shot sizes and camera angles for vertical 9:16 series — which shot size and camera position serve which meaning, how to write them in a frame prompt, how to alternate adjacent shots, and how to keep composition clear of TikTok/Reels interface zones. Use when writing a start-frame prompt, laying out a shot list, and checking a series of frames for monotony.
---

# Shot sizes & angles for 9:16

## When to use
- You are writing a prompt for a start frame or key frame.
- You are breaking a scene into shots and choosing which shot size each frame gets.
- You are checking a series of frames for a "stack of passport photos".

Do not use as a substitute for deciding "what the character does": our unit of a shot is an action, not a place and not a pose (see skill editing-grammar-for-shots).

## Shot size ladder
extreme close-up (ECU) · close-up (CU, shoulders and up) · medium close-up (MCU, chest) · medium shot (MS, waist) · medium wide (MWS/cowboy, knees to hip) · full shot (FS) · wide shot (WS, character in the environment) · extreme wide shot (EWS, character small, place large). Establishing shot — usually WS/EWS at the start of a scene.

Meaning: closer = emotion and intimacy, wider = context and place. A sharp contrast in shot sizes signals a change of emotional focus.

## Angles (height and direction)
ground level / worm's eye · low angle (the character "grows", power) · knee/waist height · eye level (neutral) · shoulder height · high angle (vulnerability, pressure) · straight overhead (overhead, scale, blocking pattern) · crane/drone (aerial). Separately: over the shoulder (OTS — dialogue), point of view (POV — between "looks" and "what they see"), Dutch angle (unease, rarely). The emotional meanings of low/high angles are a convention, not a law; break them deliberately.

## Step-by-step rules
1. **Verb before shot size.** For a shot, first write the action (a step onto the supporting leg, a wind-up, a torso turn). Only then choose the shot size in which that action reads. The start frame has the body already in motion, not posing (H3 animates only what is in the frame).
2. **Shot size by meaning, not by habit.** Reaction, a small shift of emotion → close-up/medium close-up. Dialogue exchange → medium/OTS. Orientation in space, entering a location → wide. A clue object → extreme close-up.
3. **Alternate.** Adjacent shots differ by at least two steps on the ladder (ECU→medium, close-up→wide). Six shots in a row — six different shot sizes. Do not repeat the camera position: ground level, low, waist, eye, high, crane — mix them.
4. **Lens goes with shot size.** Wide 16–35 mm for environments and wides; 85–135 mm for faces and compressed backgrounds. Everything at 24–50 mm from eye level is one shot repeated twenty times (more in camera-lenses-and-depth).
5. **Vertical 9:16.** The frame is tall and narrow: it holds a single figure well, verticals (doors, stairs, columns), top/bottom contrast; it handles "two people side by side facing each other" in a wide shot poorly (shoulders are small). For a two-person dialogue use more often: two singles + OTS, rather than a two-shot in profile. The character's eyes in the upper third to middle of the frame; room for hands and objects below the face.
6. **Do not center by default.** Center is acceptable as a decision, not as the absence of one. For a moving subject leave space ahead (lead room), for a static one leave "air" in the direction of the gaze (nose room). Too much headroom distances the character; too little cuts them off.
7. **Interface zones.** The bottom of the frame is covered by the platform's caption/buttons, the top by the header, the right edge by buttons. Guideline (approximate, platforms have no official spec for organic content): Reels ≈ 14 % top, 35 % bottom, 6 % sides; Shorts bottom ≈ 35 %. Face, gaze, key object and titles go in the central zone. Working boundary: face and titles no lower than 1248 px at a height of 1920, the right button column kept clear. Check by overlaying a mask on the finished file, not by eye.
8. **Closer shot — crop or a separate generation?** From a finished 4K frame, a crop to ~1500×2667 gives a closer shot for free and without mismatches in folds and light — provided that (a) the shot size changes between different actions/moments, not "a straight cut at the same t", (b) crop edges are checked at 100 %, (c) there is no cut-off body part or half a face in the frame. If a new angle is needed (different position, pose) — a separate generation. A crop without a change of moment reads as a digital push-in.
9. **Small face.** A face ~35 px tall is a defect, 230–270 px holds up: if the character is in a wide shot and the face is needed in it, reshoot closer rather than fixing it with resolution.
10. **Format and resolution.** Always explicit 9:16. A start frame for video is "4K" (2160×3840); "1K" in vertical for us is 720×1280, which is below the H3 input (768×1344).

## How to write it in the prompt
Order: shot size → angle/camera height → lens and depth (briefly) → who does what (one action) → three depth planes → light from visible sources → "real photograph".
- Name the camera height in words: "the camera lies in the grass at ground level", "the camera at knee height, looking up", "the camera above the character, looking down".
- Do not name the character or the look — the server adds them; describe pose, action, expression.
- Each frame has its own first line and its own facial expression; do not copy a template between frames.
- Do not ask for a push-in/zoom in a static frame: "the camera holds still".

## Checklist
- [ ] The shot names a verb; the body is in motion, not posing.
- [ ] Shot size chosen by meaning; the neighbor differs by ≥2 steps.
- [ ] Camera position does not repeat the neighbor's; the series has a wide, a low and a high angle.
- [ ] Three depth planes named.
- [ ] Face/titles outside interface zones; checked with a mask.
- [ ] 9:16 explicit; source resolution ≥ one step above the output.
- [ ] Crop (if any) — from 4K, edges at 100 %, not a straight cut on the same moment.

## Example prompt (key frame, low position, medium wide)
> 9:16 vertical. Medium-wide shot from a low camera resting on wet asphalt, shot on a 35mm lens, camera tilted up. A woman in her thirties mid-stride, weight on the left foot, right hand lifting a transit card toward a turnstile, glancing back over her shoulder. Foreground: a blurred puddle edge and a yellow tactile strip filling the bottom fifth. Midground: the woman, placed right of centre with open space on her left. Background: a long metro hall with pale tiled walls and a distant platform light. Overhead tube lights, one flickering. Natural phone-camera look, real skin, no retouching. The camera holds still.

## Sources
See `references/sources.md`.
