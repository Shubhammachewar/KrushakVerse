---
name: krushak-publishing-kit
description: Makes the cover, captions, titles, first comment, poll, WhatsApp text, subtitles, story card and posting checklist for a finished Krushak Village reel, or the weekly LinkedIn kit. Use whenever a reel is finished or changed, or when asked for a cover, caption, publishing pack, story image or LinkedIn posts.
---

# Make a Publishing Kit

Every finished reel gets one, without being asked. Making a kit is not permission to publish. Run commands from the project's main folder.

## Reel kit

1. Make sure the episode has its flat folder in `OUTPUT/`, named `DAY-<two digits>-<M or E>-<Title>`. The tool does not create it.
2. Add or update the episode in `SOCIAL-MEDIA/PUBLISHING-KITS/episodes.json`. Copy the shape of `KV-D009-E`:
   - `video`, `pillar` (`comedy`, `education`, `problem`, `story`), `time`
   - `cover`: `photo` (usually `s1a-keyframe.jpg`) and a two-line `hook`
   - `pinned`: points to the previous or next episode and asks a new question
   - `poll`, `alt`, `whatsapp`
   - `warning`: approval status and when to post
3. Captions, title and hashtags come from the script. Change them there, not in the kit.
4. Run `node SOCIAL-MEDIA/PUBLISHING-KITS/make-kit.mjs <ID>`. It stops if the script still says `NEEDS FACT-CHECK`, the title is too long or the video is missing. Fix the cause; do not work around it.
5. Story card: `node SOCIAL-MEDIA/PUBLISHING-KITS/make-stories.mjs <ID>`
6. Look at `cover.jpg` and `story.jpg`. The face must be clear, and the pillar label must match the reel's badge.
7. Check that the video in `OUTPUT/` is identical to the one in `PRODUCTION/EDITED-VIDEOS/`.

If the tool reports an older video in the folder, tell the owner. Do not delete it unasked.

## LinkedIn, once a week

Write `SOCIAL-MEDIA/LINKEDIN/week-<NN>-posts.md` in the week 1 format, add pictures to `linkedin.json`, then run `node SOCIAL-MEDIA/PUBLISHING-KITS/make-linkedin-kit.mjs W<NN>`.

## After posting

Only after the owner has clearly approved the posting: record the date, status and links in `SOCIAL-MEDIA/publishing-log.md`, one results row per platform, and update `PROJECT-MEMORY/CURRENT-STATE.md`.
