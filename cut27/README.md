# Cut 27 · Blood Angels vs Necrons

[Watch the master](review/Blood-Angels-vs-Necrons-Cut27.mp4) · [Offline review and notes](review/Review.html) · [Captions](review/Blood-Angels-vs-Necrons-Cut27.srt) · [Credits](review/Credits.txt) · [Audio checksums](audio.json)

This is the 09:59 audio reference for [Cut 28](../cut28/README.md). It keeps the 720p picture stream and subtitles of the last VOX revision, including the Chaplain at 04:54.721 and “No Mercy!” at 06:53.810. All 14,376 frames, 33 chapter intervals and 193 cue times remain in place. The review has one soundtrack. Open the HTML from the checkout to use the source jumps, roster, timecoded notes and script. The MP4 also works by itself.

## What changed

The Cut 26 listening copy used crossfades around replacements in a mixed track. The old radio channel could continue beyond the caption. This build starts with six separate tracks at 48 kHz. It never feeds the old film audio, a dialogue extraction, the prior MP3 mix, an audition reel or a game recording into the mixer.

| Track | Source and treatment |
| --- | --- |
| Sawyer | John transferred `work/cut26/full-voice.wav` from the recording PC. This is the isolated processed narration exported by [sound26.py](../cut26/sound26.py). It includes 144 performances and their room reflections. No new generation or credit spend. |
| VOX | [22 matched stereo prints](../cut26/vox/saved/README.md). Check every sample against the selection, including silence between calls. Insert once at the listed times with no extra gain. |
| Music | [The Sixth Point](../cut22/review/The-Sixth-Point.mp3), the standalone 320 kbps film arrangement. Apply the speech dips, centre EQ, opening and final automation. |
| Table | [Microphone edit](../cut22/speech.py) from four live dice reactions and six table excerpts. The 27 captions span ten recordings. Preserve the deliberate silence after “Dead” around 05:13. |
| Effects | Replay the Cut 22, 24 and 25 sound designs from synthesis, two CC0 orchestral samples and two CC0 casualty samples. Compare each event list with its archived CSV. Restore the 4.78 s bass hit and remove the three superseded armour hits. |
| Arrival | [Cut 26 Rapid Ingress](../cut26/teleport.py) at its approved level and timing, including the tail under R007. |

The mixer applies the prior dynamics to the backing and narration, then uses the printed VOX with the same short-peak control as the audition. It writes a local 24-bit stereo WAV. FFmpeg takes video from a video-only file, audio from the new WAV, and chapter names and times from the script. There is no alternate mix to switch to. The approved video stream SHA-256 is checked independently of the new container.

## Rebuild on another PC

Playback and the first two checks work from a checkout with the project Python dependencies, FFmpeg and FFprobe. The browser test also uses Playwright and Chrome.

~~~powershell
.venv/Scripts/python.exe cut27/check.py
node cut27/browser.cjs
~~~

For a new master, restore the isolated WAV privately to `work/cut26/full-voice.wav` under the repo root. The `work` directory is ignored. A pull supplies the finished movie and the saved VOX. It cannot restore that narrator file. Use the original 115,008,044-byte file, 48 kHz stereo PCM16, with the SHA-256 in [audio.json](audio.json). On the other PC it was under `C:\dev\battlereports\work\cut26`. Keep it and the private takes backed up separately.

The first command below retrieves missing `pipe` and `iron` samples and verifies them against the pinned score manifest. The picture step can recreate the two revised caption groups from the tracked Cut 26 picture on Windows with the original fonts. The mixer always renders its own tracks. Use `--tracks` on render.py to build only the five non-narration tracks.

~~~powershell
.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'score21');import fetch;assert not [k for k in ['pipe','iron'] if fetch.fetch((k,fetch.meta['notes'][k]))]"
.venv/Scripts/python.exe cut27/render.py
.venv/Scripts/python.exe cut27/check.py --tracks
~~~

The resulting `work/cut27/Blood-Angels-vs-Necrons-Cut27.wav` and the six track WAVs stay local. Exact hashes depend on the renderer, fonts and encoder versions. `check.py --write` records the hashes for an intentionally accepted new print. Review any differences before updating the baseline.

## Delivery notes

- The approved AAC track measured **−14.6 LUFS integrated and −3.0 dBTP**. The largest change in any measured radio window was under 0.01 LU compared with the matched audition. The check uses the full mixed window and ungated K-weighting for these short calls.
- Keep the original narrator-only export, sound sources, approved VOX and a silent picture on the same clock. Preserve event lists and source hashes. For future replacements, rebuild the affected tracks before mastering. A caption boundary cannot tell you when an echo ends.
- This revision removes Dawn of War recordings from the current soundtrack. Eighteen spoken phrases retain earlier wording. The [photo and publication checks](../cut26/vox/RIGHTS.md) still apply. Earlier films and A/B players retain historical soundtracks.
