# New-game evidence and player files

Use `reports/VIDEO_ID/game.json` created by intake. Keep the metadata ID, URL and duration. Edit a new `reports/VIDEO_ID/cut01/edit.json` for the film. Use a new cut number for revisions. Source seconds count from the start of the original stream. Film seconds count from the beginning of the new movie. Keep event evidence stable when retiming a cut, and snapshot the ledger used for each rendered version.

## Game

- `players` contains two distinct player names in score display order. Keep this order stable through all turns. Store factions, mission, first player, board orientation and roster source links too.
- `units` contains records with distinct string `id`, player, full name and leader. Give each model a stable ID and radius. Store sightings with coordinates, source seconds, reserve or visibility state and confidence in a separate file or nested in units.
- `events` contains `source_s`, `units` (IDs), `basis` (seen, heard, correction, inferred or agreed), round, active player, action, consequence and any verified CP cost. Keep reasons and conflicting observations.
- `scores` contains entries in film order. Each has numeric `source_s`, numeric `film_s`, `reason`, integer pair `delta` and integer pair `total`. Add the observed starting award as the first delta from zero. Keep round, turn owner and source evidence in the ledger. Count each award exactly once. If the total is known but a breakdown is incomplete, identify the unallocated difference explicitly.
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

Use the Cut 07 review data structure. Scenes start at zero, advance strictly and use `sec` for film time and `stream` for source time. Use ordered, non-overlapping `[start, end, caption]` lines, including attributed live calls and radio dialogue. Supply spoiler-safe chapter titles. Optional lists `stages`, `cues`, `rolls` and `roster` use the scene fields plus `description`. Include each action's source timestamp. Checkpoints pause on click. Roster order can follow the armies. `moments` needs only film time and heading.

Place output media in the cut's `review` subfolder. Use `Review-720p.mp4` as the portable copy. Optional file names are `Master.mp4`, `Poster.jpg`, `Male-narration.m4a` (complete alternative mix, same start and length) and `Portraits.png` (one horizontal strip of square tiles with a zero-based `idx` per roster item). Omit unavailable options. Keep the film and notes at 24 fps for this template.

Run `python skills/ba-battle-report/scripts/review.py reports/VIDEO_ID/cut01` to generate `Review.html`, `review-data.js` and `Captions.srt`. Run again with `--pack` after encoding to include available media and build the ZIP. The portable copy uses only the proxy. The local player prefers the master when present. The helper checks arithmetic, source ranges, unit references, chapter and caption timing and ZIP integrity. Inspect the actual footage and audio separately. For a different frame rate, adapt both the helper and its HTML template.
