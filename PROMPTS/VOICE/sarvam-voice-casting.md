# Sarvam AI Voice Casting — Krushak Village (All 12 Characters)

> **Source Verified:** [Sarvam AI Voices Docs](https://docs.sarvam.ai/api/api-guides-tutorials/text-to-speech/voices) & [Bulbul v4 Flash Best Practices](https://docs.sarvam.ai/api/api-guides-tutorials/text-to-speech/best-practices) (checked Dec 2026).  
> **Preview Playground:** Test Hindi lines live at [indus.sarvam.ai](https://indus.sarvam.ai) before locking.  
> **Status:** `APPROVED` *(Locked by project owner on 2026-12-25)* *(All 12 characters have **12 distinct, unique male speakers** — zero duplicates!)*

---

## Important API Rule (`bulbul:v4-flash` vs `bulbul:v3`)

- **Do NOT mix IDs:** `bulbul:v4-flash` (recommended latest model) uses persona IDs (`<name>_<lang>_<style>`), while `bulbul:v3` uses short lowercase names (`shubh`, `amit`, etc.). Using the wrong ID returns **HTTP 400**.
- **Offline Reel Export Settings:** Use REST `POST /text-to-speech` with `language_code="hi-IN"`, `speech_sample_rate=48000`, `output_audio_codec="wav"`, and `enable_preprocessing=True`.
- **Script Format:** Write Hindi in Devanagari and any English terms (like `KVK`, `soil pH`, `drone`) in Latin script—avoid romanised Hinglish.
- **Note on `varun`:** Excluded intentionally—Sarvam documents `varun` as a deep dramatic villain/suspense voice, not suited for friendly farmers.

---

## Core Cast Allocation (8 Crop Farmers)

| Character | Crop | Primary (`bulbul:v4-flash`) | Fallback (`bulbul:v3`) | Official Trait & Tier | `pace` | `pitch` | `temp` | A/B Alternate (`v4`) |
|---|---|---|---|---|---:|---:|---:|---|
| **Sagar (`CHR-SAGAR`)** | Paddy | `amit_hi_conversational` | `amit` | Steady & Trustworthy · Tier 2 (0.40%) | `0.95` | `-0.05` | `0.55` | `anand_hi_documentary` |
| **Raju (`CHR-RAJU`)** | Maize | `rehan_hi_social` | `rehan` | Youthful & Energetic · Tier 2 (0.33%) | `1.08` | `+0.12` | `0.72` | `advait_hi_character` |
| **Ganesh (`CHR-GANESH`)** | Vegetables | `sunny_hi_reels` | `sunny` | Cheerful & Upbeat · Tier 2 (0.33%) | `1.12` | `+0.08` | `0.70` | `sunny_hi_ads` |
| **Laxman (`CHR-LAXMAN`)** | Watermelon | `shubh_hi_customer` | `shubh` | Confident & Bold · Top `hi-IN` · Tier 2 (0.30%) | `1.02` | `-0.05` | `0.60` | `shubh_hi_ecomm` |
| **Mohan (`CHR-MOHAN`)** | Soybean | `mani_hi_conversational` | `mani` | Calm & Composed · Tier 1 (0.00%) | `0.96` | `-0.04` | `0.50` | `tarun_hi_conversational` |
| **Harpal (`CHR-HARPAL`)** | Wheat | `rahul_hi_conversational` | `rahul` | Deep & Authoritative · Tier 2 (0.40%) | `0.92` | `-0.14` | `0.48` | `anand_hi_news` |
| **Balwant (`CHR-BALWANT`)** | Cotton | `kabir_hi_conversational` | `kabir` | Rich & Cinematic | `1.04` | `-0.10` | `0.65` | `shubh_hi_ecomm` |
| **Shankar (`CHR-SHANKAR`)** | Sugarcane | `sumit_hi_conversational` | `sumit` | Deep & Authoritative (gentle giant tuning) | `0.88` | `-0.20` | `0.55` | `ratan_hi_customer_expressive` |

## Supporting Cast Allocation (4 Recurring Pillars)

| Character | Role | Primary (`bulbul:v4-flash`) | Fallback (`bulbul:v3`) | Official Trait & Tier | `pace` | `pitch` | `temp` | A/B Alternate (`v4`) |
|---|---|---|---|---|---:|---:|---:|---|
| **Sarpanch Ji (`CHR-SARPANCH`)** | Village Leader | `ratan_hi_documentary` | `ratan` | Rich & Mature · Tier 2 (0.33%) | `0.90` | `-0.15` | `0.50` | `anand_hi_documentary` |
| **Dr. Sharma (`CHR-DR-SHARMA`)** | Agri Scientist | `manan_hi_conversational` | `manan` | Clear & Professional · Tier 3 (0.53% — test agri terms) | `0.92` | `-0.02` | `0.45` | `aayan_hi_conversational` |
| **Master Ji (`CHR-MASTER-JI`)** | Agri-Tech | `aditya_hi_conversational` | `aditya` | Modern & Crisp · Tier 3 (0.46%) | `1.02` | `+0.04` | `0.58` | `tarun_hi_conversational` |
| **Chacha Ji (`CHR-CHACHA-JI`)** | Village Elder | `ashutosh_hi_conversational` | `ashutosh` | Traditional & Narrative · Top `hi-IN` · Tier 2 (0.40%) | `0.84` | `-0.22` | `0.72` | `ratan_hi_latenight` |

---

## Optional Future Upgrades
- **Older/Distinct Village Elder (`Chacha Ji`):** Test `ashutosh_hi_conversational` at `pitch: -0.22` first; if you want an even grittier authentic village grandfather texture, Sarvam also offers **Instant Voice Cloning (beta)** from a short consented voice reference clip.
- **Machine-Readable Config:** [sarvam-voice-roster.json](sarvam-voice-roster.json) holds these exact IDs and parameters for batch audio generation scripts.

## Quick Python Sample (Per Character Line)

```python
import json, os
from sarvamai import SarvamAI
from sarvamai.play import save

roster = json.load(open("PROMPTS/VOICE/sarvam-voice-roster.json", encoding="utf-8"))
client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

def speak_line(char_id: str, text: str, out_wav: str, use_v4: bool = True):
    cfg = roster["characters"][char_id]
    model = roster["defaults"]["primary_model"] if use_v4 else roster["defaults"]["fallback_model"]
    speaker = cfg["v4_speaker"] if use_v4 else cfg["v3_speaker"]
    audio = client.text_to_speech.convert(
        text=text,
        language_code="hi-IN",
        model=model,
        speaker=speaker,
        pace=cfg["pace"],
        pitch=cfg["pitch"],
        loudness=cfg["loudness"],
        temperature=cfg["temperature"],
        speech_sample_rate=48000,
        output_audio_codec="wav",
        enable_preprocessing=True,
    )
    save(audio, out_wav)

# Example: Day 1 Morning opening line
speak_line("CHR-CHACHA-JI", "सुनो रे… ये सिर्फ़ खेत नहीं, पूरा एक गांव है!", "chacha_d001m_s1.wav")
```
