# Keeping review files small

Open the [Cut 28 player](../cut28/review/Review.html) from the checkout for the current 720p film. Its corrected poster and roster accompany Cut 27’s single soundtrack. Keep the [upload copy and cover layouts](../cut28/launch/README.md) with this cut. The native upload master, intermediate layers and generated ZIPs remain local. [Cut 26](../cut26/review/Full.html) and [Cut 25](../cut25/review/Review.html) remain internal references with historical radio.

Back up the isolated narrator export and production stems privately. A Git pull restores the finished film, scripts, selected VOX and [checksums](../cut27/audio.json). See [Cut 27](../cut27/README.md) for the exact private path needed to reproduce the master.

## Future cuts

The [Cut 26 VOX snapshot](../cut26/vox/saved/README.md) keeps the selected locally generated voices, their stereo stems and one listening reel by exact filename. These are reusable production sources. Keep rejected takes, model weights, comparison players with embedded recordings, and the audition movie out of Git. The earlier films still include reference radio.

Keep the script, exact timing, source evidence, approved corrections, art, credits, build and verification tools, editorial notes and lessons. Make intermediate movies, alternate reads and comparisons locally. Keep private inputs, paid dry takes, response data, large masters and generated ZIPs outside Git. An older player may still work on a production machine that has the render in place.

For a finished film selected for Git, allow only its exact review filenames in its cut folder. Check the staged file list, run `python tools/check_media_policy.py`, and review every staged media file before committing. Test the selected player and portable package from a clean checkout. Ignore rules do not suppress changes to tracked files. See the [BA skill's handoff procedure](../skills/ba-battle-report/references/production.md#keep-intermediate-renders-local).

## Earlier renders

The project keeps the edit history, captions, player code and instructions for earlier versions. Their original playback and rebuild directions describe the corresponding production environment. Draft 1 through Cut 24 and the short Cut 26 previews require local copies of their retired files. The original scores and the Sawyer source audition are preserved.

The pre-cleanup Git bundle contains the full project history through the original Cut 26 commit. It is a separate local backup. To inspect or restore an older review, verify the bundle and clone it into a separate directory. Copy just the listed files you need into their original locations. Keep the old clone separate from the current branch. Merging it would reintroduce the old media history.

## Retired files

These 76 paths are excluded from the shared history. The list also records the filenames needed to replay an old review locally.

- `cut02/review/Review-720p.mp4`
- `cut03/review/Review-720p.mp4`
- `cut04/review/Male-narration.m4a`
- `cut04/review/Narrator-Comparison.mp4`
- `cut04/review/Review-720p.mp4`
- `cut05/review/Male-narration.m4a`
- `cut05/review/Review-720p.mp4`
- `cut06/review/Male-narration.m4a`
- `cut06/review/Review-720p.mp4`
- `cut07/review/Highlights.mp4`
- `cut07/review/Male-narration.m4a`
- `cut07/review/Review-720p.mp4`
- `cut08/review/Highlights.mp4`
- `cut08/review/Male-narration.m4a`
- `cut08/review/Review-720p.mp4`
- `cut09/review/Male-narration.m4a`
- `cut09/review/Review-720p.mp4`
- `cut10/review/Male-narration.m4a`
- `cut10/review/Review-720p.mp4`
- `cut11/review/Highlights.mp4`
- `cut11/review/Male-narration.m4a`
- `cut11/review/Review-720p.mp4`
- `cut12/review/Male-narration.m4a`
- `cut12/review/Review-720p.mp4`
- `cut13/review/Male-narration.m4a`
- `cut13/review/Review-720p.mp4`
- `cut14/review/Highlights.mp4`
- `cut14/review/Male-narration.m4a`
- `cut14/review/Review-720p.mp4`
- `cut15/review/Male-narration.m4a`
- `cut15/review/Review-720p.mp4`
- `cut16/review/Male-narration.m4a`
- `cut16/review/Review-720p.mp4`
- `cut17/review/Highlights.mp4`
- `cut17/review/Male-narration.m4a`
- `cut17/review/Review-720p.mp4`
- `cut18/review/Male-narration.m4a`
- `cut18/review/Review-720p.mp4`
- `cut19/review/Male-narration.m4a`
- `cut19/review/Review-720p.mp4`
- `cut20/review/Highlights.mp4`
- `cut20/review/Male-narration.m4a`
- `cut20/review/Review-720p.mp4`
- `cut21/review/Highlights.mp4`
- `cut21/review/Male-narration.m4a`
- `cut21/review/Review-720p.mp4`
- `cut22/review/Highlights.mp4`
- `cut22/review/Male-narration.m4a`
- `cut22/review/Review-720p.mp4`
- `cut23/review/Female-narration.m4a`
- `cut23/review/Highlights.mp4`
- `cut23/review/Review-720p.mp4`
- `cut24/review/Female-narration.m4a`
- `cut24/review/Highlights.mp4`
- `cut24/review/Review-720p.mp4`
- `cut26/review/Before-and-After.mp3`
- `cut26/review/Blood-Angels-Comparison.mp3`
- `cut26/review/Compare-Cut25-Six.m4a`
- `cut26/review/Compare-Cut25.m4a`
- `cut26/review/Matchup-Comparison.mp3`
- `cut26/review/Mission-Comparison.mp3`
- `cut26/review/Rapid-Ingress.mp4`
- `cut26/review/Sawyer-Blood-Angels.mp3`
- `cut26/review/Sawyer-Blood-Angels.mp4`
- `cut26/review/Sawyer-Grimdark.mp3`
- `cut26/review/Sawyer-Grimdark.mp4`
- `cut26/review/Sawyer-Matchup.mp3`
- `cut26/review/Sawyer-Matchup.mp4`
- `cut26/review/Sawyer-Mission.mp3`
- `cut26/review/Sawyer-Mission.mp4`
- `cut26/review/Sawyer-Six-Minutes-720p.mp4`
- `cut26/review/Sawyer-Six-Minutes.mp3`
- `cut26/review/Sawyer-Three-Minutes.mp3`
- `cut26/review/Sawyer-Three-Minutes.mp4`
- `review/Replay.mp4`
- `score21/v2/listen/Cut21-Score-Audition.mp4`
