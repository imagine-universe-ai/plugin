# Imagine Universe for Claude Code, Cursor and Codex

Imagine Universe is a production platform for studios: train your own characters and styles, then generate stills and video with them, from product ads to vertical series. This plugin connects your agent to your studio on Imagine Universe (an MCP server) and adds skills that carry production craft and a working order: casting, blocking, camera, lighting, editing, sound and prompting. Every paid step is priced before it runs and waits for your approval.

## Install

### Claude Code

```
/plugin marketplace add imagine-universe-ai/plugin
/plugin install imagine-universe@imagine-universe
/mcp
```

The first two commands install the plugin; `/mcp` opens the studio sign-in in your browser.

To add only the studio connection, without the skills:

```
claude mcp add --transport http imagine https://imagine.imagineuniverse.kz/mcp
```

### Claude.ai and Claude Desktop

Add a custom connector in **Settings → Connectors** with this URL, then sign in when prompted:

```
https://imagine.imagineuniverse.kz/mcp
```

A connector gives you the studio tools; the skills in this repository are installed through the Claude Code plugin.

### Cursor and Codex

Both read the plugin manifests in this repository: `.cursor-plugin/` for Cursor and `.codex-plugin/` for Codex. The skills are in `skills/`, and the studio connection is the MCP server at `https://imagine.imagineuniverse.kz/mcp`.

## Sign-in and access

Sign-in uses OAuth in your browser. No API key is needed: your agent works as you, a member of your studio, with your role and your studio's plan. Imagine Universe is a closed platform, so you need an invitation to a studio; to request access, write to hello@imagineuniverse.net. To sign in again in Claude Code, run `/mcp` and select the `imagine` server.

## Try it

Stills and clips are vertical 9:16 unless you ask for another format.

**product-ad**
```
Make an ad still with my product from this photo: a person and an emotion, the product in hand, the brand name legible. Tell me the price before you run it.
```

**casting-and-character-dna**
```
Help me cast the lead for a new series: a 30-year-old paramedic, tired but warm. Write her description and the looks we need for the character sheet.
```

**clip-from-frame**
```
Turn the approved still into a 5-second clip. Show me the plan and the price first.
```

**model-limits-and-unit-planning**
```
Break this scene into shots for video. Pick the model and the length of each shot, and flag any line that does not fit.
```

**microdrama-episode-structure**
```
Outline a 60-second episode beat by beat: hook in the first three seconds, one turn, a cliffhanger that leads into episode 2.
```

**prompting-krea2-h3-ltx**
```
Write the still prompt and the video prompt for shot 3: night, rain, she hails a taxi and looks back once.
```

## Costs

Every paid step is priced in studio credits before it runs, and runs only after you approve it. Video, and any step above 20 credits, needs an explicit confirmation. If the price goes up after you approved it, the step does not run, nothing is charged, and your agent asks you again at the new price.

## Data and privacy

This repository contains only Markdown and JSON; the plugin runs no code on your machine. Your agent sends your prompts, the reference images and files you upload, and your choice of studio characters and styles to one host, `imagine.imagineuniverse.kz`. Finished stills and clips are kept on the platform under your studio. When a step runs on a third-party cloud model, the request and its materials go to that model's provider without your name or e-mail address. Details:

- Privacy policy: https://imagine.imagineuniverse.kz/privacy
- Terms: https://imagine.imagineuniverse.kz/terms
- Security: https://imagine.imagineuniverse.kz/security

## Support

- Questions and access: hello@imagineuniverse.net
- Security reports: security@imagineuniverse.net (see https://imagine.imagineuniverse.kz/security#responsible-disclosure). Please do not report vulnerabilities in public issues.

## Skills

| Skill | What it does |
|---|---|
| `product-ad` | Plans product ad stills, ad clips and marketplace cards around a person and an emotion |
| `clip-from-frame` | Turns an approved still into a clip: model, mode, format, synced line, price |
| `model-limits-and-unit-planning` | Matches shots to video model limits and breaks a series into shots |
| `prompting-krea2-h3-ltx` | Writes still prompts for Krea 2 and video prompts for MiniMax H3 and LTX 2.5 |
| `microdrama-episode-structure` | Builds a vertical-series episode beat by beat, from hook to cliffhanger |
| `microdrama-tropes-and-formats` | Picks a genre format and turns one logline into three distinct concepts |
| `microdrama-dialogue` | Writes and times dialogue for short vertical episodes |
| `casting-and-character-dna` | Casts and describes a character, their character sheet and looks |
| `staging-location-map` | Maps a location and blocks actors and camera for each shot |
| `camera-shot-sizes-and-angles` | Chooses shot sizes and angles for 9:16 and varies adjacent shots |
| `camera-lenses-and-depth` | Chooses focal length, depth of field and camera movement |
| `lighting-for-drama` | Designs lighting setups and keeps light consistent between shots |
| `editing-grammar-for-shots` | Applies editing grammar to coverage and the cuts between shots |
| `sound-and-lipsync-for-drama` | Plans sound, voices lines, syncs lips and reviews the mix |

The skills use only your studio's tools, such as `imagine:list_generation_capabilities`, `imagine:generate_images`, `imagine:generate_videos` and `imagine:get_generation`, and only the models and features your studio has enabled.

## License

MIT, see `LICENSE`. The license covers the skill texts and manifests in this repository. Use of the Imagine Universe platform is governed by its terms: https://imagine.imagineuniverse.kz/terms
