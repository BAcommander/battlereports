# Battle Reports

## Start a new report

Paste a YouTube battle report link into Codex in this checkout. The [BA Commander skill](skills/ba-battle-report/SKILL.md) uses a new folder per video, checks the footage against the lists and scorecard, and guides the edit through to an offline review package. For an explicit invocation, use `$ba-battle-report` followed by the URL. See [what carries over to another game](docs/next-report.md#starting-a-second-game) before adapting a renderer.

The [production workflow](skills/ba-battle-report/references/production.md) covers the renderer and evidence checks. The [data guide](skills/ba-battle-report/references/data.md) describes the reusable player. The intake helper needs yt-dlp for YouTube and FFmpeg for stills. Editing and rendering still require a Codex session. Follow the [production lessons](skills/ba-battle-report/references/finishing.md) for animation, scoring and final media checks. Run `python tools/test_battle_review.py` with Node and FFmpeg available to check offline intake, scoring order, timed source links, portable packaging and media validation offline.

## 40K in 10 · Blood Angels vs Necrons · Cut 28

**[Watch the 720p review](cut28/review/Blood-Angels-vs-Necrons-Cut28-720p.mp4)** · [Review and take notes](cut28/review/Review.html) · [Portrait fixes](cut28/review/Portrait-check.png) · [Launch kit](cut28/launch/README.md) · [Checks and rebuild](cut28/README.md)

**[Warhammer 40K on Your Coffee Break | Blood Angels vs Necrons](cut28/launch/title.txt)** · [Selected thumbnail](cut28/launch/Thumbnail.jpg)

All five rounds in 09:59. Cut 28 restores the miniature photographs in the opening, army shots, battle cards and review player. It keeps Cut 27’s approved soundtrack, captions and timings. Use the native 1080p master on the render PC for upload. The [handoff](PLAN.md) lists its location and the remaining publication checks.

## Blood Angels vs Necrons · Cut 27

**[Watch Cut 27](cut27/review/Blood-Angels-vs-Necrons-Cut27.mp4)** · [Review and take notes](cut27/review/Review.html) · [Captions](cut27/review/Blood-Angels-vs-Necrons-Cut27.srt) · [Rebuild and checks](cut27/README.md)

Cut 27 keeps the picture and timing of the last 09:59 VOX revision. Its single soundtrack is a new mix of six independent tracks, including the isolated Sawyer narration and all 22 Combat calls. No Dawn of War recording is used in this master. Older comparison files retain their original audio.

## Blood Angels vs Necrons · Cut 26

**[Listen to the new VOX](cut26/vox/saved/All-22.mp3)** · [22 timed WAVs and dry takes](cut26/vox/saved/README.md) · [Photo and audio rights checks](cut26/vox/RIGHTS.md)

Use the saved Combat voices for the next mix, including the Chaplain at 04:54 and “No Mercy!” at 06:53. The film and script editor below are the original comparison versions. They still contain game recordings.

**[Edit the VOX script](cut26/vox/Review.html)** · [Spreadsheet](cut26/vox/VOX-phrases.csv) · [Continue on another computer](cut26/vox/README.md)

Open `cut26/vox/Review.html` locally after pulling. Select **Audition** for the six test lines or **All calls** for all 22. **Save review** exports your wording and notes for import on another computer.

[Full 720p film](cut26/review/Sawyer-Full-720p.mp4) · [Open the review locally](cut26/review/Full.html) · [Rapid Ingress](cut26/review/Teleport-Full.mp4) · [A Grievous Blow](cut26/review/Grievous-Blow.mp4) · [Timed script](cut26/FULL.md) · [Checks and rebuild](cut26/README.md)

The **9:59 Sawyer · Grimdark** film combines the original score, live table exchanges and unit radio. Open `cut26/review/Full.html` in the checkout to compare narrators, jump to a specific line or save feedback. The 1080p masters, private recordings and generated ZIPs stay local. The [Sawyer workflow](skills/ba-battle-report/references/sawyer.md) covers recording in batches, reusing approved lines and checking the mix.

## Blood Angels vs Necrons · Cut 25

[Review Cut 25](cut25/review/Review.html) · [Full 720p film](cut25/review/Review-720p.mp4) · [12-second shooting check](cut25/review/Highlights.mp4) · [Cut 25 script](cut24/PLAN.md) · [Sawyer plan and checks](cut25/README.md)

[Cut 24](cut24/README.md) revises combat audio, Overwatch, the Nekrosor wound tracker, Centre Ground, the final score and the closing shot. [Cut 25](cut25/README.md) synchronises both Immortal volleys in The last hold. The 9:59 film keeps the local narration, live table audio, unit radio and original score. Open the player from a local checkout for voice switching, source jumps and notes. The 1080p masters and rebuildable review ZIPs stay local.

## Earlier edits and production lessons

The complete films above are ready for review. Earlier players require their archived local renders. The [media guide](docs/media-retention.md) lists the retired files, the backup procedure and the rules for future reviews.

| Edit | Production notes |
| --- | --- |
| 23–24 | [Reviewed narration](cut23/README.md), [revised combat and score](cut24/README.md), [timed script](cut24/PLAN.md) |
| 22 | [Voice review](cut22/narration/README.md), [narrator comparison](cut22/narration/audition/Compare.html), [original film score](cut22/review/The-Sixth-Point.mp3) |
| 18–21 | [Tactical overlays](cut19/README.md), [projected finish](cut20/README.md), [profiles and deployment](cut21/README.md) |
| 15–17 | [Story](cut15/README.md), [map annotations](cut16/README.md), [live conversations](cut17/README.md) |
| 12–14 | [Story pass](cut12/README.md), [battlefield animation](cut13/README.md), [sound and display](cut14/README.md) |
| 09–11 | [Evidence and scoring](cut09/evidence.md), [picture](cut10/README.md), [final mix](cut11/README.md) |
| 06–08 | [John's notes](cut06/feedback.txt), [unit voices](cut07/README.md), [charges and dice](cut08/README.md) |
| 02–05 | [Map](cut02/README.md), [photography](cut03/README.md), [live dice](cut04/README.md), [arrival and combat](cut05/README.md), [handoff](PLAN.md) |

[First score](score21/listen/The-Sixth-Point.mp3) · [Second score](score21/v2/listen/The-Sixth-Point-II.mp3) · [Sawyer opening](cut22/narration/audition/Sawyer-Dark.mp4)

## Andrew's miniature replay handoff

The [handoff review](docs/andrew-review.md) compares the supplied 2:30 miniature replay with the first edit. [Andrew’s original ZIP](references/Replay-map-tools.zip) preserves the map editor, position viewer, layout and instructions. Local copies are in `incoming/andrew/`, with the MP4 beside `Battlefield-positions.html`. Additional extracted material is in `analysis/andrew/`. Both local folders are excluded from Git.

## The Empty Corner · review cut 01

The five-minute film is archived. The [original player](review/Review.html) uses a local copy of `review/Replay.mp4`. Use the [SRT](review/Replay.srt) for editing.

[Draft 1 notes](draft1/NOTES.md) record the scoring checks, map alignment, visual decisions, assumptions and things to check in the next edit.

The [earlier terrain reference](references/layout-c-terrain.png) and [Layout C diagram](references/layout-c.png) are kept for comparison. Cut 02 uses [Andrew’s corrected ruins](cut02/assets/current-ruins.png).

The [stream](https://www.youtube.com/watch?v=OsyarzuMzEA), [John's list](https://pastebin.com/hc5RXvmD), [Andrew's list](https://pastebin.com/v3nM41vb) and the [end card](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s) inform the reconstruction. Layout C is rotated clockwise to match the overhead. Markers represent selected groups. Positions, paths and event timing are interpretive. The final moves from 04:32 are projected. The scores include 10 starting points per player. The supplied Dawn of War IV Blood Ravens screenshot provides illustrative red portrait cards.

## Rebuild cut 01 on Windows

Edit [timeline.tsv](timeline.tsv) for the narration, source seconds and scene copy. It uses a vertical bar as its delimiter. Edit [battle.py](battle.py) for unit poses, score changes and effects. Times are in seconds. Keep the scene count aligned with the focus list and card selection.

Run these PowerShell commands in the repo root with uv and Python 3.12. The renderer uses Windows fonts including Constantia, Bahnschrift and Consolas. This rebuild uses the saved narration. It needs no YouTube access or model downloads. Rendering replaces the files in `review/`.

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
New-Item -ItemType Directory -Force -Path work
Copy-Item -Path draft1/voice/*.wav -Destination work
.venv/Scripts/python.exe art.py
.venv/Scripts/python.exe sound.py
.venv/Scripts/python.exe replay.py render
.venv/Scripts/python.exe review.py
```

For a quick visual edit, copy `draft1/board.png` and `draft1/subs.json` into `work/`, then run `.venv/Scripts/python.exe replay.py 63 108 275`. Look for `work/test*.jpg`. After a full render, `.venv/Scripts/python.exe replay.py render 5 9` rebuilds just those scenes and assembles the full video from the cache. Scene indices start at zero.

## Change the cut 01 narration

Download the Kokoro [int8 model](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx) as `work/kokoro.onnx` and [voices](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin) as `work/voices.bin`. After a script or timing change, run `.venv/Scripts/python.exe voice.py` before `sound.py` and re-render. Each line prints the start time, spoken length and fraction of the available slot. Check any fraction over 1 for overlap. Voice clips are keyed to scene start seconds.
