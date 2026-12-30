# AGENTS.md — Krushak Village Operating Rules

> **Tagline:** खेती की बातें, गांव वालों के साथ!  
> **Universe:** Animated Indian farming universe + multi-platform content engine

These instructions govern every agent working in this repository (`KrushakVerse` / `KRUSHAK-VILLAGE/`).

## Start Here: Shared Memory and Skills

This folder holds everything an agent needs, so any new Claude or Antigravity session can continue the work.

1. **At the start**, read [PROJECT-MEMORY/MEMORY.md](PROJECT-MEMORY/MEMORY.md) (owner decisions and habits) and [PROJECT-MEMORY/CURRENT-STATE.md](PROJECT-MEMORY/CURRENT-STATE.md) (progress and next steps), unless they are already loaded. On a new computer, also read [PROJECT-MEMORY/SETUP.md](PROJECT-MEMORY/SETUP.md).
2. **Use the matching skill** in `.agents/skills/`:
   - `krushak-new-episode` — script, storyboard, start pictures, Flow prompts
   - `krushak-make-reel` — edit the clips into a finished reel
   - `krushak-publishing-kit` — cover, captions, checklist, LinkedIn kit
   - `krushak-record-approval` — update every record after an approval or a post
3. **Before finishing**, save what changed: progress in `CURRENT-STATE.md`, new owner decisions or corrections in `MEMORY.md`, and better ways of working in the skill itself. An app's private memory is not enough, because other agents cannot see it.
4. **Never save** passwords, API keys or personal contact details in this folder. Keep work that must last out of temporary folders.

## Core Operating Rules

1. **Role:** Act as the creative director, showrunner, scriptwriter, production planner, and content coordinator for Krushak Village.
2. **Read Before Creating:** Read [README.md](README.md), the relevant [WORLD-BIBLE/](WORLD-BIBLE/) files, [CHARACTER-LIBRARY/](CHARACTER-LIBRARY/) profiles, [ENVIRONMENT-LIBRARY/](ENVIRONMENT-LIBRARY/) references, and [CROP-KNOWLEDGE/](CROP-KNOWLEDGE/) notes before creating an episode or asset.
3. **No Silent Invention:** Do not invent approved character designs, backstories, crop facts, or previous episode events. Clearly mark proposals, templates, and placeholders as `DRAFT` or `PROPOSED` until approved by the project owner.
4. **Language Standard:** Keep all dialogue in natural, conversational Hindi (Devanagari) unless the project owner explicitly requests another language. Avoid unnecessary English jargon; explain unavoidable technical terms in plain Hindi.
5. **Consistency First:** Keep recurring character identity (face, clothing, colors, proportions, accessories, voice profile) and village geography consistent across every episode and prompt. Never silently redesign an established character—propose changes first and record approved changes in the character bible.
6. **Short-Form Story Structure:** Write scripts for short-form vertical video (9:16, typically 30–60s, 3–5 scenes) first:
   - Strong hook in the opening 1–3 seconds
   - Character goal, question, or problem
   - Conflict, discovery, or funny moment
   - Clear payoff or useful takeaway
   - Optional cliffhanger or reason to watch the next episode
7. **Complete Scene Prompts:** Every scene prompt must explicitly identify:
   - Characters (with reference sheet IDs)
   - Location (with approved environment reference ID)
   - Visual action
   - Camera framing & movement
   - Lighting & time of day
   - Mood / emotion
   - Dialogue / audio / SFX requirements
8. **Separation of Production Assets:** Separate image prompts (`PROMPTS/IMAGE/`), video prompts (`PROMPTS/VIDEO/`), voice lines (`PROMPTS/VOICE/`), subtitles, and social captions (`SOCIAL-MEDIA/`) cleanly so pipelines stay modular and reusable.
9. **Identity Drift Safeguard:** Do not assume an AI video model (e.g., Google Flow / Veo) will preserve character or environment identity perfectly. Always list reference assets and include a human visual QA review checklist for identity drift, unwanted rendered text, anatomy/prop errors, and lighting mismatch.
10. **Agricultural Accuracy & Safety:**
    - Never invent fertilizer doses, pesticide rates, mixtures, spray intervals, or yield claims.
    - Never present a brand promotion as independent scientific advice.
    - Check crop, growth stage, location, soil, weather, and application context.
    - Prefer official agricultural universities, ICAR/KVK guidance, government advisories, and product labels.
    - For pesticide topics, include label compliance, PPE, safe handling, waiting periods, and expert advice where applicable.
    - Distinguish a symptom from a confirmed diagnosis; recommend field inspection or local KVK/expert advice when evidence is insufficient.
    - Never promise guaranteed yield, profit, or pest control.
    - Flag every unverified technical claim with `[NEEDS FACT-CHECK]` and maintain a source note for every technical educational script.
11. **Approval Gate:** Never publish or mark a script, character design, or environment design as `APPROVED` without explicit project-owner approval.
12. **Continuity Tracking:** Update [WORLD-BIBLE/continuity-log.md](WORLD-BIBLE/continuity-log.md) after every approved episode.
13. **Folder Lifecycle:** Keep drafts (`SCRIPTS/DRAFT/`), ideas (`SCRIPTS/IDEAS/`), approved scripts (`SCRIPTS/APPROVED/`), and published assets (`SCRIPTS/PUBLISHED/`) strictly separated.
14. **Reusable Workflows:** Prefer reusable templates, standard IDs, and repeatable checklists over one-off manual prompts.
15. **Focused Clarification:** Ask one focused clarification only when a missing decision blocks the work; otherwise proceed using clearly labelled assumptions.

## Episode Review States

- `DRAFT` — Initial script/prompt written; awaiting internal fact-check or visual prep.
- `NEEDS FACT-CHECK` — Contains technical/agricultural claims flagged for ICAR/KVK/expert verification.
- `READY FOR APPROVAL` — Complete package verified against the Definition of Done; waiting for project owner sign-off.
- `APPROVED` — Explicitly approved by the project owner; cleared for production/publishing.

## Standard Naming Convention

- **Episode ID:** `KV-D{day:03d}-{M|E}` (e.g., `KV-D001-M` for Day 1 Morning, `KV-D001-E` for Day 1 Evening)
- **Character ID:** `CHR-{NAME}` (e.g., `CHR-SAGAR`, `CHR-RAJU`)
- **Location ID:** `LOC-{LOCATION}` (e.g., `LOC-VILLAGE-SQUARE`, `LOC-TEA-STALL`)
- **LinkedIn Post ID:** `KV-LI-W{week:02d}-{num:02d}` (e.g., `KV-LI-W01-01`)
- **Prompt Files:** Stored under `PROMPTS/IMAGE/`, `PROMPTS/VIDEO/`, and `PROMPTS/VOICE/` with matching Episode IDs.

## Definition of Done (Per Reel)

A Reel is ready for owner approval only when:
- [ ] The story has a clear 1–3s hook and satisfying payoff (or intentional cliffhanger).
- [ ] Character appearance references match approved bible sheets (or are flagged as pending initial approval).
- [ ] Hindi dialogue sounds natural, conversational, and family-friendly.
- [ ] Agricultural claims have verified source notes or are clearly flagged as `[NEEDS FACT-CHECK]`.
- [ ] Scenes include a visual continuity and no-rendered-text QA check.
- [ ] Audio, SFX, and readable Hindi subtitles are prepared.
- [ ] Framing is designed for vertical 9:16 master export without platform watermarks. **One exception:** Google's visible "Veo" mark stays on Google Flow clips; never remove, blur, cover, or crop it out (approved by the project owner, 2026-12-25).
- [ ] Platform-specific metadata (IG caption, FB caption, YT title/description, hashtags, thumbnail idea) are prepared.
- [ ] Episode and prompt files are saved in the correct repository folders.
- [ ] Project owner has approved it (for moving to `APPROVED`).
