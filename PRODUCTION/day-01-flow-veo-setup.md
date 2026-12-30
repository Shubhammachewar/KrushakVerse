# Day 1 Google Flow / Veo Setup Pack (`KV-D001-M` & `KV-D001-E`)

> **Status:** Morning video: second draft `APPROVED` by the project owner on 2026-12-25; third draft with new name labels `APPROVED` by the project owner on 2026-12-27 (not published). Evening video: second draft made on 2026-12-25, `APPROVED` by the project owner on 2026-12-27 (not published).
> **Goal:** Make all **17 Day 1 clips** (9 morning, 8 evening) in **Google Flow** with **Veo 3.1 Lite**.
> **Storyboards:** [KV-D001-M-storyboard.md](STORYBOARDS/KV-D001-M-storyboard.md) · [KV-D001-E-storyboard.md](STORYBOARDS/KV-D001-E-storyboard.md)

---

## 1. Cost and Settings

Prices were read from Google's help pages on 2026-12-25 ([credits](https://support.google.com/flow/answer/16526234?hl=en), [models](https://support.google.com/flow/answer/16352836?hl=en), [pictures](https://support.google.com/flow/answer/16729550?hl=en)). Google can change them, so check the price shown in Flow before pressing Generate.

| Item | Amount | Credits |
|---|---:|---:|
| Morning clips | 9 | 90 |
| Evening clips | 8 | 80 |
| Evening start pictures | 8 | 0 |
| **One try of every clip** | **17** | **170** |
| Allowance for redoing about half | 8–9 | 80–90 |
| **Realistic total** | **about 26** | **about 260** |

- A clip costs 10 credits whether it is 4, 6 or 8 seconds long (5 credits on Google AI Ultra).
- Every account gets 50 credits a day, which is 5 clips. They don't carry over to the next day.
- Extra credits each month: Plus 200, Pro 1,000, Ultra 10,000 or 25,000.
- Without a paid plan, video may be unavailable from about 7:30 PM to 10:30 PM India time.
- Pictures cost 0 credits. Nano Banana 3 allows up to 20 a day without a paid plan.

| Setting | Value |
|---|---|
| Project name | `KV-D001 — Day 1` |
| Model | `Veo 3.1 Lite` |
| Mode | `Frames`, with the start picture attached every time |
| Shape | `9:16` |
| Number of results | `1` |
| Length | `8s` is the only choice Flow showed on 2026-12-25. The "make" lengths below are only the shortest that would be enough. |

### Voice and lips

- Flow's help pages describe only Google's own voices, used with Omni Flash and reference pictures. They describe no way to upload the approved Sarvam voices.
- So each prompt contains the exact Hindi line, to make the mouth say the right words. In editing, Veo's sound is removed, the approved Sarvam voice is added, and the clip's speed is adjusted to match it.
- Tested on morning `s2a` (Raju) on 2026-12-25: his lips fit the approved voice after the clip's speed was adjusted. The other clips still need the same check.

### Order of work

1. Make morning `s2a` only (10 credits). Check the face, hands, Hindi and lip match.
2. If it passes, make the other 8 morning clips.
3. Make the 6 evening voice lines and the 8 evening start pictures, and get the pictures approved.
4. Make the 8 evening clips.

---

## 2. Morning — `KV-D001-M` (9 clips, 90 credits)

All 9 start pictures and all 6 voice files are ready. Times are the real ones from draft 2 (37.2 seconds).

**Progress on 2026-12-25**

- All 9 morning clips are made and saved in `PRODUCTION/SCENES/KV-D001-M/` (10 good generations, 100 credits).
- First draft: `PRODUCTION/EDITED-VIDEOS/KV-D001-M-veo-draft-v1.mp4` — replaced by the second draft.
- **Approved video:** `PRODUCTION/EDITED-VIDEOS/KV-D001-M-veo-draft-v2.mp4` (second draft). Adds the `BRAND-KIT` title, name labels, gamcha swipe and end card, word-by-word subtitles, matched colours, and zoom, steam and fade transitions. No extra credits.
- **New name labels:** `PRODUCTION/EDITED-VIDEOS/KV-D001-M-veo-draft-v3.mp4` (`APPROVED` by the project owner on 2026-12-27). The labels now say गणेश and लक्ष्मण. Picture and sound are otherwise the same as the approved second draft.
- `s1a` was redone from the `s1b` picture by mistake. The opening uses the first 1.1 seconds of the first wide take, then the redone close clip. The first wide take is saved as `s1a-wide-take1.mp4`.
- Fixed in editing: a second tea glass (`s2a`), a gas cylinder (`s2b`), a hanging bell (`s3b`), and a clip-on microphone (`s4a`).
- Google's "Veo" mark is visible in the approved video. The owner allowed it on 2026-12-25 as the one exception to the no-watermark rule.
- Google showed an "unusual activity" message once. Make clips by hand, one at a time.

### 1. `s1a` · make 6s · used at 0:00.0–0:04.2

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s1a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s1a.mp4`
- **Approved voice:** `s01-l01-chacha-ji.wav (part 1)`
- **Line:** सुनो रे… ये सिर्फ़ खेत नहीं, पूरा एक गांव है!
- **Prompt:**

```text
Locked-off wide shot. The camera does not move or zoom at any time, and the old man under the banyan tree stays the same small size in the frame from start to end. His forehead is plain and his neck is bare. He sits up, lifts one hand in greeting and looks at the camera. Leaves and dappled sunlight move softly. The old man speaks warmly and loudly in Hindi, mouth clearly forming every word, saying: सुनो रे… ये सिर्फ़ खेत नहीं, पूरा एक गांव है! He starts speaking at once and finishes the line within the first 4 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

### 2. `s1b` · make 6s · used at 0:04.2–0:08.4

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s1b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s1b.mp4`
- **Approved voice:** `s01-l01-chacha-ji.wav (part 2)`
- **Line:** और इस गांव की सुबह शुरू होती है… गरमा-गरम चाय से!
- **Prompt:**

```text
Locked-off camera. The old man lowers his hand from his turban to his knee, leans slightly toward the camera, nods and gives a small chuckle with his eyes. He speaks slowly, like a storyteller in Hindi, mouth clearly forming every word, saying: और इस गांव की सुबह शुरू होती है… गरमा-गरम चाय से! He starts speaking at once and finishes the line within the first 5 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

### 3. `s2a` · make 6s · used at 0:08.4–0:11.7

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s2a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s2a.mp4`
- **Approved voice:** `s02-l02-raju.wav`
- **Line:** आज मेरा नया आइडिया पूरे गांव को हिला देगा!
- **Prompt:**

```text
Locked-off camera at the tea stall. The young man bounces forward on the bench with excitement, sweeps his free hand wide, and a few drops of tea jump from the glass in his other hand. Steam rises from the kettle. He stays clean-shaven. He speaks fast and excitedly in Hindi, mouth clearly forming every word, saying: आज मेरा नया आइडिया पूरे गांव को हिला देगा! Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 4. `s2b` · make 4s · used at 0:11.7–0:14.5

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s2b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s2b.mp4`
- **Approved voice:** `s02-l03-ganesh.wav`
- **Line:** पहले मेरा टोकरा बचाओ, मंडी निकल रही है!
- **Prompt:**

```text
The man jogs three quick steps toward the camera and stops, holding the vegetable basket firmly with both hands, shoulders heaving as he catches his breath. The vegetables stay in the basket. He speaks breathlessly in Hindi, mouth clearly forming every word, saying: पहले मेरा टोकरा बचाओ, मंडी निकल रही है! He starts speaking at once and finishes the line within the first 3 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

### 5. `s2c` · make 4s · used at 0:14.5–0:17.5

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s2c-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s2c.mp4`
- **Approved voice:** `s02-l04-laxman.wav`
- **Line:** भाव से पहले क्वालिटी बोलती है भाई—और टाइम भी!
- **Prompt:**

```text
Locked-off camera. The man shakes his head slowly with a dry smile, then taps the watch on his wrist once with one finger. He speaks calmly and with amusement in Hindi, mouth clearly forming every word, saying: भाव से पहले क्वालिटी बोलती है भाई—और टाइम भी! He starts speaking at once and finishes the line within the first 3 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

### 6. `s3a` · make 4s · used at 0:17.5–0:19.2

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s3a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s3a.mp4`
- **Approved voice:** `s03-l05-sarpanch.wav (part 1)`
- **Line:** शांति… शांति!
- **Prompt:**

```text
Locked-off wide shot. The camera does not move or zoom at any time, and the man on the veranda steps stays the same small size in the frame from start to end. He moves his raised open hand gently down and up twice, asking for calm. The green board stays completely blank. He speaks calmly but firmly in Hindi, mouth clearly forming every word, saying: शांति… शांति! He starts speaking at once and finishes the line within the first 2 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

### 7. `s3b` · make 8s · used at 0:19.2–0:25.0

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s3b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s3b.mp4`
- **Approved voice:** `s03-l05-sarpanch.wav (part 2)`
- **Line:** सबकी कहानी यहीं मिलेगी—हंसी भी, झगड़ा भी, और काम की खेती भी!
- **Prompt:**

```text
Locked-off camera. The man turns slightly to the camera, opens one hand in welcome and nods as he lists each thing, the other hand resting on the desk. The board and the folder stay completely blank. He speaks warmly and with dignity in Hindi, mouth clearly forming every word, saying: सबकी कहानी यहीं मिलेगी—हंसी भी, झगड़ा भी, और काम की खेती भी! He starts speaking at once and finishes the line within the first 6 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

### 8. `s4a` · make 8s · used at 0:25.0–0:31.1

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s4a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s4a.mp4`
- **Approved voice:** `s04-l06-sagar.wav (part 1)`
- **Line:** मैं हूं सागर—और ये है हमारा कृषक विलेज। खेती की बातें, गांव वालों के साथ!
- **Prompt:**

```text
Locked-off camera. The farmer bows his head slightly with folded hands, then opens one hand toward the green fields behind him. A breeze moves the young rice and the cloth on his left shoulder. He speaks calmly and warmly in Hindi, mouth clearly forming every word, saying: मैं हूं सागर—और ये है हमारा कृषक विलेज। खेती की बातें, गांव वालों के साथ! He starts speaking at once and finishes the line within the first 6 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

### 9. `s4b` · make 8s · used at 0:31.1–0:37.2

- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-M/s4b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-M/s4b.mp4`
- **Approved voice:** `s04-l06-sagar.wav (part 2)`
- **Line:** आज शाम मिलते हैं मेरे धान के खेत में!
- **Prompt:**

```text
Locked-off camera that does not move or zoom at any time. The farmer lifts one hand in a small goodbye wave, smiles and then stands quietly while the breeze moves across the rice and the shallow water glitters. He speaks warmly in Hindi, mouth clearly forming every word, saying: आज शाम मिलते हैं मेरे धान के खेत में! He starts speaking at once and finishes the line within the first 4 seconds, then the mouth stays closed. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No music. No subtitles, no captions, no text, no letters, no new objects, no extra people, no extra fingers, no morphing.
```

---

## 3. Evening — `KV-D001-E` (8 clips, 80 credits)

**Easiest way:** open [make-in-flow.html](STORYBOARDS/KV-D001-E/make-in-flow.html). It has a copy button for every prompt below.

**Progress on 2026-12-25**

- [x] The 6 voice files are made and checked. The times below come from them (44 seconds in total).
- [x] The 8 start pictures (0 credits). Reference pictures are in `PRODUCTION/STORYBOARDS/KV-D001-E/references/`.
- [x] The 8 clips are made and saved in `PRODUCTION/SCENES/KV-D001-E/` under their Flow names. `s2a` and `s3a` were made last, with the right prompts.
- First draft: `PRODUCTION/EDITED-VIDEOS/KV-D001-E-veo-draft-v1.mp4` — replaced by the second draft.
- [x] Second draft: `PRODUCTION/EDITED-VIDEOS/KV-D001-E-veo-draft-v2.mp4` (44 seconds, `APPROVED` by the project owner on 2026-12-27). Uses the new `s2a` and `s3a`. Same style as the approved morning video.
- Which file is which: `s1a` = `Farmer_speaking_in_rice_field` (1080p), `s1b` = `Man_waving_and_speaking`, `s2a` = `Two_men_talking_in_field`, `s2b` = `Glide_past_green_rice_plants`, `s3a` = `Man_in_yellow_shirt_slips`, `s3b` = `Man_speaking_to_young_man`, `s4a` = `Farmer_speaking_with_plain_notebook`, `s4b` = `Farmer_waving_and_speaking_warmly`. Not used: `Young_man_waving_bucket` (an `s3a` made with the `s1b` prompt).
- Fixed in editing: a second bucket (`s1b`) is cut out; a broad leaf that isn't rice (`s3a`) is hidden behind a short "Raju squints at the rice" view; Sagar's shirt hem looked yellow in the sun (`s3a`) and is green again.
- Still visible: Raju's bucket changes hands at the cut (about 0:07); a small leaf lies on the path during the slip; in the last shot Sagar's notebook disappears and his sandals look different.
- Lessons from the morning are in the prompts: still camera, no microphone, no new objects. Zooms are added in editing.

### 1. `s1a` · Sagar checks the rice leaves · used at 0:00.0–0:05.5

- **Attach for the picture:** `1-field.jpg`, `2-sagar.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s1a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s1a.mp4`
- **Approved voice:** `s01-l01-sagar.wav`
- **Line:** हर रोज़ दस मिनट खेत में घूमो… आधी परेशानी पहले ही पकड़ में आ जाएगी!
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Close-to-medium view. The farmer kneels on the earth path beside fresh green rice plants and gently parts two leaves with his fingers. His whole face is clearly visible, turned slightly toward the camera, calm and attentive. The farmer from picture 2 keeps exactly the same face and clothes: short black hair, thin moustache, light stubble, light olive-green shirt with rolled sleeves, dark grey trousers, brown sandals, and a cream gamcha with a thin green border on his left shoulder. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Locked-off camera. The kneeling farmer parts two rice leaves with his fingers, looks at them for a moment, then looks up at the camera. A light breeze moves the leaves. He speaks calmly in Hindi, mouth clearly forming every word, saying: हर रोज़ दस मिनट खेत में घूमो… आधी परेशानी पहले ही पकड़ में आ जाएगी! Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 2. `s1b` · Raju runs up · used at 0:05.5–0:10.3

- **Attach for the picture:** `1-field.jpg`, `3-raju.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s1b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s1b.mp4`
- **Approved voice:** `s01-l02-raju.wav`
- **Line:** अरे सागर भाई! कौन-सी जादुई दवाई डालते हो? खेत इतना हरा क्यों है?
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Medium view from the knees up. The young man stands on the earth path facing the camera, a little out of breath, one hand raised in a wave, a plain empty bucket in the other hand, eyes wide with wonder and a playful smile. The young man from picture 2 keeps exactly the same face and clothes: clean-shaven, messy wavy black hair, mustard-yellow half-sleeve shirt, red-and-white checked gamcha around his neck, blue jeans, tan canvas shoes. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Locked-off camera. The clean-shaven young man takes one last quick step, stops, and waves one hand in wonder. The plain bucket swings a little in his other hand. He speaks loudly and curiously in Hindi, mouth clearly forming every word, saying: अरे सागर भाई! कौन-सी जादुई दवाई डालते हो? खेत इतना हरा क्यों है? Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 3. `s2a` · Sagar answers Raju · used at 0:10.3–0:14.5

- **Attach for the picture:** `1-field.jpg`, `2-sagar.jpg`, `3-raju.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s2a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s2a.mp4`
- **Approved voice:** `s02-l03-sagar.wav (first part)`
- **Line:** कोई जादू नहीं राजू! बस रोज़ सुबह चार चीज़ें देखता हूं।
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Waist-up view of two men standing side by side on the earth path with a clear gap between their faces. On the left, the farmer smiles gently and opens one hand toward the field. On the right, the young man listens with wide, curious eyes and a closed mouth. The farmer from picture 2 keeps exactly the same face and clothes: short black hair, thin moustache, light stubble, light olive-green shirt with rolled sleeves, dark grey trousers, brown sandals, and a cream gamcha with a thin green border on his left shoulder. The young man from picture 3 keeps exactly the same face and clothes: clean-shaven, messy wavy black hair, mustard-yellow half-sleeve shirt, red-and-white checked gamcha around his neck, blue jeans, tan canvas shoes. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Locked-off camera. Two men stand side by side. The man on the left in the green shirt shakes his head with a small laugh and opens one hand toward the field. The man on the right in the yellow shirt listens with his mouth closed and nods. Only the man on the left speaks, kindly, in Hindi, mouth clearly forming every word, saying: कोई जादू नहीं राजू! बस रोज़ सुबह चार चीज़ें देखता हूं। Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 4. `s2b` · Field close-up, no people · used at 0:14.5–0:22.7

- **Attach for the picture:** `1-field.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s2b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s2b.mp4`
- **Approved voice:** `s02-l03-sagar.wav (rest, heard over the picture)`
- **Line:** (nobody speaks in the picture)
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Low, crisp close view with no people: a neat, firm mud edge beside calm, shallow, shining water, and healthy, even green rice plants with a few water drops on the leaf tips. The pump house and bamboo are soft and far away. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Very slow, smooth glide past green rice plants, water drops on the leaf tips, calm shallow water and a neat mud edge in golden evening light. No people. Nobody speaks. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 5. `s3a` · Raju slips · used at 0:22.7–0:28.3

- **Attach for the picture:** `1-field.jpg`, `2-sagar.jpg`, `3-raju.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s3a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s3a.mp4`
- **Approved voice:** `s03-l04-raju.wav`
- **Line:** अच्छा! तो आंखें तेज़ करनी पड़ेंगी—अरे बचाओ!
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Medium view of two men at the edge of the earth path. On the right, the young man bends forward to look very closely at a rice leaf, squinting in a funny way, his face clearly visible. Just behind him on the left, the farmer watches with a calm smile, one hand ready to help. The farmer from picture 2 keeps exactly the same face and clothes: short black hair, thin moustache, light stubble, light olive-green shirt with rolled sleeves, dark grey trousers, brown sandals, and a cream gamcha with a thin green border on his left shoulder. The young man from picture 3 keeps exactly the same face and clothes: clean-shaven, messy wavy black hair, mustard-yellow half-sleeve shirt, red-and-white checked gamcha around his neck, blue jeans, tan canvas shoes. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Locked-off camera. The young man in the yellow shirt squints at a leaf and talks, then his foot slips a little and his arms swing for balance. The man in the green shirt catches his sleeve in time and keeps his mouth closed, smiling. Nobody falls. Only the young man in the yellow shirt speaks, playfully and then in a startled shout, in Hindi, mouth clearly forming every word, saying: अच्छा! तो आंखें तेज़ करनी पड़ेंगी—अरे बचाओ! Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 6. `s3b` · Sagar steadies him · used at 0:28.3–0:33.3

- **Attach for the picture:** `1-field.jpg`, `2-sagar.jpg`, `3-raju.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s3b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s3b.mp4`
- **Approved voice:** `s03-l05-sagar.wav`
- **Line:** आराम से भाई! पहले खेत देखो, फिर फ़ैसला लो।
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Warm waist-up view of two men on the earth path. On the left, the farmer holds the young man gently by the forearm and smiles like an elder brother. On the right, the young man stands straight again with a shy, relieved smile and a closed mouth. There is a clear gap between their faces. The farmer from picture 2 keeps exactly the same face and clothes: short black hair, thin moustache, light stubble, light olive-green shirt with rolled sleeves, dark grey trousers, brown sandals, and a cream gamcha with a thin green border on his left shoulder. The young man from picture 3 keeps exactly the same face and clothes: clean-shaven, messy wavy black hair, mustard-yellow half-sleeve shirt, red-and-white checked gamcha around his neck, blue jeans, tan canvas shoes. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Locked-off camera. The man in the green shirt holds the young man by the forearm and nods kindly. The young man in the yellow shirt smiles shyly and keeps his mouth closed. Only the man in the green shirt speaks, calmly, like an elder brother, in Hindi, mouth clearly forming every word, saying: आराम से भाई! पहले खेत देखो, फिर फ़ैसला लो। Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 7. `s4a` · Sagar talks to us · used at 0:33.3–0:36.3

- **Attach for the picture:** `1-field.jpg`, `2-sagar.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s4a-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s4a.mp4`
- **Approved voice:** `s04-l06-sagar.wav (first part)`
- **Line:** बिना देखे अंदाज़ा लगाने से नुकसान होता है।
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Chest-up portrait. The farmer stands on the earth path and looks straight at the camera with a warm, sincere smile. He holds a small, plain dark-brown notebook against his chest, with nothing written on it. Golden light on his hair and shoulder, blurred shining water behind. The farmer from picture 2 keeps exactly the same face and clothes: short black hair, thin moustache, light stubble, light olive-green shirt with rolled sleeves, dark grey trousers, brown sandals, and a cream gamcha with a thin green border on his left shoulder. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Locked-off camera. The farmer holds his plain notebook against his chest, looks at the camera and nods once. Golden water shimmers softly behind him. The notebook stays completely blank. He speaks sincerely in Hindi, mouth clearly forming every word, saying: बिना देखे अंदाज़ा लगाने से नुकसान होता है। Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

### 8. `s4b` · Goodbye and tomorrow’s story · used at 0:36.3–0:44.0

- **Attach for the picture:** `1-field.jpg`, `2-sagar.jpg`
- **Start picture:** `PRODUCTION/STORYBOARDS/KV-D001-E/s4b-keyframe.jpg`
- **Save as:** `PRODUCTION/SCENES/KV-D001-E/s4b.mp4`
- **Approved voice:** `s04-l06-sagar.wav (rest)`
- **Line:** कल सुबह मिलिए राजू के मक्का के खेत में—वहां कुछ मज़ेदार होने वाला है!
- **Picture prompt:**

```text
Vertical 9:16 picture. Use the rice field from picture 1: same earth path, water plots, bamboo on the left, trees and small white pump house. Change only the light to a golden evening: low sun from the left, amber-peach sky, warm reflections on the water. Wide view from the knees up. The farmer stands on the earth path with the glowing rice plots and a peach-blue evening sky around him, smiling warmly at the camera, a small, plain dark-brown notebook in one hand. The farmer from picture 2 keeps exactly the same face and clothes: short black hair, thin moustache, light stubble, light olive-green shirt with rolled sleeves, dark grey trousers, brown sandals, and a cream gamcha with a thin green border on his left shoulder. Realistic cinematic 3D animated film look, natural adult proportions, real cloth and skin texture, soft background blur. Heads stay in the upper half and the lowest part of the picture stays simple. No microphone, no other people, no extra objects, no text, no letters, no logo, no watermark.
```

- **Clip prompt:**

```text
Locked-off camera. The farmer smiles and lifts his free hand in a small goodbye wave, then stands still and keeps smiling. The rice plants move softly in the breeze. He speaks warmly, with a hint of mischief, in Hindi, mouth clearly forming every word, saying: कल सुबह मिलिए राजू के मक्का के खेत में—वहां कुछ मज़ेदार होने वाला है! Then the mouth closes. Realistic cinematic 3D animation. Keep the face, hair, clothes, props and background exactly as in the start frame. No microphone, no new objects. No music. No subtitles, no captions, no text, no letters, no extra people, no extra fingers, no morphing.
```

---

## 4. Fast Post-Generation Checklist (CapCut / DaVinci / Premiere)
1. **Sequence:** `1080×1920` (`9:16`), `24` or `30 fps`.
2. **Mute** all native Veo clip audio tracks immediately.
3. **Add** the Sarvam WAVs from `PRODUCTION/VOICEOVERS/KV-D001-{M|E}/` at the times above, then adjust each clip's speed so the mouth matches the approved voice.
4. **Add** gentle rural SFX (birds, kettle hiss, glass clink, footsteps, brass bell, paddy wind) + acoustic flute/dholak BGM ducked **`-16 to -20 dB`**.
5. **Import** Devanagari subtitles from `KV-D001-M.srt` / `KV-D001-E.srt` inside the **bottom `18%` safe zone**.
6. **Add** editor-only overlays (`KV-D001-M` CTA outro; `KV-D001-E` 4-point checklist on `s2b.mp4`).
7. **Export clean watermark-free masters** to:
   - `PRODUCTION/EDITED-VIDEOS/KV-D001-M-master-9x16.mp4`
   - `PRODUCTION/EDITED-VIDEOS/KV-D001-E-master-9x16.mp4`
8. **QA Before Publishing:** Verify no identity drift, no extra fingers, no garbled text, East light in `M`, West light in `E`.
