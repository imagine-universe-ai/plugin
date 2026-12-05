---
name: product-ad
description: Plans and generates product advertising stills, such as a product in a scene, a start frame for an ad clip, or a marketplace card. Puts a person and an emotion at the center, treats the client's product photo as a prop, keeps the brand name legible, states format and size, and quotes the price before anything runs. Use when asked for an ad, a still or clip featuring a product, a packshot, or a marketplace card. Not for a series and its story structure (microdrama-*), for model-specific prompt text (prompting-krea2-h3-ltx), or for a clip from an already approved still (clip-from-frame).
---

# Product Advertising

## When to use
Someone brings a product (photo, link or description) and asks for a still, a set of stills, start frames for a clip, or a marketplace card. To animate a finished still, continue with the `clip-from-frame` skill.

## The core rule: the person and the emotion, not the product
- **Second 0 of the clip and the center of the frame belong to a face and an emotion**, or to an unexpected moment: awkwardness, fright, laughter, heat, a fail.
- **The product is a prop** in the character's hand, in the middle of an action: it gets opened, passed, drunk, spilled. Do not turn the label to camera on purpose; the name reads in passing and at the end.
- **The character is busy with a task or another person**, not with the viewer. A line to camera with the product in hand is the seller format; for a brand with its own identity, reject it.
- **Not allowed in the clip:** product macro shots, the "problem → product → solution" structure, a sales line, a separate packshot at the end. The clip ends on the person's reaction or a punchline, with the product name visible inside the scene.
- **Before a still for a real brand**, study how the brand shoots its own work: what people do, how the product enters, what the emotion rests on. Build the still from that.
- The exception is a **marketplace card**: there the product is the subject of the frame, and that is correct.

## Format and size come first
- Pass `aspectRatio` in every call. The default is **9:16**. Use 1:1 for marketplace cards only, and 16:9 only when the person asks for it.
- Ad stills are **2K** at minimum, **4K** where the model offers it. Do not order 1K for ads: in vertical that is 720×1280.
- A start frame for a clip is one size step above the clip's output and vertical from the start. Do not crop a vertical out of a wide still.
- Check the finished still by the file's pixel dimensions, not by the size label.

## Product from the client's photo, scene generated in one pass
1. The product photo is a reference in every still. Upload the client's file with `imagine:import_references`, then pass its `assetId` in `referenceAssetIds`.
2. **Describe the product from the photo** in the prompt: shape, color, material, cap, where the label sits, which hand holds it and at what height. Write "glass bottle" instead of describing the actual product and the model will swap it.
3. **Generate the scene with the product as a whole**, with the product photo as a reference. Choose from models that accept images (`limits.maxReferences` in `imagine:list_generation_capabilities`): reference-based editing models such as `gpt-image`, `seedream`, `krea-2-identity-edit` and others marked there.
4. **Do not place a product cutout on a generated background.** With no contact shadow and mismatched light and perspective, it reads as a sticker. A cutout works only on a deliberately graphic background: flat color, pattern, typography.
5. All stills for one clip use the same references: the character sheet and the product photo with the label. Keep one location, named identically in every prompt, with each shot from a different angle and with different passers-by.

## The brand name always reads
- For the first 1–1.5 s, the full name is visible with nothing over it.
- After that, the product and captions cover no more than the bottom ~40% of the letters, or half of one letter. If the overlap has to be heavier, put a benefit word behind the product and show the name separately.
- Card headlines and badges never sit on the product. The clip's poster is a frame where the product and the name are fully visible.
- The model must not invent text on signs or packaging that the client does not have: a real brand appears only from the client's photo.

## Real-world items come from a reference, not a word
Anything the viewer can check (money, prices, documents, signs, the language of captions, license plates) is named exactly ("a 5,000 tenge banknote", not "money") and built from a reference. Name the currency in the line or show the country in the frame. See `references/states-and-real-things.md`.

## Grip and look
- Describe the grip in the prompt: which fingers are in front and which are hidden by the object. For paper, fabric and bags, add "opaque, no finger visible through it".
- Avoid the glossy look: for stills with people and for location scenes, add the natural-photography tail from `references/look.md`. Do not write "golden hour", "neon reflections" or "cinematic".

## Call order
1. `imagine:list_generation_capabilities`: models with `available: true`, their aspect ratios, sizes, how many images they accept, and price (`cost.byAspectRatio[resolution][aspectRatio]`; with images, `cost.byReferenceCount`).
2. Client files go through `imagine:import_references`. Studio characters come from `imagine:list_characters`, styles from `imagine:list_styles`, the studio's saved elements from `imagine:list_elements`.
3. **Present the plan in one block:** stills, model, format, size, the price of each still and of the whole batch. Run only after a "yes" to this plan. "Rewrite it" is not consent to generate.
4. Call `imagine:generate_images` with `model`, `prompt`, `aspectRatio`, `resolution`, `referenceAssetIds`, `expectedCreditCost` (the price you stated) and a new `idempotencyKey` for each still. On `PRICE_CHANGED`, nothing was charged: state the new price and ask again. On `CONFIRMATION_REQUIRED`, show the price from the response and, after a "yes", repeat the same call with `confirmationToken`.
5. Call `imagine:get_generation` with `waitSeconds` to wait for the result. Do not resubmit a still that is already running: every submission is billed.
6. Run the check below. If a still fails, redo it before moving to video.

## Still check before showing
- Format and pixel dimensions match the order.
- The product matches the photo: shape, color, label. Crop the hand holding the product at 2×: five fingers, nothing showing through.
- Contact shadow, light direction and color, horizon, scale next to nearby objects.
- The brand name reads; captions do not sit on the product or the face.
- Across stills for one clip, clothing, accessories, label and background match the state table.

## Checklist
- [ ] Person and emotion at the center (except for a marketplace card)
- [ ] Format and size stated explicitly; 1K not ordered
- [ ] Product photo as a reference in every still; product described from the photo
- [ ] Scene generated in one pass, no compositing
- [ ] Brand name reads; real text only from the client's photo
- [ ] Plan with prices shown and a "yes" received for this plan
- [ ] Still checked by pixel dimensions and crops

## Sources
`references/sources.md`.
