# Week 1 Voice Lines & Audio Direction (`KV-D001` → `KV-D007`)

> **Voice Consistency Rule:** Lock one dedicated Sarvam AI Bulbul voice per character before batch-generating Week 1 audio.  
> **Full 12-Character Casting & API Guide:** [sarvam-voice-casting.md](sarvam-voice-casting.md) · **Config JSON:** [sarvam-voice-roster.json](sarvam-voice-roster.json)

## Sarvam AI Voice Profile Quick Reference (`APPROVED`)
| Character | `bulbul:v4-flash` (Primary) | `bulbul:v3` (Fallback) | Tuning (`pace` / `pitch` / `temp`) | Delivery Note |
|---|---|---|---|---|
| **Sagar (`CHR-SAGAR`)** | `amit_hi_conversational` | `amit` | `0.95 / -0.05 / 0.55` | Trusted older brother, steady & warm |
| **Raju (`CHR-RAJU`)** | `rehan_hi_social` | `rehan` | `1.08 / +0.12 / 0.72` | Youthful curiosity, playful comedic timing |
| **Ganya (`CHR-GANYA`)** | `sunny_hi_reels` | `sunny` | `1.12 / +0.08 / 0.70` | Cheerful, brisk morning storyteller |
| **Pandu (`CHR-PANDU`)** | `shubh_hi_customer` | `shubh` | `1.02 / -0.05 / 0.60` | Confident, bold, crisp business rhythm |
| **Chacha Ji (`CHR-CHACHA-JI`)** | `ashutosh_hi_conversational` | `ashutosh` | `0.84 / -0.22 / 0.72` | Traditional warm elder narrative pace |
| **Sarpanch Ji (`CHR-SARPANCH`)** | `ratan_hi_documentary` | `ratan` | `0.90 / -0.15 / 0.50` | Rich mature dignified warmth |

## Recording / Generation Checklist
- Export **dry clean dialogue tracks** (WAV, `48kHz`, REST `POST /text-to-speech`, `language_code="hi-IN"`, `enable_preprocessing=True`) separately per line into `PRODUCTION/VOICEOVERS/KV-D00X-X/`.
- Check Hindi pronunciation on key words: *कृषक*, *निरीक्षण*, *खरपतवार*, *जल निकासी*, *ग्रेडिंग*, *पुआल*, *पंचायत*, *जांच*.
- Keep background music (warm acoustic flute + subtle dholak) ducked `-16 to -20 dB` under dialogue.
- Add crisp natural Foley SFX (kettle hiss, glass clink, footsteps on dirt, paddy wind, brass bell) rather than heavy cartoon sound effects.

## Master Line Count Summary (Week 1)
| Episode | Cast Voices Needed | Target Audio Length | Est. Lines |
|---|---|---:|---:|
| `KV-D001-M` | Chacha Ji, Raju, Ganya, Pandu, Sarpanch Ji, Sagar | ~46–48s | 6 |
| `KV-D001-E` | Sagar, Raju | ~44–46s | 6 |
| `KV-D002-M` | Raju, Sagar | ~40–42s | 5 |
| `KV-D002-E` | Raju, Sagar | ~46–48s | 6 |
| `KV-D003-M` | Ganya, Pandu | ~42–44s | 6 |
| `KV-D003-E` | Ganya | ~42–44s | 4 |
| `KV-D004-M` | Pandu, Raju | ~42–44s | 6 |
| `KV-D004-E` | Pandu | ~44–46s | 4 |
| `KV-D005-M` | Chacha Ji, Ganya, Raju | ~42–44s | 7 |
| `KV-D005-E` | Raju, Chacha Ji, Sagar | ~44–46s | 6 |
| `KV-D006-M` | Sarpanch Ji, Raju, Pandu, Ganya, Sagar | ~42–44s | 7 |
| `KV-D006-E` | Sagar, Sarpanch Ji | ~46–48s | 6 |
| `KV-D007-M` | Chacha Ji, Ganya, Pandu, Raju, Sagar | ~44–46s | 8 |
| `KV-D007-E` | Chacha Ji, Sagar, Ganya, Pandu, Raju | ~48–50s | 7 |

*Full verbatim Hindi dialogue for every line is stored inside each episode script under [../../SCRIPTS/DRAFT/](../../SCRIPTS/DRAFT/).*
