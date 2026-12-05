---
name: casting-and-character-dna
description: Casts and describes characters for a vertical 9:16 series — character type, a DNA description of appearance, the character sheet, per-episode looks, outfit changes by editing, and a voice written from a description. Use when creating or editing a character, before building a character sheet, and before any still or clip featuring the character.
---

# Casting and character DNA

## When to use
- A character is being created or edited (card, sheet, look).
- You are writing a still or clip with the character in shot.
- The character needs different clothes, an injury, a different age or hairstyle for an episode.
- The character needs a voice.

## Principles
1. Character = a fixed base (face, build, distinguishing marks) + a changeable look (clothes, hairstyle, condition). The base is approved once and never rewritten; every look is derived from it.
2. The face is held by references and the trained character, not by words. On Imagine Universe a trained character is passed as `characterId` to `imagine:generate_images`, and the server adds their appearance and look. The prompt does not keep repeating "the same character" and contains no trigger words or name labels: describe the action, the place, the light.
3. One vocabulary for the whole series: words from the DNA are repeated verbatim, without synonyms (rotating synonyms cause drift).

## Rules

### 1. The card comes first
Until gender, age (as a number) and height (in cm) are known, do not draw the sheet and do not build the storyboard. If fields are missing, ask the user one short question. Do not guess "young man": the model will draw an average age and an average height, and two characters will not match in height. The prompt takes "a 25-year-old man", "a 24-year-old woman" from the card. Never write a bare "person" in a prompt.

### 2. Character type
An archetype is a template under the character, not a label on top of it. Take the role (protagonist, rival, mentor, love interest, trickster, guardian) as a quick on-screen read and add one specific trait that breaks it. In 9:16 the type must read in seconds: silhouette, one costume detail, one physical habit. In a frame with two characters, separate the types by age, build and clothing color; otherwise the faces blend toward an average.

### 3. DNA description (one line, ≤ 600 characters)
Order: age, gender, height → build → face (shape, nose, eyes, eyebrows, skin) → hair (length, texture, color) → permanent marks (scar, mole, tattoo — exactly where and what size) → LOOK (clothing item by item, accessories). Rules:
- Base and look are two separate blocks. The base has no judgment words like "beautiful", only verifiable features.
- Take accessory and tattoo sizes from the sheet, not "big" or "small" by eye.
- Write in positive form: what is there, not what is not.
- The look is itemized top to bottom: top, bottom, footwear. If the bottom half is not described, it "floats" in full-length shots.

### 4. Character sheet
Contents: full length front, full length back, face close-ups (neutral front, three-quarter left and right). The back view is needed for scenes shot from behind; a large head holds the face, while a small face in a full-length view does not.
- Sides follow the character's body: nose toward the left edge of the frame means the left side faces the camera (left ear, left shoulder); nose toward the right edge, the right side. In captions and prompts the side is stated one way only (nose + the same shoulder), never "right profile, but left shoulder".
- After generation, check the side of each panel by eye and label it by what is actually there.
- Once approved, the sheet is locked. New generations start from the sheet, not from the last "lucky" still.

### 5. References for a shot: current look only
Attach only what the character is wearing right now, and only large heads (front, three-quarter left and right). Do not attach stills in other clothes or full-length shots: the model takes the clothes from the reference, and a small face does not transfer. Before submitting, open the references and look at them.

### 6. Per-episode looks
- Keep a looks table: episode → look → distinguishing details → what changes after which event (rain, injury, promotion). Clothing breaks continuity sooner than the face does.
- Each look is a separate state derived from the approved base. Do not edit the master sheet for a temporary detail (a torn shirt): that is an edit to the still.
- Image models tend to put the described outfit of a character who is not in the frame onto whoever is in the frame. So list in the shot's LOCKS and CHARACTERS only the characters in the frame (see `staging-location-map`), and leave the look of an absent character out of the prompt entirely.

### 7. Change the look by editing, not by regenerating
If the still is good but you need different clothes, color, an object or an injury, edit the finished still: name only the change and list explicitly what stays (face, hairstyle, pose, background, light). A precise "replace the jacket with a dark green bomber, do not change face, hair or pose" preserves identity; a vague "turn into a viking" changes the face. Clothing makes the model reconsider the whole frame, so for outfit changes prefer a masked edit of the clothing area. If two edits still miss (rotating an object, changing a pose), stop and ask the user rather than making ten attempts.

### 8. Training set: a separate rule
Appearance strictly follows the reference: face, hairstyle shape, costume per the inventory. Camera, angle, shot size, emotion and background vary widely: high and low angles, over the shoulder, from behind, Dutch tilt, plenty of close-ups. Set shot-size quotas within each aspect ratio (square and horizontal also need full-length shots). Monotonous camera work gets baked into the weights.

### 9. Voice from a description
A voice description follows a template: language and accent → gender and age → timbre → pace and rhythm → character and emotion → one sentence about manner. Rules:
- Name the accent specifically ("Glasgow", "West Texas"), not "exotic".
- Age affects the maturity and texture of the voice; take it from the card.
- Describe pace in words: fast, measured, lazy.
- The sample text for auditioning must match the description in character; longer samples are more stable.
- The voice belongs to the character for the whole series; each line is spoken once, in their voice. Do not use the video model's built-in voice.

## Checklist
- [ ] Gender, age, height come from the card, as numbers.
- [ ] DNA: base and look separate, vocabulary unchanged, top and bottom itemized.
- [ ] No "person", no trigger words, no name labels in the prompt.
- [ ] Sheet: front, back, face; sides checked by eye and labeled by what is actually there.
- [ ] Shot references show the current look only, large heads only.
- [ ] Only characters in the frame are in the shot (no clothing of absent characters).
- [ ] Look changes are edits that list what to keep.
- [ ] Voice described by the template and tied to the character.

## Example
Card: Lika, 24 years old, 168 cm. Episode 3, after the rain.

Base: `a 24-year-old woman, 168 cm, slim athletic build, oval face, straight nose, dark brown eyes, straight dark eyebrows, light olive skin, shoulder-length straight black hair, small mole under the left eye (left side of her body toward camera when her nose points to frame-left)`
Look "episode 3": `olive waxed jacket over cream knit sweater, dark straight jeans, brown leather ankle boots, thin silver chain`
Shot: only Lika in the frame; Timur stays behind the door. CHARACTERS has one line, for Lika. Timur's lines and his grey coat stay out of the shot.
Edit after the rain: `Change the cream sweater to the same sweater soaked and darker, add rain on hair and shoulders. Keep her face, hairstyle, pose, the doorway and the light unchanged.`
Voice: `English, light London accent. A woman in her mid-twenties, warm low-mid timbre, slightly husky. Measured pace, drops to near-whisper when she lies. Guarded, dry humor.`

## Sources
See `references/sources.md`.
