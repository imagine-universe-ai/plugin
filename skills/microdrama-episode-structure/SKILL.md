---
name: microdrama-episode-structure
description: Builds an episode of a vertical microdrama (30/60/90/180 s, 9:16) beat by beat - hook at 0-3 s, context, turns, peak, cliffhanger - and joins adjacent episodes (different ending types, each episode starts from the last moment of the previous one). Use when planning a season, writing or reviewing an episode before storyboarding and generation.
---

# Microdrama episode structure

A skill for the studio's screenwriting agent. It works at the level of the episode and the join between episodes. Line lengths and the number of speakers are in `microdrama-dialogue`; genre engines are in `microdrama-tropes-and-formats`.

## When to use

- you are writing or revising an episode (outline, script, shot list);
- you are planning a season and need to decide how each episode ends;
- you are checking a finished script before generating frames.

## Core idea

An episode is not a mini-film but a link in a chain. Each episode answers the viewer's "what next?" at the start and poses a new one at the end. The industry itself calls the format a funnel: hook, catch up, cut off, repeat (source 7). Free episodes work as an ad for the rest of the season; the paywall sits on the strongest cliffhanger (sources 1, 4, 8).

## Compatibility with the studio rules

These requirements override any technique from open sources:

1. **The hook is a visual trigger, not a line and not a camera move.** Where sources call the hook "a loud line", in our studio that is a poor default: first decide what in the frame catches the eye (a shocked face, an object that is evidence, a movement already under way); the line is secondary. A spoken hook is acceptable only if it does not restate what is already visible.
2. **A shot is an action, not a place.** Every beat below is written with a verb ("rips off the ring", "slams the door"), not "the heroine in the office".
3. **Do not say out loud what is visible in the frame** ("I pressed the button"). Show emotion through reaction, not words.
4. **Do not invent jokes or off-screen people** whom the viewer neither sees nor hears. Test: the meaning is clear from a single frame without sound and without explanation.
5. **9:16 format from the first frame**, faces in close-up; complex geography and big action scenes read poorly (sources 2, 3, 9).

## Episode anatomy (60-120 s, baseline)

Sources give similar but not identical grids; below is a summary. Timings are a guide, not a law.

| Beat | What happens | Timing in sources |
|---|---|---|
| Hook | The first frame is already in conflict or reaction; no establishing shot and no backstory | 0-3 s (visual trigger), 0-5 s / up to 15 s (cold open) |
| Context | One action phrase: who wants what and what stands in the way. Context comes after the hook, not before it | up to ~20 s |
| Friction / escalation | The obstacle grows or a second character intervenes; the conflict is visible on screen | ~15/20-45/60 s |
| Turn | New information changes the meaning of what we have already seen | ~45-55 s (1-2 min episode) or 60-90 s |
| Peak | The emotional summit of the episode: exposure, a slap, a confession | coincides with the turn or follows right after |
| Cliffhanger | Cut off one step before the resolution; the last 3-10 s | last 3-8 / 5-10 s |

Principles:

- Each episode closes one complete piece of the story and opens the next one at the end (sources 4, 8, 10). If the episode changes nothing by its end, rewrite it or cut it.
- The cliffhanger introduces **a new problem**, not just a delay of the old one (source 1).
- Hold the last frame 4-6 s so the cut-off does not look like an editing mistake; cut a couple of seconds earlier than feels safe (sources 2, 5).
- Write the season from the endings: first a list of "how episode N ends", then the episodes themselves (source 1).

## Lengths: 30 / 60 / 90 / 180 s

In open sources a typical episode is 60-120 s, Krea more often 60-90 s, with a range of 1-3 min; Higgsfield via MCP assembles an episode of up to 180 s (sources 1, 2, 3, 11, 12). Below is our scaling of these grids, **not a quotation**:

| Length | Hook | Context + escalation | Turn/peak | Cliffhanger | Shots (at 4-6 s per shot) |
|---|---|---|---|---|---|
| 30 s | 0-3 | 3-14 | 14-24 | 24-30 | 5-7; one turn, one antagonist |
| 60 s | 0-3 | 3-35 | 35-52 | 52-60 | 10-14; one turn |
| 90 s | 0-3 | 3-50 | 50-80 | 80-90 | 15-20; turn + mini-peak in the middle |
| 180 s | 0-3 | 3-110 | 110-165 (two turns) | 165-180 | 30-40; a second hook strike in the middle so it does not sag |

For 30 s: the hook and the ending each take ~20 % of the time, and the context shrinks to a single action. For 180 s: around 60-70 s you need a "restart" - a new threat or a reveal - otherwise the viewer leaves in the middle (our assumption, no direct source). The shot count is the empirical figure of a single source (8-14 shots per 1-2 min, one action per shot; source 5).

## Joining episodes

1. **Start from the last moment of the previous episode.** Open the next episode by repeating the last ~2 s of the previous one, answer one part of the open question and immediately raise a new, sharper one (source 5). Do not resolve the cliffhanger in the recap (source 5).
2. **The consequences of a cliffhanger belong to the next episode, not the current one** (sources 6, 10).
3. **Alternate ending types between adjacent episodes.** Five working types: a revealed detail (a signature, a photo, a name), an arrival (someone walks in - cut on the face), a choice between two bad options (cut before the decision), an overheard line (end on the listener), a countdown (a clock, a message, a closing door) (sources 5, 6). The studio rule "different types for neighbors" is our own requirement; open sources confirm it only indirectly (keeping a list of cliffhangers - sources 1, 6).
4. **Keep a season log:** episode number, main location, who is in frame, last beat, cliffhanger type, what the viewer knows and what the characters know (sources 1, 3, 11). Without a log, episode 17 accidentally closes the hook of episode 16.
5. **Paywall** (if there is one): a cliffhanger on the threshold of the paid episode, the biggest reveal 1-2 episodes after it (sources 1, 3). The threshold is most often around episode 10; Chinese mini-programs use 10/20/30 (sources 8, 13). The wall must move the story: a new character, a revealed secret, a romantic crisis, a twist in a misunderstanding (source 13).

## Step-by-step workflow

1. Write the logline in one sentence: who, the problem, the stakes (source 10). If it needs a long explanation, simplify.
2. Choose the season engine (see `microdrama-tropes-and-formats`).
3. Write down the cliffhanger type for each episode; adjacent ones differ.
4. For an episode: choose the hook's visual trigger, then the beats as verbs, then timings for the length.
5. Check the join: the first second of episode N+1 continues the last frame of episode N.
6. Run the checklist.

## Checklist

- [ ] First 3 s: from the picture alone, without sound, it is clear who is involved and what the conflict is; no establishing shot.
- [ ] The hook is a visual trigger, not a "pretty camera move" and not a line restating the action.
- [ ] One main turn per episode (two at 180 s); it changes the meaning of what was seen earlier.
- [ ] The episode moves the story a step: something has changed after it.
- [ ] Last 3-10 s: a cut-off on a new problem, not on an answer.
- [ ] The ending type differs from the previous and the next episode.
- [ ] The first frame of the episode continues the last moment of the previous one and does not defuse the cliffhanger.
- [ ] Every beat is an action visible in the frame; no invented jokes and no off-screen characters.
- [ ] The running time adds up: line words / ~13 characters per second for Russian, plus shots without speech (project rule).
- [ ] The season log is updated.

## Example (our own)

Season "An Inheritance in a Stranger's Café", episodes 4 and 5, 60 s each.

Episode 4, ending (52-60 s): the waitress Lena wipes the counter; on the counter lies an envelope a customer left behind. She opens it; inside is a photo of her mother next to the café owner. Lena looks up. Behind the glass, the owner is watching her and slowly flips the sign to "Closed". Cliffhanger type: reveal + countdown.

Episode 5, opening (0-3 s): the same raised eyes of Lena, the sign clicks; immediately a close-up of the owner's hand locking the door from the inside. At 3-15 s the owner does not confess but lifts a cup and talks about the coffee blend (one part of the question is answered: she knows who Lena is). The ending of episode 5 is **a different type**: a choice. Lena stands between the door and the owner, holding a phone with "112" dialed; we cut before her finger presses call.

What matters here: the join through a shared frame, an answer to one part of the question, a sharper new question ("why did she lock the door?"), different cliffhanger types.

## Sources

See `references/sources.md` in this folder. What is unconfirmed: see the "Unconfirmed" section there.
