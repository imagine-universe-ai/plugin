---
name: editing-grammar-for-shots
description: Breaks a vertical-series scene into shots using film editing grammar, including coverage, the 180° rule, shot/reverse shot, eyeline match, match on action, the 30° rule, J- and L-cuts, end and start states between shots, line placement and shot length. Use when laying out a scene as a shot list or checking the joins between shots.
---

# Editing Grammar for Shots

## When to use
- You have a scene or a script beat and need to break it into shots and describe the joins.
- You are checking a finished shot list for breaks: crossing the line, a state jump, a dead stop.

## Basic concepts
- **Coverage** — the set of angles on one scene, enough to cut it different ways: wide/master, singles, over-the-shoulder (OTS), inserts, cutaways. It runs from wide to close.
- **The 180° rule** — the camera stays on one side of an imaginary line between the characters, so their screen left and right do not change. Crossing the line (a reverse cut) disorients. Legitimate ways to cross: a neutral shot on the line itself, a camera arc in full view of the audience, a cutaway, a change in blocking. The same principle applies to screen direction: exit right, enter from the left.
- **The 30° rule** — moving the camera less than ~30° at the same shot size reads as a jump cut. Change the angle by ≥30° or change the shot size noticeably.
- **Shot/reverse shot** — alternating between two characters whose gazes point to opposite sides of the screen (one looks right, the other left), so the dialogue reads.
- **Eyeline match** — a character looks off-screen, and the next shot shows what they see. The angle of the gaze and the position of the object must agree.
- **Match on action** — cut in the middle of a movement and continue the same movement in the next shot from the same point, with no visible seam.
- **J-cut / L-cut** — sound and picture change at different moments. J: the next shot's sound starts before its picture. L: the previous shot's sound holds over the next shot. Useful for showing the listener's reaction.
- **Murch's "rule of six"** (for priorities when you can't have everything): emotion ≈51%, story 23%, rhythm 10%, eye trace 7%, the two-dimensional plane of the screen 5%, three-dimensional space 4%. Sacrifice from the bottom up: space before emotion. The percentages are an editor's judgment, not a measurement.

## Step-by-step rules
1. **Beat → verb.** Each shot gets one simple action. "A person stands and looks" is not a shot.
2. **Coverage.** For a scene: establishing shot (where we are) → medium (who is with whom) → singles/OTS (dialogue) → detail insert (a clue) → reaction. Not every shot is required: in a 9:16 series, 3–5 shots per beat are enough.
3. **The line.** Draw the line of action before writing the shot list. Record the characters' screen positions (left/right) in the scene bible and keep them in every prompt ("she is on the left, facing right"). To switch sides, go through a neutral shot or a character's movement.
4. **Shot/reverse shot.** Character A looks right, character B looks left; adjacent singles share a similar shot size, and camera height follows meaning (who dominates).
5. **Eyeline.** A "looks" shot is followed by a "sees" shot. In the "sees" prompt, state which side the gaze comes from and use an angle that fits it (she looks up, so the object is shot from below).
6. **End state → next start state.** For each shot, record pose, which hand holds which object, clothing, lighting, position relative to the line, and where the character looks. The next shot starts from the same state, or there is a motivated transition (a cutaway, a change of location). An object cannot change state with a static camera and the same background: it reads as a glitch. The first and last frame of a clip share one recipe (same model, same words about clothing and lighting); only the camera changes.
7. **Match on action in generation.** Cut on movement, not on rest: at the end of shot A the gesture has already started; shot B picks up the gesture from a different shot size or angle (≥30°). For H3, B's start frame must show the body already in motion.
8. **Do not cut one clip into "wide + close" back to back**: that is a digital zoom. If you need a close shot from the same clip, skip at least 0.5 s and start on a new action, or shoot it separately. The crop must not cut the face at the frame edge.
9. **Shot length.** In the edit, shots average 2.2–2.8 s, about 18–26 per minute. On H3, a hold with no movement longer than ~2 s turns into a "statue". There is no still frame between clips; in the edit sheet, each shot states where its motion comes from: a clip, a crop of a clip, or a camera move over a live frame.
10. **Lines of dialogue.**
   - A line starts no more than ~7 frames from the shot change; the subtitle appears on the cut frame.
   - Cuts fall at the start of a phrase, in a pause in the voice, and are checked on the exported frames.
   - The listener and the reaction can be carried with an L- or J-cut: the speaker's audio holds over the listener's shot.
   - The model adds extra motion after the line: cut right after the mouth closes, and check the lips in close-up.
   - The speaker is a separate clip with the face in frame; a clip without the face is reshot before editing. Cut the speaker at the join between takes, not within 1–4 frames of it.
   - An accent push-in goes only on a speaking face, never on objects and never under voice-over.
11. **Background.** Name one location identically in all prompts for the scene, but shoot each shot from a different angle and with different passers-by. Not a different place (teleportation), and not the same frame shifted by one shot size (a loop).
12. **Do not stall on every shot.** Fix rejected takes by agreed rules (no more than 2–3 retakes) and work on sound and the next shots in parallel.

## Join checklist A → B
- [ ] The 180° line is not crossed (or there is a neutral shot).
- [ ] The characters' left and right match.
- [ ] The angle or shot size differs (30° / ≥2 steps).
- [ ] The state at the end of A equals the start of B (pose, object, clothing, lighting).
- [ ] The gaze in A matches the object's position in B.
- [ ] The cut is on movement, not on rest.
- [ ] The line is ≤7 frames from the cut; the mouth is closed at the end.
- [ ] No freeze frame and no back-to-back zoom.
- [ ] Crop edges and face checked at 100%.

## Example: beat "she finds a note" (3 shots)
Line of action: the woman on the left, the door on the right; she looks right.
1. Medium shot, camera at waist height, 35 mm: she steps toward the door on her left foot, her hand reaches for the handle; gaze to the right. End: hand on the handle, head turned right and down.
2. Close-up (detail), camera from above, 85 mm (match on action + eyeline): the same hand on the handle, paper sticking out from under the door; the hand opens, fingers move toward the floor. End: fingers touch the paper.
3. Medium close-up, low angle near the floor, 50 mm: fingers pick up the note, she is bent over, face in the upper third of the frame, gaze on the note. The click of the handle from shot 1 holds over the start of shot 2 (L-cut).
Shot 2 prompt:
> 9:16 vertical. Close-up from above, 85mm, shallow depth. A woman's right hand just released a brass door handle, fingers opening toward a folded note half-visible under the door. Foreground: soft edge of her sleeve at the left. Background: dark wooden floorboards receding. Warm hallway lamp from the right. Natural phone-camera look, real skin. The camera holds still.

## Sources
See `references/sources.md`.
