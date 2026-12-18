# Blood Angels vs Necrons · Cut 08

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Review with notes](review/Review.html) · One-minute highlights (local `review/Highlights.mp4`) · 720p (local `review/Review-720p.mp4`) · [Captions](review/Blood-Angels-vs-Necrons-Cut08.srt) · [Timed script](PLAN.md)

8:59 at 24 fps. **Review a moment** jumps to each of the 17 changes. The player keeps earlier cuts’ notes separate. The local 1080p master has both narrators and a third track with the table, radio, music and effects. The portable ZIP uses the 720p copy and an alternate narration track.

## What changed

| Film time | Edit | Basis |
| --- | --- | --- |
| 02:18 | The risk of two nine-inch charges, a continuous path for all three Destroyers and a call confirming both charges succeeded. | [Charges](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3600s) and John's review. Nine inches is the required distance. The path between positions is estimated. |
| 02:34 / 02:50 | “None shall stand!” and “On wings of fire!” | New dramatised Chaplain and Sanguinary Guard responses made with Kokoro and radio processing. |
| 03:07 | Original throw, then nine close-ups. Six hits are marked when John calls the count. | [Dice camera](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5789s). The inset is only 492 × 270 even in the 1080p video. Each tile uses a 36-pixel crop, choosing a clearer frame as the hand changes the exposure. The three dice removed from the right establish which six stayed. No guessed face values. |
| 03:26 | A descending metallic cry after the interrupt. | Original sound design. No verified spoken Nightbringer clip was available. |
| 04:42 / 05:03 | Three wounds before the Chaplain's five hits. “With Andrew's turn over” before the Inceptors lift off. | [Final attacks](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7980s) |
| 05:31 / 05:37 | Follow the Land Speeder on the left. Name the Immortals as the charge target. | [Into the centre](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9096s) and John's review. |
| 06:25 / 06:29 / 06:33 | Five points and a thirteen-point lead. The Blood Angels are unchallenged on the left. The bikes and speeders move once into position. | [Forward Position](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10555s) and [John's fourth turn](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10840s) |
| 07:35 | Six extra seconds highlight the left flank, central ruins and home objective in sequence. | [Talked-through finish](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12760s). Control is reconstructed. Home depends on removing the last Destroyer. Three objectives are worth twelve, capped at six more for John. The score moves once, to 95–89 after Andrew’s four. |
| 08:13 | The Immortals could neither support the shard nor punish the Blood Angels. | [Debrief](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12840s) |
| 08:36 / 08:46 | “We hope you enjoyed” leads into feedback, liking or subscribing, and a farewell over a slow shot of the actual models. | [Army close-up](https://www.youtube.com/watch?v=OsyarzuMzEA&t=385s). This is an introduction shot used as a closing cutaway. Both narrators finish before the fade. |

## Rebuild on Windows

Follow [Cut 07 preparation](../cut07/README.md#rebuild-on-windows) through its mix. Keep FFmpeg with rubberband on PATH. Cut 08 reuses earlier segments where available. The short source crops live in [shots](shots). The large master, scratch frames and review ZIP stay local.

```powershell
.venv/Scripts/python.exe cut08/prepare.py
.venv/Scripts/python.exe cut08/mix.py
.venv/Scripts/python.exe cut08/render.py render
.venv/Scripts/python.exe cut08/render.py assemble
.venv/Scripts/python.exe cut08/render.py proxy
.venv/Scripts/python.exe cut08/sample.py
.venv/Scripts/python.exe cut08/review.py --cards --audio --pack
.venv/Scripts/python.exe cut08/handoff.py
.venv/Scripts/python.exe cut08/check.py --master --decode --pack
```

[lines.txt](lines.txt) uses actual film seconds. To change the new takes, run `cut08/narrate.py` with and without `--male` before mixing. [timeline.py](timeline.py) selects the takes, moves the score and debrief forward six seconds and maps them back to the original animation clock. To proof a frame, pass the actual film time in seconds to `cut08/render.py`. Rendered proofs go into `work/cut08`.
