---
name: krushak-new-episode
description: Prepares a Krushak Village episode before editing - Hindi script, fact-check, storyboard, start pictures and Google Flow / Veo clip prompts. Use when asked to write, plan or start a day's morning or evening episode, make a storyboard or keyframes, write or fix a Flow prompt, or ask for a clip retake.
---

# Prepare an Episode

Paths are from the project's main folder. `AGENTS.md` rules always apply.

## 1. Script

1. Find the episode in `CONTENT-STRATEGY/90-day-calendar.md` and read the last few rows of `WORLD-BIBLE/continuity-log.md` for running jokes and props.
2. Read the profiles, location references and crop notes it needs, plus `WORLD-BIBLE/story-rules.md`.
3. Save it as `SCRIPTS/DRAFT/<ID>.md`. Copy the section names exactly from a finished script such as `SCRIPTS/APPROVED/KV-D009-E.md`. The voice tool and the kit maker read those headings.
4. Check that it can be read: `python PRODUCTION/VOICEOVERS/generate_episode.py <ID> --dry-run`
5. For farming claims, open the source pages themselves and list them in the script. Say plainly that it was a source check and not an expert review. Leave `NEEDS FACT-CHECK` on anything unproven.

Kit limits: YouTube title up to 70 characters, 4 to 8 hashtags.

## 2. Storyboard and start pictures

1. Write `PRODUCTION/STORYBOARDS/<ID>-storyboard.md`, following `KV-D010-M-storyboard.md`.
2. Put the reference pictures in `PRODUCTION/STORYBOARDS/<ID>/references/`: the location plate and at most 2 or 3 characters per picture.
3. Save start pictures as `PRODUCTION/STORYBOARDS/<ID>/s1a-keyframe.jpg`, `s1b-…` and so on.
4. Check every picture: face, clothes, which shoulder the towel is on, which wrist the watch is on, hands, sun direction, and no writing anywhere.

## 3. Flow prompts

Settings: Veo 3.1 Lite, `Frames` mode with the start picture attached, 9:16, 8 seconds, 1 result. The owner makes the clips by hand; check the credit price in Flow first. See `PRODUCTION/day-07-evening-flow-setup.md` for a full pack and `PRODUCTION/day-09-morning-ganesh-retake.md` for a retake.

What has worked in the prompts:

- Start with "Locked-off camera, no zoom" and the light. Give one clear action.
- Include the exact Hindi line, and "He starts speaking at once and finishes the whole line within the first 6 seconds, then the mouth stays closed".
- A line longer than about 8 seconds needs two clips.
- End with: keep the face, clothes, props and background exactly as in the start frame; no microphone, no music, no subtitles, no text, no new objects, no extra people, no extra fingers, no morphing.
- Say what must **not** appear when the story depends on it, such as "the basket stays empty".

Clips go in `PRODUCTION/SCENES/<ID>/`. Then use the `krushak-make-reel` skill.
