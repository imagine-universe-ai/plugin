---
name: vertical-series-dialogue
description: Writes and checks dialogue for short vertical drama series (also known as micro-drama, vertical drama or short drama), covering line length, timing by speech rate per language, subtext instead of restating the action, inner voice, at most three speakers per scene and one line per shot. Use when writing lines, reviewing a script before recording, or distributing lines across shots for lip-synced generation. Not for episode beats or genre choice (see vertical-series-episode-structure and vertical-series-formats).
---

# Dialogue for vertical series

This skill covers what is said on screen and how. It works together with vertical-series-episode-structure (episode beats) and vertical-series-formats (the season engine).

## When to use
- You are writing lines for a 30, 60, 90 or 180 s episode.
- You are checking whether the words fit the running time.
- You are distributing lines across shots before generation.
- You are checking whether the text reads as generic, machine-written filler.

## Ground rules
These take precedence over any technique from the sources.

1. **Do not voice what the frame already shows.** "I'm pressing the button", "look, it fits right in my palm", "I recommend it to you": that is filler. Action is shown, not told.
2. **No invented jokes,** and no lines that depend on a person outside the frame.
3. **Every line comes from the episode brief,** not invented apart from the story.
4. **Say the request or the decisive word aloud in the last seconds,** without a change of pace and without words that signal the end.
5. **Show the lines to the writer or client as options before recording and generation,** not after.
6. **Write each language version; do not translate it.** Versions differ in length; compress the longer one with stronger verbs, not by speeding up the voice.
7. **Each language gets its own editor,** reading for "is this how people actually talk", not "is this translated correctly".

## Dialogue principles
- A line must do one of three things: reveal information, shift power between characters, or raise the stakes. Cut everything else (sources 1, 2).
- Characters accuse, conceal, bargain, provoke and confess. They do not explain the plot to each other; that kills the pace (source 1).
- Subtext carries the emotion: the character acts or deflects rather than naming the feeling (source 2).
- The subtext of the conflict surfaces within the first two or three lines (source 2).
- Monologues lose the viewer. The exception is a confession, most often at the end of an episode, and even there economy rules (source 2).
- Write out the reactions: a hand movement, a glance, an unfinished sentence. In vertical the face fills almost the whole frame, and the camera holds on the reaction (sources 1, 2).
- A character says only what they already know, and reacts only after they have learned it (source 3, on keeping a knowledge log).

## Length and pace
English runs at about 2–3 words per second; a 6-second shot fits one line of about 12 words plus a pause for the reaction (source 4). Running time: words ÷ 2.5 gives seconds of speech, plus the seconds of shots without speech (source 4).

For languages better measured in characters, plan by characters per second and measure the rate on a recorded sample in that language. The table assumes **13 characters per second**; recalculate it for your measured rate. Line ceilings per shot, allowing about 0.5 s for the reaction:

| Shot length | English (~2.5 words/s) | At 13 characters/s | Use |
|---|---|---|---|
| 3 s | ~6 words | ~25 characters (3–4 words) | a short punch line, a shock line |
| 4 s | ~8 words | ~40 characters | one question or one accusation |
| 5 s | ~11 words | ~55 characters | a line plus the tail of the reaction |
| 6 s | ~12 words | ~65 characters | the ceiling for one shot with speech |

These ceilings are calculated from the rates, not measured; check them against the recorded voice, not the formula. In the final voice-over, compress pauses longer than 0.25 s to 0.18 s.

## One line per shot
- Source 5 recommends **one line per shot**: more lines in one shot slow the pace and reduce control in the edit.
- In AI video generation, long shots with speech carry a growing risk of lip-sync drift and distorted proportions; short shots are more forgiving (a remark from overview guides, weakly supported; see the caveats in the sources).
- So a shot is one action plus at most one line from one speaker. A dialogue between two characters is a chain of shots: line A, reaction B, line B.
- Voice first: record the audio of the line, then sync the lips to it (source 6).

## At most three speakers per scene
The sources contain **no** direct "at most three" rule. There is support for it: keep the conflict between two people, with a core of two or three central characters (source 2), and an example with two speakers and one off-screen line (source 4). For generation this is a working rule: no more than three people speak in a scene, each with one consistent voice for the whole season (source 6). In practice, one speaker is on screen per shot and the others play through reactions.

## Inner voice
The sources offer no guidance here; they treat voice-over only as a separate audio layer. Recommendations:
- By default, do **not** use an inner voice: it leads to restating what is visible, which breaks the first ground rule.
- If it is needed, use one short sentence that conveys what **cannot** be shown (a decision, the character's secret), at most once per episode, at 0–3 s or at the very end, never in place of facial acting.
- The voice-over must not answer a question the frame has already posed.

## Workflow
1. For each beat, decide what changes in the balance of power (who is pressing whom).
2. Write lines only where the action does not carry the meaning.
3. Cut each line in half and compare: if the meaning survives, keep the short version.
4. Split into shots: one action, at most one line.
5. Check the running time at the language's rate (2.5 words/s for English, or the measured characters-per-second rate).
6. Read it aloud and rewrite whatever is awkward to say.
7. Show the lines to the writer or client as options.

## Checklist
- [ ] Every line reveals information, shifts power or raises the stakes.
- [ ] No lines restating a visible action.
- [ ] No characters explaining the plot to each other ("as you know...").
- [ ] No invented jokes and no off-screen characters.
- [ ] At most one line per shot; a shot with speech runs no longer than 6 s.
- [ ] At most three speakers in a scene, one speaking per shot.
- [ ] The running time adds up at the speech rate, with room for reactions.
- [ ] It sounds natural aloud, not bookish.
- [ ] The episode's final line is spoken aloud, without signposting the end.
- [ ] No inner voice, or a single sentence as described under "Inner voice".

## Example
Scene: Lena has found a photo of her mother standing next to the café owner. A 60-second episode, 3–4 s shots.

Weak (restates the action and explains): "I opened the envelope and I see my mom in the photo, and you're right there next to her, you knew my mom, didn't you?"

Better (subtext, one line per shot):
- Shot 1 (3 s): Lena lays the photo on the counter, face up. No words. The owner's hand freezes over the register.
- Shot 2 (4 s): the owner, without looking up: "You opened that early." Four words, which fit with the pause.
- Shot 3 (3 s): close-up of Lena's face. Silence.
- Shot 4 (4 s): Lena: "Which of you betrayed her?" Cut on the owner's face.

The line in shot 2 does not describe the action, the meaning is clear without sound from the hand and the glance, and each shot carries at most one line.

## Sources
See [references/sources.md](references/sources.md).
