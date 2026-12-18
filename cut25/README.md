# Cut 25 · The last hold

[Watch both volleys](review/Highlights.mp4) or [open the review player](review/Review.html) and select 07:35 in the moments list.

In [his Cut 24 notes](feedback.txt), John flagged the shooting at 07:38:05 (stream 03:21:40). Six old beam cues ended before the second volley. The Immortals now fire four shots, pause, then fire three. Each tracer has a launch and a contact. The last contact of the first volley is at 07:38:05 in 24 fps timecode.

The sound cues in [effects.csv](effects.csv) follow [the observed frames](frames.json) of scene s436. When changing a scene, check both targets on the final edit timeline. A shot can disappear when a target falls, so count visible tracers before placing effects.

The three uncompressed mixes match Cut 24 sample for sample outside 457.00–462.35 seconds. Both video streams are copied from Cut 24. The 599-second running time, 23 chapters, score, narration and captions are unchanged. No speech generation is needed.

## Sawyer recording plan

**Historical plan.** John approved the N024 correction. All 144 Sawyer lines are now complete. Start with the [Cut 26 handoff](../cut26/README.md) for new revisions. The following instructions describe the original handoff from Cut 25.

Use the [Cut 24 script](../cut24/PLAN.md), [timeline](../cut24/timeline.json) and [protected lines](../cut24/protected-lines.json) with the [Cut 25 picture and effects](review/Review-720p.mp4). N041 and N141 supersede the Cut 23 readings. Keep the earlier editor export as history.

Run `python cut25/narration.py` for an offline check or add `--json` for individual cue texts, film windows and take identifiers. This uses the same profile and checksum-verified dry audition as the [Sawyer workflow](../cut22/narration/README.md). It makes no speech requests. The old opening request script is limited to the old audition.

- The film has 193 cues. Keep all 22 radio cues and 27 table captions with their original audio. Of 144 narrator cues, reuse N003 from 5.12–7.42 seconds in [Sawyer.mp3](../cut22/narration/audition/Sawyer.mp3), placing it at 6.430–8.799 in the film.
- With the archived audition alone, the remaining 143 takes contain 6,949 characters in 53 scene batches of up to four. These are text counts before any spoken spelling changes. Check usage from the actual responses. A voice selection or a script review alone does not authorise spending.
- After John approves a pilot, record just N001 and N002 (52 characters across two requests). Keep dry audio and timing. Apply the [Grimdark treatment](../cut22/narration/grimdark.py) locally, respect the pause after “Sanguinius” and listen through N003 against the Cut 25 score. Confirm the join and pacing before scaling up. Reuse each successful take independently.
- Before recording N024 at 01:29, ask John whether to change “Holding 2 objectives give Andrew” to “Holding 2 objectives gives Andrew”. His reviewed line is intact. Flag written possessives in N045, N075 and N107 for caption review. Keep spoken pronunciation choices separate. Check ATV, Ballistus, Sanguinary Guard, Ophydian, Nekrosor and Szeras in context, along with the joins N049–050, N063–064 and N127–128.
- Build a new cut using the corrected Cut 25 effects, separate score, unit radio and live table stems. Recheck the voiced picture, timecodes, final fade, chapters, audio levels and both players. Preserve this local-voice edit and its separate notes. The [credits](review/Credits.txt) identify the radio and photograph rights checks still needed before publishing.

## Delivery checks

Both 1080p masters and both archived 720p films decoded to 14,376 frames at 24 fps with 23 matching chapters. Each master contains three 599-second tracks. The Cut 25 Grimdark, alternate and backing tracks measured −14.9, −14.6 and −18.1 LUFS integrated, with peaks of −1.4, −2.2 and −2.6 dBTP. The 720p Grimdark audio matched the master. All 193 embedded captions matched the subtitle file. The review players passed Chrome tests locally, from extracted ZIPs and from the staged files without a master.

## Local rebuild

Run from the repo root with the project Python environment and FFmpeg on PATH. A full rebuild needs the Cut 24 source assets, native renderer caches, stem WAVs, processed WAVs and both delivered videos.

```powershell
python cut25/frames25.py
python cut25/mix25.py
python cut25/release25.py
python cut25/verify25.py
```

With review files only, use `python cut25/verify25.py --review-only` to check the picture against the archived Cut 24 stream checksum. If the earlier film exists locally, the check also compares both streams. Use `python cut25/release25.py --pack-only` to refresh the player and portable ZIP from existing review media. With Chrome and Playwright installed, `node cut25/browser25.cjs cut25/review 25` tests the player.
