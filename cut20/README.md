# Cut 20 · Blood Angels vs Necrons

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Open the review](review/Review.html) · Compare Cuts 17 and 20 (local `review/Highlights.mp4`) · Watch at 720p (local `review/Review-720p.mp4`) · [Timed script](PLAN.md) · [Score evidence](../cut09/evidence.md)

**9:49 · 24 fps · 52 scenes · 23 chapters · 190 captions · 37 jumps**

Choose **Review a moment** to jump to a change. **Pause & add note** captures the frame and stream time. Download the notes before moving to another computer. For offline sharing, extract the full ZIP and open Review.html. The one-minute reel pairs eight moments, with Cut 17 on the left and Cut 20 on the right. The audio follows Cut 20.

| Film time | What to review |
| --- | --- |
| 03:12 | The players make the decision. Both narrators follow with the cost and casualties. |
| 04:07 | Leaving survivors in the centre exposes the first pack of Outriders. |
| 05:32.750 | The chapter and review jump meet on the first frame of the Purge breakdown. |
| 07:49 | The Outriders and Inceptors score on opposite edges. The tracker counts down the points needed. |
| 08:08 | Four pending points could produce a tie. |
| 08:15 | Two held objectives and a conditional third offer twelve primary points. The cap leaves six. |
| 08:25 | Burden of Trust closes the gap. The last card shows all five round totals. |
| 08:46 | The ATV screen and alternative landing share an overhead view. |
| 09:11 | Captions separate two overlapping voices. Both come from the same table recording. |
| 09:18 | The first bike squad and the scoring pack return in sequence. |
| 09:33 | A corner or centre question leads into the painted models from the stream. |

## Sources and limits

The [agreed finish](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12700s) is projected. Routes and obscured positions remain approximate. The [players' discussion](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12836s) informs the centre illustration. The arrows show possibilities and do not certify range, legality or a different outcome. The original dice camera limits readable detail.

The closing table exchange is slowed slightly with pitch preserved. Both voices remain audible together. The two narration options use the existing synthetic blends. Unit radio is dramatised. The scoring motif, impacts and transitions augment the earlier backing, which retains some room sound.

## Rebuild and check

With Python 3 and FFmpeg on PATH, run `python cut18/player20.py 20 --pack` then `python cut18/check20.py 20 --review-only` from the repository root to regenerate the archive and check the review media. Substitute 18 or 19 for either earlier pass.

Full production uses the prepared [Cut 17 checkout](../cut17/README.md#local-rebuild), including earlier segment caches, 48 kHz PCM, the Cut 17 master, model footage and motion data. Script names refer to the final version in the series. The saved dry takes are sufficient unless changing narration.

```powershell
$env:Path = (Resolve-Path work).Path + ';' + $env:Path
$env:PYTHONUTF8 = '1'
$python = '.venv/Scripts/python.exe'
# Optional when changing the commentary
# & $python cut18/takes20.py
& $python cut18/band20.py
& $python cut18/sound20.py 18
& $python cut18/sound20.py 20
& $python cut18/field20.py
& $python cut18/endgame20.py
& $python cut18/analysis20.py
foreach ($n in 18,19,20) {
    & $python cut18/release20.py $n
    if ($n -eq 20) { & $python cut18/compare20.py }
    & $python cut18/player20.py $n --pack
    & $python cut18/check20.py $n
    # Requires Chrome and Playwright available to Node
    node cut18/browser20.cjs cut$n/review $n
    & $python -m zipfile -e cut$n/Blood-Angels-vs-Necrons-Cut$n-Review.zip work/cut$n/portable
    node cut18/browser20.cjs work/cut$n/portable $n --portable
}
```

All six film exports decoded at 14,136 frames. The comparison decoded at 1,440. Chapter times matched the intended timeline. Cut 20 master narration measured −14.6 and −14.7 LUFS integrated with peaks of −1.8 and −2.6 dBTP. The 720p copy measured −14.9 LUFS and −1.9 dBTP. Browser checks passed for the local and extracted players, including the Purge frame, source links, narrator sync, note export and reload, and narrow-screen width.
