# Cut 17 · Blood Angels vs Necrons

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Review Cut 17](review/Review.html) · One-minute comparison (local `review/Highlights.mp4`) · 720p film (local `review/Review-720p.mp4`) · [Timed script](PLAN.md) · [Scoring evidence](../cut09/evidence.md)

**9:49 at 24 fps** · 52 scenes · 23 chapters · 184 captions · 31 review jumps

Use **Review a moment** to jump to a change. **Add note** records the current frame and source time. The comparison pairs eight passages with the related Cut 14 footage and plays the Cut 17 mix. To share offline, send the local Cut 17 Review ZIP. Extract it and open Review.html.

| Time | Review focus |
| --- | --- |
| 00:59 | The first move follows a shorter mission and army briefing. |
| 01:24 | The empty corner explains what the ATV leaves open. |
| 03:12 | Andrew decides whether to interrupt with three wounds left. |
| 04:07 | The central Immortals have recovered and face the first bike squad. |
| 05:32.75 | The players confirm Purge. The ledger separates the three awards. |
| 06:23 | Eleven damage kills the Guard and four carries over to the Captain. |
| 07:49 | The two edges explain how Beacon and Outflank can combine. |
| 08:15 | The three objectives include a conditional home objective. |
| 08:21 | The final tally closes at 95–89 after Burden of Trust. |
| 08:46 | An alternative screen for the ATV. |
| 08:54 | The players discuss a different landing. Watch for the gold centre marker. |
| 09:18 | Ten points from two cards in a game won by six. |
| 09:40 | The sign-off returns to the painted models. |

## Evidence and sound

The [interrupt](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5847s), [first Purge](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8953s) and [post-game conversation](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12836s) use the original table audio, edited for time. The [edit list](../cut15/reel.py) records the individual source ranges in seconds. The instrumentals under these inserts are new. Narration is synthetic, unit radio lines are dramatised and the retained mix includes room noise. The original dice camera limits pip detail.

Positions and routes are estimates. The late moves are the players’ agreed projections. Both alternative deployments are illustrative. The centre marker shows the idea under discussion without proving range, legality or a different result.

## After a fresh pull

Open [Review.html](review/Review.html) in a browser. The player falls back to the tracked 720p film. Export notes before switching computers. To rebuild the ZIP and check the archived media, run these commands from the repo root with Python 3 and FFmpeg on PATH. Substitute 15 or 16 to check the earlier cuts.

```powershell
python cut15/review17.py 17 --pack
python cut15/check17.py 17 --review-only
```

## Local rebuild

Use the existing Windows production checkout with the Cut 14 master, the three PCM prints in work/cut14, the Cut 13 motion cache, earlier artwork, model footage and the project Python environment. Those large production inputs are local. The six edited mono takes are under cut15/table. The generated narration under cut15/voice and alternate can be reused. Regenerating it requires the local Kokoro models.

Run from the repository root in PowerShell.

```powershell
$env:Path = (Resolve-Path work).Path + ';' + $env:Path
$env:PYTHONUTF8 = '1'
$python = '.venv/Scripts/python.exe'
# Optional if changing the narration
# & $python cut15/narrators.py
& $python cut15/conform.py
& $python cut15/brief.py base
& $python cut15/brief.py
& $python cut15/ribbons.py
& $python cut15/score.py 15
& $python cut15/score.py 17
foreach ($n in 15,16,17) {
    & $python cut15/publish.py $n
    if ($n -eq 17) { & $python cut15/compare17.py }
    & $python cut15/review17.py $n --pack
    & $python cut15/check17.py $n
    # Requires Chrome and Playwright available to Node
    node cut15/browser17.cjs cut$n/review $n
}
```

## Checks

Decoded all three 1080p masters and 720p review films at 14,136 frames each, all narrator and backing tracks, the alternate audio files and the 1,440-frame comparison. The Cut 17 master measures −14.5 and −14.6 LUFS for the two narrators, with true peaks of −1.7 and −0.8 dBTP. The review copy measures −14.5 LUFS and −1.0 dBTP. Chrome tests passed for all local and extracted players, including notes, export, frame stepping, source jumps, audio switching and phone viewport width.
