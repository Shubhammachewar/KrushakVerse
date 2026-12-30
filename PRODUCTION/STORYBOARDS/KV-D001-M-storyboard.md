# Production Storyboard — `KV-D001-M` (Day 1 Morning)

> **Title:** Welcome to Krushak Village (*कृषक विलेज में आपका स्वागत है!*)  
> **Slot:** Day 1 Morning (`8–10 AM IST` test) · **Runtime:** `~48s` · **Aspect:** `9:16` (`1080×1920`, clean master)  
> **Script:** [SCRIPTS/APPROVED/KV-D001-M.md](../../SCRIPTS/APPROVED/KV-D001-M.md) (`APPROVED`)  
> **Subtitles:** [PRODUCTION/VOICEOVERS/KV-D001-M/KV-D001-M.srt](../VOICEOVERS/KV-D001-M/KV-D001-M.srt)  
> **Lighting Lock:** `LIGHT-MORNING` (`6:30–9:30 AM`, low **East** honey-gold sun `4200–4800K`, long shadows stretching West) · `WX-CLEAR`  
> **Audio Status:** Pending `SARVAM_API_KEY` (`6` dialogue lines via [generate_episode.py](../VOICEOVERS/generate_episode.py))  
> **Video Status:** `APPROVED` by the project owner on 2026-12-27 — `PRODUCTION/EDITED-VIDEOS/KV-D001-M-veo-draft-v3.mp4` (37.2 s). Not published.  
> **Keyframe Status:** **`9/9 KEYFRAMES GENERATED`** (saved in `PRODUCTION/STORYBOARDS/KV-D001-M/s1a-keyframe.jpg` → `s4b-keyframe.jpg`)

---

## Global R3D Style Suffix (Append to Every Keyframe Prompt)

```text
Style: realistic cinematic 3D animated Indian village drama film aesthetic (mature high-craft CG / Unreal Engine 5 quality — NOT big-eyed cartoon, NOT raw photograph), true adult ~7-head human proportions, natural-sized expressive eyes, subtle skin texture and hair strands, warm golden natural lighting, rich tactile woven fabric and foliage textures, shallow depth of field, vibrant yet authentic rural Indian color palette, vertical 9:16 composition, family-friendly dignified tone, NO text, NO letters, NO logos, NO watermarks, NO speech bubbles.
```

---

## Shot-by-Shot Production Breakdown (8 Clips · `4–6s` Each for Zero Veo Drift)

> Splitting Scene 2 into `S2a`/`S2b`/`S2c` eliminates 3-character face bleed and matches [flow-veo-environment-workflow.md](../flow-veo-environment-workflow.md) (`max 2–3 chars/frame`, `4–6s` I2V clips).

### Shot `S1a` (`00:00–00:05`, `5s`) — Cold-Open Hook: Banyan Sunrise
- **Location / Cam:** `LOC-VILLAGE-SQUARE` · `Cam A` (`35mm`) · `LIGHT-MORNING` (East sun through canopy)
- **Attach Refs:**
  - Image 1 (Set): `ENVIRONMENT-LIBRARY/VILLAGE-SQUARE/master-morning.jpg`
  - Image 2 (Char): `CHARACTER-LIBRARY/SUPPORTING-CAST/chacha-ji-master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-M/s1a-keyframe.jpg`
- **Nano Banana Prompt:**
  > Medium vertical 9:16 shot inside the exact village square from Image 1 at golden sunrise from the East. Place Chacha Ji from Image 2 (late 60s, cream folded cotton turban, bushy white mustache, warm cream kurta, light-grey dhoti, muted maroon shawl over shoulders, worn leather sandals) seated gracefully on the circular sandstone *chabutra* under the giant sunlit banyan tree, carved wooden walking stick resting beside his knee, smiling warmly straight toward camera with one playful raised brow. Dappled East sunlight across the ochre dirt ground, Panchayat flat-lintel teak veranda softly out of focus behind. Keep bottom 18% quiet earth/shadow for Hindi subtitles. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Slow smooth 35mm push-in toward Chacha Ji smiling warmly, subtle gentle tap of his wooden stick on sandstone, natural blink, soft East morning breeze swaying banyan leaves and dappled light. Mute generated speech artifacts.
- **Audio / SFX:**
  - **Line 1a (`s01-l01-chacha-ji.wav`, `ashutosh_hi_conversational`):** `"सुनो रे… ये सिर्फ़ खेत नहीं, पूरा एक गांव है!"` *(0:00–0:03 hook)*
  - **SFX:** Crisp morning birds, distant rooster, gentle wood-on-stone *tap*, flute-dholak theme fade-in.

### Shot `S1b` (`00:05–00:10`, `5s`) — Chabutra Warm Smile
- **Location / Cam:** `LOC-VILLAGE-SQUARE` · `Cam C` (`85mm` close-up) · `LIGHT-MORNING`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/VILLAGE-SQUARE/master-morning.jpg` · Image 2: `CHARACTER-LIBRARY/SUPPORTING-CAST/chacha-ji-master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-M/s1b-keyframe.jpg`
- **Nano Banana Prompt:**
  > Tight 85mm vertical 9:16 portrait of Chacha Ji from Image 2 on the sandstone *chabutra* of Image 1, adjusting his cream cotton turban slightly with a warm mischievous grandfather smile, silver hair peeking cleanly, dappled sunrise glow on his maroon shawl, softly blurred sunlit banyan roots and Panchayat roof behind. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Gentle warm breathing motion, natural chuckle crinkling his eyes, tiny welcoming tilt of head toward the tea stall lane off-right.
- **Audio / SFX:**
  - **Line 1b (continuation of `s01-l01-chacha-ji.wav`):** `"और इस गांव की सुबह शुरू होती है… गरमा-गरम चाय से!"`
  - **SFX:** Subtle tea-kettle hiss L-cut starting at `0:08.5` to bridge cleanly into Scene 2.

### Shot `S2a` (`00:10–00:14`, `4s`) — Tea Stall: Raju Boasts
- **Location / Cam:** `LOC-TEA-STALL` · `Cam A` (`50mm`) · `LIGHT-MORNING`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/TEA-STALL/master-morning.jpg` · Image 2: `CHARACTER-LIBRARY/RAJU/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-M/s2a-keyframe.jpg`
- **Nano Banana Prompt:**
  > Eye-level 50mm vertical 9:16 mid-shot at the exact village tea stall from Image 1 (muted teal counter, corrugated tin roof, steaming brass kettle, unlit bulb, wire rack of glass cups). Raju from Image 2 (early-to-mid 20s, clean-shaven, unruly wavy black hair, mustard-yellow short-sleeve cotton shirt, red-and-white checkered gamcha loosely looped around neck, indigo jeans) sits excitedly on the front wooden bench holding a small steaming glass cutting-chai cup, gesturing eagerly with his free hand and grinning wide. Warm rising morning steam catching low East sunbeams. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`4s`):**
  > Subtle lively hand gesture from Raju spilling one tiny harmless drop of tea onto dirt, bright grin, gentle rising tea steam catching morning sunlight.
- **Audio / SFX:**
  - **Line 2 (`s02-l02-raju.wav`, `rehan_hi_social`):** `"आज मेरा नया आइडिया पूरे गांव को हिला देगा!"`
  - **SFX:** Boiling kettle hiss, soft glass *clink*, upbeat playful tabla groove enters.

### Shot `S2b` (`00:14–00:18`, `4s`) — Tea Stall: Ganesh Rushes In
- **Location / Cam:** `LOC-TEA-STALL` · `Cam E` (`35mm` East lane approach) · `LIGHT-MORNING`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/TEA-STALL/master-morning.jpg` · Image 2: `CHARACTER-LIBRARY/GANESH/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-M/s2b-keyframe.jpg`
- **Nano Banana Prompt:**
  > Dynamic 50mm vertical 9:16 shot at the edge of the tea stall from Image 1 looking down the morning lane. Ganesh from Image 2 (late 20s, short cropped black hair, neat light beard, terracotta-orange short cotton kurta with rolled sleeves, olive-brown cuffed trousers, white cotton towel over right shoulder, dark-brown sandals) jogs hurriedly to a stop clutching a woven bamboo basket piled high with fresh red tomatoes, purple brinjals, and leafy greens, panting playfully with wide urgent eyes and a cheerful grin. Zero text anywhere. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`4s`):**
  > Quick smooth 3-step arrival jog to a playful stop holding bamboo basket securely (verify 5-finger grip!), slight panting chest heave, towel shifting lightly.
- **Audio / SFX:**
  - **Line 3 (`s02-l03-ganesh.wav`, `sunny_hi_reels`):** `"पहले मेरा टोकरा बचाओ, मंडी निकल रही है!"`
  - **SFX:** Brisk footsteps on packed ochre earth, light woven basket rustle.

### Shot `S2c` (`00:18–00:22`, `4s`) — Tea Stall: Laxman's Dry Smirk
- **Location / Cam:** `LOC-TEA-STALL` · `Cam B` (`50mm` bench angle) · `LIGHT-MORNING`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/TEA-STALL/master-morning.jpg` · Image 2: `CHARACTER-LIBRARY/LAXMAN/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-M/s2c-keyframe.jpg`
- **Nano Banana Prompt:**
  > Crisp 50mm vertical 9:16 mid-shot beside the teal tea stall counter from Image 1. Laxman from Image 2 (mid-to-late 30s, neat side-parted dark hair, groomed curved mustache, crisp crimson-maroon half-sleeve collared cotton shirt, khaki trousers with brown belt, silver analog wristwatch, tan sandals) stands calmly leaning slightly, smiling dryly with a knowing twinkle while lightly tapping his silver wristwatch; plain dark unmarked pocket ledger tucked in his free hand. Morning East light illuminating rising steam behind him. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`4s`):**
  > Calm subtle head-shake with dry amused smirk, crisp single tap on wristwatch face, natural blink, drifting steam softly behind.
- **Audio / SFX:**
  - **Line 4 (`s02-l04-laxman.wav`, `shubh_hi_customer`):** `"भाव से पहले क्वालिटी बोलती है भाई—और टाइम भी!"`
  - **SFX:** Subtle rhythmic woodblock tick + soft brass bell J-cut at `0:21.5`.

### Shot `S3a` (`00:22–00:28`, `6s`) — Panchayat Veranda Establish
- **Location / Cam:** `LOC-SARPANCH-OFFICE` · `Cam A` (`35mm` low veranda) · `LIGHT-MORNING`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/SARPANCH-OFFICE/master-morning.jpg` · Image 2: `CHARACTER-LIBRARY/SUPPORTING-CAST/sarpanch-ji-master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-M/s3a-keyframe.jpg`
- **Nano Banana Prompt:**
  > Slight low-angle 35mm vertical 9:16 shot of the exact Panchayat veranda from Image 1 (cream lime-washed brick walls, dark-teak flat-lintel pillared veranda, wooden railing slats, terracotta sloping roof, blank green wooden notice board completely empty with ZERO writing). Sarpanch Ji from Image 2 (early 50s, neat salt-and-pepper hair, dignified mustache, crisp off-white cotton kurta-pajama, deep navy-blue sleeveless Nehru jacket, warm saffron pocket square, dark brown leather sandals) stands warmly at the top of the veranda steps raising one calm welcoming hand; plain wooden folder resting on the green-cloth desk behind. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`6s`):**
  > Gentle subtle tilt-up from terracotta potted steps toward Sarpanch Ji calmly raising his right hand with reassuring dignified smile, gentle breeze moving potted leaves.
- **Audio / SFX:**
  - **Line 5a (`s03-l05-sarpanch.wav`, `ratan_hi_documentary`):** `"शांति… शांति!"`
  - **SFX:** Soft brass handbell chime (*ting-ting!*), light warm village murmur.

### Shot `S3b` (`00:28–00:34`, `6s`) — Sarpanch Warm Welcome Close
- **Location / Cam:** `LOC-SARPANCH-OFFICE` · `Cam B` (`50mm` porch desk mid) · `LIGHT-MORNING`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/SARPANCH-OFFICE/master-morning.jpg` · Image 2: `CHARACTER-LIBRARY/SUPPORTING-CAST/sarpanch-ji-master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-M/s3b-keyframe.jpg`
- **Nano Banana Prompt:**
  > Warm 50mm vertical 9:16 mid-shot of Sarpanch Ji from Image 2 standing beside the porch wooden desk draped in green cloth on the exact dark-teak flat-lintel veranda of Image 1, smiling with genuine village-elder warmth, small brass handbell resting untouched on the desk next to a plain brown unmarked folder, blank matte green wall board completely empty behind. Clean low-East sunlit shadows across the cream pillar. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`6s`):**
  > Warm measured welcoming nod, natural blinking, calm open-palm gesture while speaking gently, subtle morning leaf shadows shifting.
- **Audio / SFX:**
  - **Line 5b (continuation of `s03-l05-sarpanch.wav`):** `"सबकी कहानी यहीं मिलेगी—हंसी भी, झगड़ा भी, और काम की खेती भी!"`
  - **SFX:** Soft warm flute phrase building gently toward the paddy reveal.

### Shot `S4` (`00:34–00:48`, cut as `S4a` `6s` + `S4b` `6–8s`) — Sagar's Paddy Reveal & Tagline
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam A` (`35mm` bund) → `Cam C` (`85mm` portrait) · `LIGHT-MORNING`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` · Image 2: `CHARACTER-LIBRARY/SAGAR/master-ref.jpg`
- **Target Keyframe `S4a`:** `PRODUCTION/STORYBOARDS/KV-D001-M/s4a-keyframe.jpg`
  > Vertical 9:16 50mm hero shot on the exact raised compacted earthen bund from Image 1 surrounded by gleaming emerald-green young paddy plots in shallow reflective water, distant brick pump shed and bamboo windbreak behind. Sagar from Image 2 (early 30s, neat short wavy black hair, light trimmed mustache/stubble, rolled-sleeve light olive-emerald woven cotton shirt, cuffed dark slate-grey trousers, cream-white fringed cotton gamcha with thin dark forest-green border draped over **left shoulder**, sturdy brown two-strap leather slide sandals) stands calmly smiling toward camera, hands gently folded in respectful namaste welcome. Sunrise East rim light glistening on paddy dew and gamcha edge. *[Append Global R3D Style Suffix]*
- **Target Keyframe `S4b`:** `PRODUCTION/STORYBOARDS/KV-D001-M/s4b-keyframe.jpg` *(optional slow pull-back or reuse `S4a` with gentle slow zoom-out)*
  > Wider 35mm vertical 9:16 pull-back on the exact bund from Image 1 framing Sagar relaxed with arms softly down and serene proud smile, glowing terraced rice plots extending into warm morning mist toward the distant irrigation canal, generous uncluttered bottom 18% water/bund edge for title & CTA graphic added in editor. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`S4a` `6s` / `S4b` `6s`):**
  > Gentle golden morning breeze rippling emerald paddy shoots, shallow water shimmering, slight flutter on Sagar's left-shoulder cream gamcha, warm unhurried smile & soft respectful namaste nod. Slow serene pull-back in `S4b`.
- **Audio / SFX:**
  - **Line 6 (`s04-l06-sagar.wav`, `amit_hi_conversational`):** `"मैं हूं सागर—और ये है हमारा कृषक विलेज। खेती की बातें, गांव वालों के साथ! आज शाम मिलते हैं मेरे धान के खेत में!"`
  - **SFX:** Soft rustling paddy wind, gentle uplifting flute + dholak signature outro swell.

---

## Editing, Subtitles & Platform Pack Checklist
- **Editor Overlay (DO NOT bake into AI frames!):**
  - Top title badge (brief `0:00–0:03`): `कृषक विलेज` *(optional subtle)*
  - Bottom `18%` safe-zone Devanagari subtitles from [KV-D001-M.srt](../VOICEOVERS/KV-D001-M/KV-D001-M.srt)
  - Outro card (`0:44–0:48`): `कृषक विलेज — Follow करें ताकि कल की कहानी न छूटे!` + teaser `आज शाम: मिलिए सागर से`
- **Music Mix:** Warm acoustic flute + subtle dholak ducked `-16 to -20 dB` under dialogue; clean dry WAV voice tracks (`48kHz`).
- **Master Export:** `PRODUCTION/EDITED-VIDEOS/KV-D001-M-master-9x16.mp4` (`1080×1920`, H.264, clean watermark-free master).
- **IG/FB/YT Metadata & Thumbnail Idea:** Ready inside [SCRIPTS/APPROVED/KV-D001-M.md](../../SCRIPTS/APPROVED/KV-D001-M.md).

## Mandatory Human Visual QA Gate
- [ ] Every face, mustache/clean-shaven state, and outfit matches `CHARACTER-LIBRARY/*/master-ref.jpg`.
- [ ] Sagar's green-border cream gamcha stays strictly on his **left shoulder**; Ganesh's white towel on his **right shoulder**; Raju is **clean-shaven** with red-white checkered gamcha.
- [ ] Panchayat veranda shows **dark-teak flat-lintel pillars** (zero arches!) and **completely blank** green notice board.
- [ ] Sunlight originates consistently from the **East** across all 8 clips.
- [ ] Natural 5-finger hands (especially Raju's chai cup, Ganesh's bamboo basket, Laxman's watch tap, Sagar's namaste).
- [ ] Zero rendered Hindi/English text, logos, watermarks, or speech bubbles in AI frames.
- [ ] Safe zone check: faces & hero props inside central `60–70%` vertical band.
