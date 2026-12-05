# Sources

- Imagine Universe studio guidelines (November 2026): format from the frame and 9:16 by default, frame one step above the output, first and last frame from one recipe, a speaker only with a recorded line, the video model's own sound doesn't go into the final cut, a hold longer than ~2 s goes dead.
- Public Imagine Universe MCP tools: `list_generation_capabilities` (modes, `limits.*`, `cost.byResolutionDuration`), `generate_videos` (`sourceAssetIds`, a loop with one id twice, `lineAudioAssetId`, `lineStartSeconds`, `audio`, `expectedCreditCost`, `PRICE_CHANGED`), confirmation `CONFIRMATION_REQUIRED` → `confirmationToken`, `get_generation` with `waitSeconds`.
- Reference for the "price in one line and wait for a yes" rule: the `cost-preflight` skill in Krea's public plugin (MIT), as a technique only.

Text: Imagine Universe, MIT license (see `LICENSE` in the repository root). The skill contains no third-party texts.
