# The Empty Corner · Cut 02

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

John’s Blood Angels face Andrew’s Necrons. The Nightbringer enters through an open corner, but the force sent to exploit it is a long way from support. The story follows the consequences on both flanks, ending with the second bike squad and the Inceptors scoring on opposite edges.

[Open the review player](review/Review.html) · 720p MP4 (local `review/Review-720p.mp4`) · [English captions](review/The-Empty-Corner.srt) · [Narration and source times](script.tsv) · [Next game](../docs/next-report.md)

![Opening frame from the review cut](review/Poster.jpg)

## Watch and leave feedback

Open `review/Review.html` in a desktop browser with the downloaded files together. The 1080p master `review/The-Empty-Corner.mp4` takes priority where present. A fresh checkout plays the included 720p version. Both last **6:55**. The portable `The-Empty-Corner-Review.zip` contains the player, 720p film, credits and captions. Extract the ZIP first, then open `Review.html`. Neither the master nor this duplicate package is tracked in Git.

- **Scenes** plays from any of 34 cuts. **13 checkpoints** pauses near Andrew’s corresponding overhead sighting. The scene link is the editorial reference. The checkpoint link goes to the time attached to Andrew's original still, sometimes a few actions later. The links need internet access. The film plays locally.
- Step one frame at a time or change playback speed. **Pause & add note** records minutes, seconds, frames, scene and source time. Type feedback after the stamp. **Download notes** saves a text copy. Browser storage is local to this page and can be cleared.
- The master has English narration and a second stereo music and effects mix. Both versions have visible captions. The master also carries a selectable English subtitle stream for editing. Leave subtitles off for normal viewing.

| Replay | Focus |
| --- | --- |
| 00:00 | The Nightbringer and the open corner |
| 00:20 | John’s Blood Angels, 1,995 points, 40 models |
| 00:40 | Andrew’s Necrons, 2,000 points, 53 models |
| 01:00–06:00 | Five rounds from deployment to the final tally |
| 06:00 | The cost of the gap |
| 06:15 | The distance from Necron support |
| 06:30 | The value of keeping the second bike squad mobile |
| 06:45–06:55 | Invite comments and subscribe to BA Commander |

## What to check in this cut

The [first draft](../draft1/NOTES.md) supplied the longer tactical explanation and the two-flank story. [Andrew’s replay](../docs/andrew-review.md) supplied the corrected terrain, checkpoints, miniature treatment, and several later corrections. His archive did not contain the renderer, audio sessions or complete motion data. This is a reconstruction of those decisions with new artwork, code and sound.

| Replay | Evidence and decision |
| --- | --- |
| 01:33–01:49 | Follow the upper right from [the bikes moving](https://www.youtube.com/watch?v=OsyarzuMzEA&t=2420s) to [the reserve arrivals](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3300s). The open-corner annotation should remain readable. |
| 03:20 | Use Andrew’s later account of five Immortals reanimating before the primary score. Compare [his checkpoint](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7140s). |
| 03:57–04:35 | Keep the explanation of whose turn it was when units fell and why that mattered for Purge the Foe. Check the [central attack](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9420s) and the change to 58–56. |
| 05:00 | Follow Andrew's later account of [Szeras falling](https://www.youtube.com/watch?v=OsyarzuMzEA&t=11020s). Both this and the reanimation details differ from the earlier draft and merit a player check. |
| 05:37 | The players [discussed the remaining moves](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s). The film labels this section **Agreed moves**. |
| 05:50–06:00 | Compare the [end card](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s) and the running score. Both use the same ledger in this cut. |

Scores are John / Andrew. Both start on 10. The round ends are **10–13, 29–34, 58–56, 79–71 and 95–89**. Timing of individual increments is editorial. Source links locate passages for review. The full 3:41:07 broadcast has not been independently re-audited.

## What the repo preserves

- [Andrew's archive](../references/Replay-map-tools.zip) includes the original map editor and battlefield viewer. His 2:30 MP4 stays locally in `incoming/andrew/` beside the viewer. The [geometry](assets/Replay-layout.json), [terrain](assets/current-ruins.png), [13 stages](assets/stages.json) and [original captions](assets/replay.srt) are available separately. Stage image paths refer to the optional extraction under `analysis/andrew/`, created by `node tools/inspect-andrew.mjs` after extracting the ZIP into `incoming/andrew/`.
- [show.py](show.py) assigns 93 local identities using squad, model type and ordinal, consolidates changing squad keys across reserves, and estimates missing poses before losses. The [Blood Angels](../references/blood.txt) and [Necron](../references/necrons.txt) rosters anchor the counts. Identities within a squad, hidden positions, inter-shot paths and effect times are inferred. The animation interpolates in viewer space and does not solve collisions. Units can therefore appear to pass through scenery.
- [film.py](film.py) draws the corrected map, six objectives, a moving camera, individual bases, portraits, focus labels, impacts, reanimation cues and the score. Review checkpoints are aligned to the new narration using [review.py](review.py). Different units reach a saved state at slightly different times.
- [Photo sources and crops](photos.json) record Games Workshop's Warhammer Community photographs, including the [Sanguinary Guard](https://www.warhammer-community.com/en-gb/articles/vUJHzBD6/blood-angels-reveals-angelic-visions-descend-to-rout-the-enemies-of-baal/) and [Nightbringer](https://www.warhammer-community.com/en-gb/articles/v0ohrzf9/saturday-pre-orders-reclaim-the-500-worlds-of-ultramar-with-captain-titus/). [plates.py](plates.py) isolates the studio images and grades several generic Space Marine photos towards crimson. The portraits are illustrative. Thirteen model types use photo tokens and ten use simple map symbols. No generated miniature illustrations are used in this edit. The original viewer retains Andrew’s artwork. Photo credits document provenance. Publication permissions have not been checked.
- [narrate.py](narrate.py) blends three Kokoro voices, lowers the register and times phrases individually. [mix.py](mix.py) synthesises a D minor score with strings, choir, bells and percussion. It lowers the music during speech and uses the same event timings as the picture. The encoded narration mix measured −14.4 LUFS integrated with a −4.5 dB true peak.

## Rebuild on Windows

Run PowerShell from the repo root. Use Python 3.12, the Windows fonts Constantia, Consolas and Bahnschrift, and FFmpeg with ffprobe on PATH. The stored photographs and voice takes allow an offline rebuild once dependencies are installed. Use the first two commands only when setting up a new environment.

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
.venv/Scripts/python.exe cut02/plates.py
.venv/Scripts/python.exe cut02/mix.py
.venv/Scripts/python.exe cut02/film.py render
.venv/Scripts/python.exe cut02/film.py assemble
.venv/Scripts/python.exe cut02/film.py proxy
.venv/Scripts/python.exe cut02/review.py --pack
.venv/Scripts/python.exe cut02/check.py --master --decode
```

For stills, run `.venv/Scripts/python.exe cut02/film.py 95 109 266 358` after preparing the plates. Look for `work/proof*.jpg`. After a full render, `film.py render 26 27 33` replaces only those zero-based scenes in the cache. Run assemble, proxy, review and checks again. A score or camera change may span multiple scenes. Keep the timing cues in `show.py`, the panel reveals in `film.py` and the narration in sync. The explicit MP4 movie timescale preserves chapter boundaries in FFmpeg 9.

For a script change, separate phrases with ` / ` in the pipe-delimited `script.tsv`. Put the Kokoro [model](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx) and [voices](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin) at `work/kokoro.onnx` and `work/voices.bin`. Run `.venv/Scripts/python.exe cut02/narrate.py 405` for the scene that starts at second 405, or omit the number for all takes. If changing the voice blend, update the phrase cache version in that script. Rebuild from the mix step so the displayed captions, audio, scene links and exported files agree.

The checks cover the archived layout, count and bounds of assigned model positions, running totals, phrase timing, captions, source navigation and video metadata. With `--decode` they also decode all frames and audio streams. They cannot verify the historical accuracy of inferred moves.
