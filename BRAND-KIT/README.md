# Brand Kit

> **Status:** Logo and colours `APPROVED` by the project owner on 2026-12-27, along with the LinkedIn cover (`social/linkedin-cover-4200x700.jpg`) and the three YouTube playlist covers (`social/youtube-playlist-*.jpg`). Character name labels are still `DRAFT`. The show name stays Krushak Village (owner's decision, 2026-12-25).
> See everything at once: [previews/brand-sheet.png](previews/brand-sheet.png). See it on a real episode: [KV-D001-M-veo-draft-v3.mp4](../PRODUCTION/EDITED-VIDEOS/KV-D001-M-veo-draft-v3.mp4).

## The idea

In Hindi, letters hang from a line on top (the shirorekha). In this brand **that line is the ground, and the village stands on it.** Every graphic moves the same way: the gold line draws first, then the name, list or logo hangs from it.

## Brand one episode

The input must be a clean edit with **no burned-in subtitles**.

```powershell
node BRAND-KIT/apply.mjs KV-D001-M --video path/to/clean-edit.mp4
```

It reads the episode's `.srt`, script and voice lines, then adds:

| What | When | Taken from |
|---|---|---|
| Series badge and content pillar | First 3 seconds, over the hook | `DAY / CONTENT PILLAR` in the script |
| Character name | The first time each character speaks | `PROMPTS/VOICE/week-XX-lines.json` |
| Subtitles | Whole episode | `PRODUCTION/VOICEOVERS/<ID>/<ID>.srt` |
| Gamcha wipe and end card | Last line, then 3.5 seconds | `M` gives the morning card, `E` the evening card |

Output: `PRODUCTION/EDITED-VIDEOS/<ID>-branded.mp4`. Options: `--out`, `--pillar`, `--srt`, `--no-names`, `--no-badge`, `--no-endcard`, `--only 0-5` (quick test of a few seconds).

## Use the files in an editor

`video/*.mov` are transparent ProRes 4444 clips, 1080×1920, 24 fps. Drop them on a track above the footage at 100% scale; they are already in position.

| File | Use |
|---|---|
| `badge-<pillar>.mov` | First 3 seconds only |
| `name-CHR-<NAME>.mov` | Once per character, on their first line |
| `wipe-gamcha.mov` | Place it so the footage cut falls on its frame 9. Once or twice per episode |
| `checklist-KV-D001-E.mov` | Evening teaching list. Text and timing are set in `build.mjs` |
| `note-kvk.mov` | Any episode with crop advice |
| `endcard-morning.mp4`, `endcard-evening.mp4` | Full-frame ending, no sound |

## Colours

| Name | Hex | Use |
|---|---|---|
| खपरैल (roof tile) | `#A94B2A` | Lead colour: signboards, call to action, avatar |
| बरगद (banyan) | `#143F2B` | Dark ground, text on light |
| चूना (lime-wash) | `#F7F0E1` | Light ground, text on dark |
| धूप (sunlight) | `#FFC30D` | The line and the sun. Same gold as Krushak Media. Never text on light |
| टपरी (tea stall) | `#2F6069` | Comedy episodes |
| गमछा (gamcha) | `#B3262E` | The check pattern only |
| सागवान (teak) | `#3B271B` | Secondary text on light |

Pillar and character colours are in [brand.json](brand.json). Character colours follow each approved outfit.

## Type

- **Khand Bold:** names, titles, cover hooks. Shared with Krushak Media.
- **Noto Sans Devanagari 700 and 800:** subtitles (62 px), roles, lists. Nothing on video goes below 36 px.

Both fonts are under the SIL Open Font License and are in [fonts/](fonts/).

## Rules

- **Never open on the logo.** The hook starts at 0:00; the badge sits on top of it.
- **Subtitles end at y = 1530.** Instagram, YouTube and Facebook cover the area below that with captions and buttons. `visual-style.md` currently says bottom 18%, which falls inside that covered area.
- Keep all text between x = 72 and x = 950.
- Do not put the logo on a busy photo without a dark green fade behind it.
- Do not recolour, tilt or outline the logo. Use the `mono` files for one-colour printing.
- Do not use the Krushak Media shield as this show's avatar, or this emblem on @krushak.agro.
- Never generate the logo or text inside AI images or video. Add them in the edit.

## Change something

Edit [brand.json](brand.json), then:

```powershell
node BRAND-KIT/build.mjs
```

```powershell
node BRAND-KIT/check.mjs
```

`check.mjs` fails if text contrast drops below 4.5:1, a letter is missing from the font, a name runs under the platform buttons, or a clip has the wrong length. Needs Node, ffmpeg, Chrome, and the HyperFrames CLI (`npm i -g hyperframes`).

## The show name: Khetipur proposal (`REJECTED` 2026-12-25, kept for reference)

**Krushak Village is usable, but Khetipur (खेतीपुर) is stronger.** Compare: [previews/name-comparison.png](previews/name-comparison.png).

| | Krushak Village | Khetipur |
|---|---|---|
| Everyday Hindi | कृषक is formal; people say किसान | खेती is an everyday word |
| Spelling when searching | Hindi speakers type "Krishak" | Spelled as it sounds |
| Sounds like | A project title, half English | A real village: -pur means town |
| Next to Krushak Media (@krushak.agro, Marathi) | Easy to mix up | Clearly its own show |
| Fits the tagline | Yes | Yes, repeats खेती |
| YouTube handle, checked 2026-12-25 | `@krushakvillage` free | `@khetipur` taken, `@khetipurshow` free |
| `.com`, checked 2026-12-25 | Not registered | Not registered |

Not checked: Instagram and Facebook handles, and the trademark register. Check both before announcing any name.

To switch the graphics, set `"activeName": "khetipur"` in `brand.json` and rebuild. Scripts, voice lines and documents need a separate edit: the current name is in 62 files, and voice lines that say "कृषक विलेज" must be recorded again.
