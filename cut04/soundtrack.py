"""Retain the musical themes, with room for four live rolls and the reserve reveal."""
from story import film_time,slots,calls
from cut03.cues import events as previous, music as themes,air as ambience

music=[]
for i,(a,b,name,start,db,up,down) in enumerate(themes):
    begin,end=film_time(a),film_time(b)
    if i==4:end=103.45
    if i==5:begin=105.8
    if i==14:start=62
    if i==11:start=78
    if i==13:start=40
    if name=='spm_theme-gameplay_High':start=min(start,129-end+begin)
    music.append((begin,end,name,start,db,up,down))
air=[(film_time(a),film_time(b),name,at,db,up,down) for a,b,name,at,db,up,down in ambience]
def events(calls=calls):
    out=[]
    for t,name,level,pan,span in previous([]):
        if 99<t<107:continue
        if 175.5<t<179:continue
        if 239<t<242:continue
        if 275<t<286:continue
        out.append((film_time(t),name,level,pan,span))
    def put(t,name,level=-25,pan=0,span=0):
        out.append((t,'sfx_'+name+'_01',level,pan,span))
    def impact(t,kind,level,pan,span=0):
        put(t,'Impact_Explosion_'+kind,level,pan,span)
    for a,b,who,*rest in calls:
        put(a,'ui_popUp_'+('spm' if who=='John' else 'nec')+'_objective_enabled',-27,0,1.66)
    # The arrival. Lower the bed before the breach so the impact has space.
    put(101.74,'engine_voiddragon_single_loop',-30,.30,10.2)
    put(103.31,'abi_nec_voiddragon_reserve_start_single',-23,.23)
    put(106.69,'abi_nec_voiddragon_spear_impact',-21,.17,4.91)
    put(109.7,'destruction_generic_stone_large',-23,.27)
    put(111.28,'abi_nec_deathmark_teleportjump_recovery_single',-23,.46)
    impact(133.93,'Energy',-25,.25,2)
    impact(143.25,'RocketLarge',-21,.27)
    impact(143.53,'Artillery',-26,.32,2.7)
    # Short two-sided salvos, with a different impact at the destination.
    for at,pan in [(173.12,.24),(321.32,-.31)]:
        for j in range(3):
            put(at+j*.46,'wpn_daedalusmissile_shoot_single',-26,pan-.12)
            impact(at+j*.46+.38,'RocketSmall' if j<2 else 'RocketLarge',-26,pan+.08)
    impact(179.57,'EnergyOvercharged',-24,.31,3.70)
    for j in range(9):
        out.append((184.8+j*.27,'sfx_Impact_Melee_ClubStrong_on_NecMetal_'+str(j+1).zfill(2),-25 if j<8 else -21,(j%3-1)*.26,0))
    put(198.8,'abi_nec_voiddragon_spear_start_single',-27,.24,2.5)
    impact(204,'Energy',-26,.27)
    impact(254.64,'KrakGrenade',-23,.11)
    put(285.98,'Impact_Melee_ClubStrong_on_NecMetal',-23,.2)
    put(299.04,'death_nec_voiddragon_single',-21,.36)
    put(299.55,'destruction_generic_stone_large',-23,.3)
    impact(300.03,'Doomsdayblaster',-27,.20,4.20)
    for at in (312,367.47,375.03):
        for j in range(4):
            put(at+j*.36,'wpn_gaussreaper_many-shoot_single' if at>374 else 'wpn_gaussblaster_many-shoot_single',-26,.20-j*.12)
            put(at+j*.36+.19,'Impact_Ranged_GaussLarge_on_Ceramite',-30,j*.13-.35)
    put(356.6,'wpn_multimelta_shoot_single',-22,.42)
    put(358.05,'wpn_stormbolter_shoot_start',-25,.28)
    put(358.24,'wpn_stormbolter_shoot_mid',-26,.28,.58)
    put(358.64,'wpn_stormbolter_shoot_end',-26,.23)
    put(371.28,'destruction_generic_metal_large',-24,-.05)
    impact(377.65,'Energy',-23,.05)
    return sorted(out)
