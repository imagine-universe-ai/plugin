---
name: casting-and-character-dna
description: Casts and describes characters for a vertical 9:16 series, covering the character type, a fixed appearance description (character DNA), the character sheet, per-episode looks, outfit changes by editing, variety in a training set, and a voice written from a description. Use when creating or editing a character, before building a character sheet, and before generating any still or clip that features the character.
---

# Casting and character DNA

## When to use
- A character is being created or edited (card, sheet, look).
- You are writing a still or clip with the character in the shot.
- The character needs different clothes, an injury, a different age or hairstyle for an episode.
- The character needs a voice.

## Principles
1. A character is a fixed base (face, build, distinguishing marks) plus a changeable look (clothes, hairstyle, condition). The base is approved once and never rewritten; every look derives from it.
2. Reference images hold the face, and so does a trained character (for example, a LoRA) if your tools support one; words do not. Do not keep repeating "the same character" in the prompt. Describe the action, the place and the light. If your tool attaches the trained character and adds their appearance itself, also leave the name and any trigger word out of the prompt; if it does not, use the trigger exactly as it was trained, once.
3. Use one vocabulary for the whole series: repeat the words of the DNA verbatim, without synonyms. Rotating synonyms causes drift.

## Rules

### 1. The card comes first
Until gender, age (as a number) and height (in cm) are known, do not draw the sheet or build the storyboard. If fields are missing, ask the user one short question. Do not guess "young man": the model will draw an average age and an average height, and two characters will not match in height. The prompt takes "a 25-year-old man" or "a 24-year-old woman" from the card. Never write a bare "person" in a prompt.

### 2. Character type
An archetype is a template under the character, not a label on top of it. Take the role (protagonist, rival, mentor, love interest, trickster, guardian) as a quick on-screen read and add one specific trait that breaks it. In 9:16 the type must read within seconds: a silhouette, one costume detail, one physical habit. In a shot with two characters, separate the types by age, build and clothing color; otherwise their faces blend toward an average.

### 3. DNA description (one line, up to 600 characters)
Order: age, gender, height → build → face (shape, nose, eyes, eyebrows, skin) → hair (length, texture, color) → permanent marks (scar, mole, tattoo: exactly where and what size) → LOOK (clothing item by item, accessories).
- The base and the look are two separate blocks. The base contains no judgments such as "beautiful", only verifiable features.
- Take accessory and tattoo sizes from the character sheet, not "big" or "small" by eye.
- Write in the positive: what is there, not what is not.
- Itemize the look from top to bottom: top, bottom, footwear. If the lower half is not described, it changes from shot to shot in full-length framing.

### 4. Character sheet
Contents: full length from the front, full length from the back, and face close-ups (neutral front, three-quarter left and right). The back view is needed for scenes shot from behind. A large head holds the likeness; a small face in a full-length view does not.
- Sides follow the character's body: nose toward the left edge of the frame means the left side faces the camera (left ear, left shoulder); nose toward the right edge, the right side. In captions and prompts, state the side one way only (the nose plus the matching shoulder), never "right profile, but left shoulder".
- After generation, check the side of each panel by eye and label it by what is actually there.
- Once approved, the sheet is locked. New generations start from the sheet, not from the last lucky still.

### 5. References for a shot: current look only
Attach only what the character is wearing right now, and only large heads (front, three-quarter left and right). Do not attach stills in other clothes or full-length views: the model takes the clothes from the reference, and a small face does not transfer. Open the references and look at them before you submit.

### 6. Per-episode looks
- Keep a looks table: episode → look → distinguishing details → what changes after which event (rain, an injury, a promotion). Clothing breaks continuity sooner than the face does.
- Each look is a separate state derived from the approved base. Do not edit the master sheet for a temporary detail such as a torn shirt: that is an edit to the still.
- Image models tend to put the described outfit of a character who is not in the shot onto whoever is. So list only the characters in the shot under LOCKS and CHARACTERS (see staging-location-map), and leave the look of an absent character out of the prompt entirely.

### 7. Change the look by editing, not regenerating
If the still works but you need different clothes, a different color, an object or an injury, edit the finished still: name only the change and list explicitly what stays (face, hairstyle, pose, background, light). A precise "replace the jacket with a dark green bomber, do not change face, hair or pose" preserves identity; a vague "turn her into a viking" changes the face. Clothing changes make the model reconsider the whole image, so if your tools support masked editing, mask the clothing area. If two edits still miss (rotating an object, changing a pose), stop and ask the user rather than making ten attempts.

### 8. Training set
If you are training a character, appearance follows the reference strictly: the face, the shape of the hairstyle, the costume as listed in the wardrobe inventory. Camera, angle, shot size, emotion and background vary widely: high and low angles, over the shoulder, from behind, Dutch tilt, plenty of close-ups. Set shot-size quotas within each aspect ratio (square and horizontal images also need full-length shots). Monotonous camera work gets baked into the weights.

### 9. Voice from a description
A voice description follows a template: language and accent → gender and age → timbre → pace and rhythm → character and emotion → one sentence about manner.
- Name the accent specifically ("Glasgow", "West Texas"), not "exotic".
- Age affects the maturity and texture of the voice; take it from the card.
- Describe the pace in words: fast, measured, lazy.
- The audition text must match the description in character; longer samples are more stable.
- The voice belongs to the character for the whole series. Each line is recorded once, in that voice. Do not use a video model's built-in voice.

## Checklist
- [ ] Gender, age and height come from the card, as numbers.
- [ ] DNA: base and look are separate, the vocabulary is unchanged, top and bottom are itemized.
- [ ] No bare "person" and no name labels in the prompt; a trigger word only if your tool requires it.
- [ ] Sheet: front, back and face; sides checked by eye and labeled by what is actually there.
- [ ] Shot references show the current look only, and only large heads.
- [ ] Only the characters in the shot are described (no clothing of absent characters).
- [ ] Look changes are edits that list what to keep.
- [ ] The voice follows the template and is tied to the character.

## Example
Card: Lika, 24 years old, 168 cm. Episode 3, after the rain.

Base: `a 24-year-old woman, 168 cm, slim athletic build, oval face, straight nose, dark brown eyes, straight dark eyebrows, light olive skin, shoulder-length straight black hair, small mole under the left eye (left side of her body toward camera when her nose points to frame-left)`

Look "episode 3": `olive waxed jacket over cream knit sweater, dark straight jeans, brown leather ankle boots, thin silver chain`

Shot: only Lika is in the shot; Timur stays behind the door. CHARACTERS has one line, for Lika. Timur's lines and his gray coat stay out of the prompt.

Edit after the rain: `Change the cream sweater to the same sweater soaked and darker, add rain on hair and shoulders. Keep her face, hairstyle, pose, the doorway and the light unchanged.`

Voice: `English, light London accent. A woman in her mid-twenties, warm low-mid timbre, slightly husky. Measured pace, drops to near-whisper when she lies. Guarded, dry humor.`

## Sources
See [references/sources.md](references/sources.md).
