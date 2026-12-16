"""Dawn of War 4 cue sheet. Times in seconds, gains in dB RMS before mix ducking."""
# Trim separate musical performances to the edit. Their durations and tempo maps differ.
# start, end, library clip, source in, level, fade in, fade out
music=[
 (0,11.45,'dowintronec',0,-21,.05,1.55),
 (9.30,41,'spm_theme-Main_DA',55,-20.8,1.45,1.5),
 (39.45,61.9,'nec_theme-Main',19.40,-21.3,.65,2.8),
 (58.8,84.5,'nec_theme-gameplay_Low',5,-24.2,2.8,3.4),
 (81.1,99.35,'spm_theme-gameplay_Low',24,-22.6,3.3,2.1),
 (97.15,125.4,'nec_theme-gameplay_Mid',15,-21.6,1.25,1.4),
 (123.8,150.8,'nec_theme-gameplay_High',26,-22.3,.6,1.45),
 (149.4,175.6,'spm_theme-gameplay_Mid',35,-21.3,1.2,1.6),
 (174.2,200.3,'spm_theme-gameplay_High',19,-22,.8,1.6),
 (198.75,226.75,'nec_theme-Main',43,-21.7,1,1.3),
 (225.15,243.1,'spm_theme-gameplay_High',61,-22.6,1.6,2.3),
 (242.3,250.4,'nec_theme-gameplay_Low',60,-24.2,1.4,1),
 (249.25,276.7,'spm_theme-gameplay_Mid',67,-21.9,1.2,2),
 (274.7,300.45,'nec_theme-gameplay_High',74,-22,.5,1),
 (299.15,314.5,'spm_theme-gameplay_High',99,-22,1,1.8),
 (312.4,337.4,'nec_theme-gameplay_Mid',81,-22.5,1.75,1.6),
 (335.5,350.75,'spm_theme-Main_DA',95,-21.5,1.7,1.4),
 (349.55,361.4,'spm_theme-Main_vic',0,-20.5,.34,2.5),
 (359,383,'nec_theme-gameplay_Low',98,-24.5,2,3),
 (380,405.4,'spm_theme-gameplay_Low',85,-23.4,2.6,1.8),
 (403.9,415,'spm_theme-Main_DA',180.5,-20.5,1,1.8),
]
air=[
 (0,103,'atmo_hiveCity_night_base',13,-34,.35,5),
 (58,130,'atmo_combat_light',13,-35,4,4),
 (99,193,'atmo_combat_medium',60,-33.5,3,6),
 (173,249,'atmo_combat_heavy',6,-35,5,8),
 (244,326,'atmo_combat_medium',1,-34,5,6),
 (302,359,'atmo_combat_light',90,-35,4,5),
 (352,415,'atmo_hiveCity_night_base',95,-34,5,3),
]
# These recordings are illustrative accents for a tabletop reconstruction.
# The in-game event names do not identify the precise model in the source footage.
sounds=dict(
    rift='abi_nec_monolith_teleportjump_move_single',ominous='abi_nec_monolith_teleportjump_anticipation_single',
    phase='strat_nec_util_translocation_seq1step0',materialise='strat_nec_util_translocation_seq1step1',
    rise='strat_nec_buff_efficiency_step0',descent='abi_nec_deathmark_teleportjump_recovery_single',
    launch='abi_spm_asintercessor_rocketjump_anticipation_many',
    land='abi_spm_asintercessor_rocketjump_recoveryDefault_many',
    march='walk_immortal_many_move_loop',boot='walk_terminator_many_charge_loop',
    weight='step_dreadnoughtrdm_single',idle='engine_dreadnoughtrdm_single_loop',
    rev='walk_outrider_many_start_single',ride='walk_outrider_many_move_loop',brake='walk_outrider_many_stop_single',
    boom='Impact_Explosion_EnergyOvercharged',blast='Impact_Explosion_Energy',
    debris='destruction_generic_metal_large',stone='destruction_generic_stone_large',
    machine='death_dreadnoughtrdm_single',shatter='death_nec_voiddragon_single',wreck='death_outrider_single',
    fall='death_immortal_single',hit='Impact_Melee_ClubStrong_on_NecMetal',
    clang='Impact_Melee_AxeStrong_on_Ceramite',steel='Impact_Melee_Sword_on_NecMetal',
    plasma='wpn_plasmagun_shoot_single',charge='wpn_plasmagun_charge_single',salvo='wpn_heavybolter_shoot_burst-A',
    gauss='wpn_gaussblaster_many-shoot_single',pierce='Impact_Ranged_GaussLarge_on_Ceramite',
    gold='ui_popUp_spm_objective_fulfilled',jade='ui_popUp_nec_objective_fulfilled',
    necron='ui_popUp_nec_objective_enabled',marine='ui_popUp_spm_objective_enabled',
    boost='strat_spm_buff_veterancy_step0',strike='strat_spm_debuff_globalcombat_step0',
)
def events(calls):
    out=[]
    def cue(t,name,db=-25,pan=0,variant=1,span=0):
        out.append((t,'sfx_'+sounds[name]+'_'+str(variant).zfill(2),db,pan,span))
    def ride(t,end,pan):
        cue(t,'rev',-24,pan)
        cue(t+.72,'ride',-27,pan*.5,1,end-t-.4)
        cue(end-.3,'brake',-26,pan)
    def swords(t,pan):
        for i,delta in enumerate([0,.25,.70,1.02,1.68]):
            cue(t+delta,'steel',-26+i%3,pan+.045*i,1+i)
        cue(t+1.85,'fall',-28,pan)
    def volley(t,pan):
        for i,delta in enumerate([0,.19,.42,.94,1.12,1.55]):
            cue(t+delta,'gauss',-27+(i%2)*2,pan,1+i)
            if i%2==0:cue(t+delta+.17,'pierce',-29,pan-.18)
    for a,b,who,name,cost,_,_ in calls:
        cue(a,'marine' if who=='John' else 'necron',-26,0,1,1.95)
    cue(.12,'ominous',-28);cue(7.23,'rift',-24,.24)
    cue(19.92,'steel',-21,-.27);cue(29.75,'rev',-22);cue(32.3,'ride',-28,.18,1,4.6)
    cue(39.92,'phase',-26,.18);cue(49.78,'ominous',-29);cue(57.25,'rift',-28,.17)
    cue(66.1,'idle',-34,.3,1,5.75)
    cue(76.4,'march',-25,-.12);cue(77.78,'march',-28,.15)
    ride(85.3,89,.45)
    for j in range(3):cue(88.5+j*.65,'weight',-26,.22,j+1)
    cue(95.3,'ominous',-25,.4);cue(101.27,'rift',-22,.38)
    cue(106.17,'stone',-22,.42);cue(107.62,'descent',-26,.37)
    cue(113.08,'materialise',-23,.28);cue(116.36,'boot',-26,.22)
    cue(125.02,'blast',-25,.31);cue(127,'clang',-23,.06);cue(130.8,'clang',-22,.14,2)
    cue(134.31,'machine',-21,.21);cue(134.79,'debris',-24,.24)
    cue(139.85,'hit',-21,.45);cue(140.64,'steel',-24,.34);cue(141.1,'fall',-25,.29)
    ride(152.7,157,.05);cue(158.34,'launch',-24,-.33);cue(161.74,'land',-25,-.4)
    cue(164.05,'salvo',-23,-.18);cue(167.5,'land',-24,.44);cue(168.67,'charge',-25,.43)
    for j in range(4):cue(169.2+j*.34,'plasma',-25,.36,j+1)
    cue(171.23,'blast',-24,.25);cue(173.36,'boot',-24,.21)
    for j,d in enumerate([0,.26,.55,1.01,1.30,1.56,1.92,2.35,2.84]):
        cue(175.63+d,'hit',-24 if j<8 else -20,.34-.07*(j%3),j+1)
    cue(182.76,'phase',-26,.31);cue(184.18,'clang',-23,.2,3);cue(185.7,'clang',-24,.33,4)
    swords(188.94,-.4);cue(197.25,'salvo',-29,.02)
    cue(200.79,'materialise',-23,.1);cue(206.74,'rise',-25,.06,1,5.5)
    cue(215.27,'march',-29,.09);volley(220.02,.15);cue(221.17,'wreck',-23,-.09)
    cue(229.6,'launch',-29,-.39);swords(231.97,-.38)
    cue(239.1,'hit',-25,.4,7);cue(240.5,'shatter',-21,.37);cue(241.11,'stone',-23,.31)
    cue(253,'salvo',-23,-.2);ride(254,257,-.35);cue(257.89,'blast',-25,-.38)
    swords(264.06,.08);cue(267.67,'hit',-24,.15,4)
    cue(280.63,'march',-27,.3);volley(284.21,.24);cue(285.1,'debris',-25,.04)
    cue(289.55,'materialise',-26,.4);swords(304,.03);cue(307.86,'wreck',-24,.1)
    volley(314.9,.08);cue(321.26,'march',-27,.23)
    cue(332.4,'launch',-25,-.45);ride(340.05,343,-.48);cue(345.59,'land',-21,.49)
    for t in (81.7,144,204.4,292,324.5,353.6):cue(t,'jade',-31,0,1,2.25)
    for t in (150.7,271,309,342,346,355.6):cue(t,'gold',-30,0,1,2.2)
    cue(362.04,'rev',-29,.24);cue(371.35,'rift',-28,.26)
    cue(389.78,'rev',-27,-.28);cue(402.78,'gold',-28,-.22);cue(405.02,'steel',-25)
    return sorted(out)
