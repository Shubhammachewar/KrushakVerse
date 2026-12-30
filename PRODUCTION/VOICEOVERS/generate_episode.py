# Reusable Sarvam AI TTS & SRT generator for any Krushak Village episode script.
# Usage:
#   python3 PRODUCTION/VOICEOVERS/generate_episode.py KV-D001-M --dry-run
#   python3 PRODUCTION/VOICEOVERS/generate_episode.py --week1 --export-json PROMPTS/VOICE/week-01-lines.json
#   python3 PRODUCTION/VOICEOVERS/generate_episode.py KV-D001-M   (reads SARVAM_API_KEY from env or ../../.env)

import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROSTER_PATH = ROOT / "PROMPTS" / "VOICE" / "sarvam-voice-roster.json"
ENV_PATH = ROOT / ".env"

SPEAKER_MAP = {
    "सागर": "CHR-SAGAR",
    "राजू": "CHR-RAJU",
    "गणेश": "CHR-GANESH",
    "लक्ष्मण": "CHR-LAXMAN",
    "मोहन": "CHR-MOHAN",
    "हरपाल": "CHR-HARPAL",
    "बलवंत": "CHR-BALWANT",
    "शंकर": "CHR-SHANKAR",
    "सरपंच जी": "CHR-SARPANCH",
    "डॉ. शर्मा": "CHR-DR-SHARMA",
    "मास्टर जी": "CHR-MASTER-JI",
    "चाचा जी": "CHR-CHACHA-JI",
}

DIALOGUE_RE = re.compile(
    r"^([^(:\n]+?)(?:\s*\(([^)]*)\))?\s*:\s*[\"“](.+?)[\"”]\s*$"
)
SUBTITLE_RE = re.compile(r"^\[(\d{2}:\d{2}(?:\.\d{1,3})?)-(\d{2}:\d{2}(?:\.\d{1,3})?)\]\s+(.+)$")


def srt_time(mark: str) -> str:
    """Convert MM:SS or MM:SS.mmm to an SRT timestamp."""
    base, _, frac = mark.partition(".")
    return f"00:{base},{frac.ljust(3, '0')}"


def find_script(episode_id: str) -> Path:
    for folder in ("APPROVED", "DRAFT", "PUBLISHED"):
        cand = ROOT / "SCRIPTS" / folder / f"{episode_id}.md"
        if cand.exists():
            return cand
    raise FileNotFoundError(f"Script not found for {episode_id}")


def clean_spoken_text(raw: str) -> str:
    txt = raw.replace("**", "").replace("*", "").strip()
    return re.sub(r"\s+", " ", txt)


def parse_episode(script_path: Path) -> dict:
    lines = script_path.read_text(encoding="utf-8").splitlines()
    episode_id = script_path.stem
    title = ""
    dialogue = []
    subtitles = []

    scene_num = 0
    in_dlg_block = False
    in_subtitles = False

    for line in lines:
        stripped = line.strip()
        if line.startswith("TITLE:"):
            title = line.split(":", 1)[1].strip()
        if stripped.startswith("SUBTITLES:"):
            in_subtitles = True
            in_dlg_block = False
            continue
        if in_subtitles:
            if not stripped:
                continue
            m_sub = SUBTITLE_RE.match(stripped)
            if m_sub:
                subtitles.append(
                    {
                        "start": srt_time(m_sub.group(1)),
                        "end": srt_time(m_sub.group(2)),
                        "text": m_sub.group(3).strip(),
                    }
                )
                continue
            if stripped.endswith(":") and stripped.isupper():
                in_subtitles = False
            else:
                continue

        if stripped.startswith("SCENE "):
            m_sc = re.match(r"SCENE\s+(\d+)", stripped)
            scene_num = int(m_sc.group(1)) if m_sc else scene_num + 1
            in_dlg_block = False
            continue

        if stripped.startswith("- Dialogue:"):
            rest = stripped[len("- Dialogue:") :].strip()
            if rest:
                m = DIALOGUE_RE.match(rest)
                if not m:
                    raise ValueError(f"{episode_id} S{scene_num}: could not parse dialogue: {rest}")
                speaker_hi, direction, spoken = m.groups()
                cid = SPEAKER_MAP.get(speaker_hi.strip())
                if not cid:
                    raise ValueError(f"{episode_id} S{scene_num}: unknown speaker '{speaker_hi.strip()}'")
                dialogue.append(
                    {
                        "scene": scene_num,
                        "index": len(dialogue) + 1,
                        "character_id": cid,
                        "speaker_hi": speaker_hi.strip(),
                        "direction": (direction or "").strip(),
                        "text": clean_spoken_text(spoken),
                    }
                )
                in_dlg_block = False
            else:
                in_dlg_block = True
            continue

        if in_dlg_block:
            if stripped.startswith("- ") and not stripped.startswith("- Sound:"):
                item = stripped[2:].strip()
                m = DIALOGUE_RE.match(item)
                if not m:
                    raise ValueError(f"{episode_id} S{scene_num}: could not parse dialogue item: {item}")
                speaker_hi, direction, spoken = m.groups()
                cid = SPEAKER_MAP.get(speaker_hi.strip())
                if not cid:
                    raise ValueError(f"{episode_id} S{scene_num}: unknown speaker '{speaker_hi.strip()}'")
                dialogue.append(
                    {
                        "scene": scene_num,
                        "index": len(dialogue) + 1,
                        "character_id": cid,
                        "speaker_hi": speaker_hi.strip(),
                        "direction": (direction or "").strip(),
                        "text": clean_spoken_text(spoken),
                    }
                )
            else:
                in_dlg_block = False

    return {
        "episode_id": episode_id,
        "title": title,
        "script_path": str(script_path.relative_to(ROOT)),
        "line_count": len(dialogue),
        "dialogue": dialogue,
        "subtitles": subtitles,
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
        headers={"api-subscription-key": api_key, "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return base64.b64decode(body["audios"][0])


def write_srt(subtitles: list[dict], out_path: Path) -> None:
    blocks = []
    for i, sub in enumerate(subtitles, 1):
        blocks.append(f"{i}\n{sub['start']} --> {sub['end']}\n{sub['text']}\n")
    out_path.write_text("\n".join(blocks), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("episodes", nargs="*", help="Episode IDs (e.g. KV-D001-M)")
    parser.add_argument("--week1", action="store_true", help="Process KV-D001..KV-D007 (14 episodes)")
    parser.add_argument("--dry-run", action="store_true", help="Parse and validate only; no API calls")
    parser.add_argument("--export-json", type=str, help="Write parsed manifest JSON to path (relative to repo root)")
    parser.add_argument("--write-srt", action="store_true", help="Export draft .srt subtitle files into PRODUCTION/VOICEOVERS/{EP}/")
    args = parser.parse_args()

    roster = json.loads(ROSTER_PATH.read_text(encoding="utf-8"))["characters"]
    ids = list(args.episodes)
    if args.week1:
        ids = [f"KV-D00{d}-{s}" for d in range(1, 8) for s in ("M", "E")]
    if not ids:
        parser.error("Provide at least one episode ID or --week1")

    parsed = []
    for eid in ids:
        ep = parse_episode(find_script(eid))
        for item in ep["dialogue"]:
            if item["character_id"] not in roster:
                raise ValueError(f"{eid}: {item['character_id']} missing from sarvam-voice-roster.json")
        parsed.append(ep)
        print(f"[PARSED] {eid}: {ep['line_count']} spoken lines, {len(ep['subtitles'])} subtitle cues")

    if args.export_json:
        dest = ROOT / args.export_json
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(parsed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[WROTE] {dest.relative_to(ROOT)}")

    if args.write_srt:
        for ep in parsed:
            out_dir = ROOT / "PRODUCTION" / "VOICEOVERS" / ep["episode_id"]
            out_dir.mkdir(parents=True, exist_ok=True)
            srt_path = out_dir / f"{ep['episode_id']}.srt"
            write_srt(ep["subtitles"], srt_path)
            print(f"[SRT] {srt_path.relative_to(ROOT)}")

    if args.dry_run:
        return 0

    api_key = load_api_key()
    for ep in parsed:
        out_dir = ROOT / "PRODUCTION" / "VOICEOVERS" / ep["episode_id"]
        out_dir.mkdir(parents=True, exist_ok=True)
        manifest = []
        for item in ep["dialogue"]:
            cid = item["character_id"]
            cfg = roster[cid]
            slug = cid.replace("CHR-", "").lower()
            wav_name = f"s{item['scene']:02d}-l{item['index']:02d}-{slug}.wav"
            wav_path = out_dir / wav_name
            model = "bulbul:v4-flash"
            speaker = cfg["v4_speaker"]
            try:
                audio = synthesize(api_key, item["text"], model, speaker, cfg)
                status = "OK"
            except urllib.error.HTTPError:
                model = "bulbul:v3"
                speaker = cfg["v3_speaker"]
                audio = synthesize(api_key, item["text"], model, speaker, cfg)
                status = "OK_FALLBACK_V3"
            wav_path.write_bytes(audio)
            manifest.append({**item, "file": wav_name, "model": model, "speaker": speaker, "status": status, "bytes": len(audio)})
            print(f"[{status}] {ep['episode_id']} {wav_name} ({len(audio):,} bytes)")
        (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
