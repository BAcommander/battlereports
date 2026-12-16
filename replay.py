import json,subprocess,sys,os,datetime
import art
from art import *
from battle import *
import imageio_ffmpeg as ff

fps=24
subs=json.load(open("work/subs.json"))
board=sk.Image.open("work/board.png")
cards=sk.Image.open("dawn-reference.png")
card_ids=[0,0,1,5,4,3,0,3,4,2,0,3,2,5,1,2,3,4,0,1,4,0,5,1,4,2]
def clamp(x):return min(1,max(x,0))
def ease(x):
    x=clamp(x)
    return x*x*(3-2*x)
def xy(x,y):return X+S*x,Y+S*y
def clock(t):return str(datetime.timedelta(seconds=int(t)))
def pos(k,t):
    pts=units[k][3]
    x,y=pts[0][1:]
    for (s,u,v),(e,b,d) in zip(pts,pts[1:]):
        if t<s:break
        dx,dy=b-u,d-v
        p=ease((t-e+min(e-s,3.4))/min(e-s,3.4))
        arc=.13*sin(pi*p)
        x,y=u+dx*p-dy*arc,v+dy*p+dx*arc
        if t<=e:break
    return xy(x,y)
def team(k):return R if k.isupper() else G
def active(k,t):
    name,shape,end,points=units[k]
    return ease((t-points[0][0]+.7)/.7)*ease((end+.3-t)/.4)
def sigil(shape,h):
    if shape=="shard":
        path([(0,-20),(13,0),(0,19),(-13,0)],h,1,3)
        dot(0,0,5,F)
    if shape=="line":
        for x in [-10,0,10]:
            line(x,-10+abs(x)*.4,x,11,h,1,4)
            gem(x,-11+abs(x)*.4,4,F)
    if shape=="bike":
        for y in [-11,1]:path([(-13,y),(0,y+9),(13,y)],F,1,4,False)
    if shape=="heavy":
        box(-11,-11,22,22,F,1,3)
        box(-5,-5,10,10,h)
    if shape=="jet":
        path([(-16,-10),(0,-3),(16,-10),(0,17)],F)
        path([(-10,-4),(10,-4),(0,7)],h)
    if shape=="core":
        dot(0,0,11,F,1,3)
        gem(0,0,6,h)
        for i in [-1,1]:line(0,i*8,0,i*17,h,1,3)
    if shape=="blade":
        for i in [-1,1]:line(-11,i*11,11,-i*11,F,1,4)
    if shape=="wing":
        for j in [-1,1]:
            for i in range(3):line(5*j,i*6-5,(17-3*i)*j,i*7-11,F,1,3.2)
        gem(0,1,6,F)
def token(k,t,focus):
    x,y=pos(k,t)
    h=team(k)
    alpha=active(k,t)
    if not alpha:return
    shape=units[k][1]
    c.save()
    c.translate(x,y)
    r=(1 if focus else .77)*alpha*(1.22 if shape=="shard" else 1)
    c.scale(r,r)
    glow(0,5,53,"000000",1)
    if focus:
        glow(0,0,70,h,.44)
        dial(0,0,36+1.5*sin(4*t),h,.81,t*.42,20)
    dot(0,3,29,"060609")
    if h==R:
        dot(0,0,27,"300e13")
        dot(0,0,26,R,1,2.5)
        dot(0,0,22,A,.6,1.3)
    else:
        pts=[(30*cos(j*pi/3),30*sin(j*pi/3)) for j in range(6)]
        path(pts,"082824")
        path(pts,G,1,2.5)
        path([(x*.84,y*.84) for x,y in pts],F,.5,1.2)
    glow(-5,-9,24,h,.4)
    sigil(shape,h)
    c.restore()
    age=t-units[k][3][0][0]
    if 0<age<1.6 and t>12:
        dot(x,y,30+55*age,h,1-age/1.6,2.5)
        glow(x,y,100,h,.5*(1-age/1.6))
def trail(k,t):
    x,y=pos(k,t)
    h=team(k)
    pts=[pos(k,t-i*.16) for i in range(39)]
    if math.dist(pts[-1],(x,y))<8:return
    for i,(u,v) in enumerate(pts[:-1]):
        a=1-i/38
        b,d=pts[i+1]
        line(u,v,b,d,h,a*.3,10)
        if i%2==0:line(u,v,b,d,F if t>=272 else h,a,3.4)
def label(k,t,rects,occupied):
    x,y=pos(k,t)
    name=units[k][0].upper()
    if k=="T" and t>=182:name="CHAPLAIN"
    w=font("bold",23).measureText(name)+28
    def intersects(a,b):
        return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
    opts=[]
    for i,(dx,dy) in enumerate([(0,59),(0,-59),(w/2+45,0),(-w/2-45,0),(40,82),(-40,82),(-35,-82),(35,-82),(0,113),(0,-113)]):
        u=max(X+w/2+9,min(1260-w/2,x+dx))
        v=max(Y+24,min(951,y+dy))
        rect=(u-w/2-3,v-20,u+w/2+3,v+20)
        cost=100*sum(intersects(rect,b) for b in rects)+10*sum(intersects(rect,b) for b in occupied)+i*.11
        opts.append((cost,u,v,rect))
    _,u,v,rect=min(opts)
    rects.append(rect)
    h=team(k)
    if math.dist((x,y),(u,v))>70:line(x,y,u,v,h,.82,2)
    box(u-w/2,v-17,w,34,"07090c",.96)
    box(u-w/2,v-17,w,34,h,.74,1.5)
    txt(name,u,v+8,23,F,"bold")
def flash(x,y,age,h):
    if 0<=age<1.6:
        f=1-age/1.6
        glow(x,y,155*f+25,h,f**2)
        glow(x,y,80*f,F,f**4)
        dot(x,y,25+100*math.sqrt(age),h,f*f,3)
        for i in range(48):
            angle=i*2.399
            l=(i%11+4)*12*age**.65
            px,py=cos(angle),sin(angle)
            line(x+l*px,y+l*py+age**2*39,x+(l+13*f)*px,y+(l+13*f)*py+age**2*39,F if i%3==0 else h,f*f,2.4)
def exchange(t):
    for at,k,l,duration in bursts:
        if at<=t<at+duration:
            a,b=pos(k,t)
            x,y=pos(l,t)
            h=team(k)
            u=(t-at)*3%1
            line(a,b,x,y,h,.23,5)
            line(a+(x-a)*max(0,u-.3),b+(y-b)*max(0,u-.3),a+(x-a)*u,b+(y-b)*u,F,.99,3)
            glow(x,y,83,h,u*u*.9)
            dot(x,y,22+26*u,h,1-u,3)
    for at,k in impacts:
        if at<=t<at+1.6:flash(*pos(k,at),t-at,"ff963d" if k.isupper() else G)
def plate(x,y,w,b,h=A):
    box(x-3,y-3,w+6,b+6,"040404",.82,7)
    box(x,y,w,b,"716959",1,5)
    box(x+3,y+3,w-6,b-6,"161411",1,2)
    line(x,y,x+w,y,"ebd9af",.79,1.6)
    line(x,y+b,x+w,y+b,"403a31",1,2)
    for u in (x,x+w):
        for v in (y,y+b):
            gem(u,v,10,"211d1a")
            gem(u,v,9,h,.85,2)
            dot(u,v,2.5,F)

def portraits(i,t,x,y):
    crops=[(149,345),(291,345),(431,345),(572,345),(712,345),(851,345),(222,501),(363,501),(503,501),(643,501),(783,501),(294,651),(434,651),(574,651),(714,651)]
    groups=[(1,7,9),(2,0,4),(6,11,13),(5,12,8),(0,3,4),(10,14,9)]
    for j in [0,2,1]:
        idx=groups[i%6][j]
        a,b=crops[idx]
        w=178 if j!=1 else 202
        u=x+(j-1)*170
        v=y+(12 if j!=1 else -3)+12*(1-ease(t*2-j*.2))
        c.drawImageRect(cards,sk.Rect.MakeXYWH(a+1,b+2,125,138),sk.Rect.MakeXYWH(u-w/2,v-w*.55,w,w*1.1),sk.SamplingOptions(sk.FilterMode.kLinear))
        plate(u-w/2,v-w*.55,w,w*1.1)
def panel(i,t,row):
    start=row["sec"]
    age=t-start
    r=row["round"]
    h=G if row["side"]=="green" else R
    x=1597
    txt("BA COMMANDER",X,36,24,F,"serif",1,-1,490,3)
    txt("LAYOUT C    /    OVERHEAD REPLAY",656,35,21,A,"mono",1,0,580,2)
    txt("STREAM  "+clock(row["stream"]),1269,36,23,F,"mono",1,1)
    txt("DEPLOYMENT" if not r else "BATTLE ROUND   "+"I II III IV V".split()[r-1],x,66,35,F,"serif",1,0,520,2)
    for j in range(5):
        xj=x+(j-2)*103
        line(xj-45,96,xj+45,96,A,1 if r>j else .28,3)
        gem(xj,96,7,A if r>j else "675644")
    at,red,green=next(a for a in reversed(scores) if a[0]<=t)
    for j,(name,player,v,color) in enumerate([("BLOOD ANGELS","JOHN",red,R),("NECRONS","ANDREW",green,G)]):
        y=129+j*106
        box(1328,y,538,88,"0a0a0c",.83)
        glow(1390,y+43,130,color,.15)
        box(1328,y,538,88,"8f8067",.8,1.7)
        box(1329,y,5,88,color)
        seal(1392,y+43,33,color,t*.1,j==0)
        txt(name,1451,y+39,28,F,"serif",1,-1,285)
        txt(player,1451,y+69,20,color,"bold",1,-1,255,3)
        txt(str(v),1848,y+67,64,color,"serif",1,1)
    if h==R:portraits(card_ids[i],age,x,475)
    else:
        glow(x,478,214,"20886b",.28)
        dial(x,478,120,G,.62,t*.21)
        for j in [-1,1]:
            for k in range(4):
                u=x+j*(146+24*k)
                line(u,459-k*7,u,497+k*7,G,.56,2)
                gem(u,478,5,G,.9)
        seal(x,478,90,G,-t*.38,False)
    fade=ease(age/.45)
    txt(row["heading"].upper(),x,666+10*(1-fade),43,F,"serif",fade,0,554)
    line(1340,700,1854,700,A,.58,1.4)
    gem(x,700,8,A)
    txt(row["stat"].replace("″"," in").replace("−","-"),x,788,81,h,"title",fade,0,524)
    txt(row["detail"],x,836,24,F,"bold",fade,0,520,1)
    txt("PROJECTED MOVES" if t>=272 else "APPROXIMATE ROUTES",x,920,22,A,"bold",1,0,528,2)
    txt("BEACON   /   OUTFLANK" if t>=272 else "KEY UNITS SHOWN",x,955,19,"b7b3a8","mono",1,0,520,2)
def field(i,t):
    c.save()
    c.clipRect(sk.Rect.MakeXYWH(X,Y,466*S,350*S))
    if t<46:
        for j,h in enumerate([R,G]):
            pts=[(0,0),(466,0),(466,112),(233,112),(233,64),(0,64)]
            if j:pts=[(466-x,350-y) for x,y in pts]
            points=[xy(*p) for p in pts]
            path(points,h,.12*ease((46-t)/3))
            path(points,h,.65*ease((46-t)/3),2)
    for j,p in enumerate(objectives):
        x,y=xy(*p)
        dot(x,y,36,D,.65)
        dot(x,y,36,A,.9,2)
        dot(x,y,28,A,.53,1.5)
        gem(x,y,18,A,.96,2)
        gem(x,y,8,A,.93)
        if (j==3 and 36<t<45) or (j==0 and 54<t<70) or (j==2 and 249<t<261):
            dial(x,y,52+5*sin(t*3),F,.88,t*.3,24)
    keys=[k for k in units if active(k,t)]
    marked=[k for k in focus[i] if k in keys]
    if 53<t<62:
        x,y=xy(431,53)
        dial(x,y,65,R,1,t*.4,36)
    if 272<=t:
        for k in [26,439]:
            x,y=xy(k,260)
            line(x,Y,x,Y+350*S,A,.64,3)
            for j in range(5):gem(x,785+j*30+(t*38)%30,7,F)
    for k in keys:trail(k,t)
    for k in keys:token(k,t,k in marked)
    exchange(t)
    rects=[]
    occ=[(x-27,y-27,x+27,y+27) for x,y in [pos(k,t) for k in keys]]
    for k in marked:label(k,t,rects,occ)
    c.restore()
def titles(t):
    intro=t<11
    age=t if intro else t-283
    box(0,0,W,H,"090808",.69)
    glow(380,525,770,"821110",.49)
    glow(1540,525,770,"0b5747",.44)
    if intro:
        dial(960,485,436,A,.38,.045*t,120)
        dial(960,485,404,A,.38,-.04*t)
        seal(960,302,125,R,t*.12)
        txt("BA COMMANDER    /    BATTLE REPORT",960,124,30,A,"bold",1,0,1400,6)
        box(0,455,W,273,D,.87)
        for y in [455,728]:line(0,y,W,y,A,.85,2)
        txt("THE EMPTY CORNER",960,602,113+age*1.2,F,"serif",ease(age*1.6),0,1660,5)
        txt("BLOOD ANGELS    /    NECRONS",960,684,43,A,"serif",ease(age-.4),0,1600,7)
        txt("ANGELIC INHERITORS     /     CRYPTEK CONCLAVE",960,828,29,F,"mono",ease(age-1),0,1530,3)
    else:
        box(225,76,1470,864,"090b0b",.91)
        plate(225,76,1470,864)
        txt("FINAL SCORE    /    VICTORY POINTS",960,155,27,A,"bold",1,0,1350,5)
        for j,(name,h,score) in enumerate([("BLOOD ANGELS",R,"95"),("NECRONS",G,"89" if t>=284 else "85")]):
            x=590+740*j
            seal(x,275,80,h,t*.15,j==0)
            txt(name,x,433,48,F,"serif")
            txt(score,x,600,163,h,"serif")
        txt("VS",960,508,42,A,"title")
        line(329,644,1591,644,A,.58,2)
        for j,(b,n) in enumerate([(10,13),(29,34),(58,56),(79,71),(95,89)]):
            x=506+j*227
            fade=ease((age-1-j*.35)*2)
            txt("ROUND "+str(j+1),x,714,24,A,"mono",fade)
            txt(str(b)+" / "+str(n),x,770,36,F,"serif",fade)
        txt("BLOOD ANGELS VICTORY",960,878,54,F,"serif",ease(age-3.2),0,1280,5)
        txt("STREAM   3:33:40",960,918,22,A,"mono")
def frame(t):
    global c
    s=surface()
    c=art.c
    c.drawImage(board,0,0)
    i=next(i for i,r in enumerate(scenes) if r["end"]>t)
    row=scenes[i]
    if i in (0,len(scenes)-1):titles(t)
    else:
        field(i,t)
        panel(i,t,row)
    for j in range(105):
        y=H-((j*167+t*(9+j%39))%H)
        x=(j*381.72+19*sin(j+t*.64))%W
        a=.27+.23*sin(j*7+t*2)
        if x>1280 or i in (0,25) or j%3==1:
            glow(x,y,7,"fa7527",a*.61)
            dot(x,y,1.7,"ffbc64",a)
    box(0,996,W,84,"060708",.97)
    for a,b,caption in subs:
        if a<=t<b:
            txt(caption,960,1048,36,"fff7e6","sans",1,0,1790)
            break
    box(0,H-5,W*t/300,5,A)
    if i>0 and t-row["sec"]<.55:box(0,0,W,H,"f4d8a1",.18*(1-(t-row["sec"])/.55)**3)
    if t<.65 or t>298:box(0,0,W,H,"000000",1-ease(min(t/.65,(300-t)/2)))
    return s.makeImageSnapshot()
def segment(i):
    row=scenes[i]
    args=[ff.get_ffmpeg_exe(),"-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s","1920x1080","-framerate",str(fps),"-i","pipe:0","-c:v","libx264","-threads","3","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",f"work/scene{i:02}.mp4"]
    proc=subprocess.Popen(args,stdin=subprocess.PIPE)
    for j in range(row["sec"]*fps,row["end"]*fps):
        proc.stdin.write(frame(j/fps).tobytes())
    proc.stdin.close()
    if proc.wait():raise RuntimeError(i)
    print("Rendered",i,flush=True)
def assemble():
    Path("work/list.txt").write_text("".join(f"file scene{i:02}.mp4\n" for i in range(len(scenes))))
    Path("work/chapters.txt").write_text(";FFMETADATA1\n"+"".join(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={row['sec']*1000}\nEND={row['end']*1000}\ntitle={row['heading']}\n" for row in scenes),encoding="utf8")
    subprocess.run([ff.get_ffmpeg_exe(),"-v","error","-y","-f","concat","-safe","0","-i","work/list.txt","-i","work/mix.wav","-i","work/chapters.txt","-map","0:v","-map","1:a","-map_chapters","2","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","review/Replay.mp4"],check=True)
if __name__=="__main__":
    if sys.argv[1:2]==["render"]:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(8) as pool:
            list(pool.map(segment,map(int,sys.argv[2:]) if sys.argv[2:] else range(len(scenes))))
        assemble()
    else:
        for sec in sys.argv[1:]:
            frame(float(sec)).save("work/test"+sec+".jpg",sk.kJPEG,93)
