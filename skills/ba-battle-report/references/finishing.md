# Production lessons from Cuts 12–28

## Protect painted details

Use a supplied or cleared photo of the correct painted model. Do not recolour a different chapter or generate a replacement miniature. Record the source, crop dimensions and permission status together. An image can look sharp on the source page and still be too small once cropped. Find a larger original or pull back the framing.

1. Compare the original RGB photo with the first cutout on the actual dark card. A global white key can make white armour, skin, lettering and bright metal disappear. Decode straight RGBA before premultiplication. If colours have already been lost, return to the source photo.
2. Separate the connected studio backdrop, including genuine openings around weapons and limbs. Preserve interior highlights. Protect white paint touching the backdrop with a crop-specific mask. Inspect holes, edge halos and flecks. Check that the mask still fits when the source changes.
3. Make a contact sheet from actual film frames for every roster entry. Check hero images, tactical pauses, small cards, tokens, poster and thumbnail separately. Check each repeat through zooms and transitions. An early jump may land on an arrival effect that hides the intended card. Compare the full-size export at 1:1 and the compressed copy at phone size.
4. Trace repeated faults to the shared image layer. Invalidate cached tokens and regenerate the review sheet. For a locked edit, render the old and corrected layers on the same clock, isolate the changed pixels, keep fades intact and copy the approved audio. Verify the AAC packet hash, subtitles, chapters and full frame count. Keep a small before/after proof and direct player jumps.

[Cut 28 example](../../../cut28/README.md) · [Four native comparisons](../../../cut28/review/Portrait-check.png) · [Production masks](../../../cut28/matte.py). The numeric masks, timings and scene IDs belong to this match.

## Package a condensed report

For a condensed report, lead with how easily the viewer can fit a whole game into their day. Name both armies. John chose **[Warhammer 40K on Your Coffee Break | Blood Angels vs Necrons](../../../cut28/launch/README.md)** for Cut 28. The series is **40K in 10**. Treat this as a preference for a short, recognisable format. We have no performance data. Use a different promise if the length or coverage changes.

1. Give the thumbnail a separate job. [F](../../../cut28/launch/quick/FiveRounds.jpg) proves the promise with **5 ROUNDS**, **9:59** and the actual battlefield at 03:30.125. Pick a clear, recognisable moment from the new native film, confirm the rounds shown and read the duration from the final export. Leave the result out of the title, cover and chapter names.
2. Keep the board visible on the right, the large count and time on a dark field on the left and the platform badge clear at bottom right. Check the title and cover together at 320–480 pixels wide. Prefer authentic gameplay or cleared photography. Skip synthetic scenery, artificial glow, generated models and recoloured paint jobs. Check permissions for map markers too.
3. Compare ideas by what the viewer learns. [A–C](../../../cut28/launch/alternatives/README.md) asked story questions. [D–F](../../../cut28/launch/quick/README.md) showed time saved, a ten-minute challenge and a real preview of the format. Keep the story question for the opening, debrief and pinned discussion. Test one variable at a time if measuring performance.
4. Save the selected title and JPEG together. Make the offline kit, copy fields, review poster and upload ZIP agree. Keep alternate layouts and prompts separate. Cut 28 retains 33 internal jumps and groups them into 16 public chapters. Derive both lists from each new edit.

Prepare a title, long and short descriptions, tags, public chapters, the original match link, credits, a pinned discussion question and playlist copy. Verify public chapter times against the final upload. Merge very short internal review chapters. Keep the upload MP4 and matching SRT separate from the lower-bitrate review package. Record the approval status of photographs, broadcast, voices, samples, channel assets and synthetic material. Check on the intended machine after pulling. A Git push and a channel upload are separate actions.

## Build the master from separate tracks

Follow the [Cut 27 example](../../../cut27/README.md). Save a narrator-only print alongside music, table, effects, set-piece effects and radio, all starting at frame zero. Keep a picture-only master. Back up private tracks outside Git and record the file hashes. Check the source of each sample and compare the actual sound events with their cue sheets.

When removing licensed audio, omit the whole channel. A caption can end before the last reflection and a crossfade can retain a fragment. Avoid carrying an old alternate mix into the player. Check every VOX insert against the approved WAV, including silent gaps. Compare video stream hashes, subtitle times, chapter boundaries, individual cue levels, integrated loudness and true peak after encoding.

Use these decisions for future games. The times, armies, score and audio readings are specific to this example. Match the user's runtime and preserve previous versions.

## Review and reuse narration

Follow [the Sawyer workflow](sawyer.md) for approved batches, interrupted generation, incremental previews and offline checks. Keep paid recording separate from script approval, editing and playback.

- John selected Sawyer (voice ID `8dEUmyPMdDdK91vboYih`, `eleven_v4`, English) in the Grimdark mix. The darker sound is local processing after synthesis. Keep the clean takes. See `cut22/narration/grimdark.py` for the exact audition treatment and level matching.
- Before paid generation, give John a complete editable script. Show existing player and unit calls in context. Keep these on their original tracks. Save edits, stable IDs, pronunciation notes and preserved wording. Wait for John's review and approval. A saved review alone never triggers a paid request.
- Use a short timed line as the replacement unit. Work in scene batches of up to four individual takes. When a line is an incomplete thought, audition it alongside its neighbours before continuing. Verify cadence and terms such as ATV, Ballistus, C’tan and Sanguinary Guard in context. Keep spoken pronunciation overrides separate from display captions.
- Identify takes by exact speech input, voice, model, language, format and any synthesis settings. Keep dry audio, alignment, actual billed usage when reported and a checksum. Reuse unchanged takes when timing or music moves. After a timeout check existing history before retrying. Keep keys and local caches outside version control.
- Match loudness across candidates with the same picture, score and effects. Compare voice alone and in the mix. Preserve final consonants, music hits and space for authentic dice calls. The Cut 22 opening has four reusable regions in one 13-second audition.
- Keep source, album, film music bed and final mix separate. For Cut 22 the second arrangement of The Sixth Point was adapted to the 9:59 picture. Existing unit calls were isolated and checked to minimise old background music. Check the final mix for bleed and review permissions before public release.

## Review the complete local cut

- Preserve the original editor export. Verify its source revision, stable cue IDs and original text. Reconcile earlier drafts with later explicit corrections in a separate record. An old open tab may have missed an approved change. Respect any deliberate new wording or undo. Ask before changing a manual line when the intended wording is ambiguous.
- Keep one resolved timeline for both local reads, the caption file, the on-screen text and the player. Fit around live dialogue and rolls. Listen to neighbouring lines together, especially sentences split over two cues. Check the radio pulses, music level during speech and the final fade after retiming. Keep film positions separate from the offsets inside reusable recordings.
- A correction can affect several graphics. In Cut 23, “almost full strength” changed the map banner, side panel, tactical pause and review description. Inspect the rendered frames as well as the text data. Check the protected wording against all outputs.
- Recompute the offline plan from the film's final wording before estimating new narration. Cut 23 replaced the opening and one mission line, leaving only N003 reusable from the four-line audition. For the earlier Cut 25 handoff, `python cut25/narration.py --json` checks the player, captions, audition, manual edits and cached takes. The Cut 24 changes affect N041 and N141. The Cut 25 sound repair keeps their timing. Cut 26 subsequently corrected N024 and completed the voice pass. Use `cut26/full-timeline.json` and `cut26/verify26.py` for the finished film. Test a fresh checkout with the 720p copy, including seeking, switching voices and exporting notes without a local master.

## Match sound to visible action

- A review timestamp often marks the pause after a problem. Start the check a few seconds earlier. Map the spoken call, movement and impact to the final film clock. Keep intervals for table speech and unit radio intact. Check the second target and the return from a cutaway before moving on.
- Put new attacks on a common timeline for animation and audio, as in `cut24/sync24.py`. Give melee a wind-up, a contact at the visible blow and a short decay. Separate a ranged weapon’s muzzle flash, travel time, impact and any casualty burst. Give different weapons distinct attacks and leave room for narration.
- Check reused effects too. Trace calls that actually render, since models can disappear before the last scheduled attack. In `cut25/frames25.py` the Immortals fire four tracers and then three at another squad. Six inherited sounds bunched together and missed the second volley. Compare the effect log to the first visible frame of each launch and contact. Visible tracers can summarise many more dice.
- For a sound-only correction, isolate the affected stem, preserve overlapping sounds, join in quiet handles and copy the existing video stream. Compare uncompressed audio outside the repair before lossy encoding. Check picture hashes, final peaks, subtitle times and a short in-context clip. Test the 720p player from a checkout without a master as well as the extracted ZIP.
- Tie an arrival to the first visible marker and leave room for the radio response. An unexplained early bang may be an inherited armour sound. Inspect that stem before changing the music. For a scoring call, confirm the points, banner, portrait animation, VOX and next attack in order. See [the Cut 26 mix checks](sawyer.md#make-each-preview-sound-like-the-film).
- Track wound totals from the last confirmed count through damage, saves and the finishing hit. Separate board-centre requirements from nearby objective circles. Mark inferred movement, retain unit identity and centre digits by their visible bounds. Prefer a steady painted-model close-up to shaky handheld footage at the sign-off.

## Cut 21 review

- Preserve approved dialogue and requested unit radio as part of the edit. Compare the rendered timeline to the protected wording before publishing a new draft. Learn from corrections without importing another game's events.
- Use two or three short profile cards only when the stats clarify a choice. Check the actual army list and edition against 39k.pro. Include equipped wargear, record the source and show starting wounds separately from current wounds. For the shooting sequence, listen for the running total after saves, modifiers and ignored damage. Link each change to its roll.
- Show the verified deployment shape beneath the models in overhead orientation. Label any inferred boundary. Check all held objectives before making a kill a condition for scoring. In this game the third held objective is the Necron home, so the Destroyer can survive.
- John chose an original score for this game. Use solemn brass and a wordless choir for the Angels and metallic pulses for Necrons. Leave space for live reactions. Check the opening, transitions and final tail for music from earlier mixes, including any game audio under inherited VOX.
- Audition short acronyms in context in both voices. For these Kokoro blends, unpunctuated ATV worked. Check encoded peaks separately for the master, alternate, proxy and sample.

## Edit a decision around the players

- **Make room before adding time.** Introduce how each side scores and the units that matter later. Cut 15 recovered 20 seconds from the introduction and reached the first move at 00:59. Four six-second pauses, a longer score exchange and a revised ending brought 9:32 to 9:49. Budget in frames, including the end hold. The number of pauses and ten-minute ceiling belong to this brief.
- **Find the decision on the microphones.** Check the surrounding footage for a question and reply, a first successful score or a disagreement in the debrief. Listen before attributing a speaker. Use a neutral table label if uncertain. Keep the real exchange in both narrator versions, keep narration out of its slot and cut any repeated explanation. Preserve context across edits. A quieter room sound can help the transition. Audition the last and first syllables and check the final encoded mix in mono.
- **Pause on the last confirmed board state.** Map film time through the board clock before sampling each unit. Hold orientation, use close views for reactions and the whole board for two-flank plays. Reveal a ring, label or arrow with the relevant words. Leave one clear question on screen. Resume at the same state, without advancing the game during the pause. In Cut 17 the 03:12 interrupt shows five Veterans still waiting to fight. The loss of three appears after the decision.
- **Distinguish similar squads.** Carry stable IDs and flank names through narrative, counters and combat. At 04:07 the restored Immortals in the centre are distinct from those attacked on the left. The first bike squad faces the firing line. The second later scores. Show only confirmed quantities, name whether a count means models, wounds or damage and distinguish attached leaders. Change pips on the frame the models disappear together. Avoid covering the radio, CP card or tray.
- **Reconcile the call with the previous frame.** Count an award once. Before the 05:32.75 break the visible total already includes three points for Purge. Hold 45–56 through the players' confirmation, then add five each for Assassination and Plunder to reach 55–56. Check the first resumed frame as well as the breakdown. An opponent's turn can change eligibility even when a unit dies.
- **Separate the debrief from the replay.** Introduce a quiet scoring unit early, then compare its actual contribution with the winning margin. Here two cards scored ten points in a six-point win. At 08:54 two players discuss a different landing. Use their actual words, keep the observed location visible, mark the hypothetical position and distinguish suggested movement from supporting fire. Do not claim a different winner. Finish with a question specific to the game and leave room after the final words over real models.

## Show the finish on the board

Try the last turn **muted at phone size**. The viewer should be able to point to who scored, where, how many points changed hands and what still has to happen. Keep the scoreboard, map and spoken result on the same award event. These times refer to the 9:49 Cut 20.

| Example | Reusable direction |
| --- | --- |
| 07:49 · Two flanks | Hold the full board. Connect each unit to its own card and show the drop zone before a reserve arrival. Distinguish points available from points banked. Here the two five-point awards take John from 79 to 84 to 89. The amount still needed falls from 11 to 6 to 1. |
| 08:08 · A possible tie | Keep the live 89–85 in place. Show Andrew's four pending points and the possible 89–89 separately. Count a pending award only on confirmation. |
| 08:15 · Three objectives | Give map markers and ledger rows matching numbers. Cut 21 corrects the third marker to the Necron home objective at 08:28. No kill is needed. Three objectives offer twelve, but the primary cap allows six. Show the calculation before posting the award. |
| 08:25 · The final count | Apply the opponent's last four, then reveal the victory and margin. Check the round-by-round table against the end card. |
| 08:46 · Two alternatives | Use one camera for the actual screen, suggested screen and proposed landing. Restore the original positions between separate hypotheses. Reveal the threat, response and supporting fire in spoken order. Keep the actual position identifiable. |
| 09:18 · Why it mattered | Revisit both bike squads in sequence, with a source jump for each. Compare their different jobs. Credit the two scoring units for ten points in a six-point win. Avoid a second introduction to the same unit. End on a concrete tactical question, then let the final line finish over the painted army. |

## Revise commentary and pictures together

- Let a clear table decision stand. Spend the next sentence on its cost and consequence. At 03:12 the players agree to interrupt. At 03:18 the commentary explains the two CP and how five waiting Veterans become two. At 04:07 it connects the surviving Immortals to the danger for the bikes.
- Keep a stable number on each duplicate squad’s map label. Keep attached leaders out of bodyguard counts. Derive the display from verified model visibility at the same board time as the picture, including simultaneous removals. Compare both sides of a casualty, close-up and flank switch. Do not infer losses from an obstructed marker.
- For an edit that fits the old duration, keep the clock and replace only affected windows. Rebuild the new narrator over the same clean backing and preserve real calls inside split scenes. Reuse verified encoded segments for unchanged shots. Redraw changed map shots from native positions and vector artwork. If replacing only captions, protect the progress strip and align overlay coordinates to the video’s chroma grid.
- For overlapping speech on one microphone, use separate caption lines and avoid guessing speaker identities. A modest pitch-preserving slowdown can help if there is room. Cut 20 used 0.91× on one excerpt. Divide local offsets by playback speed, then add the new start. Update the source override end, captions and associated map cues together. Check the last word, the gap before narration resumes and both mixes. Keep the shared recording intact.
- Use a short recurring musical phrase for a score and its later explanation. Pull the bed down around player voices, allow a beat before a decisive impact and listen for clipping and masked consonants in the encoded result.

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
python $check cut20/review/Review-720p.mp4 --frames 14136 --tracks 1
python $check cut20/review/Male-narration.m4a --frames 14136 --tracks 1 --audio-only
```

For a new game, substitute `--edit reports/VIDEO_ID/cut01/edit.json` for `--frames` when checking the complete film. Supply the actual planned track count for each deliverable. With an explicit `chapters` list the check compares every chapter start and end in the encoded video against the edit, including the final duration. Use it on the master and review film. Verify titles separately. For the legacy film run `python cut18/check20.py 20 --review-only` after pulling.

Cut 17's Purge chapter was 750 ms early despite correct captions and duration. Cut 20 writes `round(seconds * 1000)` with a 1/1000 time base. At 24 fps the corrected 332.750 seconds is frame 7986, displayed as 05:32:18. Test actual seeking and note stamps at a fractional boundary, including the previous frame.

1. Wait for the encoders. Check every segment against its expected length before assembly. A still-open MP4 once caused FFmpeg to end the concatenation early and return success. Decode the complete assembled video and verify the expected frame count before making proxies.
2. Mix dry speech and separate music, radio, table and effects tracks where possible. Let real voices finish, cut stray syllables and leave space before a major hit. Reuse older backing only within the same match and disclose any residual material.
3. Check stereo and mono. Measure each encoded audio track independently, including the portable alternate. A clean PCM peak can overshoot after AAC compression. Locate transients, soften only the offending window with short ramps, re-encode from PCM and check again. Aim for about 1 dB of true-peak headroom. Rebuild every dependent comparison and package after a fix.
4. Test the actual local player and a separate ZIP extraction in a fresh browser profile. Seek to live and inserted scenes, switch voices during playback, step both ways, capture and export a note, reload it and check narrow-screen overflow. Confirm the portable version plays without a master. Adapt `cut18/browser20.cjs` to the game's own times, labels and source links. Only create test notes in a disposable profile. When opening the film for the user, leave the visible player ready for feedback with their existing notes preserved.
5. For an authorised push, follow the [media rules](production.md#keep-intermediate-renders-local) and confirm the index contains only the chosen finished reviews and required assets. Rebuild from an isolated index export. Keep local masters, downloads and generated ZIPs out of Git according to the project's convention. For a requested share link, verify access and size on the remote MP4. A raw GitHub URL may download the film. Never send it to someone else unless asked to do so.
