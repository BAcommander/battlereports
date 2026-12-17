# Production lessons from Cuts 12–14

Use these decisions for future games. The times, armies, score and audio readings are specific to this example. Match the user's runtime and preserve previous versions.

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

## Check the encoded files

Use the skill's `scripts/check_media.py` with FFmpeg on PATH. Give it the frame count from the planned timeline. Do not derive the expected count from the file under test. The following examples use paths relative to the repository root.

```powershell
$check='skills/ba-battle-report/scripts/check_media.py'
python $check work/cut12/new0.mp4 --frames 144 --tracks 0
python $check cut14/review/Review-720p.mp4 --frames 13728 --tracks 1
python $check cut14/review/Male-narration.m4a --frames 13728 --tracks 1 --audio-only
```

For a new game, substitute `--edit reports/VIDEO_ID/cut01/edit.json` for `--frames` when checking the complete film. Supply the actual planned track count for each deliverable.

1. Wait for the encoders. Check every segment against its expected length before assembly. A still-open MP4 once caused FFmpeg to end the concatenation early and return success. Decode the complete assembled video and verify the expected frame count before making proxies.
2. Mix dry speech and separate music, radio, table and effects tracks where possible. Let real voices finish, cut stray syllables and leave space before a major hit. Reuse older backing only within the same match and disclose any residual material.
3. Check stereo and mono. Measure each encoded audio track independently, including the portable alternate. A clean PCM peak can overshoot after AAC compression. Locate transients, soften only the offending window with short ramps, re-encode from PCM and check again. Aim for about 1 dB of true-peak headroom. Rebuild every dependent comparison and package after a fix.
4. Test the actual local player and a separate ZIP extraction in a fresh browser profile. Seek to live and inserted scenes, switch voices during playback, step both ways, capture and export a note, reload it and check narrow-screen overflow. Confirm the portable version plays without a master. Adapt `cut12/browser.cjs` to the game's own times, labels and source links.
5. For an authorised push, confirm the index contains all intended review copies. Rebuild from an isolated index export. Keep local masters, downloads and generated ZIPs out of Git according to the project's convention. For a requested share link, verify access and size on the remote MP4. A raw GitHub URL may download the film. Never send it to someone else unless asked to do so.
