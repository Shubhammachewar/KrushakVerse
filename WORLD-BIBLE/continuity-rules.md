# Continuity Rules — Permanent World Laws (Krushak Village)

> **Status:** `DRAFT — AWAITING OWNER APPROVAL`  
> **Mandate:** Krushak Village is **one permanent animated world**, never a stack of unrelated AI-generated backgrounds. Every writer, prompt engineer, and editor must obey these rules.

---

## 1. The 8 Non-Negotiable World Continuity Laws

1. **Approved Environment Reference First:** Every scene must attach an approved plate from [ENVIRONMENT-LIBRARY/](../ENVIRONMENT-LIBRARY/). Never generate a "random Indian village road" or "generic green farm" without a `LOC-*` ID.
2. **Preserve Road & Building Layout:** Roads, lanes, Panchayat veranda orientation, Tea Stall corner, Pond *ghat*, and Farm School placement must match [village-master-plan.md](village-master-plan.md) and [village-geography.md](village-geography.md).
3. **Preserve Background Landmarks:** Always verify the North/East/South/West sightline matrix—for example, looking North across `LOC-VILLAGE-SQUARE` **always** shows the cream lime-washed Panchayat behind the Banyan tree; looking West from `LOC-TEA-STALL` **always** shows the Banyan *chabutra*.
4. **No Silent Building Changes:** Never add, move, paint over, or demolish major buildings, walls, wells, or hero trees without an explicit owner-approved entry in [continuity-log.md](continuity-log.md).
5. **Preserve Approved Character Appearance & Voices:** Never redesign approved `R3D` faces, builds, hair, mustaches, clothing palettes, footwear, or locked Sarvam AI `bulbul:v4-flash` voices.
6. **Same Animation Style Everywhere:** Every frame follows [visual-style.md](visual-style.md) (**Realistic Cinematic 3D** — no sudden jumps into 2D anime, Pixar big-eye cartoon, or raw live-action stock footage).
7. **Compass-Locked Lighting & Weather:** Within one episode, keep sun side (`LIGHT-MORNING` East / `LIGHT-GOLDEN` West) and weather (`WX-*`) completely consistent across consecutive cuts.
8. **Zero Baked-In AI Text:** Chalkboards, Panchayat notice boards, notebooks, slates, bags, tarps, and shirts stay **100% blank** in raw generated images and videos. Add crisp Hindi typography only during editing.

---

## 2. Change-Control Process

If a future storyline *requires* a permanent world change (e.g., installing a new drip-irrigation line at Ganesh's farm, repainting a wall for a festival, adding Mohan's soybean plot):
1. Propose the change as `PROPOSED` in [continuity-log.md](continuity-log.md).
2. Wait for explicit **project owner approval**.
3. Update the master reference image **and** record the episode where the upgrade becomes visible (keep older pre-upgrade episodes untouched!).

---

## 3. Mandatory Pre-Assembly Visual QA Gate

Before combining generated clips into a `9:16` master Reel, verify every box:
- [ ] **World Layout:** Road widths, wall colors, roof tiles, and landmark positions match the approved plate.
- [ ] **Lighting Match:** Key sunlight side matches `LIGHT-*` preset for the episode's time of day.
- [ ] **Character Lock:** Face, age, mustache/beard, clothing colors, gamcha drape, and footwear match approved `R3D` master ref.
- [ ] **Style Cohesion:** Realistic Cinematic 3D (zero cartoon/photo style jumps).
- [ ] **Anatomy & Props:** Natural 5-finger hands, solid ground shadows, no floating baskets/kettles/tools.
- [ ] **Clean Surfaces:** Zero garbled AI letters on boards, jars, notebooks, shirts, or vehicles.
- [ ] **Safe Zone:** Faces & key crop details sit cleanly inside central 60–70% vertical frame; bottom 18% clear for Hindi subtitles.
