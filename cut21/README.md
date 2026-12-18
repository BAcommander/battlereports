# Cut 21 · Blood Angels vs Necrons

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

**Next revision, paused** — [Rebuild the music with Dawn of War](DOW-MUSIC-PLAN.md). The files here preserve the reviewed orchestral mix.

[Review Cut 21](review/Review.html) · One-minute comparison (local `review/Highlights.mp4`) · 720p film (local `review/Review-720p.mp4`) · [Timed script](PLAN.md) · [Music, profile and audio credits](review/Credits.txt)

**9:59 · 24 fps · 54 scenes · 23 chapters · 193 captions · 52 jumps**

Open Review.html to choose either narrator and use **Review a moment** to jump to a change. **Pause & add note** saves the frame and the linked stream moment. Download notes before switching devices. Extract the full review ZIP before opening the portable player. The local master adds a third track with no narrator. Voices at the table and unit radio remain.

## John's Cut 20 review

The first column uses Cut 20 time at 24 fps. The second gives the corresponding passage in Cut 21. [Protected lines](protected-lines.json) retain the requested wording and the radio calls. Check with John before changing them. The older scripts had the exact Outrider wording. The intervention sentence is a reconstruction from John's “thirsty for blood” cue.

| Cut 20 notes | Cut 21 | Changes and evidence |
| --- | --- | --- |
| 00:04:16, 00:24:01, 00:43:02, 04:12:02, 07:05:17, 07:56:23 | Throughout | New opening, orchestral score, space under the microphones and a break before the shard explodes. Replaced the homemade musical passages. |
| 00:30:07, 00:42:06 | 00:27–00:46 | Restored “Two Outrider squads. Two mounted Chaplains.” and the Outrider and Immortal calls from [Cut 14](../cut14/PLAN.md). The Reanimator can revive the unit. |
| 00:48:22, 00:55:22, 01:01:00 | 00:46–00:59 | Animated the estimated Layout C boundaries beneath the units. The Invader ATV guards the Blood Angels’ home objective. Both voices use the uninterrupted acronym throughout. |
| 01:15:11 | 01:12–01:19 | Raised the recovered engine passage by 1.5 dB before limiting. The old effects print also contains ambient sound. |
| 01:51:04, 01:57:08, 02:03:19 | 01:47–02:09 | The ATV is the target at 8.1 inches. Five hammer Terminators and their Chaplain arrive by Rapid Ingress. Their [12.1-inch gap](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s) is just outside maximum charge range. |
| 02:14:11, 02:20:07, 02:23:18 | 02:19–02:28 | The two charges pay off. Four wounds come off the ATV. Blood Angels spend one CP to intervene. |
| 02:32:06, 02:37:20 | 02:32–02:42 | Andrew reaches 34. John's second turn is the go turn with Assault Doctrine. |
| 02:48:04, 02:51:12, 02:55:20 | 02:48.5–03:05 | The [Thunderstrike](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4960s) takes the Nightbringer from 16 to 11 and then 9. [Overcharged plasma](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5020s) takes one more, leaving 8. This is the count after those weapons, before the later attacks. The Veterans charge with the remaining Terminators and Chaplain. |
| 04:29:06, 04:40:12 | 04:36–04:51 | Named the Sanguinary Guard, preserved the live eight and the six-inch movement cap, and restored the bloodthirsty charge wording from John's description. |
| 05:10:21, 05:17:14, 05:25:07 | 05:17–05:33 | John has ground to make up. The Vanguard Veterans jump to engage Immortals in the centre. A short casualty cry follows Overwatch. The points gap replaces the line about Inceptors returning to reserve. |
| 05:59:12, 06:13:21, 06:33:02 | 06:07–06:44 | Thirteen dead Necrons precede the lone Plasmancer. Re-recorded the ATV Overwatch line and added a second casualty sound at the squad wipe. |
| 06:53:14 | 06:58 | Named the second pack of Outriders. |
| 08:18:22 | 08:25–08:35 | John's correction supersedes Cut 20. The left flank, central ruins and Necron home are held in the agreed projection. Three at four offer twelve. The primary cap leaves six without killing the last Destroyer. [Score evidence](../cut09/evidence.md) and the [agreed finish](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12700s) support 95–89. |

## Two profile inserts

The [39k.pro](https://39k.pro/) public data used for the cards came from its index-33846cb6 bundle. Model and wargear IDs are in the credits. The [army list](../references/blood.txt) confirms five storm shields. Each increases the base three wounds to four. The first insert starts at 01:52 and lasts 4.5 seconds. The second at 02:48.5 shows the Nightbringer's starting profile for 5.5 seconds. Both pause the underlying board action.

## Sources and limits

The final moves are projected, and obscured routes and deployment boundaries remain estimates. Radio is dramatised. The new music is credited CC BY 4.0. The original external game library was unavailable. Short recovered effects and radio clips can retain traces of their original backing. The new music licence does not cover the earlier game clips or model photos. Check those rights separately before public release.

## Rebuild and checks

Run from the prepared [Cut 20 checkout](../cut20/README.md). The inherited picture caches, Cut 14 backing print, Cut 20 PCM and local model files are needed for production. The saved takes cover both voices. Keep FFmpeg on PATH. The player and portable ZIP can be rebuilt from the review files without the master.

```powershell
$env:Path = (Resolve-Path work).Path + ';' + $env:Path
$env:PYTHONUTF8 = '1'
$python = '.venv/Scripts/python.exe'
# Optional for changed speech only
# & $python cut21/takes21.py
& $python cut21/paint21.py
& $python cut21/mix21.py
& $python cut21/release21.py 21
& $python cut21/compare21.py
& $python cut21/player21.py 21 --pack
& $python cut21/check21.py 21
# Requires Chrome and Playwright
node cut21/browser21.cjs cut21/review 21
& $python -m zipfile -e cut21/Blood-Angels-vs-Necrons-Cut21-Review.zip work/cut21/portable
node cut21/browser21.cjs work/cut21/portable 21 --portable
```

Both films decoded at 14,376 frames and the comparison at 1,440. The 23 chapters matched the film clock including the Purge chapter at 05:42.750. Female and male master narration measured −14.6 and −14.7 LUFS integrated with peaks of −3.0 and −3.1 dBTP. The proxy measured −14.6 LUFS and −1.9 dBTP. Chrome checks passed on the local and extracted players, including the new stream anchors, narrator switching, note export and reload, frame stepping and phone layout.
