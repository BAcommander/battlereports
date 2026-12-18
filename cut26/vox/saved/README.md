# Cut 26 · Combat VOX · 22 calls

[Play all 22](All-22.mp3) · [Finished WAVs](stems/) · [Dry performances](takes/) · [Timing and levels](Matched-VOX.csv) · [Rights checks](../RIGHTS.md)

Use the 48 kHz stereo, 24-bit WAVs in `stems/` at the **In (s)** positions in the cue sheet. Each file ends at **Out (s)**. Insert them on an empty VOX track with the old calls removed. Their gain and character effects are already printed. The MP3 adds gaps for listening. **Previous source** identifies what each call replaced.

The 24 kHz mono float WAVs in `takes/` preserve the selected local performances before fitting or effects. [The manifest](manifest.json) has the exact voice direction, text sent to the model, seed, model revision, gain and file hashes. Use the saved take for a remix. Regenerating the same prompt on a different machine may change the performance.

## Decisions to carry forward

- John kept R006, R007, R012, R014, R015 and R021 in the [Combat review](../audition/feedback-combat.json). His note on R014 led to two additional steel reflections behind the natural lead. R015 belongs to the Chaplain at 04:54.721.
- R020 is the third “No Mercy!” reading at 06:53.810, take index 2, seed 29411. The 728 ms cue replaces “Forward!”, which sounded like a number after the score. The other 15 cues have no individual verdict in the saved feedback.
- The [listening copy](../audition/README.md) has the revised captions for both speakers. Its largest measured difference from the original mix across the 22 decoded cue windows was 0.029 LU. Recheck against the intended music and effects when the mix changes.

## On another PC

The reel and WAVs are ready to play. Run these checks from the repository root. The first uses only Python 3.12 or newer. The second restores missing selections into the local work folder without overwriting different takes. The third needs the project's NumPy, SciPy and FFmpeg setup. It compares every sample of each stem with a new render from the saved dry voice and gain, allowing one 24-bit quantisation step.

```powershell
python cut26/vox/saved/verify.py
python cut26/vox/saved/verify.py --restore
.venv/Scripts/python.exe cut26/vox/audition/allcalls.py --check-stems
```

These checks use no paid API, model download, GPU or reference recordings. The [comparison player](../audition/README.md) needs separate media and is for internal review.
