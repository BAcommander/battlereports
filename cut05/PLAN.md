# Cut 05 · complete edit plan

[Start here on another PC](../PLAN.md) · [Player](review/Review.html) · [Audio cues](audio-cues.csv) · [Rebuild](README.md#rebuild-on-windows)

This is the delivered edit. It contains spoilers. Scene numbers are the zero-based render indices. Times use film minutes, seconds and milliseconds. Source links seek the original broadcast near each passage. The unit voices are dramatised. Only the entries labelled **Table** use the players’ microphones.

Run `python cut05/handoff.py --write` after changing the timeline. Edit the [timeline](timeline.py) and its source files, as described in the [handoff](../PLAN.md), to change the actual cut.

## Running order

| Scene | Film | Story | Source |
| --- | --- | --- | --- |
| [00](#scene-00) | 00:00–00:10 | Blood Angels vs Necrons · Five rounds | [00:00:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=0s) |
| [01](#scene-01) | 00:10–00:20 | The mission · Five rounds | [00:05:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=320s) |
| [02](#scene-02) | 00:20–00:30 | Blood Angels · Angelic Inheritors | [00:05:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=320s) |
| [03](#scene-03) | 00:30–00:40 | Blood Angels · Purge the Foe | [00:05:25](https://www.youtube.com/watch?v=OsyarzuMzEA&t=325s) |
| [04](#scene-04) | 00:40–00:50 | Necrons · Cryptek Conclave | [00:09:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=540s) |
| [05](#scene-05) | 00:50–01:00 | Necrons · Take and Hold | [00:09:05](https://www.youtube.com/watch?v=OsyarzuMzEA&t=545s) |
| [06](#scene-06) | 01:00–01:13 | Deployment · Starting score | [00:25:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=1540s) |
| [07](#scene-07) | 01:13–01:25 | First claim · Central objective | [00:32:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=1960s) |
| [08](#scene-08) | 01:25–01:38 | The opening · Right flank | [00:40:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=2420s) |
| [09](#scene-09) | 01:38–02:00 | The breach · Take and Hold | [00:49:10](https://www.youtube.com/watch?v=OsyarzuMzEA&t=2950s) |
| [10](#scene-10) | 02:00–02:13 | Rapid Ingress · Measured gap | [00:54:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s) |
| [11](#scene-11) | 02:13–02:26 | First blood · Ballistus | [00:59:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3540s) |
| [12](#scene-12) | 02:26–02:39 | The counterblow · Necron lead | [01:08:30](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4110s) |
| [13](#scene-13) | 02:39–02:52 | Two fronts · Guard advance | [01:14:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4480s) |
| [14](#scene-14) | 02:52–03:05 | Fire in the ruins · Sustained Hits | [01:22:05](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4925s) |
| [15](#scene-15) | 03:05–03:17 | Nine hammers · Hits scored | [01:36:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5780s) |
| [16](#scene-16) | 03:17–03:29 | The interrupt · The shard survives | [01:37:35](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5855s) |
| [17](#scene-17) | 03:29–03:41 | The last few · Purge the Foe | [01:47:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6420s) |
| [18](#scene-18) | 03:41–03:53 | Insane Bravery · Battle-shock | [01:53:26](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6806s) |
| [19](#scene-19) | 03:53–04:06 | They rise again · Take and Hold | [01:54:35](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6875s) |
| [20](#scene-20) | 04:06–04:19 | The trap closes · Assassination | [02:00:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7220s) |
| [21](#scene-21) | 04:19–04:37 | The intervention · Heroic Intervention | [02:06:46](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7606s) |
| [22](#scene-22) | 04:37–04:51 | The last chance · The Chaplain | [02:13:10](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7990s) |
| [23](#scene-23) | 04:51–05:07 | The shard falls · Purge the Foe | [02:13:41](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8021s) |
| [24](#scene-24) | 05:07–05:19 | Caught in the open · Overwatch | [02:24:59](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8699s) |
| [25](#scene-25) | 05:19–05:31 | A fresh target · Assassination | [02:26:38](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8798s) |
| [26](#scene-26) | 05:31–05:42 | Into the centre · Defensive spend | [02:31:36](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9096s) |
| [27](#scene-27) | 05:42–05:50 | One wound · Round three swing | [02:37:30](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9450s) |
| [28](#scene-28) | 05:50–06:03 | One shot · Overwatch | [02:42:38](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9758s) |
| [29](#scene-29) | 06:03–06:14 | Exposed · Sanguinary Guard | [02:48:45](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10125s) |
| [30](#scene-30) | 06:14–06:21 | The last two · Captain | [02:49:15](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10155s) |
| [31](#scene-31) | 06:21–06:33 | A raid at home · Forward Position | [02:55:55](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10555s) |
| [32](#scene-32) | 06:33–06:46 | Behind the lines · Round four | [03:03:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=11020s) |
| [33](#scene-33) | 06:46–06:58 | The redraw · New secondary | [03:16:57](https://www.youtube.com/watch?v=OsyarzuMzEA&t=11817s) |
| [34](#scene-34) | 06:58–07:10 | The last hold · Centre Ground | [03:21:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12100s) |
| [35](#scene-35) | 07:10–07:22 | Six behind · Burden of Trust | [03:29:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12560s) |
| [36](#scene-36) | 07:22–07:35 | Opposite edges · Beacon and Outflank | [03:32:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s) |
| [37](#scene-37) | 07:35–07:45 | Final score · Final margin | [03:36:28](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s) |
| [38](#scene-38) | 07:45–08:00 | The cost of the gap · Screen the corner | [03:34:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12840s) |
| [39](#scene-39) | 08:00–08:15 | Beyond support · Keep contact | [03:34:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12840s) |
| [40](#scene-40) | 08:15–08:30 | The second pack · Keep a reserve | [03:32:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s) |
| [41](#scene-41) | 08:30–08:40 | BA Commander · Subscribe for more | [03:33:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12820s) |

## Scene 00

**00:00–00:10 · Blood Angels vs Necrons** · [00:00:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=0s)

| In–out | Track | Caption |
| --- | --- | --- |
| 00:00.950–00:03.238 | Narrator | Blood Angels against Necrons. |
| 00:03.678–00:06.181 | Narrator | On one side, the sons of Sanguinius. |
| 00:06.621–00:09.734 | Narrator | On the other, an army that refuses to stay dead. |

## Scene 01

**00:10–00:20 · The mission** · [00:05:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=320s)

| In–out | Track | Caption |
| --- | --- | --- |
| 00:10.360–00:12.759 | Narrator | Andrew wins ground by holding it. |
| 00:13.118–00:16.343 | Narrator | John needs to wipe out whole units on his own turn. |
| 00:16.703–00:19.750 | Narrator | Leave one Necron standing, and watch what happens. |

## Scene 02

**00:20–00:30 · Blood Angels** · [00:05:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=320s)

| In–out | Track | Caption |
| --- | --- | --- |
| 00:20.360–00:22.119 | Narrator | John brings forty Blood Angels. |
| 00:22.384–00:25.069 | Narrator | A Captain with a thunder hammer leads six Sanguinary Guard. |
| 00:25.417–00:27.702 | Vox | [CHAPLAIN] For the glory of the Imperium! |
| 00:28.051–00:29.750 | Narrator | Five Chaplains march to war. |

## Scene 03

**00:30–00:40 · Blood Angels** · [00:05:25](https://www.youtube.com/watch?v=OsyarzuMzEA&t=325s)

| In–out | Track | Caption |
| --- | --- | --- |
| 00:30.360–00:32.770 | Vox | [OUTRIDER] The Angels of Death ride to war! |
| 00:33.287–00:35.835 | Narrator | Two bike squads. Two mounted Chaplains. |
| 00:36.227–00:39.750 | Narrator | The Veterans have jump packs. The Terminators have hammers. |

## Scene 04

**00:40–00:50 · Necrons** · [00:09:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=540s)

| In–out | Track | Caption |
| --- | --- | --- |
| 00:40.360–00:42.180 | Vox | [IMMORTAL] Your Immortals awake. |
| 00:42.761–00:44.948 | Narrator | Andrew brings thirty Immortals. |
| 00:45.388–00:49.590 | Narrator | Three blocks of ten. Each led by a Royal Warden and a Plasmancer. |

## Scene 05

**00:50–01:00 · Necrons** · [00:09:05](https://www.youtube.com/watch?v=OsyarzuMzEA&t=545s)

| In–out | Track | Caption |
| --- | --- | --- |
| 00:50.391–00:52.318 | Narrator | Szeras walks among them. |
| 00:52.758–00:55.632 | Narrator | The Reanimator can rebuild a broken line. |
| 00:56.072–00:59.487 | Narrator | And Andrew's kept three hundred and sixty points off the table. |

## Scene 06

**01:00–01:13 · Deployment** · [00:25:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=1540s)

Portrait schedule · 01:00.000 Land Speeder → 01:03.000 Jump Captain → 01:06.400 Invader ATV

Scene focus · Invader ATV, Sanguinary Guard, Immortals II

Panel · Starting score · 10 VP each

| In–out | Track | Caption |
| --- | --- | --- |
| 01:00.588–01:03.028 | Narrator | Six objectives. Ten points apiece. |
| 01:03.388–01:06.561 | Narrator | Blood Angels to the north. Necrons to the south. |
| 01:06.921–01:12.087 | Narrator | An Invader ATV lies hidden inside the ruin on John's home objective. |

## Scene 07

**01:13–01:25 · First claim** · [00:32:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=1960s)

Portrait schedule · 01:13.000 Illuminor Szeras

Scene focus · Szeras, Immortals II

Panel · Central objective · +3 VP

| In–out | Track | Caption |
| --- | --- | --- |
| 01:13.564–01:15.147 | Narrator | Andrew moves first. |
| 01:15.623–01:16.686 | Vox | [IMMORTAL] We march. |
| 01:17.161–01:20.979 | Narrator | The Immortals spread across the south. Szeras takes the ruins. |
| 01:21.339–01:24.136 | Narrator | Three points before either side draws blood. |

## Scene 08

**01:25–01:38 · The opening** · [00:40:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=2420s)

Portrait schedule · 01:25.000 Outriders → 01:29.000 Ballistus Dreadnought

Scene focus · Outriders I, Ballistus, Invader ATV

Panel · Right flank · Reserves

| In–out | Track | Caption |
| --- | --- | --- |
| 01:25.360–01:26.420 | Vox | [OUTRIDER] Full speed! |
| 01:26.756–01:28.927 | Narrator | John's bikes sweep down the right. |
| 01:29.181–01:32.922 | Narrator | The ATV holds the ruin. The Ballistus stands guard. |
| 01:33.257–01:35.826 | Vox | [DREADNOUGHT] Hear the voice of angels! |
| 01:36.162–01:37.750 | Narrator | Look past that wall. |

## Scene 09

**01:38–02:00 · The breach** · [00:49:10](https://www.youtube.com/watch?v=OsyarzuMzEA&t=2950s)

Portrait schedule · 01:38.000 Invader ATV → 01:46.650 Nightbringer → 01:50.300 Ophydian Destroyers → 01:54.300 Invader ATV

Scene focus · Nightbringer, Ophydians I, Invader ATV

Panel · Take and Hold · +10 VP

| In–out | Track | Caption |
| --- | --- | --- |
| 01:38.350–01:40.220 | Narrator | Andrew scores ten more. |
| 01:40.550–01:43.800 | Narrator | Behind the Angels’ lines, something ancient stirs. |
| 01:44.050–01:46.550 | Narrator | A fragment of a murdered god. |
| 01:46.980–01:48.660 | Narrator | The Nightbringer. |
| 01:49.700–01:51.266 | Vox | [DREADNOUGHT] Multiple enemies! |
| 01:51.790–01:54.850 | Narrator | Three Ophydian Destroyers follow. |
| 01:55.140–01:57.210 | Narrator | The ATV holds the objective. |
| 01:57.380–01:59.790 | Narrator | Beyond the wall, open ground. |

## Scene 10

**02:00–02:13 · Rapid Ingress** · [00:54:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s)

Portrait schedule · 02:00.000 Assault Terminators

Scene focus · Terminators, Nightbringer, Invader ATV

Panel · Measured gap · 12.1 inches

**Decision** · 02:00.200–02:06.900 · John · Rapid Ingress · TERMINATORS · [00:54:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3280s)

| In–out | Track | Caption |
| --- | --- | --- |
| 02:00.670–02:02.982 | Narrator | John answers with Rapid Ingress. |
| 02:03.458–02:05.498 | Vox | [TERMINATOR] We are death, come among you. |
| 02:05.973–02:09.482 | Narrator | Twelve point one inches between the Terminators and the shard. |
| 02:09.842–02:11.920 | Narrator | Beyond its charge. In full view. |

## Scene 11

**02:13–02:26 · First blood** · [00:59:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=3540s)

Portrait schedule · 02:13.000 Assault Terminators → 02:16.000 Ballistus Dreadnought

Scene focus · Nightbringer, Ballistus, Terminators, Invader ATV

Panel · Ballistus · Destroyed

| In–out | Track | Caption |
| --- | --- | --- |
| 02:13.826–02:16.359 | Narrator | Two Terminators die before the charge. |
| 02:16.719–02:20.501 | Narrator | The Nightbringer sweeps past the ATV and into the Ballistus. |
| 02:20.976–02:22.536 | Vox | [DREADNOUGHT] Under melee assault! |
| 02:23.011–02:24.604 | Narrator | The Dreadnought burns. |

## Scene 12

**02:26–02:39 · The counterblow** · [01:08:30](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4110s)

Portrait schedule · 02:26.000 Bike Chaplain

Scene focus · Outriders I, Ophydians I

Panel · Necron lead · 24 points

| In–out | Track | Caption |
| --- | --- | --- |
| 02:26.360–02:28.600 | Vox | [CHAPLAIN] Emperor, guide my blows! |
| 02:29.075–02:32.207 | Narrator | The bike Chaplain kills all three Destroyers himself. |
| 02:32.567–02:36.427 | Narrator | Behind Enemy Lines and Bring It Down put Andrew on thirty-four. |
| 02:36.787–02:38.617 | Narrator | Twenty-four points clear. |

## Scene 13

**02:39–02:52 · Two fronts** · [01:14:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4480s)

Portrait schedule · 02:39.000 Outriders → 02:44.000 Jump Captain

Scene focus · Sanguinary Guard, Outriders I

Panel · Guard advance · 18 inches

| In–out | Track | Caption |
| --- | --- | --- |
| 02:39.819–02:41.965 | Vox | [OUTRIDER] Scythe down the undying! |
| 02:42.440–02:44.807 | Narrator | John drives the bikes into the centre. |
| 02:45.167–02:47.851 | Narrator | On the left, the Guard advance eighteen inches. |
| 02:48.211–02:50.618 | Narrator | Straight for Andrew's home objective. |

## Scene 14

**02:52–03:05 · Fire in the ruins** · [01:22:05](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4925s)

Portrait schedule · 02:52.000 Storm Speeder Thunderstrike → 02:57.300 Inceptors → 03:01.200 Assault Terminators

Scene focus · Thunderstrike, Inceptors, Nightbringer

Panel · Sustained Hits · 1 CP

**Decision** · 02:52.200–02:58.900 · John · Sustained Hits · 1 CP   /   THUNDERSTRIKE · [01:22:05](https://www.youtube.com/watch?v=OsyarzuMzEA&t=4925s)

| In–out | Track | Caption |
| --- | --- | --- |
| 02:52.360–02:56.242 | Narrator | John spends a command point for Sustained Hits on the Thunderstrike. |
| 02:56.602–03:00.692 | Narrator | The Inceptors return. Overcharged plasma tears into the shard. |
| 03:01.052–03:03.065 | Narrator | Three Terminators close in. |
| 03:03.540–03:04.570 | Vox | [TERMINATOR] Charge! |

## Scene 15

**03:05–03:17 · Nine hammers** · [01:36:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5780s)

Portrait schedule · 03:05.000 Assault Terminators → 03:14.700 Terminator Chaplain

Scene focus · Terminators, Nightbringer

Panel · Hits scored · 6 of 9

**Tray** · 03:07.526–03:12.326 · 9 HAMMER ATTACKS · [01:36:29](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5789s) · 6 HITS at 03:10.946

| In–out | Track | Caption |
| --- | --- | --- |
| 03:05.360–03:07.176 | Narrator | Nine thunder hammer attacks. |
| 03:07.526–03:10.916 | Table | [JOHN] [Dice roll] |
| 03:10.916–03:12.326 | Table | [JOHN] Six hits. |
| 03:12.676–03:14.719 | Narrator | One wound gets through from the hammers. |
| 03:14.984–03:16.750 | Narrator | The Chaplain swings next. |

## Scene 16

**03:17–03:29 · The interrupt** · [01:37:35](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5855s)

Portrait schedule · 03:17.000 Nightbringer

Scene focus · Nightbringer, Terminators, Veterans II

Panel · The shard survives · 2 wounds left

**Decision** · 03:17.200–03:25.600 · Andrew · Interrupt · 2 CP   /   NIGHTBRINGER · [01:37:35](https://www.youtube.com/watch?v=OsyarzuMzEA&t=5855s)

| In–out | Track | Caption |
| --- | --- | --- |
| 03:17.761–03:21.824 | Narrator | The Nightbringer lives. Andrew spends two command points to interrupt. |
| 03:22.950–03:26.180 | Narrator | The scythe comes round before John can finish the job. |
| 03:26.540–03:28.502 | Narrator | The Terminators pay for it. |

## Scene 17

**03:29–03:41 · The last few** · [01:47:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6420s)

Portrait schedule · 03:29.000 Sanguinary Guard

Scene focus · Sanguinary Guard, Immortals I

Panel · Purge the Foe · 0 kills scored

| In–out | Track | Caption |
| --- | --- | --- |
| 03:29.615–03:32.318 | Narrator | On the left, the Guard carve through the Immortals. |
| 03:32.678–03:34.315 | Narrator | A handful survive. |
| 03:34.675–03:37.570 | Narrator | John hasn't wiped out a single unit on his turn. |
| 03:37.930–03:40.032 | Narrator | Purge the Foe scores nothing. |

## Scene 18

**03:41–03:53 · Insane Bravery** · [01:53:26](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6806s)

Portrait schedule · 03:41.000 Immortals → 03:47.500 Canoptek Reanimator

Scene focus · Immortals II, Reanimator

Panel · Battle-shock · Passed

**Decision** · 03:41.200–03:49.600 · Andrew · Insane Bravery · 1 CP   /   BATTLE-SHOCK · [01:53:26](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6806s)

| In–out | Track | Caption |
| --- | --- | --- |
| 03:41.686–03:44.625 | Narrator | Andrew spends a command point on Insane Bravery. |
| 03:44.985–03:47.178 | Narrator | His Immortals pass Battle-shock. |
| 03:47.538–03:49.999 | Narrator | Now he can bring them back before scoring. |
| 03:51.021–03:52.549 | Narrator | Listen to the count. |

## Scene 19

**03:53–04:06 · They rise again** · [01:54:35](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6875s)

Portrait schedule · 03:53.000 Canoptek Reanimator → 04:00.100 Catacomb Command Barge

Scene focus · Immortals II, Reanimator, Command Barge

Panel · Take and Hold · +15 VP

**Tray** · 03:53.830–03:59.180 · REANIMATION   /   2D3 · [01:54:37](https://www.youtube.com/watch?v=OsyarzuMzEA&t=6877s) · 5 RETURN at 03:57.930

| In–out | Track | Caption |
| --- | --- | --- |
| 03:53.830–03:56.970 | Table | [ANDREW] So it's two D3 for the Immortals. |
| 03:56.970–03:57.860 | Table | [ANDREW] Gives them three… |
| 03:57.860–03:59.180 | Table | [ANDREW] Five guys back. |
| 04:00.519–04:02.575 | Narrator | Fifteen points on primary. |
| 04:02.935–04:05.456 | Narrator | The resurrection orb brings back the rest. |

## Scene 20

**04:06–04:19 · The trap closes** · [02:00:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7220s)

Portrait schedule · 04:06.000 Royal Warden → 04:11.400 Immortals

Scene focus · Immortals II, Outriders I

Panel · Assassination · +5 VP

| In–out | Track | Caption |
| --- | --- | --- |
| 04:06.405–04:08.774 | Narrator | The Royal Warden orders a retreat. |
| 04:09.134–04:11.194 | Narrator | His Immortals can still fire. |
| 04:11.669–04:13.229 | Vox | [IMMORTAL] They shall be dust. |
| 04:13.704–04:16.308 | Narrator | The bikes are gone. Their Chaplain dies with them. |
| 04:16.668–04:18.459 | Narrator | Five for Assassination. |

## Scene 21

**04:19–04:37 · The intervention** · [02:06:46](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7606s)

Portrait schedule · 04:19.000 Sanguinary Guard

Scene focus · Sanguinary Guard, Immortals I

Panel · Heroic Intervention · 2 CP

**Decision** · 04:19.200–04:27.600 · John · Heroic Intervention · 2 CP   /   GUARD · [02:06:46](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7606s)

**Tray** · 04:26.092–04:30.192 · HEROIC INTERVENTION · [02:07:03](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7623s) · 8 ROLLED at 04:28.392

| In–out | Track | Caption |
| --- | --- | --- |
| 04:19.651–04:22.893 | Narrator | John spends two command points on Heroic Intervention. |
| 04:23.253–04:25.004 | Narrator | His Guard are within six. |
| 04:26.092–04:28.402 | Table | [JOHN] And it is… |
| 04:28.402–04:30.192 | Table | [JOHN] An eight. They love it. |
| 04:30.668–04:33.293 | Narrator | The move stops at six inches. That's enough. |
| 04:33.653–04:36.572 | Narrator | The Guard sweep Andrew's home objective clean. |

## Scene 22

**04:37–04:51 · The last chance** · [02:13:10](https://www.youtube.com/watch?v=OsyarzuMzEA&t=7990s)

Portrait schedule · 04:37.000 Terminator Chaplain

Scene focus · Nightbringer, Terminators, Veterans II

Panel · The Chaplain · 4 saves

| In–out | Track | Caption |
| --- | --- | --- |
| 04:37.564–04:39.944 | Vox | [TERMINATOR] The abomination shall be brought low! |
| 04:40.420–04:43.860 | Narrator | In the far corner the Terminators struggle to land a blow. |
| 04:44.220–04:47.651 | Narrator | Their Chaplain steps in. Five attacks. All five hit. |
| 04:48.011–04:50.135 | Narrator | Andrew has four saves to make. |

## Scene 23

**04:51–05:07 · The shard falls** · [02:13:41](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8021s)

Portrait schedule · 04:51.000 Nightbringer

Scene focus · Nightbringer, Terminators, Veterans II

Panel · Purge the Foe · 0 VP

**Tray** · 04:51.830–04:59.480 · FOUR SAVES · [02:13:41](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8021s) · FOUR ONES at 04:54.050

Second throw · 5+ at 04:56.540 · outcome at 04:58.400

| In–out | Track | Caption |
| --- | --- | --- |
| 04:51.830–04:53.540 | Table | [TABLE] [Dice roll] |
| 04:53.540–04:56.540 | Table | [TABLE] Oh, four ones! There we go, come on! |
| 04:56.540–04:58.400 | Table | [TABLE] Five ups. |
| 04:58.400–04:59.480 | Table | [TABLE] Dead. |
| 05:00.893–05:03.184 | Narrator | Two kills, both on Andrew's turn. |
| 05:03.544–05:06.369 | Narrator | For Purge the Foe they're worth precisely nothing. |

## Scene 24

**05:07–05:19 · Caught in the open** · [02:24:59](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8699s)

Portrait schedule · 05:07.000 Immortals

Scene focus · Immortals II, Veterans I, Veterans II

Panel · Overwatch · 4 hits

**Decision** · 05:07.200–05:15.600 · Andrew · Overwatch · 1 CP   /   IMMORTALS · [02:24:59](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8699s)

| In–out | Track | Caption |
| --- | --- | --- |
| 05:07.607–05:09.470 | Narrator | Andrew calls Overwatch. |
| 05:09.945–05:11.919 | Vox | [IMMORTAL] Their armour means nothing. |
| 05:12.945–05:15.215 | Narrator | Twenty shots. Only sixes count. |
| 05:15.575–05:18.600 | Narrator | Four hits, and one Veteran falls before the charge. |

## Scene 25

**05:19–05:31 · A fresh target** · [02:26:38](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8798s)

Portrait schedule · 05:19.000 Storm Speeder Thunderstrike → 05:22.800 Outriders → 05:26.000 Nekrosor Ammentar

Scene focus · Outriders II, Nekrosor, Thunderstrike

Panel · Assassination · +5 VP

**Decision** · 05:19.200–05:25.900 · John · Sustained Hits · 1 CP   /   THUNDERSTRIKE · [02:26:38](https://www.youtube.com/watch?v=OsyarzuMzEA&t=8798s)

| In–out | Track | Caption |
| --- | --- | --- |
| 05:19.509–05:23.165 | Narrator | One more command point. Sustained Hits on the Thunderstrike. |
| 05:23.640–05:25.112 | Vox | [OUTRIDER] Death to the xenos! |
| 05:25.587–05:28.097 | Narrator | The second pack hunts down the Nekrosor. |
| 05:28.457–05:30.247 | Narrator | Five for Assassination. |

## Scene 26

**05:31–05:42 · Into the centre** · [02:31:36](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9096s)

Portrait schedule · 05:31.000 Immortals → 05:35.500 Jump Chaplain

Scene focus · Veterans I, Veterans II, Sanguinary Guard

Panel · Defensive spend · 4+ save

**Decision** · 05:31.200–05:37.900 · Andrew · Invulnerable save · 1 CP   /   4+ SAVE · [02:31:36](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9096s)

| In–out | Track | Caption |
| --- | --- | --- |
| 05:31.705–05:35.566 | Narrator | Andrew spends a command point for a four plus invulnerable save. |
| 05:36.041–05:37.286 | Vox | [CHAPLAIN] Slay them! |
| 05:37.761–05:40.849 | Narrator | The Guard and both Veteran squads charge the centre. |

## Scene 27

**05:42–05:50 · One wound** · [02:37:30](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9450s)

Portrait schedule · 05:42.000 Plasmancer

Scene focus · Immortals II, Veterans I, Veterans II

Panel · Round three swing · +29 VP

| In–out | Track | Caption |
| --- | --- | --- |
| 05:42.444–05:44.546 | Narrator | One Plasmancer. One wound. |
| 05:44.906–05:47.470 | Narrator | John takes twenty-nine points this round. |
| 05:47.830–05:49.380 | Narrator | He leads by two. |

## Scene 28

**05:50–06:03 · One shot** · [02:42:38](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9758s)

Portrait schedule · 05:50.000 Invader ATV

Scene focus · Invader ATV, Ophydians II

Panel · Overwatch · No hits

**Decision** · 05:50.200–05:58.600 · John · Overwatch · INVADER ATV · [02:42:38](https://www.youtube.com/watch?v=OsyarzuMzEA&t=9758s)

| In–out | Track | Caption |
| --- | --- | --- |
| 05:50.830–05:53.548 | Narrator | John calls Overwatch with the ATV. |
| 05:53.908–05:55.760 | Narrator | A multi-melta, at last. |
| 05:57.098–05:58.587 | Narrator | He needs sixes. |
| 05:58.947–05:59.848 | Narrator | Nothing. |
| 06:00.208–06:02.322 | Narrator | Now it's Andrew's turn to shoot. |

## Scene 29

**06:03–06:14 · Exposed** · [02:48:45](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10125s)

Portrait schedule · 06:03.000 Immortals → 06:08.100 Sanguinary Guard → 06:12.000 Jump Captain

Scene focus · Immortals III, Sanguinary Guard

Panel · Sanguinary Guard · 15 damage

| In–out | Track | Caption |
| --- | --- | --- |
| 06:03.360–06:05.638 | Narrator | The Sanguinary Guard are in the open. |
| 06:06.113–06:07.083 | Vox | [IMMORTAL] We fire. |
| 06:07.558–06:11.856 | Narrator | Fifteen damage. Eleven takes the Guard. Four spills onto their Captain. |
| 06:12.216–06:13.635 | Narrator | Two wounds left. |

## Scene 30

**06:14–06:21 · The last two** · [02:49:15](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10155s)

Portrait schedule · 06:14.000 Canoptek Tomb Crawlers

Scene focus · Immortals III, Sanguinary Guard

Panel · Captain · Slain

| In–out | Track | Caption |
| --- | --- | --- |
| 06:14.360–06:16.171 | Narrator | The Tomb Crawlers follow up. |
| 06:16.462–06:18.275 | Narrator | Three saves for the Captain. |
| 06:18.566–06:20.750 | Narrator | He falls. The whole flank is gone. |

## Scene 31

**06:21–06:33 · A raid at home** · [02:55:55](https://www.youtube.com/watch?v=OsyarzuMzEA&t=10555s)

Portrait schedule · 06:21.000 Ophydian Destroyers

Scene focus · Ophydians II, Terminators

Panel · Forward Position · +5 VP

| In–out | Track | Caption |
| --- | --- | --- |
| 06:21.464–06:24.138 | Narrator | Ophydians seize John's home objective. |
| 06:24.498–06:26.609 | Narrator | Five points for Forward Position. |
| 06:26.969–06:29.031 | Narrator | Andrew leads by thirteen. |
| 06:29.506–06:30.262 | Vox | [TERMINATOR] Forward! |
| 06:30.737–06:32.340 | Narrator | Look to the far left. |

## Scene 32

**06:33–06:46 · Behind the lines** · [03:03:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=11020s)

Portrait schedule · 06:33.000 Vanguard Veterans → 06:37.000 Illuminor Szeras → 06:40.000 Inceptors

Scene focus · Veterans I, Veterans II, Szeras

Panel · Round four · Veterans

| In–out | Track | Caption |
| --- | --- | --- |
| 06:33.830–06:36.456 | Narrator | The Veterans fall back, turn, and charge again. |
| 06:36.816–06:38.296 | Narrator | Szeras falls. |
| 06:38.656–06:41.381 | Narrator | The Inceptors stay behind enemy lines. |
| 06:41.741–06:44.190 | Narrator | John ends the round eight points ahead. |

## Scene 33

**06:46–06:58 · The redraw** · [03:16:57](https://www.youtube.com/watch?v=OsyarzuMzEA&t=11817s)

Portrait schedule · 06:46.000 Catacomb Command Barge → 06:54.900 Canoptek Reanimator

Scene focus · Immortals III, Command Barge, Reanimator

Panel · New secondary · Burden of Trust

**Decision** · 06:46.200–06:54.600 · Andrew · Discard and redraw · 1 CP   /   SECONDARY · [03:16:57](https://www.youtube.com/watch?v=OsyarzuMzEA&t=11817s)

| In–out | Track | Caption |
| --- | --- | --- |
| 06:46.830–06:49.774 | Narrator | One command point. Andrew throws a card away. |
| 06:50.134–06:52.498 | Narrator | The replacement is Burden of Trust. |
| 06:52.858–06:56.476 | Narrator | He names the Command Barge and the Reanimator as guards. |

## Scene 34

**06:58–07:10 · The last hold** · [03:21:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12100s)

Portrait schedule · 06:58.000 Canoptek Tomb Crawlers

Scene focus · Immortals III, Command Barge

Panel · Centre Ground · +5 VP

| In–out | Track | Caption |
| --- | --- | --- |
| 06:58.830–07:00.979 | Narrator | Watch the edge of the objective. |
| 07:01.339–07:03.681 | Narrator | The Immortals stretch into the centre. |
| 07:04.041–07:08.048 | Narrator | One last pile-in. A single Tomb Crawler slips just within reach. |

## Scene 35

**07:10–07:22 · Six behind** · [03:29:20](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12560s)

Portrait schedule · 07:10.000 Inceptors

Scene focus · Inceptors, Outriders II

Panel · Burden of Trust · Pending

| In–out | Track | Caption |
| --- | --- | --- |
| 07:10.830–07:13.527 | Narrator | Centre Ground puts Andrew on eighty-five. |
| 07:13.887–07:16.251 | Narrator | Another four points hang in the balance. |
| 07:16.611–07:20.198 | Narrator | John lifts his Inceptors and draws his final two cards. |

## Scene 36

**07:22–07:35 · Opposite edges** · [03:32:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s)

Portrait schedule · 07:22.000 Outriders → 07:28.800 Inceptors

Scene focus · Outriders II, Inceptors

Panel · Beacon and Outflank · +10 VP

| In–out | Track | Caption |
| --- | --- | --- |
| 07:22.484–07:24.436 | Narrator | The players agree the finish. |
| 07:24.796–07:26.894 | Narrator | The bikes carry the Beacon south. |
| 07:27.369–07:28.679 | Vox | [OUTRIDER] Objective locked. |
| 07:29.155–07:32.403 | Narrator | The Inceptors drop on the opposite edge for Outflank. |
| 07:32.763–07:34.299 | Narrator | Five points each. |

## Scene 37

**07:35–07:45 · Final score** · [03:36:28](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s)

| In–out | Track | Caption |
| --- | --- | --- |
| 07:35.703–07:37.475 | Narrator | Six more on primary. |
| 07:37.835–07:40.258 | Narrator | Four for Andrew's Burden of Trust. |
| 07:40.618–07:43.853 | Narrator | Blood Angels victory. Ninety-five to eighty-nine. |

## Scene 38

**07:45–08:00 · The cost of the gap** · [03:34:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12840s)

Portrait schedule · 07:45.000 Invader ATV

Scene focus · Outriders I, Invader ATV, Nightbringer

Panel · Screen the corner · Lesson 01

| In–out | Track | Caption |
| --- | --- | --- |
| 07:45.653–07:50.166 | Narrator | The ATV held the objective. The ground beyond the wall was still open. |
| 07:50.526–07:55.892 | Narrator | That gap cost John a Dreadnought, two Terminators, and a turn fighting on his own doorstep. |
| 07:56.252–07:58.956 | Narrator | Check the landing space before the bikes move. |

## Scene 39

**08:00–08:15 · Beyond support** · [03:34:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12840s)

Portrait schedule · 08:00.000 Nightbringer

Scene focus · Immortals II, Nightbringer

Panel · Keep contact · Lesson 02

| In–out | Track | Caption |
| --- | --- | --- |
| 08:00.830–08:06.077 | Narrator | Andrew got exactly what he wanted. Half the Blood Angels turned to face the Nightbringer. |
| 08:06.437–08:09.251 | Narrator | Now trace the distance back to his Immortals. |
| 08:09.611–08:12.927 | Narrator | Too far to punish the Angels. The shard died alone. |

## Scene 40

**08:15–08:30 · The second pack** · [03:32:00](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12720s)

Portrait schedule · 08:15.000 Outriders

Scene focus · Outriders II, Inceptors

Panel · Keep a reserve · Lesson 03

| In–out | Track | Caption |
| --- | --- | --- |
| 08:15.830–08:17.574 | Narrator | Remember the second pack? |
| 08:17.934–08:20.692 | Narrator | John kept them out of the slaughter in the centre. |
| 08:21.052–08:24.444 | Narrator | When he drew the Beacon, they still had the speed to reach the edge. |
| 08:24.804–08:27.456 | Narrator | Five points in a game decided by six. |

## Scene 41

**08:30–08:40 · BA Commander** · [03:33:40](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12820s)

| In–out | Track | Caption |
| --- | --- | --- |
| 08:30.830–08:33.025 | Narrator | Would you have let the Nightbringer in? |
| 08:33.385–08:34.974 | Narrator | Tell us in the comments. |
| 08:35.334–08:38.406 | Narrator | Subscribe to BA Commander for the next battle. |
