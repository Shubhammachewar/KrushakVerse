# Setup on a New Computer

Copy the whole folder, or clone the repository. Check `git status` on the old computer first: files that were never committed and pushed are missing from a clone.

## Programs

These versions worked on 2026-12-30 (Windows 11). Newer ones will probably work too.

| Program | Version | Needed for |
|---|---|---|
| Git for Windows (with Git Bash) | any | The `.sh` editing scripts |
| Node.js | 26.13 | Brand kit, publishing kit, graphics |
| HyperFrames CLI (`npm i -g hyperframes`) | 0.10.63 | Drawing graphics and covers |
| Google Chrome or Edge | any | Drawing graphics and covers |
| ffmpeg and ffprobe, on the PATH | 9.1 full build | All video and sound work |
| Python | 3.11 | Voices and reel editing |
| Python packages: `numpy scipy Pillow faster-whisper` | 2.4.6, 1.17.1, 13.0.0, 1.2.1 | Reel editing |

- `faster-whisper` needs its `medium` model. The scripts expect it to be downloaded already.
- If Chrome or HyperFrames is somewhere unusual, set `CHROME_PATH` or `HYPERFRAMES_HOME`.

## Secret key

The voice tool needs `SARVAM_API_KEY`, either as an environment variable or in a `.env` file in the project's main folder. Git ignores `.env`. **The key is not saved in this folder**, so the owner must add it on each new computer.

## Accounts

The owner signs in to Google Flow, Instagram, Facebook, YouTube and LinkedIn. No sign-ins are stored here.

## How agents load these files

| App | Rules and memory | Skills |
|---|---|---|
| Claude | `CLAUDE.md`, which loads `AGENTS.md` and this folder | `.claude/skills/`, short pointers to `.agents/skills/` |
| Antigravity | `AGENTS.md` and `GEMINI.md` | `.agents/skills/` |

Open the project's main folder itself in the app, not a folder above it. Edit skills only in `.agents/skills/`. If you add a skill or change its description, make the same change to its pointer in `.claude/skills/`.
