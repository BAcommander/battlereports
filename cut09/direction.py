"""Scoring and editorial overrides shared by the three passes."""
import details,accents
from cut06.render import *
from timeline import *
# The old artwork is kept in its own module. Resolve inherited inserts in Cut 08.
details.work=v8.work
details.root=v8.root
camera=details.camera
combat=details.combat
dice_camera=details.dice_camera
control=details.control
def focus(t,row):
    if 331<=t<333.05:row=dict(row,focus=['s'])
    if 333.05<=t<335.9:row=dict(row,focus=['m'])
    return row
def panel(t,row):
    if 381<=t<385.54:row=dict(row,stat='In play',heading='Two secondaries')
    if 146<=t<156:row=dict(row,stat='In play')
    if 418<=t<430:row=dict(row,stat='In play')
    if 319<=t<330.5:row=dict(row,stat='In play')
    if 442<=t<451.9:row=dict(row,stat='In play')
    if 259<=t<266:row=dict(row,stat='In play')
    if 277<=t<288.58:row=dict(row,stat='In play')
    if 331<=t<333:row=dict(row,detail='Left flank',stat='Land Speeder')
    accents.panel(t,row)
    if version>=10 and 60<=t<455:visuals.radio(t)

def toast(t):
    if 280<=t<282.56:
        accents.old_toast(t)
        return
    details.toast(t)
    if 270.2<=t<273.5:
        accents.strip('MOVEMENT CAP','6 INCHES',ease(min((t-270.2)/.24,(273.5-t)/.3)),R)
if version>=10:
    import visuals
    camera=visuals.camera
    combat=visuals.combat
    dice_camera=visuals.dice_camera
    control=visuals.control
    toast=visuals.toast
    focus=visuals.focus
