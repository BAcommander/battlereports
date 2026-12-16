"""Voice and event guidance. Times are seconds in the 415-second edit."""
# Role, caption, source name in John's existing sound library, slot in seconds
comms = {
    '@ride':('Outrider','The Angels of Death ride to war!','spm_outrider_notify_spawn_2',2.41),
    '@wake':('Immortal','Your Immortals awake.','nec_immortal_notify_spawn_2',1.82),
    '@speed':('Outrider','Full speed!','spm_outrider_action_move_ic_4',1.06),
    '@arrival':('Terminator','We are death, come among you.','spm_terminator_notify_spawn_1',2.04),
    '@under':('Dreadnought','Under melee assault!','spm_dreadnoughtrdm_notify_attacked_melee_1',1.56),
    '@blows':('Chaplain','Emperor, guide my blows!','spm_chaplainuniq_action_attack_melee_3',2.24),
    '@charge':('Terminator','Charge!','spm_terminator_action_attack_melee_3',1.03),
    '@dynasty':('Immortal','For our dynasty!','nec_immortal_action_capture_generic_2',1.60),
    '@dust':('Immortal','They shall be dust.','nec_immortal_action_attack_ranged_4',1.56),
    '@fire':('Immortal','We fire.','nec_immortal_action_attack_ranged_1',.97),
    '@lock':('Outrider','Objective locked.','spm_outrider_action_capture_generic_1',1.31)
}
def spoken(line):
    if line not in comms:return line
    role,caption,_,_=comms[line]
    return f'[{role.upper()}]  {caption}'
# show start, end, player, tactical call, evidenced spend, script trigger line
calls=[
 (111.15,116.8,'John','Rapid Ingress',None,111,0),
 (163.12,167.6,'John','Thunderstrike','1 CP',163,0),
 (181.1,187.6,'Andrew','Counteroffensive',None,176,2),
 (226.1,233.6,'John','Heroic Intervention','2 CP',226,0),
]
