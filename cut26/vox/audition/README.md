# Cut 26 · local VOX auditions

Start with the [saved VOX](../saved/README.md) for editing on another PC. It contains the exact dry and finished performances, the cue sheet and a listening reel. These comparison players embed reference recordings and photos and stay local. See the [rights checklist](../RIGHTS.md).

## Full 22-call review

Open `All-Calls.html` in Chrome. **Play new 16** skips the six Combat performances John picked in [his saved review](feedback-combat.json). **Play all 22** runs in film order. **Matched** and **Cut 26** compare the two actual film mixes at each timecode. Enable **In scene** for the surrounding narration. Press 1 or 2 to replay the selection from either mix. **Save review** exports `BA-Cut26-VOX-All-22.json` with all decisions, including the original six. Use that file to transfer notes between devices.

John selected **No Mercy!** for the Terminator at 06:53.810. It replaces “Forward!” in R020, which repeated “Forward Position” and sounded like a number after the score. Use the [third reading](../saved/stems/R020-Terminator.wav). The approved voice uses seed 29411, the Terminator helmet treatment and a 728 ms slot. `No-Mercy.mp4` plays the change in context. The new player carries over notes for the original line and marks the replacement as kept. The original line remains available under **Cut 26**. [call_picture.py](call_picture.py) updates the Chaplain label for R015 and the 18 caption frames of R020. Only those two keyframe groups are re-encoded. The SRT uses the same changes.

The other 21 calls retain their wording. The six selected Combat performances stay in use. John asked for more metallic tone on R014 while keeping the Combat performance. Add two quiet steel resonances to the Immortals and keep the natural lead clear. Avoid the first-pass vocoder. The other 16 calls use separately generated takes with consistent character direction and effects. R015 uses the approved Chaplain performance in the former Terminator slot.

### Matching future VOX and effects

Use the decoded film mix as the reference for each exact cue window. The original calls differ in level by about 3 LU. A single preset across all the effects misses that variation. Reconstruct the score and effects behind each replacement, then solve for gain on the incoming sound with `level_to_scene` in [allcalls.py](allcalls.py). Keep music, impacts and narration at their original levels. For a different effect supply the appropriate underlying mix with the outgoing effect removed. Check the printed file after encoding. Use the same window and stereo K-weighting on each side, including the full attack and release. These short comparisons are ungated. The separate whole-film reading uses integrated loudness and true peak.

The film score comes from the existing MP3 with the project’s gain rides. [underlay.py](underlay.py) regenerates the effects and compares their event lists with Cuts 22 and 24. The Cut 25 change is outside every call. The Cut 26 teleport remains in R007. The comparison is of entire mixed windows, since the private original radio stems are absent on this PC. It cannot guarantee identical perceived volume for different voices on every speaker. No old game call is mixed into the replacement stems.

The local outputs are `Cut26-VOX-Review-720p.mp4`, `New-16.mp3`, `All-22.mp3`, `Matched-VOX.csv` and `Matched-VOX-WAV.zip`. The ZIP includes the level comparison and 22 time-fitted stereo 24-bit WAVs. The MP3 reels contain the new effects and voices alone. Use the player for mix comparisons. The 720p review is a separate listening copy with re-encoded audio. The original Cut 26 files stay untouched.

### Rebuild the listening copy on Windows

Use the original Cut 26 checkout, Python 3.12 with project dependencies, FFmpeg, FFprobe, the Windows fonts and the two score samples. Run from the repo root. The fetch command retrieves missing percussion samples and verifies them against the score manifest. Reusing the saved takes skips both voice generators. For a voice-only verification stop after the second command.

~~~powershell
.venv/Scripts/python.exe cut26/vox/saved/verify.py --restore
.venv/Scripts/python.exe cut26/vox/audition/allcalls.py --check-stems
.venv/Scripts/python.exe cut04/plates.py
.venv/Scripts/python.exe cut26/vox/audition/combat.py
.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'score21');import fetch;assert not [k for k in ['pipe','iron'] if fetch.fetch((k,fetch.meta['notes'][k]))]"
.venv/Scripts/python.exe cut26/vox/audition/underlay.py
.venv/Scripts/python.exe cut26/vox/audition/allcalls.py
node cut26/vox/audition/test-all.cjs
~~~

## Combat pass

Open `Combat.html` locally. It includes the complete comparison, including the first six processed takes. **Combat** is the new battlefield reading, **Take 1** the earlier Grimdark audition, **Dry** the new voice before character effects and **Cut 26** the original mixed cue. Press 1–4 to switch versions of the same line. **In scene** adds the surrounding narration and music. The player includes all 48 clips.

Choose **Combat**, **Take 1** or **Retake** under **Your pick**. Use **Save review** to export `BA-Cut26-VOX-Combat.json`. This player keeps its decisions and notes separate from the first pass and the script review.

- `Combat-VOX.mp3` uses the same cue order, timing and loudness target as `Six-VOX.mp3`. The Immortal is fourth, at 00:07.
- `Immortal-AB.mp3` plays the first Immortal followed by the new performance.
- `Combat-VOX-WAV.zip` holds the six dry and six processed 48 kHz, 24-bit stereo prints and the cue sheet. Keep this archive for an exact transfer across PCs.

John’s feedback was to get the voices shouting under fire and give the Necron more human inflection. Direct the delivery before adding character effects. Compare the voice alone and in the mix at matched loudness. Keep R014 cold and commanding, with the natural consonants intact. The previous vocoder and ring modulation obscured the actor. The new version colours only the reflections. Leave the narrator and the Cut 26 master alone during auditions.

## First pass

Open `Listen.html` locally. It contains all 36 previews and the existing miniature images. Transfer the single HTML file to another PC. Choose **Play all six**, switch among **Grimdark**, **Dry voice** and **Cut 26**, or use **In scene** to hear the preceding and following Sawyer lines. Gold marks the VOX range. Click a unit to start that take and repeat it with the loop control. Dry takes are level and time matched.

Select **Keep** or **Retake** for the proposed performance and write direction in the notes box. Select the same verdict again to clear it. **Save review** exports `BA-Cut26-VOX-Auditions.json`. Import this file on the other PC. These notes are separate from the [22-line script review](../Review.html).

The six readings preserve the final Cut 26 words. R006, R007, R014, R015 and R021 use the words of the existing game calls. R012 keeps the locally generated Guard line. R015 auditions the Chaplain in place of the existing Terminator. The [cast list](../cast.json) supplied the local Kokoro voice choices. No paid generation or new speech service was used.

The original reference is an excerpt of the tracked mix and contains the existing radio and backing. For the replacement previews the original call interval is fully muted. The music in that gap comes from the film arrangement of The Sixth Point. R007 restores the enhanced arrival sound from [teleport.py](../../teleport.py). These are listening previews. The production mix and approved lines are unchanged. Use the individual WAVs for any subsequent mix with restored separate tracks.

- `Six-VOX.mp3` plays the six processed voices in film order.
- `Six-VOX-WAV.zip` contains 12 local 24-bit stereo WAVs at 48 kHz plus a cue sheet. Each print spans the exact film slot. The MP3 player allows extra silence for starting and stopping playback.
- Audio, player exports and intermediate takes stay local. For a rebuild, install the project dependencies and FFmpeg. Place the [Kokoro weights](../../../cut02/README.md#rebuild-on-windows) under `work/`. Run from the repo root.

```powershell
.venv/Scripts/python.exe cut04/plates.py
.venv/Scripts/python.exe cut26/vox/audition/takes.py
.venv/Scripts/python.exe cut26/vox/audition/process.py
.venv/Scripts/python.exe cut26/vox/audition/build.py
node cut26/vox/audition/test.cjs
```

The optional test needs Playwright and Chrome. It runs in an isolated profile. The production photographs and their sources are recorded in [photos.json](../../../cut04/photos.json).

## Rebuilding Combat

Build the first pass above for the comparison tracks. The combat readings use the free [Qwen3-TTS VoiceDesign model](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign/tree/5ecdb67327fd37bb2e042aab12ff7391903235d3) in `work/vox6/Qwen`, including its `speech_tokenizer` folder. Keep the model and GPU environment outside Git. This setup used a separate Python 3.12 environment at `work/vox6/studio` with CUDA PyTorch and torchaudio 2.11, `qwen-tts==0.1.1`, NumPy and SciPy. The renderer uses local files only and receives text and direction. No game recording, speaker sample or paid API is involved in voice generation.

~~~powershell
work/vox6/studio/Scripts/python.exe cut26/vox/audition/direct.py --selected
.venv/Scripts/python.exe cut26/vox/audition/combat.py
.venv/Scripts/python.exe cut26/vox/audition/build.py --combat
node cut26/vox/audition/test.cjs --combat
~~~

For the 16 additional performances use `direct.py --rest --selected` with the studio interpreter. For retakes use `direct.py --keys R014 --takes 3 4 5`. The performance files are cached by line, direction, model and seed in `work/vox6/combat`. Pick an index in `combat.py` for the original six or `allcalls.py` for the others. Listen for any added or lost words, check the first attack and last consonant, and rerun the mix, build and player test. A different GPU or dependency version may give a different reading for the same seed.
