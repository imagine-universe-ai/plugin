# Sources: casting-and-character-dna

All material is paraphrased; no text is copied. Site materials remain the copyright of their owners; the ElevenLabs and Black Forest Labs documentation is used as reference.

| What was taken | Source | Note |
|---|---|---|
| Character bible fields, master sheet (close-up, front, back, profile), "identity + state" layers, wardrobe tied to story time, a "lock" block versus a "shot" block, shot chaining, per-episode check | https://www.techloy.com/how-to-maintain-character-consistency-across-an-ai-microdrama-series/ | Blog, secondary |
| One character sheet and one voice per character, locked before shooting; 9:16; each take starts from the last frame of the previous one | https://www.krea.ai/micro-drama | Krea product page |
| Order @Character, action, @Location; only the camera and the action change; text descriptions drift; check against the establishing shot | https://higgsfield.ai/blog/consistent-characters-locations | Vendor blog |
| Two characters: screen sides, hands holding an object, separate sheets, "the sheet is identity only", faces merging, clothing swaps, duplication | https://higgsfield.ai/blog/two-characters-one-scene-ai-video | Vendor blog |
| Soul ID: light quality on the reference affects the face; does not transfer between models | https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-create-and-use-a-soul-id-character | Help page |
| Editing instead of regenerating: name what stays; precise versus vague wording; clothing makes the model reconsider the frame; masks | https://docs.bfl.ai/guides/prompting_guide_kontext_i2i; https://www.apatero.com/blog/flux-kontext-outfit-swap-preserve-face | Official documentation; blog |
| Voice description: template, specific accent, pace, sample text | https://elevenlabs.io/docs/eleven-creative/voices/voice-design | Official documentation |
| Archetypes as a template under the character; the list of twelve postdates Jung (Mark and Pearson) | https://nofilmschool.com/12-character-archetypes-for-your-screenplay; https://www.studiobinder.com/blog/what-are-the-jungian-archetypes/ | Articles |

## Caveats
- Runway Gen-4 References (naming multiple images "image_1…"): seen only in search results; the official help page was not reviewed.
- "Anchor to the original sheet, not the previous frame" versus "chain from the previous frame": the sources contradict each other. The skill takes a hybrid: the sheet sets the face and the look, the previous frame sets pose, light and geometry.
