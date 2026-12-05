# Imagine Universe Craft Skills

Film production craft for AI agents that make stills and video.

An open library of [Agent Skills](https://agentskills.io) covering casting, blocking, camera, lenses, lighting, editing, sound and lip sync, and writing for vertical series. It is built for studios, art leads, creative teams and developers building creative agents, and works with any image or video tools. The skills teach an agent how a production team thinks; they do not depend on a particular model, service or server.

Maintained by [Imagine Universe](https://imagineuniverse.net). Published under the MIT License.

## Skills

Listed in production order, from development to final mix.

| Skill | What it does | Example prompt |
|---|---|---|
| `vertical-series-formats` | Maps genre formats for vertical series (engine, hook, cliffhanger, the lead's first win) and turns one logline into three distinct concepts | "A night-shift nurse realizes her patient is the man who ruined her family. Give me three genuinely different series concepts." |
| `vertical-series-episode-structure` | Builds an episode beat by beat, from the three-second hook to the cliffhanger, and links each episode to the next | "Outline episode 1 as a 60-second 9:16 episode: hook in the first three seconds, one turn, a cliffhanger into episode 2." |
| `vertical-series-dialogue` | Writes and times dialogue for short episodes: line length, speech rate, subtext, one line per shot | "Tighten this scene so every line fits a single shot, and time each line at natural English pace." |
| `casting-and-character-dna` | Casts a character and writes the description, character sheet, per-episode looks and voice brief that keep them consistent | "Cast the lead: a 30-year-old paramedic, tired but warm. Write her description, character sheet and three looks for the season." |
| `staging-location-map` | Maps the location and blocks actors, camera, entrances and props, with an end state that opens the next shot | "Block the kitchen argument: map the room, place both actors and the camera, and give each shot an end state that leads into the next." |
| `camera-shot-sizes-and-angles` | Chooses shot sizes and angles for 9:16, varies adjacent shots, and keeps faces clear of TikTok, Reels and Shorts interface zones | "Plan sizes and angles for these eight vertical shots and keep every face clear of the on-screen interface." |
| `camera-lenses-and-depth` | Chooses focal length, depth of field and camera movement, and phrases them for still and video prompts | "Pick the lens and depth of field for a tense 9:16 close-up in a cramped car at night, and write it into the prompt." |
| `lighting-for-drama` | Designs key, fill and backlight setups, motivated practicals, time of day and color temperature, and holds them across shots | "Light this rooftop confession at blue hour, vertical 9:16, and keep the light consistent across all six shots." |
| `editing-grammar-for-shots` | Breaks a scene into coverage using the 180-degree rule, shot/reverse shot, eyeline and action matches, and J- and L-cuts | "Break this two-person scene into coverage that holds the 180-degree line, with J- and L-cuts on the key lines." |
| `sound-and-lipsync-for-drama` | Plans the sound sheet, voiced lines, on-screen speakers, mix and loudness, and reviews the finished cut for sync | "Write the sound sheet for episode 3, then review the finished cut for lip sync and loudness." |

## Install

### Claude Code

```text
/plugin marketplace add imagine-universe-ai/plugin
/plugin install imagine-universe@imagine-universe
```

The plugin contains skills only. Claude loads a skill when a task calls for it, or you can ask for one by name.

### Cursor and Codex

The repository ships a manifest for each client: `.cursor-plugin/plugin.json` for Cursor and `.codex-plugin/plugin.json` for Codex. Add the repository as a plugin following your client's plugin documentation. Both manifests point at the same `skills/` folder, so every client gets the same skills.

### Any other agent

Each skill is a folder with a `SKILL.md` file in the open [Agent Skills](https://agentskills.io/specification) format. Copy the folders into the skills directory your agent reads:

```bash
git clone https://github.com/imagine-universe-ai/plugin.git
cp -r plugin/skills/* ~/.claude/skills/   # replace with your agent's skills directory
```

The same folders can be uploaded as custom skills to Claude.ai or used with the Claude API.

## How the skills work

- **Progressive disclosure.** Each skill starts with a short `SKILL.md` that the agent reads only when the task matches its description. Longer material, such as lighting setups and source notes, sits in `references/` and is opened only when needed.
- **Sourced guidance.** Every skill lists its public sources in `references/sources.md`: film-craft references, platform documentation and model vendors' prompting guides. Material is summarized in our own words, and claims that could not be confirmed are marked as such.
- **Model-agnostic.** The guidance is written in the vocabulary of a film crew, not of a single model. Where a skill draws on a specific model's documentation, it names the model and the source.
- **Vertical by default.** Stills and clips are planned as 9:16 unless you ask for another format, and the aspect ratio is set explicitly in the tool, not left to the prompt.
- **Ask, don't guess.** When a character's age or height is missing, or an edit misses twice, the skills have the agent stop and ask you rather than guess or keep retrying.

## For Imagine Universe studios

[Imagine Universe](https://imagineuniverse.net) is an invitation-only production platform for studios: trained characters and styles, still and video generation, shot review and team workflows.

Studio members can connect their agent to the platform:

```bash
claude mcp add --transport http imagine https://imagine.imagineuniverse.kz/mcp
```

Then run `/mcp` and sign in with your Imagine Universe account. Sign-in uses OAuth in the browser; no API key is needed. Your agent works as you, with your role and your studio's plan. Platform-specific skills are provided to member studios separately.

To request access for your studio, write to [hello@imagineuniverse.net](mailto:hello@imagineuniverse.net).

## Contributing

Corrections and additions to the craft guidance are welcome as [issues](https://github.com/imagine-universe-ai/plugin/issues). Please cite a public source for any factual claim, such as a cinematography reference, a platform's published specification or a vendor's documentation.

## Security

Please do not report vulnerabilities in public issues. See [SECURITY.md](SECURITY.md) for how to reach security@imagineuniverse.net and for our disclosure policy.

## License

[MIT](LICENSE). The license covers the texts in this repository. Sources cited in the skills remain the property of their owners. Use of the Imagine Universe platform is governed by its [terms](https://imagine.imagineuniverse.kz/terms).
