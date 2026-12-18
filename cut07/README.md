# Blood Angels vs Necrons · Cut 07

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Review player](review/Review.html) · One-minute highlights (local `review/Highlights.mp4`) · [Running order and narration](PLAN.md) · [Captions](review/Blood-Angels-vs-Necrons-Cut07.srt)

8:43 at 24 fps. Open the player from disk and use **Review a moment** to jump to any of 17 passages. The frame controls, voice selector and timestamped notes use a separate Cut 07 page. Extract the portable ZIP before opening the page on another PC.

## John’s review notes

[Original feedback with Cut 06 timecodes](feedback.txt)

| Cut 07 | Change | Source or constraint |
| --- | --- | --- |
| 00:56, 01:29, 02:16, 08:12 | Explicit phonemes for C’tan and Ballistus in both voices. The written names stay unchanged. | [Narration settings](narrate.py) |
| 02:59 | The Vanguard Veterans land and charge beside the three Terminators. | [Charge call](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5520s). Positions between overhead shots are estimates. |
| 03:07 | Show the live tray at twice its original size. Nine diamonds become a tally of six hits when John calls the result. | [Live roll](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5789s). The compressed inset cannot resolve every pip. The tally conveys the total only. |
| 03:17 | Announce three wounds remaining and show 3/16 before the interrupt. | [Wound count](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5900s) |
| 04:06 | After eight more wounds, every fallen model is back at full strength. | [Reanimation](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6877s) |
| 04:40 | Call out the five points for A Grievous Blow. | [John identifies the other unit as the scoring kill](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8040s). The original +5 remains at 04:35 and counts once. |
| 04:59 | The shard collapses into a flash, pressure waves and scattering fragments. A rising sound leads into a stereo blast with a low tail. | [Last roll](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8021s). The effect illustrates the death and implies no additional damage. |
| 05:25 | Sixteen flashes and tracer rounds from the Outriders to the Nekrosor. | [Shot count](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8880s). The film uses John’s “twin-linked bolters” wording. The [army list](../references/blood.txt) calls the weapons Twin Bolt Rifles. |
| 06:03–06:13 | Use Sanguinary Guard throughout. Eleven damage kills the Guard, four splash onto the Captain, and he has two wounds left. | [Volley](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10125s) |
| 07:08–07:16 | Five additional Immortals move onto the central marker after the charge. | [Fight in the centre](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12560s). The final formation is approximate. |
| 08:15 | The Outriders carry the Beacon and the Inceptors secure Outflank. Two cards are worth ten in a game won by six. | [Talked-through finish](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s) |
| 08:30 | The viewer question leads into “For more Blood Angels tactics and battle reports, hit subscribe.” The banner stays through the close. | The last syllable clears before the fade on both voice tracks. |

## Rebuild on Windows

Use the [Cut 06 dependencies and preparation](../cut06/README.md#rebuild-on-windows) through `cut06/mix.py`, including preparation of the red dice. The audio backing comes from that cut, with the same limits on separating the original mix. Keep FFmpeg with rubberband on PATH. Existing Cut 06 scene exports save rendering time. Missing segments rebuild automatically.

```powershell
.venv/Scripts/python.exe cut07/mix.py
.venv/Scripts/python.exe cut07/render.py render
.venv/Scripts/python.exe cut07/render.py assemble
.venv/Scripts/python.exe cut07/render.py proxy
.venv/Scripts/python.exe cut07/sample.py
.venv/Scripts/python.exe cut07/review.py --cards --audio --pack
.venv/Scripts/python.exe cut07/handoff.py
.venv/Scripts/python.exe cut07/check.py --master --decode --pack
```

To regenerate the changed voices, edit [lines.txt](lines.txt) and run `cut07/narrate.py` with and without `--male` before mixing. It uses the Kokoro model and voices in `work`. [timeline.py](timeline.py) selects the replacement takes and lists the rerendered scenes. Keep the unchanged table and radio slots aligned to Cut 06.
