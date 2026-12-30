# Week 1 Voice Lines & Audio Direction (`KV-D001` → `KV-D007`)

> **Voice Consistency Rule:** Lock one dedicated Sarvam AI Bulbul voice per character before batch-generating Week 1 audio.  
> **Full 12-Character Casting & API Guide:** [sarvam-voice-casting.md](sarvam-voice-casting.md) · **Config JSON:** [sarvam-voice-roster.json](sarvam-voice-roster.json)

## Sarvam AI Voice Profile Quick Reference (`APPROVED`)
| Character | `bulbul:v4-flash` (Primary) | `bulbul:v3` (Fallback) | Tuning (`pace` / `pitch` / `temp`) | Delivery Note |
|---|---|---|---|---|
| **Sagar (`CHR-SAGAR`)** | `amit_hi_conversational` | `amit` | `0.95 / -0.05 / 0.55` | Trusted older brother, steady & warm |
| **Raju (`CHR-RAJU`)** | `rehan_hi_social` | `rehan` | `1.08 / +0.12 / 0.72` | Youthful curiosity, playful comedic timing |
| **Ganesh (`CHR-GANESH`)** | `sunny_hi_reels` | `sunny` | `1.12 / +0.08 / 0.70` | Cheerful, brisk morning storyteller |
| **Laxman (`CHR-LAXMAN`)** | `shubh_hi_customer` | `shubh` | `1.02 / -0.05 / 0.60` | Confident, bold, crisp business rhythm |
| **Chacha Ji (`CHR-CHACHA-JI`)** | `ashutosh_hi_conversational` | `ashutosh` | `0.84 / -0.22 / 0.72` | Traditional warm elder narrative pace |
| **Sarpanch Ji (`CHR-SARPANCH`)** | `ratan_hi_documentary` | `ratan` | `0.90 / -0.15 / 0.50` | Rich mature dignified warmth |

## Recording / Generation Checklist
- Export **dry clean dialogue tracks** (WAV, `48kHz`, REST `POST /text-to-speech`, `language_code="hi-IN"`, `enable_preprocessing=True`) separately per line into `PRODUCTION/VOICEOVERS/KV-D00X-X/`.
- Check Hindi pronunciation on key words: *कृषक*, *निरीक्षण*, *खरपतवार*, *जल निकासी*, *ग्रेडिंग*, *पुआल*, *पंचायत*, *जांच*.
- Keep background music (warm acoustic flute + subtle dholak) ducked `-16 to -20 dB` under dialogue.
- Add crisp natural Foley SFX (kettle hiss, glass clink, footsteps on dirt, paddy wind, brass bell) rather than heavy cartoon sound effects.

## Master Line Count Summary (Week 1 — 82 Spoken Lines Total)
| Episode | Cast Voices Needed | Target Audio Length | Exact Lines | Draft SRT |
|---|---|---:|---:|---|
| `KV-D001-M` | Chacha Ji, Raju, Ganesh, Laxman, Sarpanch Ji, Sagar | ~46–48s | 6 | [KV-D001-M.srt](../../PRODUCTION/VOICEOVERS/KV-D001-M/KV-D001-M.srt) |
| `KV-D001-E` | Sagar, Raju | ~44s | 6 | [KV-D001-E.srt](../../PRODUCTION/VOICEOVERS/KV-D001-E/KV-D001-E.srt) |
| `KV-D002-M` | Raju, Sagar | ~40–42s | 5 | [KV-D002-M.srt](../../PRODUCTION/VOICEOVERS/KV-D002-M/KV-D002-M.srt) |
| `KV-D002-E` | Raju, Sagar | ~46–48s | 5 | [KV-D002-E.srt](../../PRODUCTION/VOICEOVERS/KV-D002-E/KV-D002-E.srt) |
| `KV-D003-M` | Ganesh, Laxman | ~42–44s | 6 | [KV-D003-M.srt](../../PRODUCTION/VOICEOVERS/KV-D003-M/KV-D003-M.srt) |
| `KV-D003-E` | Ganesh | ~42–44s | 4 | [KV-D003-E.srt](../../PRODUCTION/VOICEOVERS/KV-D003-E/KV-D003-E.srt) |
| `KV-D004-M` | Laxman, Raju | ~42–44s | 6 | [KV-D004-M.srt](../../PRODUCTION/VOICEOVERS/KV-D004-M/KV-D004-M.srt) |
| `KV-D004-E` | Laxman | ~44–46s | 4 | [KV-D004-E.srt](../../PRODUCTION/VOICEOVERS/KV-D004-E/KV-D004-E.srt) |
| `KV-D005-M` | Chacha Ji, Ganesh, Raju | ~42–44s | 7 | [KV-D005-M.srt](../../PRODUCTION/VOICEOVERS/KV-D005-M/KV-D005-M.srt) |
| `KV-D005-E` | Raju, Chacha Ji, Sagar | ~44–46s | 6 | [KV-D005-E.srt](../../PRODUCTION/VOICEOVERS/KV-D005-E/KV-D005-E.srt) |
| `KV-D006-M` | Sarpanch Ji, Raju, Laxman, Ganesh, Sagar | ~42–44s | 7 | [KV-D006-M.srt](../../PRODUCTION/VOICEOVERS/KV-D006-M/KV-D006-M.srt) |
| `KV-D006-E` | Sagar, Sarpanch Ji | ~46–48s | 5 | [KV-D006-E.srt](../../PRODUCTION/VOICEOVERS/KV-D006-E/KV-D006-E.srt) |
| `KV-D007-M` | Chacha Ji, Ganesh, Laxman, Raju, Sagar | ~44–46s | 8 | [KV-D007-M.srt](../../PRODUCTION/VOICEOVERS/KV-D007-M/KV-D007-M.srt) |
| `KV-D007-E` | Chacha Ji, Sagar, Ganesh, Laxman, Raju | ~48–50s | 7 | [KV-D007-E.srt](../../PRODUCTION/VOICEOVERS/KV-D007-E/KV-D007-E.srt) |

## Ready-to-Run Batch Pipeline
- **Structured Dialogue & Subtitle Manifest:** [week-01-lines.json](week-01-lines.json) (all 82 spoken lines extracted verbatim from [../../SCRIPTS/DRAFT/](../../SCRIPTS/DRAFT/)).
- **Reusable Runner:** [generate_episode.py](../../PRODUCTION/VOICEOVERS/generate_episode.py)
  ```bash
  # Validate / refresh JSON & SRTs only (no API calls):
  python3 PRODUCTION/VOICEOVERS/generate_episode.py --week1 --dry-run --export-json PROMPTS/VOICE/week-01-lines.json --write-srt
  # Generate WAVs after owner approves Week 1 scripts (requires SARVAM_API_KEY):
  python3 PRODUCTION/VOICEOVERS/generate_episode.py KV-D001-M
  ```
