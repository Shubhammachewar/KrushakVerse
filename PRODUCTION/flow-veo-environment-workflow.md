# Production Workflow — Using Krushak Village Environments in Google Flow / Veo

> **Goal:** Turn permanent approved environment plates + approved `R3D` character sheets into consistent `9:16` animated Hindi Reels with **minimal identity drift, geography drift, or visual glitches**.

---

## Phase 1: Lock Master Plates (One-Time Setup)
1. Approve [village-master-plan.md](../WORLD-BIBLE/village-master-plan.md) & [krushak-village-master-prompts.md](../PROMPTS/IMAGE/krushak-village-master-prompts.md).
2. Generate **`LOC-AERIAL-OVERVIEW/master-aerial.jpg`** first in Nano Banana / Gemini (`16:9`). Approve layout.
3. Generate **individual `9:16` location master plates (#2–#12)** attaching `master-aerial.jpg` as style/architecture anchor (and matching `LIGHT-MORNING` East / `LIGHT-GOLDEN` West).
4. Save approved plates strictly inside `ENVIRONMENT-LIBRARY/{LOC}/` and log approvals in [continuity-log.md](../WORLD-BIBLE/continuity-log.md).

---

## Phase 2: Per-Episode Keyframe Preparation (Nano Banana / Gemini)
Before opening Google Flow / Veo, **compose static scene keyframes first** (much more reliable than asking a video model to invent framing + character + village simultaneously!):
1. Pick the exact script (`SCRIPTS/APPROVED/KV-Dxxx-X.md`).
2. For each of the 3–5 scenes, choose the exact **Location + Camera ID** from [camera-library.md](../WORLD-BIBLE/camera-library.md) (e.g., `LOC-TEA-STALL` · `Cam B Medium`).
3. Pass into Nano Banana / Gemini:
   - **Image 1:** Approved location plate (`master-morning.jpg` or `cam-b-medium.jpg`)
   - **Image 2+:** Approved character master portrait(s) from `CHARACTER-LIBRARY/{NAME}/master-ref.jpg` *(max 2–3 characters per frame to stop face bleed!)*
   - **Prompt:** Scene action + expression + exact clothing lock + compass lighting + `NO text, NO logos, NO watermarks`.
4. Visually inspect every keyframe **before** animating (fix wrong gamcha side, hand fingers, or background Panchayat drift at the cheap image stage!).

---

## Phase 3: Scene Animation in Google Flow / Veo
1. **Use Image-to-Video (`I2V`)** with the approved scene keyframe as the **start frame** (never text-to-video alone for recurring cast/sets!).
2. **Keep clips short (`4–6 seconds` per shot):** Shorter motion = far less face/background warping. Cut back and forth in the editor for 10–14s dialogue beats.
3. **One crisp action + one subtle camera move per clip:**
   - Good: *"Slow gentle push-in; Sagar smiles calmly, gently parts one paddy leaf, warm morning breeze ripples water behind."*
   - Bad: *"Sagar runs across field, climbs a tractor, argues with 5 people, camera orbits 360° while sunset turns to night."*
4. **Preserve geography:** Never prompt camera swings that force Veo to invent buildings behind the camera unless you generated a reverse plate (`Cam D`)!
5. **Group Scenes Trick:** For 4–5 character tea-stall/square scenes, use **1 brief wide establishing shot (`3–4s`)** + crisp **single/two-character reaction shots** for dialogue!
6. **Zero Audio Reliance Inside Veo:** Mute generated gibberish/ambient artifacts from Veo when assembling; layer clean locked **Sarvam AI `bulbul:v4-flash` Hindi WAVs** (`PRODUCTION/VOICEOVERS/`) + real rural SFX + soft acoustic flute/dholak BGM in editing.

---

## Phase 4: Human Visual QA & Assembly
Check every downloaded clip saved to `PRODUCTION/SCENES/KV-Dxxx-X/` against [continuity-rules.md](../WORLD-BIBLE/continuity-rules.md):
- [ ] Face, mustache, age, clothing & footwear match approved `R3D` sheet.
- [ ] Architecture, road curb, roof color, and landmark sightlines match approved `LOC-*` plate.
- [ ] Sunlight side matches episode time (`LIGHT-MORNING` East / `LIGHT-GOLDEN` West).
- [ ] Natural 5-finger hands; no warping baskets, sticks, kettles, or floating props.
- [ ] Zero baked-in AI text on boards, notebooks, slates, tarps, or shirts.
- [ ] Assemble in editor (`1080×1920`, `9:16`), add crisp Devanagari subtitles in bottom safe zone, gentle color-match clips for uniform warm tone, export clean watermark-free master to `PRODUCTION/EDITED-VIDEOS/`.

---

## Phase 5: Reuse & Scale
- Keep approved **reverse angles (`Cam B–E`)** inside each `ENVIRONMENT-LIBRARY/{LOC}/` folder as you create them.
- By Episode 15, you will pull 80%+ of shots straight from your locked Krushak Village plate library—cutting generation time dramatically while making every viewer feel like they truly *live* in Krushak Village!
