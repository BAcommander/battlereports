# Battle report handoff review — 16 December 2026

This records the original review of Andrew’s materials. The [new 6:55 cut](../cut02/README.md) implements the findings. The [original ZIP](../references/Replay-map-tools.zip), [corrected terrain](../cut02/assets/current-ruins.png), [positions](../cut02/assets/stages.json) and [Andrew’s captions](../cut02/assets/replay.srt) are now in Git. Links below into `incoming/` and `analysis/` refer to local working files.

Andrew's miniature replay is the strongest visual baseline for the next report. It develops the earlier **The Empty Corner** cut into a compact tactical reconstruction: individual miniatures, corrected terrain, camera emphasis, a persistent scoreboard and a unit portrait that identifies the current subject. The handoff contains useful editing tools and recoverable assets, but does not contain the production project needed to rebuild this newer video.

This review covers the two supplied files, Andrew's pasted message, the existing repository scripts, army lists and Draft 1 notes. Video observations use sampled frames across the replay, targeted full-resolution stills, extracted captions and media analysis. I have not listened to the soundtrack or independently checked the reconstruction against the full original broadcast. Captions describe the narration; they are not independent evidence of what happened in the game.

## Open the collected material

- [Andrew's replay](../incoming/andrew/Blood-Angels-vs-Necrons-Miniatures-1080p.mp4)
- [13 battlefield stages](../incoming/andrew/Battlefield-positions.html)
- [Map editor](../incoming/andrew/Map-layout.html)
- [Supplied layout JSON](../incoming/andrew/Replay-layout.json) and [Start-here.txt](../incoming/andrew/Start-here.txt)
- [Earlier five-minute review](../review/Review.html) and [its production notes](../draft1/NOTES.md)
- [New replay contact sheet](../analysis/andrew/contact-sheet.jpg), [captions](../analysis/andrew/replay.srt), [extracted stage data](../analysis/andrew/stages.json) and [file hashes/inventory](../analysis/andrew/inventory.json)

The MP4 is beside Battlefield-positions.html for its relative replay links. Originals in Downloads remain intact.

## What changed

| Aspect | Existing workspace cut | Andrew's supplied cut |
| --- | --- | --- |
| Length | 5:00, 26 scenes | 2:30, seven chapters |
| Battlefield | Selected squad symbols | Individual miniature illustrations with base outlines |
| Presentation | Fixed overview, illustrative portrait cards | Overview and close-ups, model-specific focus portrait, explanatory sidebar |
| Terrain | Earlier procedural board; corrected artwork saved for Draft 2 | Corrected ruins embedded in editor and replay |
| Story | More measurements, scoring reasons and turning-point explanation | Faster summary of five rounds and the agreed finish |
| Captions | Visible captions and editing SRT | Embedded, selectable English captions; not burned into sampled frames |
| Rebuild materials | Python renderer, timeline, voice WAVs and supporting scripts | Finished MP4, map editor, geometry and saved stage viewer |

The existing Python scripts still describe the earlier five-minute symbol renderer. Running the README rebuild commands will not reproduce Andrew's miniature replay. Replacing only the board image would also leave the old representation and timeline in place.

## What Andrew's claims are supported by

- **1080p / 24 fps / 3,600 frames:** confirmed by MP4 metadata; duration is exactly 150 seconds. H.264 video, two stereo 48 kHz AAC tracks, English mov_text subtitles, and seven chapters are present.
- **Second audio track:** present and labelled “Music and effects”; the default track is labelled “English narration”. Labels and track presence are verified; their audible content has not been assessed here.
- **36 walls and eight tower footprints:** confirmed in Replay-layout.json. All supplied points are finite and within its 1395 × 1080 coordinate bounds. The editor's embedded default geometry matches the JSON exactly.
- **13 saved battlefield stages and 23 illustrated model types:** confirmed in the viewer's embedded data. The stages include source time, replay time, round, description, squad grouping, model type, position and radius.
- **93 miniatures:** the local army lists total 40 Blood Angels and 53 Necrons, including attached characters, consistent with Andrew's total. Saved stages show between 28 and 79 models, because of reserves, losses and timing. They do not provide persistent individual model IDs, so this does not establish a complete, auditable 93-model movement history.
- **Python/Skia, Kokoro and FFmpeg:** consistent with the earlier repository's pipeline. The newer project's source and narration takes are absent, so its exact build process remains Andrew's account.
- **Estimated positions and discussed finish:** clearly disclosed in the supplied notes. The late replay visibly labels the finish “AGREED MOVES”; keep that distinction in future reports.

Full decoding of the video and both audio streams completed with exit code 0 and no reported decode errors. The default audio stream measures approximately −15.08 LUFS integrated and −3.72 dB true peak. This is a technical measurement, not a judgement of narration, pronunciation or sound balance.

## Editorial review

**Keep the miniature treatment.** The 00:26.7 Nightbringer close-up immediately explains the open corner. At 00:53.3 the converging attacks and effects make the fight easier to follow than the older squad symbols. At 01:06.7 the reanimation labels and visible model bases communicate the returning force. The matching unit portrait is useful identification rather than decoration.

**Keep the older cut's causal explanation.** The original script explains why kills on the opponent's turn did not score Purge the Foe and why the isolated Nightbringer mattered. The faster cut compresses these ideas. A next edit should retain the new visual language while giving the decisive scoring and support-distance beats time to register. The supplied 2:30 duration is an existing edit choice, not a user requirement for every future report.

**Synchronise outcome text with score changes.** At 01:33.3 the heading says “A two-point lead” while the scoreboard is still 42–56; by [01:36](../analysis/andrew/score-96.jpg) it is correctly 58–56. At 01:46.7 the sidebar already says Andrew leads by 13 while the board is 58–61; by [01:51](../analysis/andrew/score-111.jpg) it reaches 58–71. These are temporary presentation mismatches, not evidence of incorrect final arithmetic. Reveal the outcome phrase alongside the final score increment, or label it as a turn-end summary.

**Reconcile changed factual detail before making a master timeline.** The new captions say five Immortals return before scoring and the remainder afterwards (01:00–01:07), and explicitly say the Veterans bring down Szeras (01:52–01:59). The earlier script uses a different reanimation summary and leaves Szeras represented on the board later. Andrew may have corrected these details; do not merge both accounts automatically. Check the relevant original footage or obtain his corrected event ledger.

**Make uncertainty readable on the video itself.** “Map reconstruction” and the HTML estimates notice help, but individual miniatures and clean trajectories can imply more precision than the evidence supports. Use a short estimate cue on inferred routes and keep “agreed/projected” on the discussed finish. Preserve the source timestamp with each event.

**Plan caption delivery explicitly.** The supplied MP4 has a non-default subtitle track. Captions will depend on the player enabling and supporting it. The extracted SRT is available for editing; a distribution version can burn in captions if required. The full-map miniature sizes and sidebar paragraphs should also be checked at the intended viewing size, especially on phones.

The [final scorecard](../analysis/andrew/final.jpg) matches the earlier notes: 10–10 start; round ends 10–13, 29–34, 58–56, 79–71 and 95–89. This is agreement between the supplied materials, not a fresh audit of the original stream.

## Reusable material and boundaries

The map editor is a terrain-authoring tool. It exports geometry and a marked PNG, and embeds the geometry in a PNG tEXt field named RuinDrawing. It does not alter the finished MP4 or the 13 saved stage images.

For another board, its source confirms the workflow Andrew described: load a prepared overhead image, work in 1395 × 1080 coordinates, trace actual walls, draw tower bases, save JSON and marked PNG. New images are stretched to the fixed canvas; crop and correct perspective beforehand. “Repeat opposite” uses paired tiles for the supplied layout and a 180° rotation around the board centre for custom boards. Custom-board edits are not automatically persisted by the editor, so saving the image and JSON matters.

The viewer's coordinates are **930 × 720**, while the map editor's are **1395 × 1080**. Multiply viewer positions and radii by **1.5** to express them in editor coordinates. Neither should be passed directly into the old renderer's **466 × 350** stream-space system without an explicit transform.

Recovered under analysis/andrew: clean-tiles.png, current-ruins.png, original-overhead.jpg, model-atlas.png, 13 stage JPEGs and stages.json. These are assets embedded in the supplied HTML, not the original layered artwork, isolated render sprites, animation paths or renderer source. The snapshot data groups pieces by squad and sometimes changes group keys across reserve/redeployment stages; introduce stable model identities before building casualty and movement tracking.

Browser policy blocked opening local file URLs, so I did not interactively verify drawing, undo/redo, downloads or stage navigation. Their implementation was inspected as source; this review does not claim an end-to-end browser test.

## What was carried into production

The second cut uses a [new reconstruction](../cut02/show.py) with inferred individual IDs, a shared score ledger, camera cues and effect timings. The 13 exported snapshots cannot recover the original paths or effects. The [production guide](../cut02/README.md) distinguishes the new editorial decisions from the evidence. The [checklist for the next game](next-report.md) preserves the useful steps from Andrew’s message and Start-here.txt.

Re-run asset extraction and geometry validation with `node tools/inspect-andrew.mjs` after placing the supplied HTML and JSON in incoming/andrew. It parses literal data and does not execute supplied HTML scripts.
