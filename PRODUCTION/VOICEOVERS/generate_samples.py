# Reusable script to generate Sarvam AI TTS audition samples for all Krushak Village characters.
# Reads SARVAM_API_KEY from ../../.env (or environment variable) and roster from PROMPTS/VOICE/sarvam-voice-roster.json.

import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROSTER_PATH = ROOT / "PROMPTS" / "VOICE" / "sarvam-voice-roster.json"
ENV_PATH = ROOT / ".env"
OUT_DIR = ROOT / "PRODUCTION" / "VOICEOVERS" / "SAMPLES"

SAMPLE_LINES = {
    "CHR-SAGAR": "नमस्ते! मैं हूं सागर। पहले खेत देखो, फिर फ़ैसला लो — जल्दबाज़ी नहीं भाई, फसल सब बताती है।",
    "CHR-RAJU": "अरे रुक भाई, मेरे पास एक धांसू आइडिया है! मैं हूं राजू, और इस बार पक्का जुगाड़ काम करेगा!",
    "CHR-GANESH": "अरे सुनो तो सही! आज सुबह मंडी में क्या गज़ब हो गया! ताज़ा माल है भाई, एक मिनट की देरी मतलब नुकसान!",
    "CHR-LAXMAN": "नमस्कार, मैं हूं लक्ष्मण। याद रखो—भाव से पहले क्वालिटी बोलती है! खेत में पसीना, मंडी में हिसाब, दोनों पक्के होने चाहिए।",
    "CHR-MOHAN": "राम-राम जी, मैं हूं मोहन। मेहनत के साथ हिसाब सही हो, तभी खेत टिकता है और परिवार आगे बढ़ता है।",
    "CHR-HARPAL": "नमस्कार! मैं हूं हरपाल। खेती में सही समय और तैयारी की कीमत, सोने से कम नहीं होती।",
    "CHR-BALWANT": "मैं हूं बलवंत! मुकाबला करना है तो मैदान में आओ—खेत में उतरोगे तो सब साफ़ हो जाएगा!",
    "CHR-SHANKAR": "राम-राम भाइयों, मैं हूं शंकर। सब्र मीठा होता है भाई—बिल्कुल गन्ने की तरह!",
    "CHR-SARPANCH": "शांति… शांति! मैं सरपंच बोल रहा हूं। कृषक विलेज में पहले सबकी बात सुनी जाएगी, फिर गांव का फ़ैसला होगा।",
    "CHR-DR-SHARMA": "नमस्कार, मैं डॉ. शर्मा हूं। याद रखिए, पत्ती का लक्षण देखना पहला कदम है—पक्का कारण जांच के बाद ही पता चलता है।",
    "CHR-MASTER-JI": "नमस्ते दोस्तों! मैं हूं मास्टर जी। तकनीक मुश्किल नहीं है—बस सही तरह से समझना होता है!",
    "CHR-CHACHA-JI": "सुनो रे नौजवानों… ये सिर्फ़ खेत नहीं, पूरा एक गांव है! और ज़मीन जल्दबाज़ी नहीं मानती!",
}


def load_api_key() -> str:
    key = os.environ.get("SARVAM_API_KEY", "").strip()
    if key:
        return key
    if ENV_PATH.exists():
        for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("SARVAM_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise RuntimeError("SARVAM_API_KEY not found in environment or .env")


def synthesize(api_key: str, text: str, model: str, speaker: str, cfg: dict) -> bytes:
    payload = {
        "text": text,
        "language_code": "hi-IN",
        "model": model,
        "speaker": speaker,
        "pace": cfg["pace"],
        "pitch": cfg["pitch"],
        "loudness": cfg["loudness"],
        "temperature": cfg["temperature"],
        "speech_sample_rate": 48000,
        "output_audio_codec": "wav",
        "enable_preprocessing": True,
    }
    req = urllib.request.Request(
        "https://api.sarvam.ai/text-to-speech",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "api-subscription-key": api_key,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return base64.b64decode(body["audios"][0])


def main() -> int:
    api_key = load_api_key()
    roster = json.loads(ROSTER_PATH.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    results = []
    for cid, cfg in roster["characters"].items():
        slug = cid.replace("CHR-", "").lower()
        text = SAMPLE_LINES[cid]
        out_path = OUT_DIR / f"{slug}.wav"

        used_model = "bulbul:v4-flash"
        used_speaker = cfg["v4_speaker"]
        try:
            audio = synthesize(api_key, text, used_model, used_speaker, cfg)
            status = "OK"
            err = ""
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")[:300]
            print(f"[WARN] {cid} v4-flash ({used_speaker}) failed HTTP {e.code}: {detail}")
            # Try v3 fallback
            used_model = "bulbul:v3"
            used_speaker = cfg["v3_speaker"]
            try:
                audio = synthesize(api_key, text, used_model, used_speaker, cfg)
                status = "OK_FALLBACK_V3"
                err = f"v4 failed HTTP {e.code}"
            except Exception as e2:
                results.append((cid, used_model, used_speaker, "FAILED", 0, str(e2)))
                print(f"[FAIL] {cid} v3 fallback ({used_speaker}) failed: {e2}")
                continue
        except Exception as e:
            results.append((cid, used_model, used_speaker, "FAILED", 0, str(e)))
            print(f"[FAIL] {cid} error: {e}")
            continue

        out_path.write_bytes(audio)
        results.append((cid, used_model, used_speaker, status, len(audio), err))
        print(f"[{status}] {cid} -> {out_path.name} ({len(audio):,} bytes) [{used_model}: {used_speaker}]")

    manifest_path = OUT_DIR / "samples-manifest.json"
    manifest_path.write_text(
        json.dumps(
            [
                {
                    "character_id": cid,
                    "file": f"{cid.replace('CHR-', '').lower()}.wav" if st.startswith("OK") else None,
                    "model": m,
                    "speaker": sp,
                    "status": st,
                    "bytes": sz,
                    "note": note,
                }
                for cid, m, sp, st, sz, note in results
            ],
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    ok_count = sum(1 for r in results if r[3].startswith("OK"))
    print(f"\nSummary: {ok_count}/{len(results)} samples generated.")
    return 0 if ok_count == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
