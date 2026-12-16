"""Dialogue, dice camera extracts and command calls, in Cut 04 seconds."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cut03.directions import comms as original

comms={**{k:v for k,v in original.items() if k!='@dynasty'},
 '@march':('Immortal','We march.','nec_immortal_action_move_ic_3',1.063),
 '@angels':('Dreadnought','Hear the voice of angels!','spm_dreadnoughtrdm_action_attack_ranged_1',2.569),
 '@slay':('Chaplain','Slay them!','spm_chaplainuniq_action_attack_melee_2',1.245),
 '@scythe':('Outrider','Scythe down the undying!','spm_outrider_action_attack_nec_infantry_2',2.146),
 '@armour':('Immortal','Their armour means nothing.','nec_immortal_action_attack_spm_hvyinfantry_2',1.974),
 '@xenos':('Outrider','Death to the xenos!','spm_outrider_action_attack_nec_infantry_1',1.472),
 '@abomination':('Terminator','The abomination shall be brought low!','spm_terminator_action_attack_voiddragon_2',2.380),
 '@forward':('Terminator','Forward!','spm_terminator_action_move_ic_2',.756),
 '@glory':('Chaplain','For the glory of the Imperium!','spm_chaplainuniq_action_attack_melee_1',2.285),
}
# Cut from the original table microphones and dice tray, no synthetic dice.
# Label, caption, source time, duration, overlay, result, result reveal time.
live={
 '@hits':('John','Six hits.',5789.78,4.8,'9 HAMMER ATTACKS','6 HITS',3.42),
 '@rise':('Andrew',"So it's two D3 for the Immortals. Gives them three… five guys back.",6877,5.35,'REANIMATION   /   2D3','5 RETURN',4.10),
 '@eight':('John','And it is… an eight. They love it.',7623.36,4.1,'HEROIC INTERVENTION','8 ROLLED',2.3),
 '@ones':('Table','Oh, four ones! There we go, come on! Five ups. Dead.',8021.70,7.65,'FOUR SAVES','FOUR ONES',2.22),
}
def spoken(line):
    if line not in comms and line not in live:return line
    name,words=(live.get(line) or comms[line])[:2]
    return f'[{name.upper()}]  {words}'

# Cut scene, speaker, title, effect or confirmed cost, original broadcast seconds.
decisions=[
 (120,'John','Rapid Ingress','TERMINATORS',3280),
 (172,'John','Sustained Hits','1 CP   /   THUNDERSTRIKE',4925),
 (197,'Andrew','Interrupt','2 CP   /   NIGHTBRINGER',5855),
 (221,'Andrew','Insane Bravery','1 CP   /   BATTLE-SHOCK',6806),
 (259,'John','Heroic Intervention','2 CP   /   GUARD',7606),
 (307,'Andrew','Overwatch','1 CP   /   IMMORTALS',8699),
 (319,'John','Sustained Hits','1 CP   /   THUNDERSTRIKE',8798),
 (331,'Andrew','Invulnerable save','1 CP   /   4+ SAVE',9096),
 (350,'John','Overwatch','INVADER ATV',9758),
 (406,'Andrew','Discard and redraw','1 CP   /   SECONDARY',11817)
]
calls=[(s+.20,s+(8.6 if s in [197,221,259,307,350,406] else 6.9),who,name,desc,s,src) for s,who,name,desc,src in decisions]
