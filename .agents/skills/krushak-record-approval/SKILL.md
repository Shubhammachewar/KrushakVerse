---
name: krushak-record-approval
description: Updates every Krushak Village record when the project owner approves a script or reel, or when one is published. Use when the owner says approve, approved or yes to a finished reel or script, or asks to fix mismatched episode statuses.
---

# Record an Approval

Use this only after a clear yes from the owner. Approval does not include posting.

Search for the episode ID first, because another agent may have changed a record. Change only this episode's status, and keep everything else as it is.

| File | Change |
|---|---|
| `SOCIAL-MEDIA/publishing-log.md` | Status `APPROVED` (date) — not published. A new reel also needs its row and three results rows |
| `CONTENT-STRATEGY/90-day-calendar.md` | Status and script link |
| `CONTENT-STRATEGY/90-day-backlog.csv` | Script status, fact-check and path |
| `PRODUCTION/STORYBOARDS/<ID>-storyboard.md` | Video status with date |
| `WORLD-BIBLE/continuity-log.md` | Approval date, the story event, and prop or running-joke changes |
| `SOCIAL-MEDIA/PUBLISHING-KITS/episodes.json` | Update `warning`, then run the kit again |
| `PROJECT-MEMORY/CURRENT-STATE.md` | Progress and next steps |

- **Script approved:** move it from `SCRIPTS/DRAFT/` to `SCRIPTS/APPROVED/` and fix the links to it.
- **Published:** move the script to `SCRIPTS/PUBLISHED/`, then run the kit again so its script link stays right.
- Approval does not close a fact-check. Keep `NEEDS FACT-CHECK` until sources support the claim.

Finish by searching for the ID again. No record should still show the old status.
