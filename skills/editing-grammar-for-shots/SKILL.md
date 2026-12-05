---
name: editing-grammar-for-shots
description: How to break a vertical-series scene into shots — coverage, the 180° rule, shot/reverse shot, eyeline match, match on action, the 30° rule, J-/L-cuts, a shot's end state and the next shot's start state, line placement, and shot length. Use when laying out a scene as a shot list and when checking the joins between shots.
---

# Editing Grammar for Shots

## When to use
- You have a scene or a script beat and need to break it into shots and describe the joins.
- You are checking a finished shot list for breaks: jumping the line, a state jump, a dead stop.

## Basic concepts (in our own words)
- **Coverage** — the set of angles of one scene, enough to cut it in different ways: wide/master, singles, over-the-shoulder (OTS), inserts, cutaways. Goes from wide to close.
- **The 180° rule** — the camera stays on one side of an imaginary line between the characters so their screen left/right does not change. Crossing the line (reverse cut) disorients. Legitimate ways to cross: a neutral shot on the line itself, a camera arc in full view of the audience, a cutaway, a change in blocking. The same principle applies to screen direction: exits right, enters from the left.
- **The 30° rule** — a change of camera position of less than ~30° (at the same shot size) reads as a jump cut. Change either the angle by ≥30° or the shot size noticeably.
- **Shot/reverse shot** — alternating between two characters; their gazes point to opposite sides of the screen (one looks right, the other left), so the dialogue reads.
- **Eyeline match** — a character looks off-screen, the next shot shows what at. The angle of the gaze and the position of the object must match.
- **Match on action** — cut in the middle of a movement and continue the same movement in the next shot from the same point; no seam.
- **J-cut / L-cut** — sound and picture change shot at different moments: J — the next shot's sound starts before its picture; L — the previous shot's sound holds over the next shot. Helps show the listener's reaction.
- **Murch's "rule of six"** (for priority when you can't have everything): emotion ≈51%, story 23%, rhythm 10%, eye trace 7%, two-dimensional plane of the screen 5%, three-dimensional space 4%. Sacrifice from the bottom up: space before emotion. The percentages are an editor's view, not a measurement.

## Step-by-step rules
1. **Beat → verb.** Each shot gets one action (one simple action per clip). If the shot is "a person stands and looks", it is not a shot.
2. **Coverage.** For a scene: establishing (where we are) → medium (who is with whom) → singles/OTS (dialogue) → detail insert (a clue) → reaction. Not all are required: in a 9:16 series, 3–5 shots per beat are enough.
3. **The line.** Draw the line of interaction before the shot list; write the characters' screen positions (left/right) into the scene Bible and hold them in every prompt ("she is on the left, facing right"). To change sides, go through a neutral shot or a character's movement.
4. **Shot/reverse shot.** Character A looks right, character B looks left; adjacent singles have a similar shot size, camera height follows meaning (who dominates).
5. **Eyeline.** "Looks" shot → "sees" shot. In the "sees" prompt, state the side the gaze comes from and an angle compatible with the gaze (looks up — the object is shot from below, looking up).
6. **End state → next start state.** For each shot, write down: pose, hand holding an object, clothing, lighting, position relative to the line, where the character looks. The next shot starts from the same state, or there is a motivated transition between them (cutaway, change of location). An object cannot change state with a static camera and the same background — it reads as a glitch. The first and last frame of a clip use one recipe (the same model, the same words about clothing/lighting); only the camera changes.
7. **Match on action in generation.** Cut on movement, not on rest: at the end of shot A the gesture has already begun; shot B starts on the continuation of the gesture from a different shot size/angle (≥30°). For H3, B's start frame must contain the body already in motion.
8. **Do not cut one clip into "wide + close" back to back** — that is a digital zoom. You need a close shot from the same clip: skip ≥0.5 s and start on a new action, or shoot it separately. The crop must not cut the face with the frame edge.
9. **Shot length.** Shots ≤ ~2 s on H3 (longer becomes a "statue"); average 2.2–2.8 s, ~18–26 shots per minute. There is no still frame between clips; in the edit sheet each shot states where its motion comes from: clip / crop of a clip / camera move over a live frame.
10. **Lines of dialogue.**
   - A line starts no more than ~7 frames from the shot change; the subtitle opens on the cut frame.
   - Cuts fall on phrase starts, timed by pauses in the voice, on the export frame.
   - The listener and the reaction can be carried with an L-/J-cut: the speaker's audio holds over the listener's shot.
   - The model adds extra after the line — cut right after the mouth closes; check the lips in close-up.
   - The speaker is a separate clip with the face in frame; a clip without the face is reshot before editing. Cut the speaker at the join between takes, not within 1–4 frames of it.
   - An accent push-in is only on the speaking face, not on objects and not under voice-over.
11. **Background.** One location is named identically in all prompts of the scene, but each shot is from a different angle and with different passers-by. Not a different place (teleportation) and not the same frame shifted by one shot size (a loop).
12. **Do not stop on every frame.** Resolve defects by agreed rules (up to 2–3 takes); work on sound and the next shots in parallel.

## Join checklist A → B
- [ ] The 180° line is not crossed (or there is a neutral shot).
- [ ] The characters' left/right matches.
- [ ] The angle or shot size differs (30° / ≥2 steps).
- [ ] The state at the end of A = the start of B (pose, object, clothing, lighting).
- [ ] The gaze in A matches the object's position in B.
- [ ] The cut is on movement, not on rest.
- [ ] The line is ≤7 frames from the cut; the mouth is closed at the end.
- [ ] No freeze frame and no back-to-back zoom.
- [ ] Crop edges/face checked at 100%.

## Example: beat "she finds a note" (3 shots)
Line: the heroine on the left, the door on the right; the heroine looks right.
1. Medium, camera at waist height, 35 mm: on her left foot she steps toward the door, her hand reaches for the handle; gaze to the right. End: hand on the handle, head turned right and down.
2. Close-up (detail), camera from above, 85 mm (match on action + eyeline): the same hand on the handle, paper sticking out from under the door; the hand opens, fingers move toward the floor. End: fingers touch the paper.
3. Medium close-up, low angle near the floor, 50 mm: fingers pick up the note, the heroine is bent over, face in the upper third of the frame, gaze on the note. The click of the handle from shot 1 holds at the start of shot 2 (L-cut).
Shot 2 prompt: «9:16 vertical. Close-up from above, 85mm, shallow depth. A woman's right hand just released a brass door handle, fingers opening toward a folded note half-visible under the door. Foreground: soft edge of her sleeve at the left. Background: dark wooden floor boards receding. Warm hallway lamp from the right. Natural phone-camera look, real skin. The camera holds still.»

## Sources
See `references/sources.md`.
