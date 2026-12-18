# Cut 24 · Blood Angels vs Necrons

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Review player](review/Review.html) · Full 720p film (local `review/Review-720p.mp4`) · One-minute highlights (local `review/Highlights.mp4`) · [Timed script](PLAN.md) · [Cut 25 and Sawyer handoff](../cut25/README.md)

All five rounds run 9:59. This pass uses the local Grimdark and female reads, the original score The Sixth Point, preserved unit radio and the players' recorded exchanges. No new ElevenLabs speech was ordered. Cut 23 and its notes are intact. [Original feedback](feedback.txt) · [Evidence from earlier cuts](../cut09/evidence.md) · [Credits](review/Credits.txt)

## Review changes

The first column gives John's Cut 23 note in minutes, seconds and frames. The repair follows the actual frame of contact or spoken cue, which sometimes precedes the pause for feedback.

| Note | What to watch or listen for |
| --- | --- |
| 02:21:16 | The Ballistus detonates at 02:19.72. A low blast, a second pressure wave and debris play beneath the Destroyers line. |
| 02:28:08 | Three Chaplain blows at 02:28.36, 02:28.94 and 02:29.60 combine a swing, heavy contact and fragments. |
| 02:38:00 | N041 now reads “John starts Turn 2 by calling Assault Doctrine”. Both voices, the player and the captions match. |
| 03:37:12 | The Nightbringer's scythe, the Veterans' reply and the Guard's attacks have separate impacts. The camera holds the second counterblow before crossing the board. |
| 05:26:15 | The Immortals speak first. [Overwatch](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8699s) begins at 05:29.18, with four visible hits representing twenty shots. The Veteran falls at 05:31.52. |
| 05:36:08 | The Thunderstrike now has distinct weapon sounds. [Six damage leaves three](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8860s), implying nine before this hit. [The missiles are saved](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8880s). The wound bar holds at three until [the Outriders finish the Nekrosor](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8940s). |
| 06:08:13 | Staggered blows break up the Immortal formation. The debris carries across the cut to the Plasmancer. |
| 06:35:04 | Five Guard markers fall with individual beam contacts. The Captain takes the remaining damage and a separate Tomb Crawler volley finishes him. |
| 07:07:19 | Szeras falls at 07:03.73 with a processed casualty vocal, electronic decay and green fragments. |
| 07:52:15 | [Andrew measures the centre](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12500s) and discusses moving a Tomb Crawler. The route is estimated. The marker reaches the exact board midpoint (465, 360), with two Immortals behind it. The five points take Andrew to 85. The nearby objective is separate. |
| 08:32:13 | The three map numbers and three score-panel numbers use the centre of each glyph's visible bounds. |
| 09:53:01 | The question in N141 and the closing card now read “Where would you have deployed the Nightbringer?” |
| 09:57:20 | A slow move over the existing painted Outriders photograph replaces the handheld footage. The closing line finishes before the score fades. |

## Reuse and verification

Use [timeline.json](timeline.json) for film times and [protected-lines.json](protected-lines.json) for manual edits. Only N041 and N141 changed from Cut 23. Run `python cut24/edit24.py --plan` to recompute the offline Sawyer plan against the local cache. Await John's authorisation before spending credits. The old recording's offsets are independent of filmStart and filmEnd.

[sync24.py](sync24.py) provides the attack times to both the renderer and the new [effects list](effects.csv). It separates a projectile's launch, flight and impact. Unchanged sounds come from the Cut 22 effects stem. The older private review restrictions on the photographs and radio still apply. The 720p film uses the same encoded narrator mix as the master. The second narrator is available in the player. The master also has a mix without narration.

The player uses the local 1080p master when available and the archived 720p film on a fresh checkout. Use `python cut24/player24.py` to rebuild the portable ZIP. Extract before watching. Run `python cut24/check24.py --review-only` with FFmpeg on PATH. A full rebuild uses the prepared render caches and dependencies listed in [Cut 23](../cut23/README.md).

```powershell
.venv/Scripts/python.exe cut24/edit24.py --takes
.venv/Scripts/python.exe cut24/scene24.py
.venv/Scripts/python.exe cut24/sound24.py
.venv/Scripts/python.exe cut24/picture24.py
.venv/Scripts/python.exe cut24/release24.py
.venv/Scripts/python.exe cut24/player24.py
.venv/Scripts/python.exe cut24/check24.py
$env:NODE_PATH="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules"
node cut24/browser24.cjs cut24/review 24
node cut24/browser24.cjs work/cut24/portable 24 --portable
```
