---
name: product-ad
description: Product advertising in the studio — a frame with the product in a scene, a start frame for an ad clip, a marketplace card. A person and an emotion at the center, the product from the client's photo as a prop, a legible brand name, format and size stated, price before launch. Use when asked for an ad, a frame or clip with a product, a packshot or a marketplace card. Do not use for a series and its dramaturgy (microdrama-*), for a prompt tailored to a specific model (prompting-krea2-h3-ltx), or for a clip from an already approved frame (clip-from-frame).
---

# Product Advertising

## When to use
A person brings a product (photo, link, description) and asks for a frame, a series of frames, start frames for a clip, or a marketplace card. Video from a finished frame — continue with the `clip-from-frame` skill.

## The core rule: the person and the emotion, not the product
- **Second 0 of the clip and the center of the frame are a face and an emotion**, or an unexpected moment: awkwardness, fright, laughter, heat, a fail.
- **The product is a prop** in the hero's hand in the middle of an action: it gets opened, passed, drunk, spilled. Don't deliberately turn the label to camera; the name reads along the way and in the ending.
- **The hero is busy with a task or another person**, not with the viewer. A line to camera with the product in hand is the seller format; for a brand with its own style it is a defect.
- **Banned in the clip:** product macro shots, the "problem → product → solution" scheme, a sales line, a separate packshot at the end. The ending is the person's reaction or punchline, with the product name visible within the scene itself.
- **Before a frame for a real brand**, look at how the brand itself shoots: what people do, how the product enters, what the emotion rests on. Write the frame from that.
- The exception is a **marketplace card**: there the product is the hero of the frame, and that is correct.

## Format and size — the first decision
- `aspectRatio` in every call. Default **9:16**. 1:1 — marketplace card only. 16:9 — only if the person named it themselves.
- Ad image size — no lower than **2K**, **4K** where the model offers it. Don't order 1K for ads: in vertical that is 720×1280.
- A start frame for a clip — one step above the clip's output and vertical from the start. Don't crop a vertical out of a wide frame.
- Check the finished frame by the file's pixels, not by the size label.

## Product from the client's photo, scene in a single shot
1. The product photo is the reference in every frame. A file from the client goes through `import_references`, then its `assetId` into `referenceAssetIds`.
2. **Describe the product from the photo** in the prompt: shape, color, material, cap, where the label is, which hand, at what height. Write "glass bottle" instead of the actual product and the model will swap the product.
3. **The scene with the product is generated as a whole**, with the product as a reference. Pick the model from those that accept images (`limits.maxReferences` in `list_generation_capabilities`): reference-based editing models — `gpt-image`, `seedream`, `krea-2-identity-edit` and others marked there.
4. **Don't place a product cutout on a generated background:** no contact shadow, foreign light and perspective, it reads as a sticker. A cutout is acceptable only on a deliberately graphic background — color, pattern, typography.
5. All frames of one clip come from the same references: the hero sheet and the product photo with the label. One location, named identically in every prompt, each shot from a different angle and with different passers-by.

## The brand name always reads
- In the first 1–1.5 s — the full name, nothing on top.
- After that, the product and captions cover no more than the bottom ~40% of the letters or half of one letter. For heavy overlap, put a benefit word behind the product and give the name separately.
- Card headlines and badges don't sit on the product. The clip's poster is a frame where the product and the name are fully visible.
- The model doesn't invent text on signs and packaging that the client doesn't have: a real brand in the frame only from the client's photo.

## Real things — from a reference, not from a word
Everything the viewer can check — money, prices, documents, signs, the language of captions, license plates — is named exactly ("a 5,000 tenge banknote", not "money") and built from a reference. Name the currency in the line or show the country in the frame. More in `references/states-and-real-things.md`.

## Grip and look
- Name the grip in the prompt: which fingers are in front, which are covered by the object; paper, fabric and bags — "opaque, no finger visible through it".
- No glossy look: for frames with people and for scenes, add the natural-photography tail from `references/look.md`. Don't write "golden hour", "neon reflections", "cinematic".

## Call order
1. `list_generation_capabilities` — models with `available: true`, their aspect ratios, sizes, how many images they take, price (`cost.byAspectRatio[resolution][aspectRatio]`, with images — `cost.byReferenceCount`).
2. Files from the client — `import_references`; a studio hero — `list_characters`, a style — `list_styles`, the studio's saved items — `list_elements`.
3. **The plan in one block:** frames, model, format, size, price of each frame and of the whole batch. Launch only after a "yes" to this plan. "Rewrite it" is not consent to generate.
4. `generate_images` with `model`, `prompt`, `aspectRatio`, `resolution`, `referenceAssetIds`, `expectedCreditCost` (the price you stated) and a new `idempotencyKey` for each frame. `PRICE_CHANGED` — nothing was charged: state the new price and ask again. `CONFIRMATION_REQUIRED` — show the price from the response and after a "yes" repeat the same call with `confirmationToken`.
5. `get_generation` with `waitSeconds` — wait for the result. Don't resubmit a frame that is already running: every submission is billed.
6. Check — below. If it fails, redo the frame before video.

## Frame check before showing
- Format and file pixels match what was ordered.
- The product is the same as in the photo: shape, color, label. Crop of the hand with the product at ×2: five fingers, nothing shows through.
- Contact shadow, light direction and color, horizon, size next to neighboring objects.
- The brand name reads; captions don't sit on the product or the face.
- Between frames of one clip, clothing, accessories, label and background don't diverge from the state table.

## Checklist
- [ ] Person and emotion at the center (except a marketplace card)
- [ ] Format and size stated explicitly, 1K not ordered
- [ ] Product photo as the reference in every frame, product described from the photo
- [ ] Scene in a single shot, no compositing
- [ ] Brand name reads; real text only from the client's photo
- [ ] Plan with prices shown, "yes" received for this plan
- [ ] Frame checked by pixels and crops

## Sources
`references/sources.md`.
