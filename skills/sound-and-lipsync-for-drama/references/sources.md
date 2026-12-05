# Sources: sound-and-lipsync-for-drama

All material is paraphrased; no text is copied.

- MiniMax H3 prompt-writing guide — https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md — fields, the dialogue tag and voice-over handling; only format facts are used (the model license is on the repository page).
- ITU-R BT.1359-1, relative timing of sound and vision for broadcasting — https://www.itu.int/rec/R-REC-BT.1359/en — the +45 ms / -125 ms sync tolerance.
- iZotope, tips for mixing short films — https://www.izotope.com/en/learn/tips-for-mixing-short-films — general sound-design principles (layers, J- and L-cuts, ducking, -14 LUFS delivery).

## Caveats
- Speech time per take: D × 1000 − 500 − 400 ms; 15 s gives about 14.08 s. This is arithmetic from the constants, not a vendor figure.
- The -30 LUFS music, -16 LUFS voice and 14–18 LU gap are working values from production, not from the sources above.
