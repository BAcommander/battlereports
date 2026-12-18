# The Sixth Point II

[Compare the scores against Cut 21](Compare.html) · Watch the audition (local `listen/Cut21-Score-Audition.mp4`) · [Hear 90 seconds](listen/Overture.mp3) · [Play all ten minutes](listen/The-Sixth-Point-II.mp3)

Open Compare.html locally in Chrome or Edge. **A** selects the first score, **B** the second, and **D** the new mix with the narrator and table audio. Switching keeps the picture clock. **Space** pauses. Select **Pause & mark** to write a timecoded note and **Save notes** before closing. The first score is trimmed by about 0.45 dB for comparison.

The audition uses the 720p Cut 21 picture. It retains 144 dry narration lines and ten table recordings. It omits the earlier backing, game VOX and effects. Unit radio captions and existing visual credits remain in the picture. This is a music review copy. Check captions and credits before release.

## Listen for

| Film time | Change |
| --- | --- |
| 00:00–00:46 | A descending machine call under the breach gives way to the D–A–B♭ horn theme at the title. Lower choral syllables answer a held upper line. The engine takes over at 00:33. |
| 01:11–01:52 | The bikes pass from low strings into a running violin part. A pair of processed trombones drop in pitch as the Nightbringer appears. |
| 02:35.50 | Trumpets, divided strings and short choral answers raise the attack for Assault Doctrine. |
| 04:07.25–04:23 | The reanimation rhythm builds through six bars in triple time, then gives way to a solo violin. |
| 04:36–05:21 | The Guard answer the eight. The drums fall away during the last saves. The shard breaks at 05:13.59 with a sub drop, low iron and falling pitched fragments. |
| 06:15–07:59 | The second attack uses uneven triplets against a sustained violin. Brass and a higher horn answer return with the second pack. |
| 08:25–08:43 | Three bell accents mark the objectives. The major fanfare waits for the 95–89 call. |
| 09:04–10:00 | Harp and cello support the table discussion. A rising trumpet answers the theme in D major at the close. |

## Edit and delivery

The [10:00 lossless master](listen/The-Sixth-Point-II.flac) and the MP3 are for listening. The [9:59 music bed](listen/Cut21-Music-Only.wav) is 48 kHz stereo. Put it at frame zero alongside isolated dialogue and effects. Combining it with the old mixed soundtrack would play two scores. The [seven dry sections](listen/Sections.zip) are synchronized 24-bit FLAC files at −6 dB before desk levels, hall and master processing. The WAV, FLAC and ZIP are local rebuildable outputs.

The first score's cue clock, harmony and main theme come from [write_score.py](../write_score.py). The second version performs those cues with [new parts](arrange.py) and [section players](stage.py). [mix.py](mix.py) handles stereo placement, low bass, room and dynamics. [audition.py](audition.py) builds the dialogue dips, aligns the dry takes and copies the video stream without re-encoding it.

All music is original. The [reference compilation](https://www.youtube.com/watch?v=jG2zf3s9_Kw) guided the orchestral colour and percussion balance. No soundtrack samples, game audio, stock music loops or first-mix recordings are in the score. The individual orchestral samples are from [VSCO 2 Community Edition](https://versilian-studios.com/vsco-community/), CC0. The [first manifest](../instruments.json) and [additional manifest](instruments.json) pin individual recordings and their hashes. The wordless voices are synthesized. The separate picture audition includes the original [battle report](https://www.youtube.com/watch?v=OsyarzuMzEA) table material and the existing Kokoro narration.

## Delivery checks

The preview's picture stream matches the existing 720p film byte for byte. All 14,376 frames and 23 chapters match. The new MP3 measures −16.7 LUFS integrated and −2.2 dBTP. The standalone mix loses 0.71 dB on mono fold-down. The music bed measures −24.1 LUFS and −4.6 dBTP. The AAC preview measures −16.3 LUFS and −3.3 dBTP.

## Rebuild

Use the repository root with NumPy, SciPy and FFmpeg. Only the cache command needs the network on a fresh machine. The comparison player expects the first MP3 in its original folder. The checks use the local battle report media checker and Playwright with Chrome.

```powershell
$env:Path = (Resolve-Path work).Path + ';' + $env:Path
.venv/Scripts/python.exe score21/v2/cache.py
.venv/Scripts/python.exe score21/v2/arrange.py
.venv/Scripts/python.exe score21/v2/mix.py
.venv/Scripts/python.exe score21/v2/audition.py
.venv/Scripts/python.exe score21/v2/audition.py --parts
.venv/Scripts/python.exe score21/v2/verify.py
node score21/v2/check.cjs
```

Earlier dialogue WAVs start at their first scripted cue. Later ones start at the scene boundary. Keep the origin adjustment in audition.py when changing takes. Recheck the final encoded audio after mastering, especially the dice transients and the spoken call before the shard falls.
