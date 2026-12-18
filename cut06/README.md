# Blood Angels vs Necrons · Cut 06

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Review player](review/Review.html) · [Timed script and source links](PLAN.md) · [John’s 53 notes](feedback.txt) · [Captions](review/Blood-Angels-vs-Necrons-Cut06.srt)

The running time stays at 8:40, with 24 frames per second. Open the player locally. It uses the full-resolution master when available and falls back to the 720p film. **Review a moment** jumps to 20 revised passages. **Female** and **Male** switch the narrator. The note box saves to a separate Cut 06 browser key so earlier notes stay intact. Download notes before switching devices.

## What to review

| Film | Change | Check against the stream |
| --- | --- | --- |
| 00:00–01:24 | New pronunciation cues for Necrons and the Ballistus Dreadnought. Full Vanguard Veterans name, clean background behind the Necron title, C’tan in reserve and ten painted-army points each. The ATV sits in the lower left of the home ruin. | [Deployment](https://www.youtube.com/watch?v=OsyarzuMzEA&t=1540s) |
| 01:38–02:39 | Two objectives score ten. The 12.1-inch measurement leads into two ranged shots, the charge into the ATV and the Outriders’ one-CP Heroic Intervention. Score banners show the scorer, reason and points. | [Rapid Ingress](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s) · [Counterattack](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3740s) |
| 02:39–03:41 | John’s second turn, plasma fire, closer red dice, three Veterans lost in the interrupt and the Sanguinary Guard piling in before fighting. | [Dice tray](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5789s) · [Pile-in](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6250s) |
| 03:41–05:07 | Five models return before scoring. The orb and Reanimator then restore eight wounds. The Warden enables a retreat and shooting. The second tray throw reads “5+ Feel No Pain Rolls”. The Inceptors leave at the end of Andrew’s turn. | [Reanimation](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6877s) · [Last rolls](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8021s) |
| 05:07–06:33 | John advances before Overwatch. One Plasmancer survives on one wound. The second pack burrows in before the ATV fires. Fifteen damage kills five Guard and leaves the Captain with two wounds. The Crawlers finish him. | [Andrew’s Overwatch](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8699s) · [John’s Overwatch](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9758s) |
| 06:33–07:22 | Left-flank Outriders, hidden Inceptors, Andrew’s redraw and the Immortals firing into two units before charging the isolated Chaplain. | [Fourth turn](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10840s) · [Centre](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12100s) |
| 07:22–08:40 | The final race to eleven, score breakdown and a new victory radio call. The debrief connects the ATV gap, the unsupported Nightbringer and the second Outriders. The closing question asks what viewers want improved. | [Talked-through finish](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12700s) |

## Score and evidence

John trails 79–85. With four points pending for Burden of Trust, Andrew can reach 89. John needs eleven to guarantee a win. Beacon and Outflank give him five each, taking him to 89. Holding three objectives would award twelve, but only six fit under the primary cap. The final score is **95–89**. The [ledger](timeline.py) groups some scoring events to keep the banners readable.

The 12.1 inches come from the table call. The route lines interpolate between overhead positions. The last moves carry an agreed-moves label. The red dice are enlarged and contrast-adjusted from the 492 × 270 broadcast insert. The live count supplies the result where the pips are soft.

John’s note at 05:44 says fifteen. The [Necron list](../references/necrons.txt) and model tracks give ten Immortals, two Tomb Crawlers, a Warden and a Plasmancer. The narration focuses on the [one-wound survivor](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9380s) and leaves the starting count open.

Both narrator tracks are new. The private audio library was unavailable here. [Recovery](recover.py) and [mixing](mix.py) use the two encoded Cut 05 mixes and their dry narration to estimate the common backing. Faint traces of the old voice or effects timed to the old edit may remain. The third audio track includes unit dialogue and the actual table calls. “Victory! For the Blood!” is a new synthetic radio performance. [Original audio cues](../cut05/audio-cues.csv) document the backing sources.

## Rebuild on Windows

Keep earlier cuts and the reference files in place. Use the [project dependencies](../requirements.txt) and put FFmpeg with rubberband on PATH. This machine used the executable in `work`. Run from the repository root.

```powershell
.venv/Scripts/python.exe cut04/plates.py
.venv/Scripts/python.exe cut04/prepare.py
.venv/Scripts/python.exe cut05/prepare.py
.venv/Scripts/python.exe cut06/prepare.py
.venv/Scripts/python.exe cut06/recover.py
.venv/Scripts/python.exe cut06/mix.py
.venv/Scripts/python.exe cut06/render.py render
.venv/Scripts/python.exe cut06/render.py assemble
.venv/Scripts/python.exe cut06/render.py proxy
.venv/Scripts/python.exe cut06/review.py --cards --audio --pack
.venv/Scripts/python.exe cut06/handoff.py
.venv/Scripts/python.exe cut06/check.py --master --decode --pack
```

To revise speech, edit [lines.txt](lines.txt). With Kokoro’s `kokoro.onnx` and `voices.bin` in `work`, run `cut06/narrate.py` once per voice, adding `--male` on the second run, before mixing. Preserve the original unit and table slots. Each line starts at an absolute film second. The [timeline](timeline.py) maps those times onto the board clock. To rerender a subset, pass zero-based [scene numbers](PLAN.md) after `render`. Regenerate the assembled film and player after changes.
