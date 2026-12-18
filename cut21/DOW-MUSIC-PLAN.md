# Revision 21 · Dawn of War music pass

**Superseded.** John ruled out using the game soundtrack for licensing reasons. Use [the original score](../score21/README.md) for this project. The notes below document the earlier proposal.

**Planned, paused at John's request.** [Cut 21](README.md) is the baseline. Its existing review still uses Kevin MacLeod's orchestral tracks. No replacement mix has been exported.

John prefers Dawn of War music throughout. Do not add a homemade score, generated drones, musical stings, or stock orchestral substitutes, including under the introduction, tactical pauses, scoreboard and outro. Speech, table sound, VOX and synchronised sound effects are separate. Silence is useful before a reveal.

## 1. Check the supplied music before editing

- On the production machine, check `DOW4_SOUNDS` or the existing library at `G:\AI\dow4 sounds`. The other supported input is the [private Cut 05 audio handoff](../PLAN.md#private-audio-for-a-full-remix). The indexed library and transfer ZIP were unavailable in this checkout when the work paused.
- Point `DOW4_SOUNDS` at the folder containing `_extracted_files.csv` and run `.venv/Scripts/python.exe cut05/handoff.py --check-audio`. Keep the private library and transfer pack outside Git. Check usage rights before public release.
- If the individual files are unavailable, ask for the supplied pack before a clean remix. The recovered Cut 06 backing is useful for auditioning the old arrangement, but it combines music, effects, dialogue and occasional voice residue. Do not pass it off as an isolated score or fill gaps with the Cut 21 music.

## 2. Keep the approved edit

Use a sibling output folder such as `cut21b` and separate review note storage. Keep [the script](PLAN.md), [protected wording](protected-lines.json), both narrators, unit calls, dice, player reactions, source jumps, profiles and corrected 95–89 finish. The 599-second film has 14,376 frames at 24 fps. Both profile inserts already count towards that time.

Build independent 48 kHz narration, table, VOX, effects and music tracks. Use the saved takes and the narration logic in [mix21.py](mix21.py). Isolate speech before the limiter. Avoid carrying old music under words or effects from a previously mixed track. Use the original tray and table recordings from `cut04/shots` and `cut15/table`. Keep the extra Cut 08 radio performances, the casualty effects and the louder engine passage. Compare each live line against [the review data](review/review-data.js).

## 3. Audition and place the score

The [Cut 05 cue sheet](../cut05/audio-cues.csv) identifies 21 musical passages and their offsets. Its timecodes belong to the shorter film. Rebuild the cues using the Cut 21 clock below. These are starting points for listening, not a fixed playlist.

| Cut 21 time | Direction |
| --- | --- |
| 00:00–00:46 | Try the Necron intro for the breach, Space Marine main theme for the title and bikes, then Necron main. Leave room for the calls at 00:30.320 and 00:43.830. |
| 00:46–01:52 | Use lower intensity themes under deployment and the two armies' first moves. Preserve the engine lift at 01:12–01:19 and dip before the Nightbringer appears. |
| 01:52–03:22 | Bring in the Marine battle theme for Rapid Ingress, lift through the charge, then pull back for the nine hammer dice. |
| 03:22–05:21 | Let the interrupt and reanimation calls lead. Build through the Guard intervention. Clear the table's “Dead” and let the shard explosion land at 05:13. |
| 05:21–07:59 | Alternate the faction themes on changes of initiative. Dip for the first Purge exchange and both casualty cries. Let the comeback build at 07:11. |
| 07:59–09:59 | Hold the victory theme until 95–89 is revealed. Keep the players clear at 09:04. Return to the Marine theme for the second pack and let the sign-off finish before fading. |

## 4. Deliver and verify

- Keep a cue sheet with source clip, offset, gain, fades and final film time. Audition joins in stereo and mono. Confirm every music entry comes from the supplied Dawn of War material, including fills and tails.
- Re-render the outro credit in [paint21.py](paint21.py). Update the player footer, credits, README, highlights and portable package. Keep the original Cut 21 files and feedback intact.
- Check both voices, the backing, preview and ZIP. Adapt [check21.py](check21.py) and [browser21.cjs](browser21.cjs) to the new paths and note key. Verify 23 chapters, the Purge chapter at 05:42.750, all source links, caption sync, voice switching and note export.
- Measure every encoded audio stream for true peaks. The first Cut 21 AAC master overshot despite safe WAV levels. The verified 256 kbps master used a 0.3 dB trim and measured about −14.6 LUFS for speech mixes. Recheck the new encodes independently.
