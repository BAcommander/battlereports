# Cut 26 · Sawyer · Grimdark · 09:59

**[Current Cut 27 master](../cut27/README.md)** · [Listen to all 22 new calls](vox/saved/All-22.mp3) · [Use the exact WAVs](vox/saved/README.md) · [Release checks](vox/RIGHTS.md)

The links below describe the original mix with 19 legacy game recordings. The separate VOX listening copy replaces all 22 calls and updates the Chaplain and “No Mercy!” captions. See the [rebuild notes](vox/audition/README.md).

[Full review](review/Full.html) · [720p film](review/Sawyer-Full-720p.mp4) · [Captions](review/Sawyer-Full.srt) · [Timed script](FULL.md) · [Credits](review/Full-Credits.txt)

**From 05:57** jumps to the first of the 60 new takes. **Teleport** and **Grievous Blow** play the two revised sequences with their lead-ins. **Script** lists all 193 cues. Pause to add a note with the timecode, source and line ID. Notes for this cut are separate from the earlier previews. The player uses the local 1080p master when available and falls back to 720p. For an offline review on another computer, extract Sawyer-Full-Review.zip and open Review.html.

### Final recording and mix

The [recording ledger](recordings.json) covers all 144 lines. ElevenLabs reported **3,058 credits** for the 143 new takes in Cut 26, covering 6,953 characters. N003 reuses the earlier audition at no additional cost. The ledger stores each speech input hash, audio checksum and reported cost. N003's checksum covers the source audition. The clip runs from 5.12 to 7.42 seconds within that recording. The ledger does not contain dry speech or credentials.

The [last batch](remaining-lines.json) covered N085–N144, with 2,882 characters and **1,267 credits** reported for 60 separate requests. All 84 earlier narrator takes were reused. The [full timeline](full-timeline.json) has 144 Sawyer lines, 22 unit calls and 27 captions for table audio. The local narrator comparison uses the same revised effects and score timing. The music is the original BA Commander score, The Sixth Point.

- [Rapid Ingress](review/Teleport-Full.mp4) removes the three early armour impacts from the effects track only. The stereo rise, bass discharge and metallic echoes accompany the arrival at frame 2872. The effect measures 1.20 times the previous RMS level before mixing, about +1.58 dB. It recedes under the unit call.
- [A Grievous Blow](review/Grievous-Blow.mp4) starts the award and N071 together at 04:51.956. John goes from 29 to 34. The banner clears before R015 at 04:54.721. The wound count and attacks follow. The original dice and table exchanges keep their timing.
- Both versions run 14,376 frames at 24 fps with 33 chapters. The 1080p mix measures −14.6 LUFS integrated and −3.0 dBTP. The 720p mix measures −14.7 LUFS and −1.7 dBTP. The 05:58 player requires the archived preview media.

### Verify a fresh checkout

Open `cut26/review/Full.html` to watch the whole film. The files in Git are sufficient for playback, verification and making the portable ZIP. From the repo root, run the following with Python and FFmpeg available. The two browser checks also need Chrome and Playwright.

```powershell
python cut26/verify26.py --media
python cut26/player26.py --full --pack
node cut26/browser26.cjs --full
node cut26/browser26.cjs --full --portable
```

For an audio revision, restore the private cache and run `python cut26/verify26.py --private` to compare all 144 source checksums and costs with the ledger. The original three- and six-minute players remain at `review/Review.html` and `review/SixMinutes.html`. Use `--six --pack` to rebuild the six-minute ZIP.

### Rebuild the full film offline

Restore the existing private take cache, original scene renders, audio stems, accepted intermediate mixes and project environment first. These commands make no speech requests. Keep the 1080p masters and generated ZIPs local.

```powershell
.venv/Scripts/python.exe cut26/full26.py
.venv/Scripts/python.exe cut26/grievous26.py
.venv/Scripts/python.exe cut26/sound26.py --full
.venv/Scripts/python.exe cut26/preview26.py --full --picture --release --check --small
.venv/Scripts/python.exe cut26/player26.py --full --pack
node cut26/browser26.cjs --full
node cut26/browser26.cjs --full --portable
```

## Previous preview through the first Purge kill

The earlier players, samples and audio comparisons below need their [archived local media](../docs/media-retention.md). The full film and its two samples are included in Git.

[Open the 05:58 review](review/SixMinutes.html) · Rapid Ingress sample (local `review/Rapid-Ingress.mp4`) · 720p film (local `review/Sawyer-Six-Minutes-720p.mp4`) · Mixed audio (local `review/Sawyer-Six-Minutes.mp3`) · [Captions](review/Sawyer-Six-Minutes.srt)

**From 03:07** starts the new section at the first hammer roll. **Teleport** plays the Terminators’ arrival in context. The previous player keeps its own browser notes. The local 1080p master and ZIP are generated separately. For the portable version, extract the ZIP and open Review.html.

### Recording and sound

John requested the next three minutes and [a sound for Rapid Ingress](feedback-six.txt). At [00:54:40 in the stream](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s), the players discuss the gap. His 02:03:17 note lands during N032. In the film, the six markers start to materialise a few seconds earlier. The [original stereo effect](teleport.py) builds into frame 2872 (01:59:16 at 24 fps). The initial discharge precedes R007, and the short tail drops under “We are death”. The previous 03:07 mix matches outside that effect up to its review fade.

The [planned 40 lines](six-minute-lines.json) span N047–N086. ElevenLabs returned 38 individual takes, N047–N084, for **808 reported credits**. It declined N085 with HTTP 401 quota_exceeded. No retry was made and N086 was never submitted. This test ends after “The Land Speeder swings left” with a review-only fade. The full film subsequently resumed at N085 and reused all 84 cached reads. No player speech or VOX was submitted.

The [timing edits](six-minute-edit.json) preserve the reviewed script and the gaps for dice and table dialogue. The mix verifies 17 radio cues and 17 table captions against Cut 25 PCM before layering the teleport. It leaves the Nightbringer’s blast a beat before the narrator returns. Each video runs 8,600 frames at 24 fps with 22 chapters. Both encoded mixes of the Sawyer preview measure −14.5 LUFS integrated and −3.0 dBTP. Chrome playback tests cover the local and extracted players, notes and voice switching.

## Previous preview through the Terminators’ charge

[Review the first 03:07](review/Review.html) · Watch the MP4 (local `review/Sawyer-Three-Minutes.mp4`) · Listen to the mix (local `review/Sawyer-Three-Minutes.mp3`) · [Captions](review/Sawyer-Three-Minutes.srt)

Select **From 00:33** to start with the Necrons. Switch between **Sawyer · Grimdark** and **Cut 25 · local** at any point. Captions follow Sawyer, including the approved correction to Andrew’s score at 01:29. **Script** jumps to individual lines. **Pause & add note** records the time, source, voice and active line ID.

## Extension through round two

John requested approximately three minutes. This preview ends at 03:07.375 after the Terminator calls “Charge!” and before the dice. It covers 17 scenes and 12 chapters, with 4,497 frames at 1080p and 24 fps. The encoded mix measures −14.6 LUFS integrated and −3.0 dBTP.

The [new lines](three-minute-lines.json) cover N010–N046. ElevenLabs reported **844 credits** for 37 separate takes totalling 1,921 characters. The original nine takes brought the cache to 46 at that point.

The [timing edits](three-minute-edit.json) shorten pauses locally, including the gaps between “Invader” and “ATV”. Keep the dry takes intact. The uncompressed mix matches the approved opening through 32.930 seconds and all 13 Cut 25 radio intervals before the preview fade. The fade belongs only to this excerpt.

## Batch 4 · Blood Angels

Watch the full 33-second preview (local `review/Sawyer-Blood-Angels.mp4`) · Listen to the mix (local `review/Sawyer-Blood-Angels.mp3`) · Compare the Blood Angels introduction (local `review/Blood-Angels-Comparison.mp3`)

The Blood Angels card starts at 00:20. The comparison plays the same 13 seconds with Cut 25 first, then Sawyer at 00:14. The original Outrider radio call closes both versions. The first 20 seconds of the new mix match the preceding preview up to its closing fade.

John approved N007, N008 and N009. The separate takes cost 24, 17 and 20 credits respectively. N007 uses the normal Grimdark treatment. N008 has a 1.10 tempo multiplier and uses the wider caption window from 24.000 to 26.875 seconds. N009 has a 1.07 multiplier. The mix rejoins the original radio and music between 30.425 and 30.490 seconds after the last dry word. R001 begins at 30.524. Its uncompressed mix matches Cut 25 sample for sample before the short preview fade at 32.930.

The video runs 792 frames at 24 fps and measures −14.8 LUFS integrated and −3.2 dBTP. This preview covered the first nine narration cues.

## Batch 3 · The mission

Watch the 20-second opening (local `review/Sawyer-Mission.mp4`) · Listen to the mix (local `review/Sawyer-Mission.mp3`) · Compare just the briefing (local `review/Mission-Comparison.mp3`)

The mission card begins at 00:13. The comparison plays Cut 25 first, then Sawyer at 00:08. Both use the film arrangement of The Sixth Point and the Cut 25 effects. The uncompressed opening matches the approved matchup through the start of its preview fade. Only the 20-second preview fades at the end of the mission card.

John approved N005 and N006. ElevenLabs reported 16 and 18 credits respectively. Both clean takes have independent cache entries. After Grimdark processing, N005 uses a 1.065 tempo multiplier to fit the existing caption. N006 keeps the normal Grimdark pace. The 1080p review runs 480 frames at 24 fps and measures −15.0 LUFS integrated and −3.2 dBTP.

## Batch 2 · Five rounds

Watch the 13-second opening (local `review/Sawyer-Matchup.mp4`) · Listen to the mix (local `review/Sawyer-Matchup.mp3`) · Compare the matchup (local `review/Matchup-Comparison.mp3`)

John approved one further scene batch. N003 was already available, so N004 was the only new request. The service reported a character cost of 21 for 48 characters. The comparison plays Cut 25 first and Sawyer at 00:08. The two versions of the title sequence measured −14.6 and −14.5 LUFS respectively.

The new read needs more room than the original subtitle window. The mix removes 260 ms of silence after “Five rounds” and uses a 1.14 tempo multiplier after Grimdark processing. N004 runs from 8.875 to 12.708 seconds on the revised timeline, with the caption visible on frames 213–304. Keep this timing when mixing the full film. The scene ends at 13 seconds. The pilot fade at the end of this sample is for review only.

## Batch 1 · Original pilot

Watch the nine-second pilot (local `review/Sawyer-Grimdark.mp4`) · Listen to the mix (local `review/Sawyer-Grimdark.mp3`) · Compare Cut 25 and Sawyer (local `review/Before-and-After.mp3`) · [Revised script](PLAN.md)

The comparison plays the local Cut 25 narrator first. Sawyer starts at 00:10. Both use the same picture timing, original score and effects. The short fade after the title is for the pilot.

John initially approved two new takes. N001 and N002 were recorded separately using the selected Sawyer profile. The API reported character costs of 12 and 11. N003 uses the archived matchup introduction. Each new take has its own verified dry recording and alignment in local work storage. Check the audio when revising timings. Both new alignments extend the terminal punctuation 80 ms past the end of the audio file. The spoken characters fit.

The [timeline](timeline.json) and [protected wording](protected-lines.json) carry the approved correction to N024. The previous films and captions remain as reviewed. The full film applies full-edit.json on top of this timeline. Only N001–N003 are in the pilot.

## Rebuilding the earlier previews

With the original project Python environment, FFmpeg and the local caches, run these from the repository root.

```powershell
.venv/Scripts/python.exe cut26/script26.py --prepare
.venv/Scripts/python.exe cut26/pilot.py
.venv/Scripts/python.exe cut26/matchup.py
.venv/Scripts/python.exe cut26/matchup.py --mission
.venv/Scripts/python.exe cut26/matchup.py --angels
.venv/Scripts/python.exe cut26/sound26.py
.venv/Scripts/python.exe cut26/preview26.py --picture --release --check
.venv/Scripts/python.exe cut26/player26.py
node cut26/browser26.cjs
.venv/Scripts/python.exe cut26/sound26.py --six
.venv/Scripts/python.exe cut26/preview26.py --six --picture --release --check --small
.venv/Scripts/python.exe cut26/player26.py --six --pack
node cut26/browser26.cjs --six
node cut26/browser26.cjs --portable
```

The browser check needs Chrome and Playwright. Use `cut26/script26.py --json` for the full offline plan. With the private API responses restored, `cut26/script26.py --ingest --ingest-matchup --ingest-mission --ingest-angels --ingest-three --ingest-six --ingest-rest` verifies and caches the 143 recorded responses offline. N003 comes from the archived audition. A fresh checkout needs the private take cache restored before replanning or mixing. Keep the encrypted key, API responses and dry takes outside Git. Never regenerate missing audio merely because a checkout lacks the cache.

The mixer rebuilds the spoken music bed from The Sixth Point, adds Cut 25 effects and places the bass accent at 4.78 seconds. It checks the result with the original voice against the Cut 25 PCM master before substituting Sawyer. Both pilots measure −15.1 LUFS integrated. The nine-second delivery has 216 frames at 24 fps.
