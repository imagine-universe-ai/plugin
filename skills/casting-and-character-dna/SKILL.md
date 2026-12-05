---
name: casting-and-character-dna
description: Casting and character description for a vertical 9:16 series — character type, DNA description of appearance, character sheet, per-episode looks, outfit changes by editing, voice by description. Use when creating or editing a character, before building a character sheet, and before any frame or video featuring the character.
---

# Casting and character DNA

## When to use
- A character is being created or edited (card, sheet, look).
- You are writing a frame or video with the character in shot.
- The character needs different clothes, an injury, an age or a hairstyle for an episode.
- The character needs a voice.

## Principles
1. Character = a fixed base (face, build, distinguishing marks) + a changeable look (clothes, hairstyle, condition). The base is approved once and never rewritten; the look is derived from the base.
2. The face is held by references and the adapter, not by words. The text does not repeat "the same character" over and over and does not introduce machine keys: describe the action, the place, the light.
3. One vocabulary for the whole series: words from the DNA are repeated verbatim, without synonyms (rotating synonyms = drift).

## Rules

### 1. The card comes first
Until gender, age (as a number) and height (cm) are known, do not draw the sheet and do not assemble the board. Fields missing — one short question to the user. Guessing "young man" is not allowed: the model will draw an average age and average height, and pairs will not match in height. The text gets "a 25-year-old man", "a 24-year-old woman" from the card. Never write a bare "person" in text for the model.

### 2. Character type
An archetype is a template under the character, not a label on top of it. Take the role (hero, rival, mentor, love interest, trickster, guardian) as a quick on-screen read and add one specific trait that breaks it. For 9:16 the type must read in seconds: silhouette, one costume detail, one body habit. In a frame with two characters, separate the types by age, build and clothing color, otherwise the faces blend toward an average.

### 3. DNA description (one line, ≤ 600 characters)
Order: age-gender-height -> build -> face (shape, nose, eyes, eyebrows, skin) -> hair (length, texture, color) -> permanent marks (scar, mole, tattoo — exactly where, what size) -> LOOK (clothing itemized, accessories). Rules:
- Base and look are two separate blocks. The base has no rating words like "beautiful"; only verifiable features.
- Accessory and tattoo size — from the sheet, not "big/small" by eye.
- The description is written in positive form: what is there, not what is not.
- The look inventory is complete top and bottom: top, bottom, footwear. If the bottom is not described, it "floats" in full-length shots.

### 4. Character sheet
Contents: full length front, full length back, face close-up (neutral front view, three-quarter left and right). Reasons: the back view is needed for scenes from behind; a large head gives the face, while a small face in a full-length view does not hold the face.
- Sides by the character's body: nose toward the left edge of the frame means the left side faces the camera (left ear, left shoulder); nose toward the right edge — the right side. In captions and text the side is set one way only (nose + the same shoulder), without mixing "right profile, but left shoulder".
- After generation, check the side of each panel by eye and label it by what is actually there.
- The approved sheet is locked. New generations start from the sheet, not from the last "lucky" frame.

### 5. References for the job — current look only
Attach to the frame only what the character is wearing right now, and only large heads (front, 3/4 L/R). Do not attach frames in other clothes or full-length shots: the model takes the clothes from the reference, and a small face does not get swapped in. Before launching, open the references and look at them.

### 6. Per-episode looks
- Keep a looks table: episode -> look -> distinguishing details -> what changes after which event (rain, injury, promotion). Clothing breaks continuity earlier than the face does.
- Each look is a separate state derived from the approved base. Do not edit the master sheet for a temporary detail (a torn shirt): that is a frame edit.
- A weak spot of the platform: the wardrobe of a character who is not in the frame gets put on whoever is in the frame. So in the shot's LOCKS and CHARACTERS list only the characters in the frame (see skill staging-location-map). Do not write the look of an absent character into the shot prompt at all.

### 7. Change the look by editing, not by regenerating
If the frame is good but you need different clothes, color, object or injury: edit the finished frame, naming only the change and explicitly listing what stays (face, hairstyle, pose, background, light). A detailed "replace the jacket with a dark green bomber, do not change face, hair or pose" preserves identity; a vague "turn into a viking" changes the face. Clothing forces the model to reconsider the whole frame, so for outfit changes prefer a masked edit of the clothing area. If after two edits the result still does not match (rotating an object, pose), stop and ask the user rather than making ten attempts.

### 8. Training set (dataset) — a separate rule
Appearance strictly per the reference: face, hairstyle shape, costume per the inventory. Camera, angle, shot size, emotion, background — wide variety: high and low angles, over the shoulder, from behind, Dutch tilt, more close-ups. Set shot size by quotas within each frame format (square and horizontal also need full-length frames). Monotonous camera work gets baked into the weights.

### 9. Voice by description
A voice description follows a template: language and accent -> gender and age -> timbre -> pace and rhythm -> character/emotion -> one sentence about manner. Rules:
- Name the accent specifically ("Tbilisi", "Northern Russian"), not "exotic".
- Age affects the maturity and texture of the voice — take it from the card.
- Pace in words: fast, measured, lazy.
- The sample text for listening must match the description in character; longer is more stable.
- The voice is assigned to the character for the whole series; a line is spoken once, in their voice. Do not use the video model's built-in voice.

## Checklist
- [ ] Gender, age, height — from the card, as numbers.
- [ ] DNA: base and look separate, vocabulary unchanged, top and bottom itemized.
- [ ] No "person", no trigger keys, no name labels in the model prompt.
- [ ] Sheet: front, back, face; sides checked by eye and labeled by what is actually there.
- [ ] Shot references = current look only, large heads only.
- [ ] Only characters in the frame got into the shot (clothing of absent ones not described).
- [ ] Look change — an edit listing "what to keep".
- [ ] Voice described by the template, tied to the character.

## Example (our own)
Card: Lika, 24 years old, 168 cm. Episode 3, after the rain.

Base: `a 24-year-old woman, 168 cm, slim athletic build, oval face, straight nose, dark brown eyes, straight dark eyebrows, light olive skin, shoulder-length straight black hair, small mole under the left eye (left side of her body toward camera when her nose points to frame-left)`
Look "episode 3": `olive waxed jacket over cream knit sweater, dark straight jeans, brown leather ankle boots, thin silver chain`
Shot: only Lika in the frame, Timur stays behind the door. In CHARACTERS: one line for Lika. Timur's lines and his grey coat do not get into the shot.
Edit after the rain: «Change the cream sweater to the same sweater soaked and darker, add rain on hair and shoulders. Keep her face, hairstyle, pose, the doorway and the light unchanged.»
Voice: `Russian, light Moscow accent. A woman in her mid-twenties, warm low-mid timbre, slightly husky. Measured pace, drops to near-whisper when she lies. Guarded, dry humor.`
