# Blood Angels vs Necrons VOX review

## Current performances

[Listen to the reel](saved/All-22.mp3) · [Use the saved takes and timed WAVs](saved/README.md) · [Read the decisions and rebuild the player](audition/README.md) · [Check release rights](RIGHTS.md)

Use the saved pack for the new mix. R015 is the Chaplain and R020 is “No Mercy!”. The script editor below retains the original performances, early proposals and reference wording for comparison.

## Original script review

Open [Review.html](Review.html) from the checkout in a browser. The only playback dependency is the tracked [Cut 26 mix](../review/Sawyer-Full.mp3). No server, API key or installation is needed to review the script.

1. Click a timecode to hear the current recording. Toggle **Context** to include the surrounding action.
2. Select **Audition** for one proposed call per voice or **All calls** for the full script. A is cinematic and B is battlefield radio. Pick either, type your own words or omit the call. The three local takes can also be kept.
3. Add delivery notes separately and tick **Reviewed**. Use **Save review** to download `BA-VOX-Review.json`. Transfer that file with your work and use **Import** in the editor on the next computer. Browser autosaves stay with the browser and file location. Git does not sync them.

The [CSV](VOX-phrases.csv) is an alternative blank worksheet. Use **Export CSV** in the editor to include your edits. Use the JSON for a full round trip.

## Before recording

The [source audit](Cut26-VOX-audit.csv) identifies 19 game recordings and three local calls. R015 is currently a Terminator. The proposal assigns it to the Chaplain who attacks the Nightbringer. The [six proposed voices](cast.json) and [other suggestions](words.json) are drafts. Respect saved wording and omissions. Review does not authorise paid generation. Never send the existing game audio, table speech or notes to a voice service.

The initial estimate of 79 credits uses 179 characters including delivery tags at the previous Cut 26 rate of 3,058 credits for 6,953 characters. No prices are guaranteed. The editor works offline.

## Optional maintenance

Run `python cut26/vox/build.py` from the repository root to update the embedded cues and blank CSV using NumPy and FFmpeg. The script reads the tracked timeline, source audit, proposed lines and MP3. It uses FFmpeg on PATH or the local copy in `work/ffmpeg.exe`. Run `node cut26/vox/check.cjs` with Playwright and Chrome to check playback, editing, filters and import/export in a disposable profile. Screenshots stay under `work/`.
