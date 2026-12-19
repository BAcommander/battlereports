# Preparing the next BA Commander report

## Starting a second game

Start with the completed stream link. A clear overhead view, visible turn and score changes, and links to both lists make the biggest difference. If recording a new game, hold a clean shot after deployment and each player turn, say the score and CP change aloud and keep the original dice camera feed. Those few seconds save repeated searches through the footage.

| Stage | What carries over | Work for each match |
| --- | --- | --- |
| Intake | [Intake script](../skills/ba-battle-report/scripts/intake.py) creates a game folder and collects available captions, possible roster links and optional reference media. | Verify both lists, leaders, reserves, mission, first player and final score from the recording. The game file starts with empty units and events. |
| Board and evidence | [Andrew’s layout editor](../references/Replay-map-tools.zip), [game file format](../skills/ba-battle-report/references/data.md) and score checks. | Fit the terrain to a clean overhead. Save the crop, JSON and marked PNG. Track each squad and model through sightings, losses and returns. Mark estimates, corrections and any agreed finish. |
| Story and picture | [Drawing and timing examples](../skills/ba-battle-report/references/production.md#direct-and-render), portrait checks, dice treatment and tactical pauses. | Choose the turning points, confirm rolls and stratagem costs, source the actual models and animate the new board. Keep original footage times separate from film times. |
| Sound | Local scratch narration, [Sawyer direction](../skills/ba-battle-report/references/sawyer.md), original score and VOX techniques. | Write the script, select live exchanges and retime effects. Review the local film before approved paid takes. Back up the silent picture and isolated narration, table, music, effects, set pieces and radio privately. |
| Delivery | [Reusable player](../skills/ba-battle-report/scripts/review.py), [media checks](../skills/ba-battle-report/scripts/check_media.py) and the [Cut 28 launch example](../cut28/launch/README.md). | Supply a rendered film and its edit, check the final score and source jumps, then rebuild captions, chapters, artwork, copy and credits for this match. |

**The main work is reconstructing the match.** A scoreboard can confirm the total while two awards are in the wrong order. Transcribe independent checkpoints before comparing the ledger. Use a clear, continuous overhead for the first repeat if possible.

**First production milestone.** Take one player turn through a 60–90 second local preview with a move, a consequential roll or decision, and the resulting board or score change. Check it against the stream in the player. Time footage review, data entry, rendering and corrections separately. Use those measurements to budget the remaining turns. Then finish the full local cut before recording paid lines.

**Best engineering improvement.** Make the same renderer read two different games. [Cut 28’s patch](../cut28/layers.py) imports Cut 21 and [its assembler](../cut28/finish.py) expects the locked Cut 27 picture. Keep that recovery path intact. For the next report, put the board, roster, portraits, sightings, events and scores under `reports/VIDEO_ID/`. Use `cut01/edit.json` for timing and scene choices. Feed one timeline into graphics, audio cues, captions, chapters and review jumps. Test a second match without editing shared drawing code or importing an old match. This part still needs implementing.

Run `.venv/Scripts/python.exe tools/test_battle_review.py -v` before starting and follow the [intake steps](../skills/ba-battle-report/references/production.md#gather-evidence). A fresh checkout needs the local voice files, FFmpeg, FFprobe, Node and a working yt-dlp for public intake. On the original G: render PC, if yt-dlp is missing from PATH and the virtual environment, the cached module is available via `$env:PYTHONPATH=(Resolve-Path work/cut04/packages).Path` in a fresh PowerShell session. Check with `.venv/Scripts/python.exe -m yt_dlp --ignore-config --version`. That cache is outside Git.

## Sound and picture references

For unit radio, follow the [Combat VOX process](../cut26/vox/audition/README.md) and [saved example](../cut26/vox/saved/README.md). Write original lines for the action. Direct a shout with a specific threat, breath and stressed word. Keep the Necron lead expressive and add metal to the reflections. Match each sound in its mixed scene, then remeasure the encoded result. Keep dry selections, finished stems, decisions and captions together. The [rights checklist](../cut26/vox/RIGHTS.md) separates reference media from reusable production assets.

For the current production, start with the [Cut 28 film review](../cut28/review/Review.html), [portrait workflow](../skills/ba-battle-report/references/finishing.md#protect-painted-details), [separate-track workflow](../cut27/README.md), [current captions](../cut28/review/Blood-Angels-vs-Necrons-Cut28-720p.srt) and [recording workflow](../skills/ba-battle-report/references/sawyer.md). See [Cuts 18–20](../skills/ba-battle-report/references/finishing.md#show-the-finish-on-the-board) for endgame scoring, audio overlap and chapter checks. See the [Cut 15–17 lessons](../skills/ba-battle-report/references/finishing.md#edit-a-decision-around-the-players) for using real table exchanges, tactical pauses, strength graphics and a post-game discussion. This guide covers decisions worth carrying into a different game.

John ruled out Dawn of War recordings for licensing reasons. Use the soundtrack as a listening reference only. For Blood Angels vs Necrons, [The Sixth Point](../cut22/README.md) is the original score in Cut 22. Keep the earlier homemade cues and stock substitutes out of the replacement mix.

## Carry forward Cut 28

Review the [native four-shot comparison](../cut28/review/Portrait-check.png) before keying models. Light paint needs to remain opaque on the dark cards. Follow the [portrait and export checks](../skills/ba-battle-report/references/finishing.md#protect-painted-details). Check full-size faces, moving cards and every reused thumbnail. For a condensed episode start with the [Coffee Break approach](../skills/ba-battle-report/references/finishing.md#package-a-condensed-report). Rebuild the public chapter list and discussion question around the new game's decisions.

## Review words before paid narration

John chose Sawyer in Grimdark mode. Give him a full, editable transcript with scene times, existing radio and table dialogue, preserved manual wording and a place for delivery notes. Keep an offline draft available while he reviews. Wait for his approval before submitting any new paid narration. The [Cut 22 workflow](../cut22/narration/README.md) keeps each narrator line individually replaceable and groups up to four per scene batch. Never send player dialogue or notes for synthesis.

After the script pass, give John the complete film with local narration and the intended original music. Reconcile saved edits with later confirmations by cue ID. If a line runs long, adjust the surrounding timing while holding live audio in place. Check that the new words agree with the animated graphics, subtitles, review jumps and notes. Run `python cut26/verify26.py --media` to check the completed Blood Angels vs Necrons film. The [Cut 23 lessons](../skills/ba-battle-report/references/finishing.md#review-the-complete-local-cut) cover this pass.

## Extend a voice review

Start with the opening over the real score and effects. Once John approves a larger section, extend through a natural pause and include the previous material. Save the whole recording before processing each take. Compare its input hash with the approved words and voice settings. After an interrupted run, check any uncertain requests and resume only the missing approved lines. Time and cost estimates are separate from reported charges.

The [Cut 26 checks](../cut26/README.md#verify-a-fresh-checkout) can run without credentials. The 144 finished lines include one audition excerpt. The [ledger](../cut26/recordings.json) identifies the 143 new takes and their costs. Keep the private cache backed up separately. Check the last audible sound of each line alongside the next call, dice roll or music cue. Preview fades must end before the next spoken line and must be removed when extending the cut. Keep separate notes and give each player a jump to its first new scene.

## Capture the game

Keep the original report link or file, both army lists including attachments, mission, deployment, starting points, end card and any corrections from the players. Note who plays first. A clean overhead at deployment, after each player turn and after any important reserve arrival or casualty makes the reconstruction much easier. Keep the same orientation. Record both the spoken result and what the camera actually shows if the players talk through the end.

### Dice coverage

Record the tray camera separately at full resolution if possible. Keep a steady overhead angle, lock focus on the pips, diffuse the lights and use contrasting dice. Roll near the centre and leave the dice untouched for a beat after the call. Record a shared clap or other sync cue with the commentary.

When the broadcast inset is all that survives, measure its pixel dimensions in the highest-quality source. In Cut 04 the 320 × 176 crop filled 860 × 473 pixels. In Cut 05 the tray measures 492 × 270 in the 1080p stream and occupies that same area in the master. Check the master at 100% as well as the review copy on a phone.

Hold the clearest real frame for the count, keep the table microphones, then bring in the confirmed total as type. Avoid inferring individual pips from a blurred image. Distinguish successive rolls on the same card and wait for the players to call each result. Keep the source timestamp and any skipped discussion in the edit notes.

### Map effects and reserve arrivals

Draw movement from the history of each visible model. Break trails at teleports or changes of identity. Anchor wrecks to the last sighting, place smoke below live models and keep labels, captions and scores steady. Use faction colours to clarify a fight for an objective, leaving uncertain control in brass. Confirm scoring from the players and scorecard.

For a major reserve arrival, plan the music dip, ground effect, push towards the landing point, portrait hit and return to the map together. Keep the voice reply clear of the narrator. Time short effects against the final audio clock, especially when the reconstruction slows for a dice insert. Review the transitions on both voice tracks. Check inherited attacks for missing or doubled sounds. Follow [the Cut 24–25 combat checks](../skills/ba-battle-report/references/finishing.md#match-sound-to-visible-action) to compare visible launches and contacts against the mix. For [Cut 26](../cut26/README.md), three early armour impacts came from the effects stem. Anchor the new discharge to the first visible arrival. When an award moves, check the banner, scoreboard, radio indicator and attacks together.

## Build the map

1. Extract [Andrew's tools](../references/Replay-map-tools.zip) and open **Map-layout.html**. The default is the corrected layout from Blood Angels vs Necrons. Compare **Original footage** with **Current ruins** using opacity. The supplied layout has 36 wall segments and eight tower bases.
2. Save any existing work. For a new game, crop to the table edges, correct perspective and prepare a clean overhead in the same aspect ratio as 1395 × 1080. **New board** scales the picture to that canvas. Work in the full-map view for a custom layout.
3. Draw **Wall** along each built section. Leave open tile edges clear. Use **Tower** across opposite corners of the footprint on the ground. Use pen marks as notes. Check straight edges with **Align to tile**. Hold Alt at the start of a line for free angles.
4. Use **Repeat opposite** only for verified symmetry. The supplied board pairs tiles. A custom board rotates shapes 180° about the centre. Each copy can be edited independently. Check both sides after moving any endpoint.
5. Save the clean board, **JSON** and **marked PNG** together. The PNG also carries a `RuinDrawing` text field. Keep the JSON because image editors can strip metadata. To resume, reopen the same picture with **New board**, then **Open JSON**. Custom board work is not autosaved.
6. Overlay the map and objectives on the original overhead before placing units. Coordinates start at the upper left, with x to the right and y down. On this game multiply the 930 × 720 viewer positions and radii by 1.5 to get editor coordinates. Recalculate that transform for new footage. Walls have two endpoints and tower footprints have four corners.

Changing the editor drawing leaves the already exported film and saved position views unchanged. The renderer uses a baked terrain image. Make a clean terrain layer and check it against the markings before using it as a background.

## Reconstruct the action

Start a new set of sightings, scores and effects for each game. The stage data, round boundaries, camera moves and source times in [cut 02](../cut02/README.md) belong to one match. Use the map editor for terrain and the battlefield viewer as a reference for inspection.

| Record | Fields to capture |
| --- | --- |
| Roster | One persistent ID per model, player, unit ID, type, attached leader, base radius, reserve status |
| Overhead sighting | Source time, round and active player, model ID, x, y, visibility, evidence or estimate |
| Event | Source time, unit IDs, action, loss or return, spoken explanation, confidence |
| Score | Round, scoring player, turn owner, objective or card, change, running totals, end-card check |
| Edit | Replay time, source time, narration, focus units, camera, caption, effect and score cues |

Keep the same ID when a model redeploys or reanimates. Separate an obscured model from a casualty. Confirm attachments and counts against the lists. Keep duplicate squads distinct, especially when a survivor later scores. Check all bases against walls, towers, neighbouring bases and the map edges. A clean curve between sightings is an estimate. Label it accordingly.

When commentary, live overlay and scoreboard disagree, log the discrepancy. Check the relevant footage and round-end totals. A kill during the opponent's turn may have a different scoring consequence. Keep the event and the scoring change separate. Label any discussed finish on screen.

## Shape and review the film

Use the first 20 seconds to introduce the matchup and mission. Give each army 20 seconds to introduce its plan and the units that matter later. The compact format allows five minutes for deployment, the decisive actions and the scorecard. Cut 05 extends the whole film to 8:40 for close rolls, decisions and consequences. Allow 45 seconds for three lessons, each backed by a moment on the board. Close with an invitation to comment and subscribe.

Use photographs of painted models with recorded sources or simple tactical icons. Keep colours consistent, highlight the relevant base, then show the consequence on the score. Check the framing at phone size. Keep a clean voice take, a separate music and effects mix, editable captions and source links.

For the current game, **Battlefield-positions.html** has Andrew's 13 original stills. Use the arrows or slider, then select a miniature to see its squad. Its replay links expect `Blood-Angels-vs-Necrons-Miniatures-1080p.mp4` beside the HTML. For the extended version use [the Cut 05 review player](../cut05/review/Review.html). Compare the scene and checkpoint links against the original report, add notes at the relevant frames and download the notes.

## Lessons from Cut 03

- **Keep the actual paint scheme.** Search for a photographed miniature already painted as the correct faction. Verify heraldry, armour, rider and base at full size. Do not recolour an Ultramarine or use generated model art. A tactical symbol can stand in while a suitable photograph is missing. Record the photographer or gallery, URL, framing and reuse status.
- **Check the inside of each home ruin.** A hidden model can hold an objective while leaving room outside for reserves. John's opening ATV was already in the roster. Correct its existing track, identify the first reliable later sighting and check the zoomed view. Retain the original observations separately.
- **Call out decisions as they happen.** Record player, action, turn, CP spent, source timestamp and confidence. Speak the stratagem name and show it beside the action. If only the spend is known, give the player, unit and cost. Never fill in a cost from a different edition. Keep the score visible.
- **Keep the narrator brisk.** Start from the Cut 03 voice blend and phrasing. The performance measured about 164 words per minute during speech, up from 139. Reserve pauses for consequences, music accents and unit voices. Add weight with a low secondary voice and short room reflections instead of stretching speech.
- **Audition the clips.** Check the spoken words and faction before using a file. Avoid names from other chapters and orders that misdescribe the game. Allow room for the complete unit line. Caption and identify the speaker. Delay the loudest effects until the important words are clear. Check the mix in mono and at ordinary listening volume.
- **Keep game audio external.** The [Cut 03 guide](../cut03/README.md) records the local library, cue sheet and rebuild steps. Low, Mid and High files can have different lengths. Audition time ranges and crossfade at narrative changes. Keep a music and effects stem without speech. Review usage permissions before publishing.

## Lessons from Cut 04

- **Open with the matchup.** Put both faction names and painted miniatures on the first frame. Omit episode numbers and save the decisive mistake or surprise arrival for the battle. Carry the same title through the poster, captions, chapters, player, notes and filenames.
- **Choose the extra minutes by ear.** Give a close roll room for the stakes, dice, reaction and consequence. In this [8:40 edit](../cut04/README.md), four short pieces of real table audio carry the most important rolls. Keep the source camera, announce the threshold first and delay the result caption until the player says it. Skip the roll if it cannot be verified. Avoid reconstructing individual die faces from a total.
- **Distinguish actions from options.** A player saying they could Overwatch is different from a declared spend. Mark the player, cost, effect and source. Only give the formal stratagem name if supported. Read auto-captions as search hints. Listen to the moment and compare the image and score before committing.
- **Check coverage against the lists.** Follow the links in the stream description. Count units and leaders separately. Check each model type against the map, photo assets and the actual sidebar shots. Review at phone size. A file in a folder does not guarantee a visible portrait.
- **Keep the two voices comparable.** Use the same script and sound bed. Align both performances to sentence boundaries. Check for clipped consonants and reserve the entire player reaction. Drop the music before a reveal, give the impact a beat, then return to the exact point on the board. Use distinctive firing and impact sounds sparingly so the listener can tell which side is acting.
- **Collect the channel assets.** Ask for the latest banner, check any baked-in subscriber number, key it over a clean dark background and leave its original click and bell intact. Keep game WAVs external. Track source and release status separately for the broadcast, portraits, music, voices and branded assets.

## Lessons from Cut 05

### Directing the sequence

- **Keep the viewer oriented.** Establish the route, show a decision, let the audience see or hear its outcome, then update the score. Keep the affected unit's portrait beside the action. A support character can change the result and deserves a card even if attached to a squad.
- **Protect the surprise everywhere.** The poster, opening frame, chapter list and review player can all spoil the result. Show the current spoken line under the player. Reveal a result on the call, including any second throw. Use the full script for production review only.
- **Give one event room.** The [reserve sequence](../cut05/PLAN.md#scene-09) takes 12 seconds. From 01:40, spend two seconds falling quiet and dark, two on the rumble and fractures, two pushing towards the actual position, three on the photographic reveal and three back on the board. The music hits at 106.69 seconds, the name at 106.98 and the radio at 109.70. Use that rhythm selectively.
- **Leave room around an impact.** A label can slide into the gap left by a destroyed model. Reserve space through the explosion and the first smoke frames. Check before, during and after the hit. Keep shake small and confined to the playing surface. Treat smoke, trails, embers, wrecks and reanimation as illustrations. The on-screen effects are drawn in Skia. Dawn of War provides sound.
- **Respect different clocks.** The broadcast, Andrew's replay, the board animation and the final film have different timings. Use stable model IDs and board coordinates for trails and debris. Use final film seconds for transients, subtitles, VOX and music. A slow board during a live roll should never freeze the flash or stretch the player's voice.
- **Test a minute before the long render.** The [sample edit](../cut05/sample.py) uses seven selections with short audio and picture fades. After rendering those scenes and mixing the audio, check the first sighting, action, all four dice cards, the return to the board and the last reaction. A full run still needs the score, lessons and banner checked separately.

### Narration and sound

Use short sentences and a brisk, low, controlled read. Let quiet and contrast carry the menace. Keep the original microphones for genuine reactions. The current English Kokoro blends are Lily, Alice and Nicole at 65/23/12 by default, with George, Daniel and Fenrir in the same proportions for the alternate. Both follow the same time slots. Pronunciation needs a listening pass even when the subtitle is correct. “Andrew scores ten more” fixed a mispronounced ending. The synthesis spelling can differ from the written name. Keep the canonical names in the captions.

Record dry narration at 24 kHz, mix stereo at 48 kHz and preserve a third speech-free track. The [mixer](../cut05/mixdown.py) adds a low secondary voice, short room reflections, radio filtering and music ducking. Reserve a complete gap for each VOX line. Match each sound to the acting side and check that the words fit the action. Treat the Dreadnought's “Multiple enemies!” as dramatised dialogue. The [cue sheet](../cut05/audio-cues.csv) lists 21 music placements, seven atmosphere placements, 202 effects and 20 unit lines. Times are film seconds, offset is within the source and an empty effect span plays the clip to its end. Cue gains precede the mixer's adjustments. Table audio, the banner bell and the generated bass swell are separate.

The original extraction on 16 December 2026 reported 27,756 WAVs across 27 source bundles, about 7.4 GB. Most were 48 kHz 16-bit PCM and 378 were 44.1 kHz. Verification was mostly by count and file size. Audition individual clips. Low, Mid and High gameplay music files are intensity layers with differing lengths. Listen before combining or crossfading them. Audio embedded in the 63 cutscene videos was outside the extraction.

| Search location | Use |
| --- | --- |
| `Music`, `Atmo`, `Ambience` | Themes and stings, sustained environments and short loops |
| `VO_Shouts`, `VO`, `VO_Profile` | Unit replies grouped by speaker, campaign dialogue and quotes |
| `Units`, `UnitEngine`, `Structures`, `DeployDrops` | Movement, mechanical texture, abilities, arrivals and deaths |
| `Weapons`, `Impacts`, `Destruction` | Distinct source and impact sounds, followed by debris |
| `UI`, `Stratagems` | Restrained callouts at the decision |

Prefixes are `spm` for Space Marines, `nec` for Necrons, `ork` for Orks, `adm` for Adeptus Mechanicus, `imp` for Imperial and `com` for common. Campaign names use `cXXmYY`. The full library's `HANDOFF.md` records the source build and extraction steps. Preserve `_extracted_files.csv` and the relative paths. The full library also holds `_tools/clips.csv`, `scan_dirs.py`, `index_audio.py`, `extract.py` and `_source_bundles`. The extraction used Python 3.12 and UnityPy 1.25.4. A patch can change bundle names. Re-extraction can overwrite matching WAVs. Use a separate destination for a new version. The [private transfer](../PLAN.md#private-audio-for-a-full-remix) contains the current mix inputs and reduced index only.

### Handing over the next cut

Save the production files, approved text, edit history and lessons. Keep intermediate review films, samples, audio exports, duplicate masters and ZIPs local. Only opt selected finished reviews into Git. Run `python tools/check_media_policy.py` before a requested commit and follow the [media handoff rules](../skills/ba-battle-report/references/production.md#keep-intermediate-renders-local).

Test the project from tracked files without the production cache. Check every portrait, both voices, timing of dice reveals, number of frames, soundtracks, final totals, source links and ZIP contents. Keep the plan with the commit that changes the timeline. Document any local-only inputs, their expected location and how to replace them. A mobile review copy can hide faults in the master. Compare the encoded tray pixels at their original scale and check at least one frame on either side of every key transition.

## Lessons from Cuts 06 and 07

- **Show the cause before the reaction.** Animate a charge into the ATV before showing the bikes’ intervention. Move the Veterans before the Immortals fire Overwatch. After the last charge, check how many bases reach the objective. Keep the overhead frame, the player’s correction and the interpolated route distinct.
- **Reconcile each score change once.** Drive the centre banner and scoreboard from the same [ledger](../cut06/timeline.py). A later voice reminder of A Grievous Blow explains the earlier five points. Test the totals at the end of every round. Explain caps and pending points before displaying the winner.
- **Use the live count for unclear rolls.** Ask for an independent full-resolution tray feed. A larger crop makes the throw easier to follow but cannot restore lost pips. In [Nine hammers](../cut07/PLAN.md#scene-15), nine markers show the attack count and six light up on John’s call. Avoid assigning a result to a particular die without evidence.
- **Check pronunciation in both voices.** Keep the display spelling in captions. Listen to the full sentence after synthesis and adjust the [phonemes](../cut07/narrate.py) for difficult names such as Ballistus and C’tan. Leave at least two seconds after the final spoken phrase. Check the banner and the audio fade together.
- **Keep clean stems for the next editor.** Archive narration, table microphones, unit calls, music and effects separately where permissions allow. The [Cut 06 recovery](../cut06/recover.py) used both narrator mixes to estimate shared audio. It can leave traces of old words and effects. Label the third track accurately when it includes table and radio voices.
- **Test the delivered files.** Keep notes separate for each cut. Compare the [one-minute sample](../cut07/sample.py) with the full export, including the last line. Verify chapter times, alternate narration, captions and frames. Test the ZIP from a clean checkout without the local master or production cache.

## Lessons from Cut 08

- **Follow every model through a charge.** A long move can accidentally trigger reserve logic. Track movement type separately from distance. Check visibility on every frame of a normal move and watch for a second jump on the next camera change. [The three Destroyers](../cut08/check.py) provide a regression test.
- **Watch the pickup.** If the dice are tiny, scrub forward until the player removes the misses. A hand passing over the tray can change the exposure enough to clarify a face. Compare earlier and later frames by position. Only group dice as hits or misses when the pickup and spoken result agree. Otherwise show the total alone. Keep all source crops and record their times.
- **Tell the viewer what is at stake.** Give the remaining wounds before the attack. Keep the confirmed result hidden until the call. Check the speaker, portrait, movement and target together during every unit reply. Identify new synthetic lines in the edit notes.
- **Check the order within the turn.** Verify each intermediate score against the spoken sequence. Two equal awards can be swapped without changing the final total. Check the named banner, score and margin on the frame where the narrator says them.
- **Show how the win works.** Highlight held objectives in sequence before the scorecard. Use a distinct label for a conditional kill or projected move. Explain the difference between points available and points still allowed under the cap. Keep the tabletop closing shot linked to its own source time.
- **Retest shifted scenes.** When adding time, recompute progress, chapters, notes, frame stepping and both mixes from the final film clock. Check the encoded review copy as well as the master. Let the goodbye finish before the music and picture fade.

## Lessons from Cuts 09–11

- **Check what scored and when.** The [round-four evidence](../cut09/evidence.md) shows how two awards of five could trade places while every total stayed correct. Take independent named checkpoints. Hold end-of-turn points through the redraw. Show available points, the cap and what actually scores.
- **Let the original tray settle.** [Cut 10](../cut10/README.md) keeps the dice in place and marks the retained hits on the call. Check pickups before adding rings. Separate a charge requirement, actual roll and maximum permitted move.
- **Watch the busiest pairs.** The [geometry audit](../cut09/audit.py) flagged a pair that spent over a minute overlapping. Separating lanes and adjusting the middle of moves reduced the worst pair to 6.5 seconds. Keep evidenced endpoints and check the result on a small screen.
- **Review the encoded result.** [Cut 11](../cut11/README.md) gives the original microphones priority, fixes the time strip over reused clips and pairs seven excerpts with the previous review for comparison. Follow the [three editorial checks](../skills/ba-battle-report/references/production.md#three-editorial-checks) for a new match.

## Lessons from Cuts 12–14

- **Spend extra seconds on the stakes.** [Cut 12](../cut12/README.md) added a preview, a 21-point swing, a possible tie and an alternative screen in 33 seconds. The observed ATV remains visible beside the hypothetical move. Listen across edits for repeated explanations.
- **Keep movement measurable.** [Cut 13](../cut13/README.md) reduced the worst pair's cumulative overlap to 30 frames. Compare model IDs, radii, visibility, wall crossings and motion extremes at film frame rate. Keep both ends of a volley on screen.
- **Separate the turn from the reaction.** [Cut 14](../cut14/README.md) keeps the turn owner visible when an opponent speaks or spends CP. Use the sidebar for the margin or the target when the tray already shows the result.
- **Verify every handoff.** [The finishing guide](../skills/ba-battle-report/references/finishing.md) covers unfinished segments, audio peaks after AAC encoding, relocated source links and browser tests against a separate extraction. Rebuild dependent media after an audio or timing fix.

## Copy for a new handoff

> The game is [players, armies, points, mission]. The report is [link or file]. Attached are both lists, the clean overhead, map JSON, marked PNG and final scorecard. The board orientation is [orientation]. The players' corrections, hidden deployments and any agreed moves are [details]. The available model photos, credits, original dice camera, table microphones and channel assets are [files or sources]. Build a terrain preview, link sightings to source times and track models and scoring separately. Use Cut 14 as the reference. Preview a tactical problem without spoilers and introduce both armies. Use genuine photographs in the correct faction colours, both brisk narrator options, a dramatic mix, captioned unit lines and a review player. Call out declared stratagems and verified CP costs. Give important rolls space, show the real tray and wait for the call before displaying the tally. Flag estimates and unresolved scoring questions. Save the scene plan, cue sheet and learnings with the edit.
