# Production lessons from Cuts 12–17

Use these decisions for future games. The times, armies, score and audio readings are specific to this example. Match the user's runtime and preserve previous versions.

## Edit a decision around the players

- **Make room before adding time.** Introduce how each side scores and the units that matter later. Cut 15 recovered 20 seconds from the introduction and reached the first move at 00:59. Four six-second pauses, a longer score exchange and a revised ending brought 9:32 to 9:49. Budget in frames, including the end hold. The number of pauses and ten-minute ceiling belong to this brief.
- **Find the decision on the microphones.** Check the surrounding footage for a question and reply, a first successful score or a disagreement in the debrief. Listen before attributing a speaker. Use a neutral table label if uncertain. Keep the real exchange in both narrator versions, keep narration out of its slot and cut any repeated explanation. Preserve context across edits. A quieter room sound can help the transition. Audition the last and first syllables and check the final encoded mix in mono.
- **Pause on the last confirmed board state.** Map film time through the board clock before sampling each unit. Hold orientation, use close views for reactions and the whole board for two-flank plays. Reveal a ring, label or arrow with the relevant words. Leave one clear question on screen. Resume at the same state, without advancing the game during the pause. In Cut 17 the 03:12 interrupt shows five Veterans still waiting to fight. The loss of three appears after the decision.
- **Distinguish similar squads.** Carry stable IDs and flank names through narrative, counters and combat. At 04:07 the restored Immortals in the centre are distinct from those attacked on the left. The first bike squad faces the firing line. The second later scores. Show only confirmed quantities, name whether a count means models, wounds or damage and distinguish attached leaders. Change pips on the frame the models disappear together. Avoid covering the radio, CP card or tray.
- **Reconcile the call with the previous frame.** Count an award once. Before the 05:32.75 break the visible total already includes three points for Purge. Hold 45–56 through the players' confirmation, then add five each for Assassination and Plunder to reach 55–56. Check the first resumed frame as well as the breakdown. An opponent's turn can change eligibility even when a unit dies.
- **Separate the debrief from the replay.** Introduce a quiet scoring unit early, then compare its actual contribution with the winning margin. Here two cards scored ten points in a six-point win. At 08:54 two players discuss a different landing. Use their actual words, keep the observed location visible, mark the hypothetical position and distinguish suggested movement from supporting fire. Do not claim a different winner. Finish with a question specific to the game and leave room after the final words over real models.

## Give the viewer a tactical question

- Try a five- to six-second preview of a genuine problem, such as an exposed landing zone. Label the preview and round. Return to the matchup before explaining the answer. Keep the result out of the hook and chapter names.
- Show the active turn independently of the portrait, voice and CP spender. During a reaction the opponent may act while the turn stays with the original player.
- When the lead changes quickly, update the margin with each confirmed award. Then give the arithmetic one short scene of its own. In Cut 14 the shift from 58–71 to 79–71 is eight, five and eight. The final eight are grouped awards. Credit the quiet scoring unit without giving it the whole turn's points.
- Keep the live score, outstanding awards and hypothetical totals distinct. At 89–85 the four pending points could make it level. Only then explain why one more point would guarantee victory. Show objective control, conditional kills and the cap before the final score.
- For a coaching alternative, retain the real position and animate a translucent copy along a dashed path. Label the example hypothetical. Explain the trade-off without claiming a certain outcome or validating a move from a 2D illustration.
- Listen across both joins of every insert. Cut 14 shortened a line that repeated the previous explanation of Behind Enemy Lines. Re-record both voices if a line changes. Keep the new version's dry takes separate.

## Direct movement and combat

- Start with verified tracks. Save the identities, radii and visibility of each frame as a baseline. Stagger models within ordinary moves, ease into lanes, limit offsets near walls and ease back to confirmed sightings. Exclude reserve arrivals, teleports and stationary units from movement trails. Use the same positions for shadows, labels, attack origins and camera tracking.
- Compare cumulative overlaps per pair, total overlapping pair-frames, abrupt moves and wall crossings before and after. Do not confuse the span from first to last contact with time spent overlapping. In this example the worst pair fell from 155 to 30 frames at 24 fps. The wall count stayed at 92. Treat these as visual review flags.
- Keep attacker and target visible on a phone. Follow the action, then pull back before switching flanks. Give an objective change a brief colour pulse and a contest two distinct colours. Use muzzle flashes and moving tracers for shots, short lunges and arcs for melee, and energy converging on surviving or returning models for reanimation. Keep sparks off missed targets and avoid implying extra casualties with cinematic debris.
- Enlarge the actual tray and labels together. Scale ring positions from original tray coordinates. Keep the die count legible after encoding, wait for the call and avoid duplicating the tally in the sidebar. Use the spare space for the target, cap, remaining wounds or points needed.

## Protect the timeline

Keep source, board and film seconds separate. Store insert positions on one immutable earlier clock. At a cut point, the preceding interval ends before the insert and the resumed interval starts after it. Split a scene if a new insert interrupts it. Shift starts and ends independently. Preserve source timestamps, including the actual table shot at the end.

Use one segment list for render order, voice windows, score cues, captions, masks, note times, jumps, chapters and the progress strip. Regenerate any baked-in strip, even on reused shots. Check both sides of every inserted boundary. Keep transitions, final hold and fade inside the runtime limit.

Keep subsecond offsets in the edit list. A 13.25-second insert is 318 frames at 24 fps. Compute frame and PCM boundaries from absolute times. Write chapter boundaries in milliseconds without truncating seconds first. A source link may start at the preceding whole second. Record each microphone excerpt separately with its source start, duration and local offset. Clip any intersecting source and decision ranges to each retained span. Drop cues from removed material. Check gaps between edited takes return to the scene's source. Cache takes by source and trim settings so moving a cut without changing its duration cannot silently reuse stale speech.

On Windows, use distinct module names for new passes. Earlier scripts modify the Python import path and already import modules such as `story`. Check which module loaded before starting a batch. Use one process per drawing context when the renderer stores a global canvas. Preflight output resolution, frame rate, pixel format, time base and length across native and reused segments.

## Check the encoded files

Use the skill's `scripts/check_media.py` with FFmpeg on PATH. Give it the frame count from the planned timeline. Do not derive the expected count from the file under test. The following examples use paths relative to the repository root.

```powershell
$check='skills/ba-battle-report/scripts/check_media.py'
python $check work/cut12/new0.mp4 --frames 144 --tracks 0
python $check cut17/review/Review-720p.mp4 --frames 14136 --tracks 1
python $check cut17/review/Male-narration.m4a --frames 14136 --tracks 1 --audio-only
```

For a new game, substitute `--edit reports/VIDEO_ID/cut01/edit.json` for `--frames` when checking the complete film. Supply the actual planned track count for each deliverable.

1. Wait for the encoders. Check every segment against its expected length before assembly. A still-open MP4 once caused FFmpeg to end the concatenation early and return success. Decode the complete assembled video and verify the expected frame count before making proxies.
2. Mix dry speech and separate music, radio, table and effects tracks where possible. Let real voices finish, cut stray syllables and leave space before a major hit. Reuse older backing only within the same match and disclose any residual material.
3. Check stereo and mono. Measure each encoded audio track independently, including the portable alternate. A clean PCM peak can overshoot after AAC compression. Locate transients, soften only the offending window with short ramps, re-encode from PCM and check again. Aim for about 1 dB of true-peak headroom. Rebuild every dependent comparison and package after a fix.
4. Test the actual local player and a separate ZIP extraction in a fresh browser profile. Seek to live and inserted scenes, switch voices during playback, step both ways, capture and export a note, reload it and check narrow-screen overflow. Confirm the portable version plays without a master. Adapt `cut15/browser17.cjs` to the game's own times, labels and source links.
5. For an authorised push, confirm the index contains all intended review copies. Rebuild from an isolated index export. Keep local masters, downloads and generated ZIPs out of Git according to the project's convention. For a requested share link, verify access and size on the remote MP4. A raw GitHub URL may download the film. Never send it to someone else unless asked to do so.
