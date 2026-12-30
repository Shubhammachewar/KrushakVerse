# PROJECT-PLAN.md — Krushak Village 90-Day Roadmap & Production Pipeline

> **Tagline:** खेती की बातें, गांव वालों के साथ!  
> **Status:** `DRAFT` — Pending project owner review

---

## 1. Strategic Objective

Build **Krushak Village** into a recognizable, recurring 3D animated Indian village series distributing 2 clean 9:16 short videos daily across Instagram Reels, Facebook Reels, and YouTube Shorts, plus 3 professional LinkedIn posts per week.

- **Initial Target:** Work toward 10,000 followers within 3–6 months *(ambition, not a guarantee)*.
- **Single Brand Rule:** Do NOT create separate crop accounts. Keep one unified Krushak Village identity.

---

## 2. Phased 90-Day Rollout Plan

### Phase 1: Days 1–15 — Establish the Village
- Approve visual style, character reference sheets (starting with Sagar, Raju, Ganesh, Laxman, Chacha Ji, Sarpanch Ji), and core environment references (Village Square, Tea Stall, Paddy/Maize/Vegetable/Watermelon fields, Sarpanch Office).
- Establish natural Hindi voice profiles for recurring cast.
- Test comedy, character introductions, and practical education formats.
- Begin consistent daily publishing (Morning 8–10 AM, Evening 6–8 PM testing windows).

### Phase 2: Days 16–30 — Build Recurring Stories
- Introduce Mohan (Soybean), Harpal (Wheat), Balwant (Cotton), and Dr. Sharma / Master Ji into recurring story arcs.
- Develop friendships, playful rivalries, and running jokes anchored at the Tea Stall and Village Square.
- A/B test opening hooks (1–3s) and story endings (payoff vs. cliffhanger).
- Launch reply-to-comment story videos.

### Phase 3: Days 31–60 — Expand the Universe
- Gradually introduce approved future crop characters (Week 5 working proposals: Ramesh, Vijay, Ganpat, Deepak, Kailash, Mahesh — only after owner approval).
- Produce seasonal crop, soil science, crop-protection safety, and market/business arcs.
- Standardize winning mini-series formats.
- Collaborate with credible agricultural experts / KVK resources where possible.

### Phase 4: Days 61–90 — Strengthen What Works
- Double down on top-performing characters, formats, and hooks identified in weekly analytics.
- Produce multi-part story arcs and community festival/special episodes.
- Turn real viewer questions into episode storylines.
- Conduct full 90-day retrospective (retention, shares, saves, follows, returning viewers) and plan Season 2.

---

## 3. Repeatable Production Workflow

```text
[1] Planning & Writing (Antigravity / Claude)
      │  Read World Bible + Character Profiles + Crop Knowledge
      │  Draft script (9:16, 30–60s, 3–5 scenes) + flag agri claims
      ▼
[2] Agricultural Fact-Check & Human Script Review
      │  Verify technical claims against ICAR/KVK/univ sources
      │  Owner approves script → move from SCRIPTS/DRAFT/ to SCRIPTS/APPROVED/
      ▼
[3] Character & Environment Images (Nano Banana / Gemini)
      │  Use approved master references + location references
      │  Check clothing, face, proportions, style, NO rendered text
      │  Save approved frames to CHARACTER-LIBRARY/ or ENVIRONMENT-LIBRARY/
      ▼
[4] Scene Animation (Google Flow / Veo)
      │  Generate 3–5 short scenes separately using reference assets
      │  Human QA check for identity drift, anatomy, props, lighting
      │  Save clips to PRODUCTION/SCENES/
      ▼
[5] Voice, Sound & Editing
      │  Record/generate Hindi dialogue using locked voice profiles
      │  Add readable Hindi subtitles, SFX, warm rural BGM
      │  Keep intro/outro light so the 1–3s hook stays sharp
      │  Export clean 9:16 master (no platform watermarks) → PRODUCTION/EDITED-VIDEOS/
      ▼
[6] Multi-Platform Publishing & Logging
      │  Publish master to IG Reels, FB Reels, YT Shorts with tailored metadata
      │  Publish 3 weekly LinkedIn posts with professional agri-business framing
      │  Update publishing log & WORLD-BIBLE/continuity-log.md
      ▼
[7] Sunday Analytics Review
         Track views, watch time, retention, shares, saves, comments,
         followers/video, returning viewers, best character/format/hook
```

---

## 4. Pre-Scaling Approval Gates

Before generating bulk video assets beyond the pilot week:
1. **Owner signs off on [WORLD-BIBLE/visual-style.md](WORLD-BIBLE/visual-style.md)** (lighting, color palette, 3D realism level).
2. **Owner approves master turnaround sheets** (front, side, 3/4, full-body, expression sheet) for Week 1 cast: Sagar, Raju, Ganesh, Laxman, Chacha Ji, Sarpanch Ji.
3. **Owner approves master environment shots** for Week 1 locations: Village Square, Tea Stall, Sarpanch Office, Sagar's Paddy Field, Raju's Maize Field, Ganesh's Vegetable Farm, Laxman's Watermelon Field.
4. **Owner confirms Hindi voice profiles** (TTS/voice actor pitch, pace, accent, catchphrases).
5. **Owner approves Week 1 scripts & fact-checks** inside [SCRIPTS/DRAFT/](SCRIPTS/DRAFT/).

---

## 5. Risk Register & Mitigations

| Risk | Mitigation |
|---|---|
| Character identity drift across Veo/Flow scenes | Always attach approved master refs; short scenes; mandatory human QA checklist before assembly |
| Inaccurate or unsafe farming advice | Zero invented doses/rates; mandatory `[NEEDS FACT-CHECK]` tag; cite ICAR/KVK/univ sources |
| Looking like generic AI stock tips | Anchor every Reel in character relationships, village comedy, and permanent geography |
| Unwanted garbled text in AI renders | Explicitly forbid in-frame text in image/video prompts; overlay Hindi text/subtitles in editor |
| Scope creep / burnout (14 Reels/week) | Batch scripts weekly, reuse approved locations, keep backlog trackable in CSV/Markdown |
| Unapproved future character names drifting into canon | Keep Week 5+ names strictly marked `PROPOSED` until owner confirms |
