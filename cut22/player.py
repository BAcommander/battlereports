"""Preserve source links and existing notes. The new score has its own audition button."""
from session import *
from zipfile import ZipFile
import re,shutil
old=repo/'cut21/review'
package=root22/(name22+'-Review.zip')

def prepare():
    for name in ['review-data.js','Poster.jpg','Portraits.png']:
        shutil.copyfile(old/name,out22/name)
    credits=(old/'Credits.txt').read_text('utf8')
    credits=credits[:credits.index('Music by')].replace('CUT 21','CUT 22')+"""The Sixth Point
Original music for BA Commander. Film arrangement for Cut 22.
Orchestral notes from Versilian Studios VSCO 2 Community Edition, CC0.
https://versilian-studios.com/vsco-community/
The wordless chorus and electronic voices are synthesized.
No commercial game soundtrack was used as a music track.

"""+credits[credits.index('Casualty vocals'):credits.index('This review reuses')]+"""The 19 legacy radio performances were isolated from previous same-game edits with UVR Vocal FT.
The original calls may retain traces of prior ambience. Three other calls are generated performances.
The unit radio and miniature photographs need a separate rights check before public release.
See Photo sources in the review. Dice and table exchanges are from the original stream.
Positions and deployment boundaries are estimated. The last moves reflect the players’ projected finish.
"""
    (out22/'Credits.txt').write_text(credits,encoding='utf8')
    plan=(repo/'cut21/PLAN.md').read_text('utf8').replace('Cut 21 ·','Cut 22 ·',1).replace('../cut20/PLAN.md','../cut21/PLAN.md')
    (root22/'PLAN.md').write_text(plan,encoding='utf8')
    page=re.sub(r'([Cc]ut[ -]?)21',r'\g<1>22',(old/'Review.html').read_text('utf8'))
    page=page.replace('Compare 20 and 21','60-second highlights')
    page=page.replace('<small>Voice</small>','<small>Listen</small>')
    page=page.replace('Male</button><select','Male</button><button id="solo" aria-pressed="false">Score only</button><select')
    page=page.replace('</audio>','</audio>\n<audio id="music" preload="metadata" src="The-Sixth-Point.mp3"></audio>',1)
    page=page.replace("const other=el('alternate')","let other=el('alternate')")
    page=page.replace("function choose(alt){","""function choose(alt,solo=false){
 other.pause()
 other=el(solo?'music':'alternate')
 el('solo').setAttribute('aria-pressed',String(solo))""")
    page=page.replace("el('male').setAttribute('aria-pressed',String(alt))","el('male').setAttribute('aria-pressed',String(alt&&!solo))")
    page=page.replace("el('male').onclick=()=>choose(true)","el('male').onclick=()=>choose(true);el('solo').onclick=()=>choose(true,true)")
    page=page.replace('Keep Male-narration.m4a beside the player.','Keep the music and narration files beside the player.')
    page=page.replace("time(s.stream)+']  — '","time(s.stream)+']  ['+(external?(other.id==='music'?'Score only':'Male'):'Female')+']  — '")
    page=re.sub(r'Edited music by Kevin MacLeod.*?See <a', 'Original score · <a href="The-Sixth-Point.mp3">The Sixth Point</a> · See <a',page)
    assert not re.search('MacLeod|cut21|[Cc]ut 21',page) and 'score only' in page.lower()
    (out22/'Review.html').write_text(page,encoding='utf8')
    return page

def pack(page):
    page=page.replace('<source src="'+name22+'.mp4" type="video/mp4">','')
    page=page.replace("v.querySelectorAll('source')[1]","v.querySelector('source')")
    page=page.replace('../../cut04/photos.json','photos.json').replace('../../references/','')
    with ZipFile(package,'w') as archive:
        archive.writestr('Review.html',page)
        archive.write(repo/'cut04/photos.json','photos.json')
        for name in ['blood.txt','necrons.txt']:archive.write(repo/'references'/name,name)
        for name in ['review-data.js','Poster.jpg',name22+'.srt','Review-720p.mp4','Male-narration.m4a','Portraits.png','Credits.txt','Highlights.mp4','The-Sixth-Point.mp3']:
            archive.write(out22/name,name)
    with ZipFile(package) as z:
        assert z.testzip() is None
        links=set(re.findall(r'(?:href|src|poster)="([^"]+)"',page))
        links.update(re.findall(r"url\('([^']+)'\)",page))
        assert links==set(z.namelist())-{'Review.html'},links.symmetric_difference(set(z.namelist()))
        z.extractall(w22/'portable')
        print(package,len(z.namelist()),'verified')

if __name__=='__main__':
    page=prepare()
    if '--pack' in sys.argv:pack(page)
