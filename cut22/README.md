# Cut 22 · The Sixth Point

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Review Cut 22](review/Review.html) · [1080p master](review/Blood-Angels-vs-Necrons-Cut22.mp4) · 60-second highlights (local `review/Highlights.mp4`) · [Portable review](Blood-Angels-vs-Necrons-Cut22-Review.zip) · [Score](review/The-Sixth-Point.mp3) · [Timed script](PLAN.md) · [Evidence](../cut09/evidence.md)

John asked for the second original score to go into the battle report with another push for scale and drama. The result keeps the 9:59 edit, both narrator performances, all 22 radio calls and ten live table excerpts. The previous 53 shots are unchanged. The 54th shot carries the new music credit. The [protected text](protected-lines.json), 193 caption lines, 23 chapters, 52 review jumps and original stream links carry forward from Cut 21.

Select **Female**, **Male** or **Score only** to switch at the current frame. The music button plays the separate ten-minute album mix against the film. **Pause & add note** records the listening option, scene, frame and source timestamp. The player keeps Cut 22 notes separate. Extract the portable ZIP before opening Review.html. The local 1080p MP4 also has an audio track with music, effects, live microphones and radio but no narrator.

## Next narration pass

John chose **Sawyer with the Grimdark mix** after a three-voice opening comparison. [Review the complete script](narration/Review.html) and [see how to reuse recordings](narration/README.md). The audition covers the first 13 seconds only. The archived film retains both earlier narrators.

## What changed

| Time | Musical direction |
| --- | --- |
| 00:00–00:46 | The breach draws down before the title. Short brass attacks introduce the horn theme, with a low choir answering it. Engines and then the mechanical pulse lead into the faction calls. |
| 01:11–01:52 | Two passing engines reinforce the right flank. A low brass sweep and metallic impact mark the arrival in the open corner. |
| 02:09–03:37 | Divided strings and staggered drums drive the charges. The mix makes space for the tray, then for the decision to interrupt. |
| 04:07–05:21 | Rising metal pulses, the Guard's charge on the eight, and silence after “Dead”. A burst of debris and a high string answer arrive at 05:13.59. |
| 05:21–07:59 | Original flybys, volleys and impacts track the board. Brass returns with the second pack as John makes up thirteen points and goes eight ahead. |
| 07:59–09:59 | Two sides answer each other in stereo. Each objective has its own accent. The final fanfare lands on the scoreboard. Harp and cello leave space under the debrief, then the opening phrase resolves over the models. |

The [film arrangement](score.py) adds three orchestral and electronic layers to the [second version](../score21/v2/README.md) before mastering. The music dips around each line, with [local level changes](rides.csv) at the reveals. The [effect sheet](effects.csv) lists the placements. There are separate dry tracks for both narrators, the table, effects and radio in work/cut22.

The private game library was unavailable. Nineteen radio performances were isolated locally from the earlier same-game material with [UVR Vocal FT](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models). Some calls may retain faint background residue. The other three use the saved synthetic performances. Effects were rebuilt with synthesis, the existing percussion library and two earlier CC0 casualty takes. No game soundtrack was placed in the score. The choir is synthesized. See [credits and media limits](review/Credits.txt). Check radio and photo permissions separately before public release.

Routes and deployment zones remain estimates. The end follows the players’ projected finish. The three held objectives offer twelve points, capped at six. Andrew earns four for Burden of Trust. The result is 95–89.

## Checks

Both films decoded to 14,376 frames at 24 fps. The highlights decoded to 1,440 frames. The 23 chapter ranges matched exactly. Chrome passed on the 1080p player and the extracted 720p package, including listening options, source links, phone width, note persistence and export. The main PCM mix lost 0.15 dB on mono fold-down.

| File | Integrated LUFS | True peak dBTP |
| --- | ---: | ---: |
| 1080p female / male / no narrator | −15.3 / −14.5 / −18.9 | −3.9 / −2.2 / −3.1 |
| 720p female / alternate male | −14.5 / −14.5 | −3.0 / −2.3 |
| Highlights | −14.2 | −3.4 |
| Standalone ten-minute score | −16.5 | −2.3 |

## Rebuild

Use the prepared Cut 21 workspace, including the earlier selected shots, Cut 14 and 20 PCM, the second score's room.wav, the original instrument cache, the existing Python environment, FFmpeg and Chrome with Playwright. The isolated radio model is a local dependency. The script verifies its SHA-256 before inference. All media processing runs locally.

```powershell
$env:Path = (Resolve-Path work).Path + ';' + $env:Path
$env:PYTHONUTF8 = '1'
$python = '.venv/Scripts/python.exe'
& $python cut22/picture.py
& $python cut22/proxy.py
& $python cut22/score.py
& $python cut22/speech.py
if (!(Test-Path work/cut22/Voc_FT.onnx)) {
    curl.exe --fail --location https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/UVR-MDX-NET-Voc_FT.onnx --output work/cut22/Voc_FT.onnx
}
& $python cut22/isolate.py
& $python cut22/radio22.py
& $python cut22/effects.py
& $python cut22/mix22.py
& $python cut22/release.py
& $python cut22/player.py --pack
& $python cut22/check.py
node cut22/browser22.cjs cut22/review 22
node cut22/browser22.cjs work/cut22/portable 22 --portable
```

For a checkout containing only review media, run player.py --pack and check.py --review-only from the repository root using the paths above. The large master and review archive stay local.
