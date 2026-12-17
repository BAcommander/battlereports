# Making the report

## Gather evidence

Run from the repository root. Use the installed skill directory for scripts if the repo copy is absent. On John's Windows machine the renderer uses Python 3.12 in `.venv/Scripts/python.exe`. Check `requirements.txt`, the separate `yt-dlp` tool, a working FFmpeg (often `work/ffmpeg.exe`), and the Kokoro files in `work`. Use project tools first. Missing voice models can be prepared from the links in the root README. For normal public intake use the following commands, replacing the URL and example source seconds.

```powershell
.venv/Scripts/python.exe skills/ba-battle-report/scripts/intake.py "YOUTUBE_URL"
.venv/Scripts/python.exe skills/ba-battle-report/scripts/intake.py "YOUTUBE_URL" --media
.venv/Scripts/python.exe skills/ba-battle-report/scripts/intake.py "YOUTUBE_URL" --offline --at 60 300
```

The first call retrieves metadata and English captions. The second adds a proxy up to 720p and separate audio. The third extracts requested stills. The script reuses existing files. Check outputs before relying on them. `--offline --cached-prefix work/battle` is for matched `.info.json`, `.en*.json3` and `.mp4` files such as the original game. The metadata ID must match. A recording supplied by John can also be analysed directly. Avoid importing old game files into a new game.

Read `work/reports/ID/index.json`, the full description and timestamped transcript. Follow relevant public roster links and compare against the introduction, including leaders, attachments, reserve units and duplicates. Treat automatic captions as search hints. Inspect real frames and listen around ambiguous calls. If caption retrieval fails, use available audio transcription or video analysis. If a higher-resolution public or supplied source is available, use short native-resolution extracts for dice, roster slides, score overlays and the end card. Respect access restrictions. Keep private media, full transcript and raw metadata out of version control.

## Establish the game

1. Find the first clean deployment view, each turn change, major charge, reserve arrival, casualty, objective change and final score. Capture extra frames either side when a hand blocks sight. Record the true player order, starting bonuses, mission, scoring caps and possible extra end-of-game points from this game.
2. Match the tabletop edges and asymmetric terrain before choosing a rotation. Preserve the source orientation. Check the inside of home ruins for small hidden models. Use the map editor in `references/Replay-map-tools.zip` or derive equivalent terrain from the supplied overhead. The old 930 × 720 viewer, 1395 × 1080 editor, objectives and 1.5 transform are examples. Recalculate the transform and verify the baked terrain against a marked overhead for every new board. Retain the map JSON and a labelled comparison image.
3. Assign persistent IDs per unit and model. Keep independent positions for duplicate squads. Record sightings, uncertainty, leader attachment, reserve status, casualties and returns. Maintain identity through reanimation and redeployment. A model hidden by terrain is not automatically dead. Verify endpoints against terrain, model bases and board bounds.
4. Record events, scores and source times separately. Distinguish a declared action from a possibility. Check active player, who scored and when, actual CP change, modifiers and remaining wounds. Confirm player corrections against the video and log conflicts. Reconcile the starting score, every known turn total and the end card. Preserve reasons for any capped award. If a finish was verbally agreed, mark the projected portion on screen and in notes.

## Direct and render

Write a new per-match edit and renderer in `reports/ID/cutNN`. Use the [data guide](data.md). Adapt the reusable drawing and timing logic below. The original Cut 08 imports game-specific tracks through earlier cuts. Running that renderer unchanged recreates the old film. Replace units, positions, roster, missions, cards, clocks, score ledger, captions, photos, voices, music, stream links, fonts if unavailable and media names. Keep dependencies explicit so the new project can be rebuilt.

| Reference in battlereports | Decisions to carry forward |
| --- | --- |
| `cut08/PLAN.md`, `cut08/lines.txt`, `cut04/story.py` | Plan film times separately from source timestamps and board time. Give each scene a clear action, consequence and source link. Reveal the result only after the decisive call. |
| `cut03/show.py`, `cut04/film.py`, `cut05/render.py` | Preserve the overhead. Interpolate evidenced poses, keep the map dominant, put round, player scores, active unit and CP card in the side rail. Leave a full-width caption band. Use original brass trim, dark metal, subtle embers and readable faction accents. |
| `cut06/overlays.py`, `cut06/timeline.py`, `cut07/accents.py`, `cut08/details.py` | Centre a brief scoring banner on the same event as the score change. Use verified measurement lines, arrival effects, ranged tracers, melee arcs, debris and short board-only shake. Aim even misses past their targets. Reserve space around blast effects. Never draw a trail across a teleport. |
| `cut08/narrate.py`, `cut06/audio.py`, `cut08/mix.py` | Use the established British Kokoro blends, correct proper names with phonemes and audition both voices in context. Preserve canonical spelling in captions. Record dry takes at 24 kHz and mix at 48 kHz. Adapt synthesis and effect functions. An old mixed backing contains old players' voices and should never accompany a new match. |
| `cut08/render.py`, `cut08/sample.py`, `cut08/check.py` | Render selected proof frames first, then independent 24 fps segments with matching H.264 settings. Assemble chapters, subtitles and labelled audio tracks. Derive all frame counts and durations from the new timeline. |

Open on the matchup. Introduce mission incentives and key units quickly. Explicitly name the active player and turn at handovers. Show what each flank was doing. Let viewers see the move before Overwatch, the charge before Heroic Intervention, the pile-in before fighting and the reposition after combat. Include the cost of confirmed command decisions. Keep the portrait on the acting unit. Use exact unit names and equipment where supported. Explain what score is needed and why. End with two or three match-specific lessons, the role of quieter scoring units, an invitation for feedback and a spoken subscription line. Check any baked-in subscriber number before reusing the banner.

For a pivotal roll, show the stakes, threshold, original tray and real microphone call, then display the confirmed count. Keep successive throws distinct. A dim or tiny insert may justify a separate tally and held frame. Never invent faces. Distinguish a cinematic death effect from actual explosion damage.

Use original or cleared music and effects. Check individual unit calls for faction, speaker and context, and keep them clear of narration. Do not transfer an old unit call as real player dialogue. Keep separate stems for narration, music, effects, radio and table audio. Fade after the last word, leaving about two seconds for the tail. Use two narrator variants if available. Prefer one complete mix over a broken switch.

### Checks from Cut 08

- Check all ordinary moves frame by frame for accidental disappearance or a second jump. Keep reserve status independent of distance. Match the active model, speaker, portrait and target. Allow a reaction shot if the listener is clearly identified.
- Inspect the pickup after a blurred roll. Only mark individual hits if the dice can be tracked and the player's call confirms the interpretation. Keep actual close-ups. Preserve the source timestamp of each insert.
- Compare the order and names of awards with the recording even when totals agree. Before the scorecard, highlight each held objective on the map and explain the cap. Distinguish observed control from conditional or agreed moves.
- Use the final film clock for the progress bar, chapters, notes and mix. Check jumps at both sides of an inserted scene. Leave space for the farewell over a relevant shot from the table if available.

## Revising an edit

Map each note from film minutes, seconds and frames to its source scene at the correct frame rate. Recheck disputed movements, wounds and CP against overheads, speech and scores. Store the notes, corrected evidence, changes and known limits with the next cut. Use new output paths and independent browser storage keys. For the original Angels vs Necrons edit, use the legacy scripts and cut inheritance rather than manufacturing a new evidence file. Do not regenerate another match’s narration, track or backing from that project.

Extend speech windows when a line feels rushed. If timings change, update all affected chapters, footage, captions, mix cues, score events, frame limits, jumps and adjacent transitions. Re-render the changed segments plus anything affected by continuity or total duration. Keep unchanged cuts available for comparison.

## Finish and check

1. Save a source-linked scene plan, timed narration, evidence and score notes, reusable rendering scripts, credits and any uncertainties. Render a roughly one-minute reel containing the riskiest transitions and final words.
2. Deliver a 1920 × 1080, 24 fps H.264 master with chapters, readable captions and stereo audio. Provide a 1280 × 720 review MP4, alternate narration where available, SRT, offline player, poster, and portable ZIP. Use the [review helper](data.md) for the new file layout.
3. Verify both files through full FFmpeg decoding with `-xerror -map 0:v -map 0:a -f null -`. Check runtime, expected frames, audio channels, chapters, subtitle boundaries and agreement of captions, timeline and final totals. Inspect encoded frames around key actions, the score reveal and final fade. Listen to the original calls, pronunciation, action effects and both outros.
4. Test the portable files independently of the local master, including alternate voice, source URLs, frame stepping and note export when the browser permits. Disclose any untested interactions. Give John the review link first. If asked to push, follow the repository's current media conventions and keep raw/private assets, caches and duplicate masters out of Git.
