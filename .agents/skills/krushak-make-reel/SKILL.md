---
name: krushak-make-reel
description: Edits Google Flow / Veo clips into a finished Krushak Village reel with approved Sarvam voices, lip timing, Hindi subtitles, brand graphics, music and end card. Use when asked to make, build, edit, fix or rebuild a day's morning or evening reel, or to find the clips and make the reel.
---

# Make a Reel

This is the method behind the approved reels. `starter/` holds the scripts from `KV-D009-E` as a worked example, so **the times, words and sounds in them belong to that episode and must be replaced**. The scripts used for every earlier reel are in `PRODUCTION/EDIT-SOURCES/<ID>/`.

Needs the programs in `PROJECT-MEMORY/SETUP.md`. Use Git Bash. On Windows, first run `export PYTHONUTF8=1 PYTHONIOENCODING=utf-8 HF_HUB_OFFLINE=1`.

## 1. Check the inputs

- The approved script, the storyboard, and the clips in `PRODUCTION/SCENES/<ID>/`. Clips often have Flow's names, so look at frames and listen with `asr.py` to match each one to its shot.
- Look for faults: wrong props, microphones, writing, odd eyes or hands, a missing Hindi line. If one cannot be fixed in the edit, write a retake prompt (`krushak-new-episode`).

## 2. Start the work folder

```bash
ID=KV-D010-M
mkdir -p PRODUCTION/WORK/$ID
cp .agents/skills/krushak-make-reel/starter/* PRODUCTION/WORK/$ID/
python PRODUCTION/VOICEOVERS/generate_episode.py $ID
cp PRODUCTION/VOICEOVERS/$ID/*.wav PRODUCTION/WORK/$ID/
```

The voice tool uses the online Sarvam account and overwrites that episode's voice files. Skip that line if approved voices already exist. Do not add `--write-srt` when the tool reports 0 subtitle cues, as it does for `KV-D010-M`: it would replace the subtitle file with an empty one. `tl.py` makes the real subtitles. Copy the clips into the work folder as `s1a.mp4`, `s2a.mp4` and so on, then work there. Git ignores `PRODUCTION/WORK/`.

## 3. Build, in this order

| Step | File | What it does, and what to change |
|---|---|---|
| Word times | `al.py 0`, `1`, `2` | Finds when each word is spoken. Replace `TX` with each voice and clip and its exact text. The three parts can run together |
| Timeline | `tl.py` | The one place for every time: `NF` (frames), `END` (end card), `P` (voice pieces: file, speed, from, to, reel time), `S` (shots), `CUE` (subtitle groups), and the word-start corrections |
| Lip match | `dtw.py` | Matches voice to clip. Replace the shot list `J`. Run it, then run `tl.py` to write `words.json` and `subs.srt` |
| Picture | `bash render.sh a b c d e`, then `bash base.sh` | Retimes the shots and joins them into `base.mp4`. `slow.py` lists parts that would look frozen |
| Sound | `snd.py`, then `bash loud.sh` | Voices, tune and effects, then loudness. Change the shot times, effects and random seed. The bucket, clink and splash sounds belong to `KV-D009-E` |
| Graphics | `overlay.mjs` through `bash ov.sh` | Hook, badge, name labels, cards, subtitles and end card, saved as `m1.mp4`. Change the text, times and `END` |

If the length is not 900 frames, also change `900` in `ov.sh` and `overlay.mjs`, and `902` and `range(11)` in `fin4.py`.

House style: 1080×1920, 24 fps, about 37 seconds. The hook starts at 0:00, never the logo. Each name label appears once. Crop advice gets the KVK note. The end card asks a question. Crop shots from the bottom-right corner, as `shots.py` does, so the Veo mark stays in the picture.

## 4. Check before showing it

- `fin4.py`: no still frames before the end card, no black edges, cuts only where planned.
- `sync.py`: lip match for each shot. The approved Day 9 reels scored mostly 0.65 to 0.93, within about 30 ms. Noise in a clip lowers the score, so also look at the mouth in stills.
- Loudness near -14 LUFS. The frame count and length are right.
- `asr.py` on the finished sound hears every line.
- Look at stills from every shot: subtitles readable and spelled correctly, graphics not covering faces, Veo mark visible, props and towel sides steady.
- Say honestly what you could not check, such as how the sound feels to a listener.

## 5. Save

1. Copy `m1.mp4` to `PRODUCTION/EDITED-VIDEOS/<ID>-veo-draft-v1.mp4`. Use the next version number for a change; never overwrite an approved video.
2. Copy `subs.srt` to `PRODUCTION/VOICEOVERS/<ID>/<ID>.srt`.
3. Copy the scripts and small `.json` files, not video or sound, to `PRODUCTION/EDIT-SOURCES/<ID>/`.
4. Make the kit with `krushak-publishing-kit`, and update the records to `READY FOR APPROVAL`.
5. Ask the owner to approve the reel. After a yes, use `krushak-record-approval`.

If you find a better way to do a step, update this file and `starter/`.
