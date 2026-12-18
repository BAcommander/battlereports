# The Sixth Point

An original score for Blood Angels vs Necrons, written against [Cut 21](../cut21/PLAN.md). John chose solemn brass and choir for the Angels and cold metal pulses for the Necrons. The title refers to the six points that decide the game.

[First listen · 60 seconds](listen/First-listen.mp3) · [With the Cut 21 narrator · 60 seconds](listen/With-narration.mp3) · [Full music · 10:00](listen/The-Sixth-Point.mp3)

The existing film is unchanged. The [9:59 stereo WAV](listen/Cut21-Music-Only.wav) starts on frame zero and dips with the dialogue. Use it as the music track alongside isolated narration, microphones and effects. Layering it over an old mixed track would restore the previous music. Revisit inherited game VOX, effects and credits separately before any public release.

## Listen for

| Film time | Musical idea |
| --- | --- |
| 00:00–00:33 | A cold metallic opening. The horns climb D–A–B♭ and leave the phrase hanging on E. Choir and moving strings introduce the Blood Angels. |
| 00:33–01:52 | The machine rhythm cuts in and fragments the tune. The brass returns briefly with the bikes. The pulse deepens as the Nightbringer arrives. |
| 01:52–03:22 | The hammer squad, the charge and a higher brass reply for Assault Doctrine. Leave room for the nine attacks and the interrupt. |
| 03:22–05:21 | The Necron pulse overtakes the choir. Metal strikes climb through reanimation. The music drops for the table call and hits again at 05:13.59. |
| 05:21–07:59 | The first Purge exchange gets space. The machine rhythm returns with the Destroyers, then the Marines take the lead. |
| 07:59–08:41 | Alternating voices for opposite edges. Three bell strikes mark three held objectives. The major chord waits until 08:38.13. |
| 08:41–10:00 | The debrief thins to strings. The second pack brings back the opening theme. The final phrase resolves to D. The last second gives the standalone track a quiet tail. |

## Sources and production

The [reference compilation](https://www.youtube.com/watch?v=jG2zf3s9_Kw) informed the instrumentation and pacing only. No game audio, sampled music, previous score or stock loops are in the composition. The sole external instrument library is [Versilian Studios VSCO 2 Community Edition](https://versilian-studios.com/vsco-community/), provided under CC0. The [manifest](instruments.json) pins the upstream commit and file hashes for 90 individual notes, articulations and percussion sounds. The wordless ensemble uses synthetic vowels, formants, pitch drift and vibrato. The narration audition uses the existing Cut 21 voice takes without the film backing.

The [four dry stereo stems](listen/Score-stems.zip) start together at zero. They are 48 kHz, 24-bit FLAC with 6 dB headroom added before export. Brass and strings share the Orchestra stem. Choir, Drums and Machine are separate. The common hall, dynamics and level automation happen after the stems. The main 256 kbps MP3 measured −16.3 LUFS integrated and −2.2 dBTP. The 9:59 bed measured −24.7 LUFS and −6.6 dBTP.

## Rebuild

From the repository root with NumPy, SciPy and FFmpeg available, run these commands. The first caches and verifies the CC0 samples in the ignored work directory. The other two run offline. The large WAV and stem archive are local outputs.

```powershell
$env:Path = (Resolve-Path work).Path + ';' + $env:Path
.venv/Scripts/python.exe score21/fetch.py
.venv/Scripts/python.exe score21/write_score.py --full
.venv/Scripts/python.exe score21/prints.py
```

Edit the cue times, parts, melodies and harmony in [write_score.py](write_score.py). Adjust the individual instruments in [ensemble.py](ensemble.py), the room and fades in [master.py](master.py), and the narration dips in [prints.py](prints.py).
