---
name: staging-location-map
description: Plans the location map and blocking for a scene of a vertical 9:16 series, covering who stands where, entrances and exits, movement, the first frame, the shot's LOCKS, an END STATE that becomes the start of the next shot, and props. Use when describing a location, writing a shot prompt (LOCATION MAP, FIRST FRAME, LOCKS), or joining the shots of one scene. Not for choosing shot sizes or cutting the scene (see camera-shot-sizes-and-angles and editing-grammar-for-shots).
---

# Location map and blocking

## When to use
- A location or a location sheet is being created.
- A shot is being written: LOCATION MAP, CHARACTERS, FIRST FRAME, ACTION, LOCKS, END STATE.
- Several shots of one scene must cut together without jumps.
- The scene has props that carry over from shot to shot.

## Principles
1. Blocking is how the actors move; staging is where the camera and objects are. Block first, then place the camera. The map is the plan, the blocking is the route, the camera is the viewer's seat.
2. One scene, one location, named the same way in every prompt. Angles and passers-by change from shot to shot; the geography does not.
3. Describe geometry, not mood: what is on the left, what is on the right, what is closer to the camera, and the distances.

## Rules

### 1. Location sheet
An empty location, with no people and no text (do not ask for signs or posters). It shows a wide view of the whole space, a visible light source, three to five landmark objects that make drift easy to spot, and the surface materials. Locations drift more than faces because many details have to hold at once, so keep the landmarks few and large.

### 2. LOCATION MAP (text)
Start with orientation inside the space: "from the camera in the first frame". Then list entrances and exits (a door in the left wall, a staircase far right), furniture and distances in meters, windows and light sources, and what is in the background. Set sides from the camera, and for a person by their body (nose toward the left edge of the frame means the left side faces the camera). Use one side convention for the whole text.

### 3. Actor positions
- For each character in the first frame: screen side, depth (foreground, midground, background), pose, eyeline, what is in their hands and in which hand.
- State the exact number of people of each kind ("one man, one woman"); otherwise the model may duplicate a character.
- Separate the characters by height and build: give heights in cm from the character card, and their ratio at the same distance.
- Two characters: each has their own character sheet; a sheet provides identity only, not the layout of the shot.
- The line of action (180°): the camera stays on one side of the line between the characters in every shot of the scene; otherwise screen sides flip and the viewer gets lost. Cross it only deliberately, as a change in dynamics.

### 4. Composition for 9:16
The frame is narrow and tall: use depth (foreground, midground, background) and verticals (a staircase, a doorway, the ceiling). Two people work one above the other in the frame, the nearer one larger; side by side they are cramped. Levels (sitting, standing, crouching) shift power within the frame. A triangle of three characters reads as alliance and conflict. Eyelines and the fall of light lead the eye to what matters.

### 5. Motivated movement
Every movement reveals intention rather than just relocating a body. Describe it with physical verbs (strides to the window, grips the suitcase handle, recoils from the door), not technical pose language: "three-quarter profile toward the right, locked gaze" makes the scene stiff. For closeness between characters, use contact, faces close together, and depth. Play the emotion the scene calls for, without invented suffering.

Physics: a body in the air with no motion trace and no support (floating) is a rejected take. Hanging: the arm stretched up and taut, the head below the grip, the body plumb, the feet unsupported. A jump or a throw needs a motion trace (sand, spray, hair, fabric).

### 6. FIRST FRAME
What is visible at second zero: shot size, angle, positions per rule 3, light, and props in their places. The first frame of a 9:16 shot is composed vertically from the start, not cropped from a horizontal image. An image-to-video model invents whatever the first frame hides, so important objects must be in it.

### 7. LOCKS: only what is in the shot
LOCKS lists what does not change during this shot: the face, hairstyle and look of the characters in the shot only; the geography of the location; the light and its direction; the props and whose hand they are in; the number of people. A character who is not in the shot does not go into LOCKS or CHARACTERS, and their clothing is not described: image models tend to put any described clothing on whoever is in the shot. An off-screen character is present only as sound or as a visible object.

### 8. END STATE to the start of the next shot
At the end of a shot, record the state: the characters' positions and poses, where they look, where the props are, the state of clothing and any injuries, the light, the camera position. The next shot starts from this state: it uses the last frame of the previous shot for positions, and the character sheet for the face and look. Between shots only the camera angle and the action change. A new angle on the same room must show the location sheet's landmarks.

### 9. Props
Every object with a history (a letter, a mug, a key, a phone) has a starting position at the beginning of the scene, a hand that holds it, something that happens to it, and an end position in the END STATE. An object noticed in close-up early in a scene gains a meaning that a later line develops. Do not add props that are not in the script; a "no text, no lettering" instruction keeps signs and writing out of the frame.

### 10. Background between shots
One location, but each shot's background comes from a new angle with different passers-by: not the same image shifted by one shot size, and not a different place. If each background is invented independently, objects jump behind the other shoulder and the character appears to teleport. Check the contact sheet of stills before moving to video.

## Checklist
- [ ] Location sheet: empty, no people or text; landmarks and a light source present.
- [ ] LOCATION MAP: entrances, distances, light sources, sides set from the camera.
- [ ] For each character: screen side, depth, pose, eyeline, hands.
- [ ] Number of people stated; heights given as numbers.
- [ ] The camera stays on one side of the line of action for the whole scene.
- [ ] FIRST FRAME composed vertically; everything that matters is visible.
- [ ] LOCKS and CHARACTERS list only the characters in the shot.
- [ ] END STATE recorded; the next shot starts from it.
- [ ] Every prop has a start, a hand, a fate and an end.
- [ ] Physical verbs instead of technical poses; body physics checked.

## Example
Scene: a rehearsal room, Lika and Timur, 20 s. Lika is on the stage; Timur enters.

LOCATION MAP: `Small rehearsal room seen from the back wall, camera at chest height. Door in the left wall, 2 m from camera. Mirror wall on the right. Piano 3 m ahead on the right, its lid up. One tall window straight ahead, gray afternoon light from it; a floor lamp left of the piano with a warm bulb. Wooden floor, blue chalk cross taped at center.`

FIRST FRAME: `Vertical 9:16, medium-wide. Lika (24, 168 cm) stands on the cross at center, back half-turned, her nose toward frame-left, left shoulder toward camera, a script in her right hand. Door closed behind her at left.`

ACTION: `0–6 s: she flips a page, whispers a line. 6–9 s: the door opens, Timur (31, 186 cm) enters at left and stops in the doorway, nearer camera, a head taller. 9–20 s: she turns toward him, the script lowered, he steps to the piano and puts his phone on the lid.`

LOCKS: `Lika: face, hair, olive jacket. Timur: face, hair, gray coat. Window light from the front, lamp warm from the right. Script in her right hand, phone in his left hand. Two people only, no one else.`

END STATE: `Lika center facing Timur, script at her hip in the right hand. Timur at the piano, phone on the lid, his back to the mirror, looking at her. Light unchanged. Camera same side of the line, chest height.`

The next shot, a close-up of Lika, starts from the END STATE. Timur is present only as a voice, so his clothing is not in LOCKS.

## Sources
See [references/sources.md](references/sources.md).
