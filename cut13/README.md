# Cut 13 · Battlefield animation

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Watch Cut 13](review/Review.html) · [Timed script](PLAN.md) · [Movement audit](geometry.csv) · [Final review](../cut14/README.md)

This pass retains the Cut 12 audio and running time. It staggers individual models within moves, spreads crowded formations, adds heading marks and dust, and brings the camera closer for the advance, reanimation, volume of fire and final charge. Melee has short lunges and blade arcs. Shooting uses muzzle flashes and directional impact sparks. The ATV miss has no hit flash on a model. Fragments and embers remain after major losses.

## What the movement check measures

The check compares projected marker centres on the 930 × 720 board across 9,480 active frames. A pair counts when its centres are closer than 70% of the sum of its radii. The CSV reports **Cut 11 seconds** and cumulative frames. The span between first and last may include long gaps. Convert the times with [edit.py](../cut12/edit.py).

| Check | Cut 11 | Cuts 13 and 14 |
| --- | ---: | ---: |
| Pairs with at least one deep overlap | 151 | 87 |
| Total overlapping pair-frames | 3,626 | 646 |
| Worst single pair, cumulative | 155 frames | 30 frames |
| Models flagged crossing wall lines | 45 | 45 |

The largest offset including stagger is 12.63 board units during the Guard's advance. The number, identities, radii and visibility of models match Cut 11 frame by frame. The wall check flags 92 centre crossings in both versions. A flat drawing cannot resolve ruin levels, legal traversal or a player's exact path. Keep the estimated-route disclosure.

[Motion code](../cut12/motion.py) · [Animation code](../cut12/battlefield.py) · [Build instructions](../cut12/README.md#build-all-three-versions)
