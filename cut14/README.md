# Cut 14 · Blood Angels vs Necrons

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Open the player](review/Review.html) · Compare Cuts 11 and 14 (local `review/Highlights.mp4`) · Watch at 720p (local `review/Review-720p.mp4`) · [Read the script](PLAN.md) · [Check the scores](../cut09/evidence.md)

**9:32 at 24 fps** · 47 scenes · 20 chapters · 176 captions · 23 review jumps

Select **Review a moment** in the offline player to jump to a specific change. Pause and add a note to capture the film frame and source time. Both narrators use the same clock. The one-minute reel pairs eight passages, with Cut 14 sound throughout. For the new scenes, the left side shows the relevant earlier passage.

| Film time | What to review |
| --- | --- |
| 00:00 | The first shot previews the gap behind the Angels. The title follows at 00:06. |
| 02:26 | Follow both charges and the reaction. The active turn stays visible during an opponent's response. |
| 03:13 | The original tray is larger. Six rings identify the retained dice once the count is called. The source still limits pip detail. |
| 03:59 | The camera closes on the returning Immortals. |
| 04:57 | Two rolls lead to the call, a short silence and the blast. |
| 06:09 | Both shooters and targets stay in view. |
| 06:39 | The margin changes from thirteen down to five down, level and eight ahead. The breakdown starts at 06:52. |
| 07:53 | Four pending points could tie it. The numbered objectives follow at 08:00, including the conditional home objective. |
| 08:31 | A ghost marker illustrates a different ATV screen. No alternative result is claimed. |
| 09:19 | The final shot returns to the painted models. |

## What changed

[Cut 12](../cut12/README.md) adds the story beats. [Cut 13](../cut13/README.md) revises movement and combat. Cut 14 adds larger map labels, turn indicators, running margins, clearer charge and damage thresholds, wider dice footage and a shorter comeback line. It preserves both British narrator choices, the 95–89 score and the approved photography.

The new mix uses separate dry narration, original instrumental layers, movement and weapon effects and a shared backing derived from earlier edits. Some residual sound may remain in that backing. The recorded table calls and dramatised radio lines stay distinct. The two master narration tracks measure approximately −14.5 and −14.6 LUFS integrated, with true peaks of −2.1 and −2.5 dBTP. The review mix and alternate audio peak below −1 dBTP.

## Verification and rebuild

- All three films and their 720p copies decoded through 13,728 frames. Both narrator options, progress, captions, jump times and package contents were checked. The comparison decoded through 1,440 frames.
- Chrome tests used an isolated profile with the local master and a separate extraction of the ZIP. They covered audio switching and sync, source links, frame stepping, phone-width layout, persistent notes and a downloaded notes file.
- The [movement audit](../cut13/README.md) documents the remaining overlaps and wall crossings. The [evidence log](../cut09/evidence.md) records the scoring sequence and uncertainties.
- [Rebuild the three cuts](../cut12/README.md#build-all-three-versions). Use `.venv/Scripts/python.exe cut12/verify.py 14` to test local media. With Playwright and Chrome available, run `node cut12/browser.cjs cut14/review 14` or supply an extracted folder followed by `14 --portable`.

## Lessons for the next game

Check the value of every insert by listening across its boundaries. A good standalone line can repeat the previous scene. When a player reacts, keep the turn owner separate from the portrait and the CP spender. Use a scoreboard to explain a swing after the action and distinguish pending points from awarded ones. Gate final assembly on every segment's duration, then check the frame count. Measure peaks on the encoded copies because the tray can overshoot even if the source WAV is clean.
