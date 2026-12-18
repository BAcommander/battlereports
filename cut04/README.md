# Blood Angels vs Necrons · Cut 04

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Open the local player](review/Review.html) · Watch at 720p (local `review/Review-720p.mp4`) · Compare the two narrators (local `review/Narrator-Comparison.mp4`)

![Opening matchup](review/Poster.jpg)

This 8:40 review cut starts with the matchup and mission. The armies appear at 00:20 and 00:40. The battle starts at 01:00, the score is revealed at 07:35, and the three lessons start at 07:45. At 08:30 John's own ten-second banner finishes the film. The subscriber number **25,000** is part of the supplied graphic.

**Female** is the default. **Male** uses the previous narrator's blend. Click **↶ 8 seconds** to compare a line. The short comparison repeats the same 22 seconds starting at 01:38, female first. The local master `review/Blood-Angels-vs-Necrons-Cut04.mp4` carries both full mixes and a speech-free music and effects track. The player falls back to the 720p file where the master is absent and uses `Male-narration.m4a` for the alternate soundtrack. Extract the portable ZIP before opening `Review.html`. Only source links require an internet connection.

## What the camera caught

The [stream description](https://www.youtube.com/watch?v=OsyarzuMzEA) links to both complete lists. The [Blood Angels export](https://pastebin.com/hc5RXvmD) and [Necrons export](https://pastebin.com/v3nM41vb) match [John's saved list](../references/blood.txt) and [Andrew's saved list](../references/necrons.txt) after whitespace normalisation. The early broadcast includes close-ups of [John's models](https://www.youtube.com/watch?v=OsyarzuMzEA&t=325s) and [Andrew's models](https://www.youtube.com/watch?v=OsyarzuMzEA&t=540s).

**Dice** jumps directly to these moments. Each uses the broadcast's own small tray camera and microphones. The live inserts are deliberately brief. Die faces can be hard to see, especially at the left edge during the intervention. The spoken totals provide the check.

| Cut | Original broadcast | What to watch for |
| --- | --- | --- |
| 03:07 | [01:36:29](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5789s) | Nine hammer attacks yield six hits. The cut holds the tray frame and jumps forward to John's count, omitting the intervening discussion. |
| 03:53 | [01:54:37](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6877s) | Andrew rolls 2D3. Five Immortals return before primary scoring. |
| 04:26 | [02:07:03](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7623s) | John calls an eight. The players apply the six-inch cap to Heroic Intervention. |
| 04:51 | [02:13:41](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8021s) | Four ones against the Chaplain, then the last saves. The reaction and the final call belong to the players. |

**Vox & CP** indexes 19 unit lines and ten decisions. The [cue sheet](voices.py) holds the source seconds and captions. Examples include [Rapid Ingress](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s), [Sustained Hits on the Thunderstrike](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4925s), [the two-point interrupt](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5855s), [Insane Bravery](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6806s), [Heroic Intervention](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7606s), [Overwatch](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8699s) and [Andrew's redraw](https://www.youtube.com/watch?v=OsyarzuMzEA&t=11817s). The overlay distinguishes a reported ability or spend from a named stratagem. Some decisions rely on the auto-captions and earlier notes. Review those against the linked passages before release.

**Armies** lists all 23 model types, squad counts and points, with a jump to each portrait. The totals are 1,995 and 2,000. Cut 03 used 14 photographic token types and eleven named sidebar cards. Cut 04 adds nine photographed miniatures and rotates the cards within scenes to include attached leaders. Examples include [Blood Angels Inceptors](https://koof-workshop.com/warhammer_paint/p_w4k_ba29), the [Thunderstrike](https://merlinsminiatures.co.uk/products/storm-speeder-thunderstrike-blood-angels-space-marines-warhammer-40k) and [Terminator Chaplain](https://www.ebay.com/itm/395110534410). Keep [source URLs and crops](photos.json) with the edit. The photographs illustrate the units and can differ from the models on the table.

## Production decisions

- [story.py](story.py) maps the new clock to the earlier board reconstruction, including John's hidden ATV. It preserves 93 identities and the 13 stages. The sidebar, score and replay use the same clock. Paths, obscured positions and intermediate timing remain estimates. The players [agreed the remaining moves](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s) at 07:22. The [scorecard](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s) gives John 95 and Andrew 89.
- [film.py](film.py) prepares the reveal with a disturbance at the landing point, cuts to the Nightbringer at full screen and returns to that corner. The effect uses the [studio photograph](https://www.warhammer-community.com/en-gb/articles/v0ohrzf9/saturday-pre-orders-reclaim-the-500-worlds-of-ultramar-with-captain-titus/), original animation and the local audio library. The game contributes sounds. The tracers, sparks and explosions on screen are drawn in Skia.
- [soundtrack.py](soundtrack.py) places 202 sound effects against 21 music cues and seven ambient passages. [mix.py](mix.py) uses 108 distinct recordings from the local Dawn of War 4 folder. The voices represent unit roles. The reserve effect uses an analogous sound from the library. No raw game library is bundled. The encoded female and male tracks measured −13.9 and −14.0 LUFS integrated respectively.
- [narrate.py](narrate.py) uses Lily, Alice and Nicole in a 65/23/12 blend for the new performance, and George, Daniel and Fenrir for the alternative. Time the breath around the reveal, protect the original table and unit lines, then match the other take sentence by sentence. Use [the script](script.tsv) for narration and [the review captions](review/Blood-Angels-vs-Necrons-Cut04.srt) for final timings.
- The green-screen animation in `shots/subscribe.mp4` is the supplied `ba-commander-25000-v6-greenscreen.mp4`. Keep its original sound. Review public-use permissions for the source clips, game recordings, photos and branded material before publication.

## Rebuild

Run PowerShell at the repo root with the [project dependencies](../requirements.txt), Python 3.12, Windows fonts Constantia, Consolas and Bahnschrift, and FFmpeg with ffprobe, rubberband and drawtext. Keep Cuts 02 and 03 in place. The generated narrator takes and short live extracts are stored in this cut. The separate game library defaults to `G:\AI\dow4 sounds`. Set `DOW4_SOUNDS` if it moves and retain `_extracted_files.csv` and its relative WAV paths.

```powershell
.venv/Scripts/python.exe cut04/plates.py
.venv/Scripts/python.exe cut04/prepare.py
.venv/Scripts/python.exe cut04/mix.py
.venv/Scripts/python.exe cut04/film.py render
.venv/Scripts/python.exe cut04/film.py assemble
.venv/Scripts/python.exe cut04/film.py proxy
.venv/Scripts/python.exe cut04/compare.py
.venv/Scripts/python.exe cut04/review.py --cards --audio --pack
.venv/Scripts/python.exe cut04/check.py --master --decode --pack
```

For a script change, use the [Kokoro model and voices](../cut02/README.md#rebuild-on-windows) and run `cut04/narrate.py`, followed by `cut04/narrate.py --male`. Add the scene start second to either command for a single take. Review the timing of live clips after a dialogue change. For stills, run `.venv/Scripts/python.exe cut04/film.py 5 108 191 295 514`. Use `film.py render 0 1` for zero-based scene indices after a full render. Reassemble, regenerate the review material and check both versions. A fresh checkout can run `.venv/Scripts/python.exe cut04/check.py --decode` without the master or game library.
