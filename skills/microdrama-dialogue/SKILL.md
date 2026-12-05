---
name: microdrama-dialogue
description: Dialogue rules for vertical microdrama - line length, timing by speech rate (Russian and English), subtext instead of restating, inner voice, no more than three speakers per scene, one line per shot. Use when writing lines, reviewing a script before voicing, and when breaking an episode into shots for generation with lip sync.
---

# Microdrama dialogue

Works together with `microdrama-episode-structure` (episode beats) and `microdrama-tropes-and-formats` (engine). This skill covers what is said on screen and how.

## When to use

- you are writing lines for a 30/60/90/180 s episode;
- you are checking whether the words fit the running time;
- you are distributing lines across shots before generation;
- you are checking whether the text sounds like "AI slop".

## Studio rules (override techniques from sources)

1. **Do not voice what is visible in the frame.** "I'm pressing the button", "look, it fits right in my palm", "I recommend it to you" - that is slop. Action is shown, not told.
2. **Do not invent jokes** or lines that depend on a person outside the frame.
3. **A line comes from the episode brief**, not invented separately from the story.
4. **Say the request or the decisive word aloud in the last seconds**, without a change of pace and without words that signal the end.
5. **The text is shown to the episode's author as variants before voicing and before shooting** (not after).
6. Russian and English texts are written separately, not translated; English is usually 15-25 % shorter in characters, and Russian has to be compressed with verbs rather than by speeding up the voice.
7. Each language goes through its own editor: Russian is read for "is this how people talk out loud", not "is this translated correctly".

## Dialogue principles (from open sources)

- A line must do one of three things: reveal information, shift power between characters, raise the stakes. Everything else is cut (sources 1, 2).
- Characters accuse, conceal, bargain, provoke, confess. They do not explain the plot to each other; that kills the pace (source 1).
- Emotion is carried by subtext: the character acts or deflects rather than naming the feeling (source 2).
- The subtext of the conflict must appear within the first 2-3 lines (source 2).
- Monologues lose the viewer. The exception is a confession scene, most often at the end of an episode, but even there economy rules (source 2).
- Write out the reactions: hand movement, a glance, an unfinished sentence; in vertical the face fills almost the whole frame, and the camera holds on the reaction (sources 1, 2).
- A character says only what they already know and reacts only after they have learned it (source 3, on the knowledge log).

## Length and speed

Sources (English): speech runs at about 2-3 words per second; a 6-second shot fits one line of about 12 words plus a pause for the reaction (source 4). Running-time calculation: words / ~2.5 gives seconds of speech, plus the seconds of shots without speech (source 4).

For Russian we have our own project rule: **13 characters per second** (studio measurement). In practice:

| Shot length | Max line length (Russian) | Comment |
|---|---|---|
| 3 s | ~25 characters (3-4 words) | a short punch line, a shock line |
| 4 s | ~40 characters | one question or one accusation |
| 5 s | ~55 characters | line + tail of the reaction |
| 6 s | ~65 characters | the ceiling for one shot with speech |

This is our calculation from 13 characters/s, allowing ~0.5 s for the reaction; check against the finished voice, not the formula. Pauses longer than 0.25 s in the finished voiceover are compressed to 0.18 s (project rule).

## One line per shot

- Source 5 recommends **one line per shot**: more lines in one piece slow the pace and take away control in the edit.
- AI generation practice (a remark from overview guides): long shots with speech carry a growing risk of lip desync and drifting proportions; short shots are more forgiving (see "Unconfirmed", weakly confirmed).
- Therefore: a shot = one action + at most one line from one speaker. A dialogue between two characters is a chain of shots "line A - reaction B - line B".
- Voice first: the audio of the line is recorded first, then the lips are synced to it (source 6, the Morphic workflow).

## No more than three speakers per scene

There is **no** direct "no more than three" rule in open sources. There are supports: keep the conflict between two people, the core is two or three central characters (source 2); an example with two speakers and one off-screen line (source 4). For generation this is our rule: no more than three people speak in one scene, each with their own consistent voice for the whole season (source 6). In practice: one speaker in frame per shot; the others through reaction.

## Inner voice

No confirmation was found in open sources (the search only showed that voice-over is a separate audio layer). Our recommendations:

- By default we do **not** use an inner voice: it leads to restating what is visible, which goes against the studio rule.
- If it is needed, then only as one short sentence that conveys what **cannot** be shown (a decision, the character's secret), at most one per episode, at 0-3 s or at the very end, never instead of facial acting.
- The voice-over must not answer a question the frame has already posed.

## Step-by-step workflow

1. For each beat of the episode, determine what changes in the balance of power (who is pressing whom).
2. Write lines only where the action does not carry the meaning.
3. Cut each line in half and compare: if the meaning survives, keep the short one.
4. Split into shots: one action, at most one line.
5. Calculate the running time at 13 characters/s (Russian) or 2.5 words/s (English).
6. Read it aloud. Rewrite whatever is awkward to say.
7. Show the texts to the episode's author as variants.

## Checklist

- [ ] Every line reveals information, shifts power or raises the stakes.
- [ ] No lines restating a visible action.
- [ ] No explaining the plot to each other ("as you know...").
- [ ] No invented jokes and no off-screen characters.
- [ ] No more than one line per shot; a shot with speech is no longer than 6 s.
- [ ] No more than three speakers in a scene, one speaking per shot.
- [ ] The running time adds up by speech rate, with room left for the reaction.
- [ ] It reads naturally aloud, not "bookish".
- [ ] The episode's final line is spoken aloud, without ending words.
- [ ] There is no inner voice, or it is one sentence as described under "Inner voice".

## Example (our own)

Scene: Lena has found a photo of her mother next to the café owner. A 60-second episode, 4 s shot.

Bad (restating the action + explanation): "I opened the envelope and I see my mom in the photo, and you're right there next to her, you knew my mom, didn't you?"

Better (subtext, one line, 4 s, ~35 characters):
- Shot 1 (3 s): Lena lays the photo on the counter face up. No words. The owner's hand freezes over the register.
- Shot 2 (4 s): the owner, without looking up: "You opened that early." (22 characters - fits together with the pause.)
- Shot 3 (3 s): close-up of Lena's face. Silence.
- Shot 4 (4 s): Lena: "Which of you betrayed her?" Cut on the owner's face.

The hook line in shot 2 does not describe the action, the meaning is clear without sound from the hand and the glance, and there is one line per shot.

## Sources

See `references/sources.md`.
