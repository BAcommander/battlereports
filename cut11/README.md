# Cut 11 · Blood Angels vs Necrons

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Review the film](review/Review.html) · Compare Cut 08 with Cut 11 (local `review/Highlights.mp4`) · Watch the 720p copy (local `review/Review-720p.mp4`) · [Read the timed script](PLAN.md) · [Check the score and sources](../cut09/evidence.md)

The combined review edit runs 8:59 at 24 fps. The player has 19 review jumps, two voice options and separate Cut 11 notes. The one-minute comparison pairs seven excerpts from the two versions with audio from Cut 11. The local master has both narrators and a third backing track that includes table audio and radio dialogue.

## Where to look

| Time | What to check |
| --- | --- |
| 02:20–02:39 | The charge reaches the ATV. The Bike Chaplain now appears as he speaks. Andrew’s secondaries put him on 31 and the centre on 34. |
| 02:45–02:52 | The camera follows the Guard across the left as they advance. |
| 03:07–03:12 | Six rings appear over the actual tray as John calls the count. The inset has 492 × 270 source pixels. Individual pips remain soft. |
| 04:26–04:34 | The Guard roll eight but their move is capped at six. |
| 04:51–05:00 | Four failed saves, then the separate 5+ roll. The table mics take priority. The next question is faded out before the blast. |
| 05:31–05:42 | The Speeder moves left before the camera returns to Andrew’s defensive spend and the charge. |
| 06:21–06:36 | Two cards put Andrew on 66. Forward Position makes it 71–58. The next pack moves in two files around the left ruin. |
| 07:08–07:15 | Andrew’s fifth-turn points now arrive at the end of the turn. |
| 07:35–07:51 | A numbered map explains the projected third objective. Three objectives offer twelve but only six fit the primary cap. Burden of Trust closes the score at 95–89. |
| 08:46–08:59 | The closing shot comes from the original army introduction. Both voices finish before the fade. |

## Production record

- [Cut 09](../cut09/README.md) covers the scoring order and revised takes. [Cut 10](../cut10/README.md) covers camera, portraits, dice and score graphics. All three review pages include a 720p film. The 1080p masters and regenerable ZIP files remain local.
- The [mix](../cut09/finish.py) uses the original microphone extracts inside their existing slots, with a quieter contribution from the inherited backing. Radio levels and music ducking vary by scene. Encoded female and male tracks measure approximately −14.8 and −14.9 LUFS integrated. The inherited Cut 06 backing may contain residual material from the earlier mixes.
- The [geometry audit](../cut09/audit.py) sampled 9,480 frames of board time in the film. It identified sustained overlap around the shard, the Captain and Szeras. The longest cumulative overlap of any one pair at the audit threshold fell from 60.8 seconds to 6.5 seconds. Some markers still overlap or cross drawn terrain. The paths are interpolations from incomplete footage. The last home kill is conditional.
- The [delivery checks](../cut09/delivery.py) cover the progress bar on both encodes, all seven comparison chapters and the 19 review jumps. A Node test exercises the player controller with simulated controls. Real browser audio switching and file downloads depend on the browser. The review ZIP includes the comparison, 720p film, alternate voice, player and references.

## Rebuild on Windows

Prepare the [Cut 08 workflow](../cut08/README.md#rebuild-on-windows), including its prior scene renders, its backing and the Cut 08 master used on the left side of the comparison. Run from the repository root with Python and FFmpeg available.

```powershell
.venv/Scripts/python.exe cut09/build.py
```

Add `--speech` to regenerate the seven revised scene takes for both narrators with the local Kokoro files. For individual scripts set `$env:BA_PASS='11'`. The default is 9. All three passes share [the timeline](../cut09/timeline.py). The [progress strip](../cut09/progress.py) corrects reused scenes that still had the older clock. The remaining clips draw it directly. The full export is 12,936 frames.

To rebuild just the portable ZIP using the included review files, set `$env:BA_PASS='11'` and run `.venv/Scripts/python.exe cut09/review.py --pack`. Check it with `.venv/Scripts/python.exe cut09/check.py --pack --decode` with FFmpeg on PATH.
