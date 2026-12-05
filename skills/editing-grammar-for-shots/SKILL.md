---
name: editing-grammar-for-shots
description: Breaks a vertical-series scene into shots using film editing grammar, covering coverage, the 180° rule, shot/reverse shot, eyeline match, match on action, the 30° rule, J- and L-cuts, end and start states between shots, line placement and shot length. Use when laying out a scene as a shot list or checking the joins between shots before generating clips. Not for blocking and the location map (see staging-location-map).
---

# Editing grammar for shots

## When to use
- You have a scene or a script beat and need to break it into shots and describe the joins.
- You are checking a finished shot list for breaks: a crossed line, a jump in state, a dead stop.

## Core concepts
- **Coverage:** the set of angles on one scene, enough to cut it in different ways: master (wide), singles, over-the-shoulder (OTS), inserts, cutaways. It runs from wide to close.
- **The 180° rule:** the camera stays on one side of an imaginary line between the characters, so their screen left and right do not change. Crossing the line (a reverse cut) disorients the viewer. Legitimate ways to cross: a neutral shot on the line itself, a camera arc the audience sees, a cutaway, a change in blocking. The same principle governs screen direction: exit frame right, enter frame left.
- **The 30° rule:** moving the camera less than about 30° at the same shot size reads as a jump cut. Change the angle by at least 30° or change the shot size noticeably.
- **Shot/reverse shot:** alternating between two characters whose gazes point to opposite sides of the screen (one looks right, the other left), so the dialogue reads.
- **Eyeline match:** a character looks off-screen and the next shot shows what they see. The direction of the gaze and the position of the object must agree.
- **Match on action:** cut in the middle of a movement and continue the same movement in the next shot from the same point, with no visible seam.
- **J-cut and L-cut:** sound and picture change at different moments. In a J-cut, the next shot's sound starts before its picture; in an L-cut, the previous shot's sound carries over the next shot. Useful for showing the listener's reaction.
- **Murch's rule of six** (for priorities when you cannot have everything): emotion 51 %, story 23 %, rhythm 10 %, eye trace 7 %, the two-dimensional plane of the screen 5 %, three-dimensional space 4 %. Sacrifice from the bottom up: space before emotion. The percentages are an editor's judgment, not a measurement.

## Rules
1. **Beat to verb.** Each shot gets one simple action. "A person stands and looks" is not a shot.
2. **Coverage.** For a scene: establishing shot (where we are) → medium (who is with whom) → singles or OTS (dialogue) → insert (a clue) → reaction. Not every shot is required: in a 9:16 series, three to five shots per beat are enough.
3. **The line.** Draw the line of action before writing the shot list. Record the characters' screen positions (left or right) in the scene notes and keep them in every prompt ("she is on the left, facing right"). To switch sides, go through a neutral shot or a character's movement.
4. **Shot/reverse shot.** Character A looks right, character B looks left. Adjacent singles share a similar shot size, and camera height follows meaning (who dominates).
5. **Eyeline.** A shot of someone looking is followed by a shot of what they see. In the prompt for the second shot, state which side the gaze comes from and choose an angle that fits it: if she looks up, shoot the object from below.
6. **End state to start state.** For each shot, record the pose, which hand holds which object, the clothing, the light, the position relative to the line and where the character looks. The next shot starts from the same state, or there is a motivated transition (a cutaway, a change of location). An object cannot change state under a static camera against the same background: it reads as a glitch. The first and last frames of a clip share one recipe (the same model, the same words for clothing and light); only the camera changes.
7. **Match on action in generation.** Cut on movement, not on rest: at the end of shot A the gesture has already begun, and shot B picks it up from a different shot size or an angle at least 30° away. For image-to-video models, B's start frame must show the body already in motion.
8. **Do not cut one clip into a wide and a close back to back:** that is a digital zoom. If you need a closer shot from the same clip, skip at least 0.5 s and start on a new action, or generate it separately. The crop must not cut the face at the edge of the frame.
9. **Shot length.** In the edit, shots average 2.2–2.8 s, about 18–26 per minute. In many image-to-video models, a hold with no movement longer than about 2 s turns the character into a statue. Do not insert freeze frames between clips: in the edit plan, state where each shot's motion comes from (a clip, a crop of a clip, or a camera move over a moving image).
10. **Dialogue lines.**
    - A line starts no more than about 7 frames from the cut; the subtitle appears on the first frame of the shot.
    - Cuts fall at the start of a phrase or in a pause in the voice, and are checked on the exported frames.
    - Carry the listener's reaction with an L-cut or J-cut: the speaker's audio continues over the listener's shot.
    - Video models often add extra motion after the line: cut right after the mouth closes, and check the lips in close-up.
    - The speaker is a separate clip with the face in shot; regenerate any speaking clip that loses the face before editing. When a line spans two takes, cut exactly at the join between them; a cut one to four frames off shows as a jump.
    - An emphasis push-in goes only on a speaking face, never on objects and never under a voice-over.
11. **Background.** Name one location identically in every prompt for the scene, but shoot each shot from a different angle with different passers-by. Not a different place (the character appears to teleport), and not the same image shifted by one shot size (it reads as a loop).
12. **Do not stall on every shot.** Cap regenerations per shot (two or three is a sensible limit), then move on, and work on sound and the next shots in parallel.

## Join checklist, shot A to shot B
- [ ] The 180° line is not crossed, or there is a neutral shot.
- [ ] The characters' left and right match.
- [ ] The angle changes by at least 30° or the shot size by at least two steps.
- [ ] The state at the end of A matches the start of B (pose, object, clothing, light).
- [ ] The gaze in A matches the object's position in B.
- [ ] The cut is on movement, not on rest.
- [ ] The line starts within 7 frames of the cut; the mouth is closed at the end.
- [ ] No freeze frame and no back-to-back zoom.
- [ ] Crop edges and the face checked at 100 % zoom.

## Example: beat "she finds a note" (3 shots)
Line of action: the woman on the left, the door on the right; she looks right.
1. Medium shot, camera at waist height, 35 mm: she steps toward the door on her left foot and reaches for the handle; gaze to the right. End: hand on the handle, head turned right and down.
2. Detail close-up from above, 85 mm (match on action and eyeline): the same hand on the handle, a sheet of paper sticking out from under the door; the hand releases, fingers move toward the floor. End: fingers touch the paper.
3. Medium close-up from a low angle near the floor, 50 mm: her fingers pick up the note; she is bent over, face in the upper third of the frame, eyes on the note.

The click of the handle in shot 1 carries over the start of shot 2 (an L-cut).

Prompt for shot 2:
> 9:16 vertical. Close-up from above, 85mm, shallow depth. A woman's right hand just released a brass door handle, fingers opening toward a folded note half-visible under the door. Foreground: soft edge of her sleeve at the left. Background: dark wooden floorboards receding. Warm hallway lamp from the right. Natural phone-camera look, real skin. The camera holds still.

## Sources
See [references/sources.md](references/sources.md).
