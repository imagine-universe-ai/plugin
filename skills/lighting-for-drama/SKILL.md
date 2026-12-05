---
name: lighting-for-drama
description: Designs lighting for vertical 9:16 series, covering key, fill and backlight, motivated and practical light, time of day and color temperature, mood by genre, and lighting language that image and video models follow. Use when writing the lighting line of a still or video prompt, creating a location, or checking that lighting stays consistent between shots.
---

# Lighting for drama

## When to use
- Every still or shot prompt needs a lighting line.
- You are creating a location sheet, which needs a visible light source.
- A scene runs across several shots and the lighting must stay the same.
- The scene needs a mood: thriller, melodrama, comedy, night.

## Principles
1. Name the light by its source: where it comes from, how hard it is, what color it is and what shadows it casts. "Cinematic lighting" without a source gives a flat result, because the model has to guess where the light is.
2. Light is motivated: the source is visible in the frame (a window, a lamp, neon, blinds, a screen) or obvious from the scene. The viewer does not notice the technique.
3. Light creates depth: a warm key on the face against a cool background separates the planes. This matters as much as facial likeness.
4. One lighting setup per scene. Between shots the angle and action change; the direction and color of the light do not.

## Rules

### 1. Three-point lighting as a vocabulary
- **Key:** the main source, roughly 45–60° off the camera axis, to the side and slightly above.
- **Fill:** from the opposite side and weaker. A rule of thumb is 2:1 (the key twice as bright as the fill); without fill, shadows go deep.
- **Backlight or kicker:** behind and above the subject; it puts a rim on the hair and shoulders and separates the character from the background.

For a generative model this is not a lighting plot but a list of what to write: "one warm key from the window at left, faint cool fill, rim from behind right".

### 2. Hardness and contrast
Soft light (a large, diffused source: an overcast window, a shaded lamp) suits close-ups and tenderness. Hard light (a small source: direct sun, a bare bulb, a streetlight) suits tension and noir. Low key (high contrast, shadows without fill) suits mystery and fear; high key (few shadows) suits a light tone and comedy.

### 3. Face lighting patterns (portraits and close-ups)
Butterfly (front and above; flattering), loop (a soft nose shadow on the cheek; versatile), Rembrandt (a lit triangle on the shadow-side cheek; serious), split (half the face in shadow; threat or duality). Models understand these names, but check by eye: the Rembrandt triangle must fall on the shadow side.

### 4. Motivated and practical light
A practical is a lamp, neon sign, candle, screen or streetlight visible in the frame. One warm practical plus faint cool window light adds color contrast. State where the light on the face comes from and what is visible in the frame: "lit by the desk lamp visible at frame-right". The source on the location sheet and in the prompt is the same one.

### 5. Time of day and color
Approximate color temperatures (values vary between sources): candle 1500–1900 K; household incandescent bulb about 2800 K; studio tungsten 3200 K; golden hour about 3000–4000 K; noon daylight 5500–6000 K; overcast 6000–7500 K; clear blue sky above 10,000 K. Lower values look warmer. The sources give no figure for blue hour, so describe it in words: cool, blue, diffused light with a remnant of warm sky at the horizon and warm windows.

Set the time of day with a word and a visual cue: morning (low, soft, cool-golden), day (white, hard, from above), golden hour (warm side light, long shadows), evening or blue hour (blue diffused light plus warm windows), night (artificial sources, dark background), dawn (pinkish gray, mist).

### 6. Mood by genre (working pairings)
- **Melodrama, romance:** warm soft key, backlight in the hair, close to the face, warm practicals.
- **Thriller, detective:** low key, hard side light or low side light, cool background, shadows in the corners.
- **Relationship drama:** neutral soft window light with a light warm fill; contrast grows toward the climax.
- **Comedy, light tone:** high key, even light, saturated colors.
- **Horror, threat:** one practical with everything else falling into shadow; light from above or below against the logic of the room only if that is the idea of the scene.

This table is a working synthesis of general film-lighting principles, not a quotation from a single source.

### 7. Phrasing for models
Structure of the lighting line: `source + side + hardness + color + what is in shadow + backlight`.
- Write in the positive: what is there, not "no flat light".
- One strong idea beats a list of ten techniques.
- For video, say whether the light is stable or how it changes (candle flicker, passing headlights).
- Keep trigger words and style names away from anything that could render as text (signs, badges), and check stills that have text in the scene.
- Lighting and color are a required part of every image prompt.

### 8. Lighting and the character's face
A hard shadow across the face in a reference image damages likeness, so face references use even, soft light. Scene lighting is created in the shot, not in the character sheet. Do not bake lighting into the character description.

### 9. Continuity between shots
Record the lighting in the END STATE: key side, color, hardness and which practicals are visible. The next shot repeats it. Light changes only for story reasons (a lamp is switched off, dawn breaks), and the change is written into the action and into the END STATE.

## Checklist
- [ ] Source, side, hardness and color are named.
- [ ] The source is visible in the frame or motivated by the scene.
- [ ] Warm plays against cool; light separates the planes.
- [ ] Time of day is named and consistent with the color.
- [ ] Lighting does not contradict the location sheet.
- [ ] No empty "cinematic lighting" or "dramatic lighting".
- [ ] Lighting is recorded in the END STATE.
- [ ] No unwanted text appeared from lighting or style words.

## Example
Scene: a rehearsal room, late evening, anxious.

Weak: `cinematic dramatic lighting`.

Strong: `Late evening. The only warm source is the floor lamp visible left of the piano, a soft amber key on her face from frame-left, close to her cheek. Cold blue-gray light from the tall window straight ahead lights the floor and the mirror wall. A faint cool rim from the window outlines her hair and the shoulder, separating her from the dark corner behind. Shadows deep on the right side of her face, the room's far end falling into darkness.`

In the END STATE: `Key: warm lamp from frame-left; window cool behind; the second character's face half in shadow when the lamp is behind the piano.`

## Sources
See [references/sources.md](references/sources.md). A quick reference of lighting setups is in [references/schemes.md](references/schemes.md).
