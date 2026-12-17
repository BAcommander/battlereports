# Battle report handoff

**Cut 07** is the current review edit. [Open the player](cut07/review/Review.html), [read the 42-scene script](cut07/PLAN.md) or [rebuild the film](cut07/README.md#rebuild-on-windows). It uses [Cut 06](cut06/README.md) for the backing and unchanged scenes. The instructions below preserve the original Cut 05 workflow and private audio transfer.

## Pick up Cut 07 on another PC

Open [Review.html](cut07/review/Review.html) from disk after cloning or pulling. The player falls back to the included 720p copy when the local 1080p master is absent. The [one-minute reel](cut07/review/Highlights.mp4) gives a quick check of thirteen changes. Export browser notes separately before switching machines.

The [Cut 06 feedback](cut06/feedback.txt), [Cut 07 change log](cut07/README.md#johns-review-notes) and [production lessons](docs/next-report.md#lessons-from-cuts-06-and-07) explain the decisions. Both cuts include the dry takes needed for playback and rebuilding. The original microphone and unit dialogue slots stay fixed. The backing comes from the two Cut 05 mixes and can contain residual narration.

For a portable ZIP from the checkout, run `python cut07/review.py --pack` from the repo root. Substitute `cut06` for the earlier cut. To check a fresh checkout with FFmpeg on PATH, run `python cut07/check.py --decode --pack` after packaging. For the full 1080p render, follow the [Cut 07 rebuild](cut07/README.md#rebuild-on-windows).

## Pick up Cut 05 on another PC

**Blood Angels vs Necrons** · BA Commander · 8:40 · 1080p24 · 17 December 2026

Cut 05 is finished and ready for review. The film and production files landed in [f344d15](https://github.com/BAcommander/battlereports/commit/f344d15dc1c740d19605da2a2f737cbf1fa307bb). This handoff adds the complete plan and repeatable checks. Earlier cuts stay in place because the renderer uses them.

**[Complete 42-scene plan and timed script](cut05/PLAN.md)** · [What changed](cut05/README.md) · [Audio cue sheet](cut05/audio-cues.csv) · [Lessons for the next report](docs/next-report.md)

## First five minutes on the other PC

1. For a new checkout run `git clone https://github.com/BAcommander/battlereports.git` and open the resulting folder. For an existing clean checkout on `main`, run `git pull --ff-only origin main`. Run the commands below at the repository root.
2. Open [cut05/review/Review.html](cut05/review/Review.html) **from disk**. The committed 720p film, alternate male mix, cards, captions and reference lists work offline. The page uses the 1080p master first if present. No Python, game installation or new download is needed to review.
3. Use **Review a moment** for the reserve entrance, Ballistus, Thunderstrike or four live rolls. Compare **Female** and **Male** with **↶ 8 seconds**. Step a frame at a time, use **Pause & add note** and **Download notes**. Browser notes stay on that device until exported. Bring any saved notes separately.
4. For the exact finished 1080p file, copy `cut05/review/Blood-Angels-vs-Necrons-Cut05.mp4` from the first PC to the matching folder or rebuild it below. The one-minute `Highlights.mp4` and the portable review ZIP are also local exports. Regenerate the ZIP from the checkout with `python cut05/review.py --pack`.

## What to do next

John’s [Cut 05 review notes](cut06/feedback.txt) led to [Cut 06](cut06/README.md). Check the four dice moments at full resolution, listen for unit dialogue over the score and confirm the score changes against the broadcast. Collect feedback with film time, source time and the intended change.

The original five-minute battle idea grew to 8:40 to give the actual table calls, reactions and score consequences time to land. Keep a short edit possible by cutting repetition first. Preserve the reason each roll matters.

| Film time | Purpose | Review |
| --- | --- | --- |
| 00:00–00:20 | Matchup and mission | Show both factions, no episode number or early plot reveal. |
| 00:20–01:00 | Twenty seconds per army | John, 1,995 points and 40 models. Andrew, 2,000 points and 53 models. |
| 01:00–01:38 | Deployment and first round | Show the Invader ATV inside the upper-right home ruin. Check the space beyond the wall. |
| 01:38–03:41 | Round two | Watch the [12-second entrance](cut05/PLAN.md#scene-09) from 01:40, the Ballistus at 02:23 and the hammer count at 03:07. |
| 03:41–05:50 | Round three | Follow reanimation before scoring, the capped intervention, four ones and the separate 5+ throw. |
| 05:50–06:46 | Round four | Show the failed Overwatch, the exposed Guard and the home raid. |
| 06:46–07:35 | Round five | Check the redraw, centre and agreed ending. Label the agreement at 07:22. |
| 07:35–07:45 | Final score | Let the last points land before showing the winner. |
| 07:45–08:30 | Lessons | Screen the landing zone, keep the shard supported, save the second bike pack. |
| 08:30–08:40 | Close | John's own keyed banner, click and bell. The 25,000 count is baked in. |

### Score and evidence

| Checkpoint | John · Blood Angels | Andrew · Necrons |
| --- | ---: | ---: |
| Start | 10 | 10 |
| Round 1 | 10 | 13 |
| Round 2 | 29 | 34 |
| Round 3 | 58 | 56 |
| Round 4 | 79 | 71 |
| Final | 95 | 89 |

Use the [livestream](https://www.youtube.com/watch?v=OsyarzuMzEA), [John's list](references/blood.txt), [Andrew's list](references/necrons.txt), [agreed moves](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s) and [scorecard](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s). Round totals are fixed. Intermediate points, routes, flashes, control rings and obscured positions are editorial reconstructions. An opportunity to use a stratagem is insufficient evidence of a spend. Check ambiguous commentary and costs against the linked source. Check permissions for broadcast, game audio, studio photography and channel assets before publishing.

Andrew's [original tools](references/Replay-map-tools.zip), [layout](cut02/assets/Replay-layout.json), [corrected terrain](cut02/assets/current-ruins.png), [13 sightings](cut02/assets/stages.json) and [replay captions](cut02/assets/replay.srt) are tracked. [Andrew's original review](docs/andrew-review.md) also mentions local scratch files. His viewer's replay links require his separate original MP4 beside the extracted HTML. Cut 05 playback is independent of that MP4.

## Rebuild and edit

The production PC used Python 3.12.14, FFmpeg 9.0 full with ffprobe, rubberband, colorkey and despill, and Windows Constantia, Bahnschrift and Consolas fonts. Use a fresh virtual environment on the other machine. Use `python` in place of `py -3.12` if Python 3.12 is already selected.

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe cut05/handoff.py
.venv/Scripts/python.exe cut05/check.py --decode
```

For a picture check without the game library, run these commands. The resulting stills go to `work/cut05/proof*.jpg`.

```powershell
.venv/Scripts/python.exe cut04/plates.py
.venv/Scripts/python.exe cut04/prepare.py
.venv/Scripts/python.exe cut05/prepare.py
.venv/Scripts/python.exe cut05/render.py 5 68 107.8 143.5 191.5 238.5 269 295 516
```

### Private audio for a full remix

The original library stays outside Git. Either point `DOW4_SOUNDS` at the full extracted folder or transfer just the used clips. A pack is available on the production PC at `work/cut05/Cut05-private-audio.zip`. To recreate it there, run `.venv/Scripts/python.exe cut05/handoff.py --pack-audio` with the original library available. It checks the indexed sizes and creates a ZIP with 109 WAVs and a reduced index. Keep that ZIP private.

On the other PC, put the ZIP in `work/cut05` after running the checks above. Extract once into a new folder. Set the variable again in each new shell, using the directory that directly contains `_extracted_files.csv`.

```powershell
Expand-Archive -LiteralPath work/cut05/Cut05-private-audio.zip -DestinationPath work/cut05/audio
$env:DOW4_SOUNDS = (Resolve-Path work/cut05/audio).Path
.venv/Scripts/python.exe cut05/handoff.py --check-audio
```

Follow the [full build sequence](cut05/README.md#rebuild-on-windows). If you already prepared the images and tray frames above, start at `mixdown.py`. The first render on another PC needs all 42 scenes. Later, `render.py render 9 11` updates just scenes 09 and 11. Reassemble the master, review copy, highlights and pack after picture changes. The complete checkout needs no original tray downloads, Kokoro weights or Steam installation for a rebuild with the supplied takes and transfer pack.

### Where to change things

| Intent | Files and dependencies |
| --- | --- |
| Understand a scene | [Complete edit](cut05/PLAN.md) shows the effective narration, captions, panel, table audio, CP cards and broadcast links. [Final SRT](cut05/review/Blood-Angels-vs-Necrons-Cut05.srt) contains 166 timed entries. |
| Change narration | [Cut 05 timeline](cut05/timeline.py) inherits [Cut 04 script](cut04/script.tsv) and [clock](cut04/story.py). Scene 09 at second 98 uses [performance.py](cut05/performance.py) and [098.json](cut05/voice/098.json). Audio filenames use start seconds. Render commands use scene indices. |
| Change a performance | Existing dry takes are tracked. For new speech only, fetch the [Kokoro files](cut02/README.md#rebuild-on-windows) into `work/kokoro.onnx` and `work/voices.bin`. Run `cut05/performance.py` for both entrance takes. The other 41 scenes use [Cut 04 narration](cut04/narrate.py). Preserve the earlier cut by adding overrides in a new cut when revising. |
| Correct positions or scoring | [Tracks, camera and points](cut03/show.py) build on the original sightings. [Film clock](cut04/story.py) maps replay time to film time. Keep the source seconds distinct. Preserve original observations and document corrections. |
| Change dice, portraits or effects | [Tray preparation](cut05/prepare.py), [photo credits and crops](cut04/photos.json), [renderer](cut05/render.py). Rebuild the plates when changing photos. Check the full screen, sidebar and miniature token independently. |
| Change audio | [Decisions and unit lines](cut04/voices.py), [new contact line](cut05/timeline.py), [base cues](cut03/cues.py), [film cues](cut04/soundtrack.py), [mixer](cut05/mixdown.py) and [cue sheet](cut05/audio-cues.csv). New clip IDs can require a fresh private pack from the full library. |
| Change review or exports | [Player](cut05/review/Review.html), [review data generator](cut05/review.py), [one-minute sample](cut05/sample.py), [validation](cut05/check.py) and [handoff generator](cut05/handoff.py). |

### Checks before the next push

- Run `python cut05/handoff.py --write` after timeline or cue changes. Run it without flags to check the generated plan and CSV for drift. Edit source files first.
- Run `.venv/Scripts/python.exe cut05/check.py --master --decode --pack` after a full build. Expect 12,480 frames, 520 seconds, 14 chapters, three master audio tracks, 23 portraits, 20 vox lines, 10 decisions, four live inserts and five tray-frame comparisons. Verify the last 5+ throw separately.
- Check the full master at 100% and the player at phone size. Listen to both narrator versions through the transitions. Export notes and verify the portable ZIP in an extracted folder.
- Keep `work/`, model weights, raw game audio, original long videos and local master exports out of the commit. Keep the updated review player, 720p copy, alternate audio, captions, sources, plan and [learnings](docs/next-report.md) together.
