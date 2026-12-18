# Cut 12 · The story

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Watch Cut 12](review/Review.html) · [Timed script](PLAN.md) · [Final review](../cut14/README.md)

This is the story pass over [Cut 11](../cut11/README.md). The original five rounds stay in sequence after a six-second preview. Four additions bring the film to 9:32. All times below are on the new film clock.

| Time | Addition | Editorial purpose |
| --- | --- | --- |
| 00:00 | Behind the lines | Show the gap in the home ruin before explaining the armies. |
| 06:52 | A quiet landing | Show the eight, five and eight points that turn 58–71 into 79–71. The final eight are a group of awards. |
| 07:53 | Burden of Trust | Show a conditional tie at 89 if Andrew gets all four pending points. |
| 08:31 | A different screen | Keep the original ATV visible and move a translucent copy closer to the landing site. The alternative is hypothetical. |

[edit.py](edit.py) maps the Cut 11 film clock to the new edit. Each insert begins before the old scene resumes. Split the six-second objective map from the preceding scene to prevent incorrect notes, captions or jump times. The board clock and stream time remain independent. Keep the common scripts here when reviewing the later passes.

## Build all three versions

Start with the [Cut 11 build](../cut11/README.md#rebuild-on-windows), including source segments, plates, tray extracts, dry voice takes, backing and the Cut 11 master. Use the repository virtual environment and Windows fonts. Run from the repository root.

```powershell
.venv/Scripts/python.exe cut12/build.py
```

Add `--speech` only to regenerate the new voice takes with Kokoro. The final comeback uses its own takes under `cut14`. A full run replaces generated media for Cuts 12–14. Earlier review cuts are inputs. The master and ZIP files stay local. The tracked review film is the portable 720p version.

For a player or ZIP rebuild alone, use `.venv/Scripts/python.exe cut12/player.py 14 --pack` with the delivered media in place. Supply 12 or 13 for those versions.

On a fresh checkout, run `python cut12/player.py 14 --pack`, then `python cut12/verify.py 14 --portable` with NumPy and FFmpeg available. This checks the tracked film, alternate voice, comparison, timing and portable archive without the local 1080p master.
