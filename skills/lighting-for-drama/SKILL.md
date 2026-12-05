---
name: lighting-for-drama
description: Writes the lighting for 9:16 vertical series, covering key, fill and backlight setups, motivated practical light, time of day and color temperature, mood by genre, and lighting phrasing for generative models. Use when writing the lighting line of a still or video prompt, creating a location, or checking that lighting holds between shots.
---

# Lighting for Drama

## When to use
- Every still or shot prompt needs a lighting line.
- You are creating a location sheet: it needs a visible light source.
- A scene runs across several shots: the lighting must stay the same.
- The scene needs a mood: thriller, melodrama, comedy, night.

## Principles
1. Name the light by its source: where it comes from, how hard it is, what color it is, what shadows it casts. "Cinematic lighting" without a source gives a flat result, because the model has to guess where the light is.
2. Light is motivated: the source is visible in the frame (window, lamp, neon, blinds, screen) or obvious from the scene. The viewer does not notice the technique.
3. Light creates depth: a warm key on the face against a cold background separates the planes. This matters as much as facial likeness.
4. One lighting setup per scene. Between shots the angle and action change, but the direction and color of the light do not.

## Rules

### 1. Three-point lighting as a vocabulary
- Key: the main source, roughly 45–60 degrees off the camera axis, to the side and slightly above.
- Fill: from the opposite side, weaker. Rule of thumb 2:1 (key twice as bright as fill); without fill, shadows are deep.
- Backlight/kicker: behind and above, gives a rim on the hair and shoulders, separates the character from the background.
For a generative model, this is not a lighting plot but a list of what to write: "one warm key from the window at left, faint cool fill, rim from behind right".

### 2. Hardness and contrast
Soft light (large, diffused source: overcast window, shaded lamp) for close-ups and tenderness. Hard light (small source: direct sun, bare bulb, streetlight) for tension, noir. Low key (high contrast, shadow without fill) for mystery and fear; high key (few shadows) for a light tone and comedy.

### 3. Face patterns (for portraits and close-ups)
Butterfly (front and above, flattering), loop (soft nose shadow on the cheek, versatile), Rembrandt (a lit triangle on the shadow-side cheek, serious), split (half the face in shadow, threat or duality). Models understand these names, but check by eye: the triangle under the eye must be on the shadow side.

### 4. Motivated and practical light
A practical is a lamp, neon, candle, screen, or streetlight visible in the frame. One warm practical plus faint cool window light adds color contrast. State where the light on the face comes from and what is visible in the frame: "lit by the desk lamp visible at frame-right". The source on the location sheet and in the prompt is the same one.

### 5. Time of day and color
Approximate color temperatures (values vary between sources): candle 1500–1900 K; incandescent bulb ~2800 K, studio tungsten 3200 K; golden hour ~3000–4000 K; noon 5500–6000 K; overcast 6000–7500 K; clear sky above 10,000 K. Low K looks warm. The sources give no figure for "blue hour", so describe it in words: cold blue diffused light with a remnant of warm sky at the horizon, window lights warm.
Set the time of day in the prompt with a word and a cue: morning (low, soft, cool-golden), day (white, hard, from above), golden hour (warm side light, long shadows), evening/blue hour (blue diffused + warm windows), night (artificial sources, dark background), dawn (pinkish-grey, mist).

### 6. Mood by genre (practical pairings)
- Melodrama/romance: warm soft key, backlight in the hair, close to the face, warm practicals.
- Thriller/detective: low key, hard side light or low side light, cold background, shadows in the corners.
- Relationship drama: neutral soft window light, light warm fill; contrast grows toward the climax.
- Comedy/light tone: high key, even, saturated colors.
- Horror/threat: one practical, everything else falls into shadow; light from above or below against the room's logic only if that is the idea of the scene.
This is a working table built from general principles of film lighting, not a quote from a single source.

### 7. Formulas for models
Structure of the lighting line: `source + side + hardness + color + what is in shadow + backlight`.
- Write positively: what is there, not "no flat light".
- One strong idea instead of a list of ten techniques.
- For video, state that the light is stable or how it changes (candle flicker, passing headlights).
- Do not add a trigger word or style name in a way that could print as text (signs, badges); check stills that have text in the scene.
- Lighting and color are a required part of every image prompt.

### 8. Lighting and the character's face
A hard shadow across the face in a reference damages likeness, so face references use even, soft light. Scene lighting is created in the shot, not in the character sheet. Do not bake lighting into the character description.

### 9. Shot continuity
Record the lighting in END STATE: key side, color, hardness, which practicals are visible. The next shot repeats it. Light changes only for story reasons (a lamp is switched off, dawn breaks), and that is written into the action and into END STATE.

## Checklist
- [ ] Source, side, hardness, and color are named.
- [ ] The source is visible in the frame or motivated by the scene.
- [ ] There is warm against cold; light separates the planes.
- [ ] Time of day is named and consistent with the color.
- [ ] Lighting does not contradict the location sheet.
- [ ] Empty "cinematic lighting" and "dramatic lighting" are not used.
- [ ] Lighting is recorded in END STATE.
- [ ] No text appeared from lighting or style words.

## Example
Scene: a rehearsal room, late evening, anxious.

Bad: `cinematic dramatic lighting`.
Good: `Late evening. The only warm source is the floor lamp visible left of the piano, a soft amber key on her face from frame-left, close to her cheek. Cold blue-grey light from the tall window straight ahead lights the floor and the mirror wall. A faint cool rim from the window outlines her hair and the shoulder, separating her from the dark corner behind. Shadows deep on the right side of her face, the room's far end falling into darkness.`
In END STATE: `Key: warm lamp from frame-left; window cool behind; the second character's face half in shadow when the lamp is behind the piano.`

## Sources
See `references/sources.md`. A quick cheat sheet of lighting setups is in `references/schemes.md`.
