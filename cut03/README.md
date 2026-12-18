# The Empty Corner · Cut 03

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Open the review player](review/Review.html) or watch the 720p copy (local `review/Review-720p.mp4`). The player uses `review/The-Empty-Corner-Cut03.mp4` when the local 1080p master is present. For a portable review, extract `The-Empty-Corner-Cut03-Review.zip` before opening `Review.html`. The ZIP and master stay local. Playback works offline. Source links open the original broadcast online.

**Vox & CP** plays each of 11 unit lines and four command decisions. **13 stages** pauses on the reconstructed board. Step through a play a frame at a time, then use **Pause & add note** and **Download notes** to keep the cut time, source time and feedback together. The clock shows minutes, seconds and frames at 24 fps.

![Frames at 00:31 and 01:09 showing the Outriders and the hidden Invader ATV](Deployment.jpg)

## Review the game

The film runs 6:55. John's Blood Angels appear at 00:20 and Andrew's Necrons follow at 00:40. The five-minute replay starts at 01:00. The three lessons start at 06:00, 06:15 and 06:30. The closing invitation starts at 06:45.

| Cut | What to check | Basis |
| --- | --- | --- |
| 00:30 | Outrider line, then the two bike squads | [Photographed Blood Angels Outriders](https://www.ebay.com/itm/303787015720) in their original paint. The same source supplies the portraits and map tokens. |
| 01:09 and 01:36 | The Invader ATV holds the home objective. A landing space remains beyond the wall. | John's correction and screenshot, [deployment](https://www.youtube.com/watch?v=OsyarzuMzEA&t=1540s) and [the first move](https://www.youtube.com/watch?v=OsyarzuMzEA&t=2420s). |
| 01:51 | John uses Rapid Ingress | [Terminator arrival](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s). No confirmed cost in the notes. |
| 02:43 | John spends 1 CP on the Thunderstrike | [Fire in the ruins](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4920s). The [original timeline](../timeline.tsv) records the spend only. |
| 03:01 | Andrew interrupts the fight | [Nine hammer attacks](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5780s). **Counteroffensive** is inferred from the interrupt. Confirm the name with the players. |
| 03:46 | John uses Heroic Intervention for 2 CP | [The Guard turn back](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7620s). The timeline records both action and cost. |
| 05:37 onwards | Agreed moves and 95–89 to John | Compare the [discussion](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s) and [scorecard](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s). |

[show.py](show.py) keeps the 93 model identities and applies John's correction to the existing ATV in the first five snapshots. The estimated centre is (745, 180) on Andrew's 930 × 720 board, inside the lower-left corner of the upper-right ruin. Its route out to the north and back to the next observation is estimated. Keep the [original positions](../cut02/assets/stages.json) intact when applying further corrections. Checkpoints, intermediate scores, hidden positions and paths are approximate. The edit builds on the [Cut 02 review notes](../cut02/README.md). The full broadcast has not been independently rechecked.

Use real painted models in the right colours. [MiniWarGaming's Blood Angels collection](https://forge.miniwargaming.com/products/warhammer-40-000-blood-angels-painted-primaris-fast-attack-force) supplies the ATV and mounted Chaplain. [Photo credits](photos.json) record sources and crops. [plates.py](plates.py) handles framing and background removal. Leave the paint alone and use a tactical symbol when a suitable picture is unavailable. Public release permissions for photos and game recordings remain unverified.

## Narration and sound

- Keep the Cut 02 Kokoro blend of 65% George, 23% Daniel and 12% Fenrir. [narrate.py](narrate.py) sets a quicker pace with shorter phrases. The narrator averages about 164 words per spoken minute, up from 139. A quiet lower double, saturation and short reflections add weight. Leave space for the order, the consequence or the score.
- [script.tsv](script.tsv) is pipe-delimited. Separate phrases with ` / `. An `@` cue reserves silence in the dry take. [directions.py](directions.py) supplies each speaker, caption, clip and duration as well as the decision cards. [mix.py](mix.py) adds the unit voices at their original speed and ducks the music and effects. Voices and effects dramatise the tabletop action. They are illustrative and separate from the players' commentary.
- [cues.py](cues.py) places 21 music passages, seven atmospheric beds and 154 effects. The edit uses 84 distinct local WAVs, including 11 unit lines. Audition the Low, Mid and High music passages separately. Their lengths differ. Crossfade at changes of initiative and leave narration clear during the exchange.
- The 1080p master has two 48 kHz stereo tracks. Track one is the full mix, measured after encoding at −14.1 LUFS integrated and −2.1 dB true peak. Track two is music and effects without speech. The 720p copy carries the full mix. Both have visible captions. The master also includes a selectable text track and the [sidecar SRT](review/The-Empty-Corner-Cut03.srt) has 120 entries.

## Rebuild on Windows

Run from the repository root with Python 3.12, Constantia, Consolas, Bahnschrift, ffprobe and FFmpeg with the `rubberband` filter. Use the first two commands for a fresh environment. The 34 stored narration takes, photos and earlier terrain files are sufficient for pictures and narration. The full mix also needs John's local audio folder.

The mixer defaults to `G:\AI\dow4 sounds`. Set `$env:DOW4_SOUNDS` to point to a relocated library. Keep `_extracted_files.csv` and its relative WAV paths together. The mixer verifies each selected clip name and byte count. The local `HANDOFF.md` and `_tools` describe the extraction. No cutscene audio is needed. Keep the original library outside Git.

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
.venv/Scripts/python.exe cut03/plates.py
.venv/Scripts/python.exe cut03/mix.py
.venv/Scripts/python.exe cut03/film.py render
.venv/Scripts/python.exe cut03/film.py assemble
.venv/Scripts/python.exe cut03/film.py proxy
.venv/Scripts/python.exe cut03/review.py --pack
.venv/Scripts/python.exe cut03/check.py --master --decode --pack
```

For a text change, use the [model and voice files from Cut 02](../cut02/README.md#rebuild-on-windows) and run `.venv/Scripts/python.exe cut03/narrate.py 405` to regenerate the scene starting at second 405. Omit the number to regenerate all takes. Rebuild from the mix step so captions, scene timings and navigation agree.

For stills after plate preparation, run `.venv/Scripts/python.exe cut03/film.py 32 69 115 183`. Inspect `work/cut03/proof*.jpg`. After a full render, `film.py render 3 6` replaces just those zero-based scenes in the cache. Reassemble, rebuild the proxy, pack and run the checks. For a fresh checkout without the master or ZIP, `.venv/Scripts/python.exe cut03/check.py --decode` checks the committed review copy.
