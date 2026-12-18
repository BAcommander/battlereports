# Blood Angels vs Necrons · Cut 05

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Other PC setup and project status](../PLAN.md) · [42-scene plan with dialogue and source times](PLAN.md) · [All 250 game audio cues](audio-cues.csv) · [Lessons to carry forward](../docs/next-report.md#lessons-from-cut-05)

[Open the review player](review/Review.html) or watch the 720p review copy (local `review/Review-720p.mp4`). The local files `review/Blood-Angels-vs-Necrons-Cut05.mp4` and `review/Highlights.mp4` are the full 8:40 master and a one-minute detail check at 1920 × 1080 and 24 fps. The master has female and male narration mixes, a third music and effects track and timed English captions. The review player also supports both voices, frame stepping and timecoded notes. Extract the portable review ZIP before opening its HTML file.

## What to review

| Film time | Moment | What changed |
| --- | --- | --- |
| 01:00 | Deployment | Movement fades behind individual models. Arrivals and teleports break their trails. John's original ATV correction remains in the home ruin. |
| 01:40 | Reserves | Two seconds of falling light and music, two seconds of rumble and green fractures, a two-second push into the deployment zone, a three-second photographic portrait, then three seconds back on the map. The music hits at 01:46.69. A Dreadnought reports contact at 01:49.70. |
| 02:21 | Ballistus | The flash, burning hull and smoke stay at the last sighting. Labels leave the impact area clear. |
| 02:52 | Thunderstrike | Timed projectiles, flashes, plasma and impacts track the miniatures. The picture shakes briefly on selected impacts. Scores and subtitles stay fixed. |
| 03:07 | [Nine hammers](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5789s) | Hold the settled tray through John's six-hit call. The intervening discussion was cut in the original sound edit. |
| 03:53 | [Reanimation](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6877s) | Let Andrew count the 2D3 roll before showing five returning Immortals. Green light connects the Reanimator and then the orb to the formation on the map. |
| 04:26 | [Heroic Intervention](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7623s) | John calls eight. The move is capped at six inches. The dice settle on the left edge of the camera. |
| 04:51 | [The final saves](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8021s) | Hold the actual four ones, ring their positions, then switch to the separate 5+ roll. Wait for the table to call the result. |

Choose **Review a moment** to go directly to the changes. **Dice** links to each original broadcast passage. The text below the player follows the current spoken line so it cannot reveal an outcome ahead of the audio.

## Limits of the reconstruction

The 720p feed previously supplied a 320 × 176 inset that filled 860 × 473 pixels, a 2.69× enlargement. [prepare.py](prepare.py) takes a 492 × 270 crop at (1418, 6) from the 1080p broadcast, with light sharpening and no resize. [render.py](render.py) draws those pixels one-to-one in the master. The 720p player copy downscales the whole film. Some pips are still soft, particularly the red dice. The players' audio confirms the totals. The four large die symbols and gold rings are explanatory graphics. A dedicated full-resolution tray recording would improve future reports.

The [Cut 04 source notes](../cut04/README.md) cover both lists, the ten decisions, footage, photographs and game audio. The reconstruction preserves the 13 checkpoints, 93 model identities, 23 photographic unit types and 95–89 finish. The new unit reaction brings the total to 20. It comes from John's local Dawn of War 4 library and is dramatised. The 202 timed sound cues retain their existing sources. New narration and a synthetic bass swell are timed to the reserve arrival. The miniature photographs are unchanged.

Red and green objective arcs show the editorial reading of control. Split arcs mark a fight around the point. Brass leaves control unspecified. These cues, flight paths, wrecks, intermediate positions and timing are illustrative. The score comes from the existing reconstruction and scorecard. Review any uncertain decisions against the source links before release. The final agreed moves remain labelled.

## Rebuild on Windows

The [private audio transfer instructions](../PLAN.md#private-audio-for-a-full-remix) cover the 109 source files used here. A clean export of the tracked dependencies was tested with that subset in a different folder. All three remixed WAVs and nine freshly rendered reference frames matched the production files by SHA-256. The 720p review copy also decoded and passed the portable ZIP checks with no master present.

Use the [Cut 04 dependencies](../cut04/README.md#rebuild) and keep Cuts 02–04 in place. The checked-in replacement takes and four short tray crops are sufficient. The full local mix needs the Dawn of War library and its index under `G:\AI\dow4 sounds` or `DOW4_SOUNDS`. From the repo root run the following commands.

```powershell
.venv/Scripts/python.exe cut04/plates.py
.venv/Scripts/python.exe cut04/prepare.py
.venv/Scripts/python.exe cut05/prepare.py
.venv/Scripts/python.exe cut05/mixdown.py
.venv/Scripts/python.exe cut05/render.py render
.venv/Scripts/python.exe cut05/render.py assemble
.venv/Scripts/python.exe cut05/render.py proxy
.venv/Scripts/python.exe cut05/sample.py
.venv/Scripts/python.exe cut05/review.py --cards --audio --pack
.venv/Scripts/python.exe cut05/check.py --master --decode --pack
```

The renderer reuses the unchanged opening, army, final score and banner scenes when the Cut 04 cache exists. Use `render.py 105.5 107.8 109.8 143.5 240.4 295` for stills and `render.py render 9 11` for selected zero-based scene numbers. Regenerate the assembly, proxy, sample and review pack after changing frames. The generated master, ZIP and one-minute sample stay local.

To regenerate the two entrance takes, put the [Kokoro files](../cut02/README.md#rebuild-on-windows) in `work`, run `cut05/performance.py` and remix. Other takes and the original live microphones come from Cut 04. To recrop the tray, supply 1080p excerpts starting at the stream seconds in [prepare.py](prepare.py) as `work/cut05/table-{second}.mp4` and run that script with `--source`. The normal preparation command just decodes the included crops. A checkout can run `cut05/check.py --decode` with ffmpeg and ffprobe, without the private audio library.
