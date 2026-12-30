# Production Storyboard — `KV-D001-E` (Day 1 Evening)

> **Title:** Meet Sagar, the Rice Farmer (*मिलिए सागर से — धान किसान*)  
> **Slot:** Day 1 Evening (`6–8 PM IST` test) · **Runtime:** `~46s` · **Aspect:** `9:16` (`1080×1920`, clean master)  
> **Script:** [SCRIPTS/APPROVED/KV-D001-E.md](../../SCRIPTS/APPROVED/KV-D001-E.md) (`APPROVED` · ICAR/NCIPM Fact-Check `VERIFIED`)  
> **Subtitles:** [PRODUCTION/VOICEOVERS/KV-D001-E/KV-D001-E.srt](../VOICEOVERS/KV-D001-E/KV-D001-E.srt)  
> **Lighting Lock:** `LIGHT-GOLDEN` (`4:30–6:15 PM`, low **West** amber-peach sun `3400–4000K`, long warm shadows stretching East) · `WX-CLEAR`  
> **Plate Note:** Relight `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` to **golden-hour West sunlight** across all 8 shots (keep exact terraced bunds, pump shed, bamboo windbreak & stone canal!).  
> **Audio Status:** `GENERATED (6/6 .wav)` via Sarvam AI `bulbul:v4-flash` ([manifest.json](../VOICEOVERS/KV-D001-E/manifest.json))  
> **Keyframe Status:** `GENERATED (8/8 .jpg)` in `PRODUCTION/STORYBOARDS/KV-D001-E/` (2026-12-25) — golden-hour sky glow consistent on right side across all 8 frames; `s3a` regenerated with Raju's tan canvas lace-up sneakers and Sagar's brown two-strap sandals verified.  
> **Video Status:** `APPROVED` by the project owner on 2026-12-27 — second draft `PRODUCTION/EDITED-VIDEOS/KV-D001-E-veo-draft-v2.mp4` (2026-12-25). Known flaws are listed in [day-01-flow-veo-setup.md](../day-01-flow-veo-setup.md).

---

## Global R3D Style Suffix (Append to Every Keyframe Prompt)

```text
Style: realistic cinematic 3D animated Indian village drama film aesthetic (mature high-craft CG / Unreal Engine 5 quality — NOT big-eyed cartoon, NOT raw photograph), true adult ~7-head human proportions, natural-sized expressive eyes, subtle skin texture and hair strands, warm golden natural lighting, rich tactile woven fabric and foliage textures, shallow depth of field, vibrant yet authentic rural Indian color palette, vertical 9:16 composition, family-friendly dignified tone, NO text, NO letters, NO logos, NO watermarks, NO speech bubbles.
```

---

## Shot-by-Shot Production Breakdown (8 Clips · `4–6s` Each for Zero Veo Drift)

### Shot `S1a` (`00:00–00:05`, `5s`) — Cold-Open Hook: Sagar Inspects Paddy
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam C`→`Cam B` (`85mm` leaf close → rack focus) · `LIGHT-GOLDEN` (West relight)
- **Attach Refs:**
  - Image 1 (Set): `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` *(relit golden-hour West)*
  - Image 2 (Char): `CHARACTER-LIBRARY/SAGAR/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s1a-keyframe.jpg`
- **Nano Banana Prompt:**
  > Close-to-medium 85mm vertical 9:16 shot on the raised compacted earthen bund from Image 1, **relit in rich late-afternoon golden-hour sunlight streaming from the West** (amber-peach sky, warm mirror reflections on shallow paddy water). Sagar from Image 2 (early 30s, neat short wavy black hair, light trimmed mustache/stubble, rolled-sleeve light olive-emerald woven cotton shirt, cuffed dark slate-grey trousers, cream-white fringed cotton gamcha with thin dark forest-green border draped over **left shoulder**, brown two-strap leather slide sandals) kneels calmly beside glistening emerald rice shoots, gently parting two green leaves between natural fingers to examine them intently. Soft peach rim light along hair and gamcha. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Gentle rack focus from foreground emerald paddy leaf tips glistening in golden West sun to Sagar calmly examining them; delicate two-finger leaf part, subtle wind ripple across water.
- **Audio / SFX:**
  - **Line 1 (`s01-l01-sagar.wav`, `amit_hi_conversational`):** `"हर रोज़ दस मिनट खेत में घूमो… आधी परेशानी पहले ही पकड़ में आ जाएगी!"` *(0:00–0:04 hook)*
  - **SFX:** Soft water trickle, warm breezy paddy rustle.

### Shot `S1b` (`00:05–00:10`, `5s`) — Raju Jogs Up Breathless
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam E` (`35mm` bund path) · `LIGHT-GOLDEN`
- **Attach Refs:**
  - Image 1 (Set): `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` *(West golden relight)*
  - Image 2 (Char): `CHARACTER-LIBRARY/RAJU/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s1b-keyframe.jpg`
- **Nano Banana Prompt:**
  > Dynamic 50mm vertical 9:16 shot down the earthen bund of Image 1 in warm golden-hour West sunlight. Raju from Image 2 (early-to-mid 20s, clean-shaven, unruly wavy black hair, mustard-yellow short-sleeve cotton shirt, red-white checkered gamcha around neck, cuffed indigo jeans, worn tan canvas sneakers) jogs excitedly toward camera carrying a plain unmarked empty plastic bucket in one hand, waving his other hand high with wide amazed eyes and playful open grin. Terraced emerald rice plots and distant pump shed glow amber behind him. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Smooth lively 3–4 step bund jog to breathless stop, animated arm wave, gentle bounce of checkered gamcha, shimmering amber water reflection.
- **Audio / SFX:**
  - **Line 2 (`s01-l02-raju.wav`, `rehan_hi_social`):** `"अरे सागर भाई! कौन-सी जादुई दवाई डालते हो? खेत इतना हरा क्यों है?"`
  - **SFX:** Hurried footsteps on compacted dirt bund, light plastic bucket sway.

### Shot `S2a` (`00:10–00:17`, `7s` → trim/split `5–6s`) — Walking the Bund (Two-Shot)
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam D` (`50mm` bund two-shot) · `LIGHT-GOLDEN`
- **Attach Refs:**
  - Image 1 (Set): `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` *(West golden relight)*
  - Image 2 (Char): `CHARACTER-LIBRARY/SAGAR/master-ref.jpg`
  - Image 3 (Char): `CHARACTER-LIBRARY/RAJU/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s2a-keyframe.jpg`
- **Nano Banana Prompt:**
  > Waist-up 50mm vertical 9:16 two-shot walking along the raised earthen bund from Image 1 in warm amber-peach West golden-hour light. On the left, Sagar from Image 2 (light olive-emerald shirt, green-border cream gamcha on **left shoulder**, calm chuckle) gestures patiently toward the neat earthen bund edge and shallow mirror-like water. On the right, Raju from Image 3 (clean-shaven, mustard-yellow shirt, red-white checkered gamcha) leans in listening intently with curious wide eyes. Zero face blending; keep clear separation between both faces. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Slow steady side tracking glide along bund; Sagar gestures gently down toward water and bund edge, Raju nods curiously looking across emerald plots.
- **Audio / SFX:**
  - **Line 3a (`s02-l03-sagar.wav`, `amit_hi_conversational`):** `"कोई जादू नहीं राजू! बस रोज़ सुबह चार चीज़ें देखता हूं—मेड़ मज़बूत है या नहीं, पानी बराबर है या नहीं…"`
  - **SFX:** Soft gentle acoustic flute underscore, distant birds flying across golden sky.

### Shot `S2b` (`00:17–00:24`, `6s`) — Visual Insert: 4 Daily Observation Checks
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam C` (`85mm` low crop macro) · `LIGHT-GOLDEN`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` *(West golden relight)* · *(No faces required — ultra-clean B-roll!)*
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s2b-keyframe.jpg`
- **Nano Banana Prompt:**
  > Crisp low 85mm vertical 9:16 agricultural detail shot inside the exact paddy plot of Image 1 at golden West hour: compacted tidy earthen bund edge meeting calm shallow reflective water, vibrant healthy emerald young rice stalks rising evenly in golden sunlight, tiny clean morning/evening droplets clinging softly to blade tips, shallow depth of field melting toward the distant brick pump shed and bamboo windbreak. Clean natural field detail — zero pests caricatured, zero text/graphics. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`6s`):**
  > Slow serene slider glide across glistening emerald leaf tips and calm shallow water bordering the tidy mud bund; delicate breeze.
- **Audio / SFX:**
  - **Line 3b (continuation of `s02-l03-sagar.wav`):** `"पत्ती का रंग कैसा है, और कहीं खरपतवार या कीड़ा तो नहीं बढ़ रहा।"`
  - **Editor Overlay (added in edit, NOT in AI image!):** Clean minimal Devanagari checkmarks appearing rhythmically: `1. मेड़ · 2. पानी · 3. पत्ती का रंग · 4. खरपतवार / कीड़ा`.

### Shot `S3a` (`00:24–00:30`, `6s`) — Comedy Beat: Raju Leans Too Far
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam D` (`50mm` two-shot) · `LIGHT-GOLDEN`
- **Attach Refs:**
  - Image 1 (Set): `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` *(West golden relight)*
  - Image 2 (Char): `CHARACTER-LIBRARY/RAJU/master-ref.jpg`
  - Image 3 (Char): `CHARACTER-LIBRARY/SAGAR/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s3a-keyframe.jpg`
- **Nano Banana Prompt:**
  > Playful 50mm vertical 9:16 comedic mid-shot on the narrow bund edge of Image 1 in warm amber West light. Raju from Image 2 (clean-shaven, mustard-yellow shirt, checkered gamcha) leans far forward squinting comically hard right near a paddy leaf, one foot slightly slipping on the outer bund edge, arms pinwheeling gently for balance; just behind him, Sagar from Image 3 (olive shirt, green-border cream gamcha on **left shoulder**) reaches out calmly grinning to steady Raju's sleeve. Authentic dignified 3D humour (not slapstick distortion!). *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Light playful forward lean and tiny safe ankle wobble from Raju near bund edge; Sagar calmly catches his sleeve with warm chuckling smile. Small subtle splash ripple only.
- **Audio / SFX:**
  - **Line 4 (`s03-l04-raju.wav`, `rehan_hi_social`):** `"अच्छा! तो आंखें तेज़ करनी पड़ेंगी—अरे बचाओ!"`
  - **SFX:** Short comedic foot-slide *shhup!* + light shallow water *plip-splash*.

### Shot `S3b` (`00:30–00:36`, `6s`) — Sagar's Catchphrase Beat
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam B` (`50mm` two-shot recovery) · `LIGHT-GOLDEN`
- **Attach Refs:** Same as `S3a` (`master-morning.jpg` relit + `SAGAR` + `RAJU`).
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s3b-keyframe.jpg`
- **Nano Banana Prompt:**
  > Warm 50mm vertical 9:16 two-shot on the earthen bund from Image 1 in rich peach-gold sunset light. Sagar from Image 3 stands steady holding Raju gently upright by the forearm, smiling warmly with calm elder-brother amusement; Raju from Image 2 straightens up sheepishly clutching his shirt collar grinning nervously. Glowing golden paddy water stretches smoothly behind both characters. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Sagar gently steadies Raju upright with reassuring chuckle and warm nod; Raju exhales sheepishly flashing a goofy relieved grin.
- **Audio / SFX:**
  - **Line 5 (`s03-l05-sagar.wav`, `amit_hi_conversational`):** `"आराम से भाई! पहले खेत देखो, फिर फ़ैसला लो।"`
  - **SFX:** Warm soft chuckle, calm acoustic guitar chord resolves.

### Shot `S4a` (`00:36–00:41`, `5s`) — Sagar Sunset Portrait
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam C` (`85mm` close portrait) · `LIGHT-GOLDEN`
- **Attach Refs:** Image 1: `ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/master-morning.jpg` *(West golden relight)* · Image 2: `CHARACTER-LIBRARY/SAGAR/master-ref.jpg`
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s4a-keyframe.jpg`
- **Nano Banana Prompt:**
  > Trustworthy 85mm shallow-depth vertical 9:16 sunset portrait of Sagar from Image 2 standing on the bund of Image 1, warm amber-peach West rim light illuminating hair, short mustache, and green-border cream gamcha over his **left shoulder**. He holds a plain unmarked dark-brown pocket field notebook comfortably against his chest (ZERO text/logos), looking straight at camera with dignified serene confidence and warm smile. Glowing paddy water softly blurred behind. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Calm gentle breathing, warm natural smile and sincere small nod straight toward viewer; subtle golden water bokeh shimmering softly behind.
- **Audio / SFX:**
  - **Line 6a (`s04-l06-sagar.wav`, `amit_hi_conversational`):** `"बिना देखे अंदाज़ा लगाने से नुकसान होता है।"`

### Shot `S4b` (`00:41–00:46`, `5s`) — Golden Pull-Back + Day 2 Teaser
- **Location / Cam:** `LOC-SAGAR-PADDY` · `Cam A` (`35mm` wide sunset) · `LIGHT-GOLDEN`
- **Attach Refs:** Same as `S4a`.
- **Target Keyframe:** `PRODUCTION/STORYBOARDS/KV-D001-E/s4b-keyframe.jpg`
- **Nano Banana Prompt:**
  > Sweeping 35mm golden sunset vertical 9:16 pull-back along the earthen bund of Image 1, Sagar from Image 2 standing calmly off-center smiling warmly holding his plain field notebook as terraced emerald plots turn mirror-gold beneath a tranquil peach-blue twilight horizon. Keep lower 18% clean calm reflective paddy water for subtitle & CTA overlay. *[Append Global R3D Style Suffix]*
- **Flow / Veo I2V Motion Prompt (`5s`):**
  > Slow serene 35mm pull-back revealing the full glowing terraced paddy farm as evening breeze gently waves rice shoots.
- **Audio / SFX:**
  - **Line 6b (continuation of `s04-l06-sagar.wav`):** `"कल सुबह मिलिए राजू के मक्का के खेत में—वहां कुछ मज़ेदार होने वाला है!"`
  - **SFX:** Calm signature flute-chime outro tag fading out smoothly.

---

## Agricultural Safety & Fact-Check Lock
- **Verified Source (`2026-12-25`):** ICAR/NCIPM weekly rice pest scouting & surveillance practice (`https://icar.org.in/en/node/2950`), logged in [CROP-KNOWLEDGE/paddy/notes.md](../../CROP-KNOWLEDGE/paddy/notes.md).
- **Guardrails Preserved:** Zero invented doses, zero pesticide names/rates, zero yield guarantees, Pan-India scope respected (directs specific diagnosis/doses to local KVK / State Agricultural University).

## Editing, Subtitles & Platform Pack Checklist
- **Editor Overlays (DO NOT bake into AI images!):**
  - Clean Devanagari subtitles from [KV-D001-E.srt](../VOICEOVERS/KV-D001-E/KV-D001-E.srt) in bottom `18%` safe zone.
  - Rhythmic 4-point checklist graphic over `S2b` (`0:17–0:24`).
  - Subtle disclaimer caption inside IG/YT descriptions (already drafted inside [SCRIPTS/APPROVED/KV-D001-E.md](../../SCRIPTS/APPROVED/KV-D001-E.md)).
- **Master Export:** `PRODUCTION/EDITED-VIDEOS/KV-D001-E-master-9x16.mp4` (`1080×1920`, H.264, watermark-free).

## Mandatory Human Visual QA Gate
- [ ] Sagar's identity & left-shoulder green-border cream gamcha match **`KV-D001-M`** seamlessly (same shirt, cuffed slate trousers, two-strap brown sandals!).
- [ ] Raju is **clean-shaven** with mustard shirt + red-white checkered gamcha + cuffed indigo jeans.
- [ ] Sunlight originates consistently from the **West** (golden amber-peach) across all 8 shots — zero morning East jump!
- [ ] Bunds, pump shed, bamboo windbreak & stone canal match `LOC-SAGAR-PADDY/master-morning.jpg`.
- [ ] Zero rendered text on Sagar's field notebook, bucket, or background.
- [ ] Safe zone check: faces & hero props inside central `60–70%` vertical band.
