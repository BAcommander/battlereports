# New-game evidence and player files

Use `reports/VIDEO_ID/game.json` created by intake. Keep the metadata ID, URL and duration. Edit a new `reports/VIDEO_ID/cut01/edit.json` for the film. Use a new cut number for revisions. Source seconds count from the start of the original stream. Film seconds count from the beginning of the new movie. Keep event evidence stable when retiming a cut, and snapshot the ledger used for each rendered version.

## Game

- `players` contains two distinct player names in score display order. Keep this order stable through all turns. Store factions, mission, first player, board orientation and roster source links too.
- `units` contains records with distinct string `id`, player, full name and leader. Give each model a stable ID and radius. Store sightings with coordinates, source seconds, reserve or visibility state and confidence in a separate file or nested in units.
- `events` contains `source_s`, `units` (IDs), `basis` (seen, heard, correction, inferred or agreed), round, active player, action, consequence and any verified CP cost. Keep reasons and conflicting observations.
- `scores` contains entries in film order. Each has numeric `source_s`, numeric `film_s`, `reason`, integer pair `delta` and integer pair `total`. Add the observed starting award as the first delta from zero. Keep round, turn owner and source evidence in the ledger. Count each award exactly once. If the total is known but a breakdown is incomplete, identify the unallocated difference explicitly.
- `score_checks` is an optional ordered list of independently transcribed award checkpoints. For example, `{"source_s":10520,"reason":"Forward Position","total":[58,71]}` records a named award and the score immediately afterwards. Match the ledger's spelling and player order. Take these from score overlays, player calls and the end card before checking the edit. Never generate them by copying the ledger. Partial lists are fine. Each entry must match a separate row, in order. Source times can differ when the broadcast posts a delayed update. An empty list leaves award names unchecked.
- `final` is the independently confirmed end-card pair. If unknown leave it null and record the issue under `unresolved`. Never declare a winner based solely on an assumption.

## Edit and player

Minimum illustrative edit structure for a 24 fps excerpt. Replace all example values. Generate this from the effective production timeline to prevent drift.

```json
{
  "id": "VIDEO_ID",
  "cut": "cut01",
  "title": "Faction A vs Faction B",
  "duration": 12,
  "notice": "Routes between overhead sightings are estimated.",
  "scenes": [
    {"sec": 0, "stream": 0, "heading": "The mission"},
    {"sec": 6, "stream": 340, "heading": "Deployment"}
  ],
  "chapters": [[0, "Matchup"], [6, "Deployment"]],
  "lines": [[0.4, 3.2, "Opening narration."], [6.5, 10.2, "Deployment narration."]],
  "moments": [{"sec": 6, "heading": "Check the deployment"}]
}
```

Scenes start at zero, advance strictly and use `sec` for film time and `stream` for source time. Use ordered, non-overlapping `[start, end, caption]` lines, including attributed live calls and radio dialogue. Supply spoiler-safe chapter titles. Optional lists `stages`, `cues`, `rolls` and `roster` use the scene fields plus `description`. Include each action's source timestamp. Checkpoints pause on click. Roster order can follow the armies. `moments` needs only film time and heading.

Use optional `sources` for cutaways whose evidence differs from the surrounding scene. For example, `[{"sec":7,"end":9.5,"stream":411,"heading":"The charge roll"}]` overrides the heading and stream link for playback and note capture from 7 seconds until just before 9.5 seconds. Order inserts by film time without overlaps. The player returns to the current scene automatically. Test both boundaries after retiming.

For a conversation edited from separate takes, give each excerpt its own source interval. For example, within a scene starting at 192 seconds, a take starting at offset 0.14 and lasting 1.68 seconds has `sec=192.14` and `end=193.82`. Keep the exact original `stream=5847.8` in the data. The YouTube link starts at 5847 seconds so the first word is audible. Check the gap before the reply and the first frame of the reply in both the display and exported notes.

When inserting time, split any interrupted scene and create a new entry with its own source. The resumed scene begins after the insert. Preserve the old source times and map film times from the same original clock for both narrator versions. See [timeline guidance](finishing.md#protect-the-timeline).

Place output media in the cut's `review` subfolder. Use `Review-720p.mp4` as the portable copy. Optional file names are `Highlights.mp4` (linked in the footer and included in the ZIP), `Master.mp4`, `Poster.jpg`, `Male-narration.m4a` (complete alternative mix, same start and length) and `Portraits.png` (one horizontal strip of square tiles with a zero-based `idx` per roster item). Omit unavailable options. Keep the film and notes at 24 fps for this template.

Run `python skills/ba-battle-report/scripts/review.py reports/VIDEO_ID/cut01` to generate `Review.html`, `review-data.js` and `Captions.srt`. Run again with `--pack` after encoding to include available media and build the ZIP. The portable copy uses only the proxy. The local player prefers the master when present. The helper checks arithmetic, supplied award checkpoints, source ranges, unit references, chapter and caption timing and ZIP integrity. Run [the media checks](finishing.md#check-the-encoded-files) and inspect footage and audio separately. For a different frame rate, adapt both the helper and its HTML template.
