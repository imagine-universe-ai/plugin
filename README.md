# Imagine Universe for Claude Code

Bring the Imagine Universe studio into your agent: frames with your studio's characters and styles, clips from an approved frame, product ads from a photo, and vertical series. The plugin adds the studio connection (MCP) and a set of skills — craft rules and a working order. Every paid step is shown as a plan with its price and runs only after you approve that plan.

## Install

Claude Code — two lines and sign in:

```
/plugin marketplace add imagine-universe-ai/plugin
/plugin install imagine-universe@imagine-universe
/mcp
```

`/mcp` opens the studio sign-in in your browser. No API key is needed: work runs as a member of your studio, on your studio's plan.

Connection only, without the plugin:

```
claude mcp add --transport http imagine https://imagine.imagineuniverse.kz/mcp
```

Cursor and Codex read the same skills: their manifests are in `.cursor-plugin/` and `.codex-plugin/`.

## What's inside

| Skill | What it covers |
|---|---|
| `product-ad` | Product ads: a person and an emotion, the product from a photo as a prop, a legible brand name |
| `clip-from-frame` | A clip from an approved frame: model, mode, aspect ratio from the frame, a spoken line in sync |
| `model-limits-and-unit-planning` | Video model limits and breaking an episode into shots |
| `prompting-krea2-h3-ltx` | How to write prompts for the frame and video models |
| `microdrama-episode-structure`, `microdrama-tropes-and-formats`, `microdrama-dialogue` | Vertical series: episode structure, formats, dialogue |
| `casting-and-character-dna` | Casting and a character's look |
| `staging-location-map` | Blocking and the location map |
| `camera-shot-sizes-and-angles`, `camera-lenses-and-depth` | Shot sizes, angles, lenses |
| `lighting-for-drama` | Lighting |
| `editing-grammar-for-shots` | Editing |
| `sound-and-lipsync-for-drama` | Sound and lip sync |

The skills call only the studio's tools: `list_generation_capabilities`, `generate_images`, `generate_videos`, `get_generation` and others your studio makes available to you.

## Pricing

Every step is priced by the studio, in studio credits. Video, and anything above 20 credits, needs a separate confirmation from the studio. If the price changes, nothing is charged.

## Links

- Connection and permissions: https://imagine.imagineuniverse.kz/mcp
- Privacy: https://imagine.imagineuniverse.kz/privacy
- Terms: https://imagine.imagineuniverse.kz/terms

## License

MIT — see `LICENSE`. The license covers the skill texts and manifests in this repository; use of the studio itself is governed by its terms: https://imagine.imagineuniverse.kz/terms
