/* Reusable 16:9 cover layout. The model layers come directly from the film. */
const { chromium } = require('playwright')
const path = require('node:path')
const fs = require('node:fs')
const root = path.resolve(__dirname, '../..')
const work = path.join(root,'work','cut28')
const url = f => 'data:image/png;base64,'+fs.readFileSync(path.resolve(root,f)).toString('base64')

async function main(){
  const browser = await chromium.launch({channel:'chrome', headless:true})
  try {
    const page = await browser.newPage({viewport:{width:1280,height:720}})
    await page.setContent('<!doctype html><title>BA Commander cover proof</title>')
    for (const mode of ['duel','dice']){
      const file = mode==='duel' ? 'Miniatures' : 'Dice'
      const result=await page.evaluate(async ({mode,assets})=>{
        const pics = {}
        for (const [k,src] of Object.entries(assets)) {
          const im=new Image(); im.src=src; await im.decode(); pics[k]=im
        }
        const canvas=document.createElement('canvas')
        const ctx=canvas.getContext('2d',{alpha:false})
        canvas.width=3840; canvas.height=2160; ctx.scale(3,3)
        ctx.imageSmoothingQuality='high'
        const {PI,sin,cos}=Math
        function radial(x,y,r,stops){
          const s=ctx.createRadialGradient(x,y,0,x,y,r)
          for (const [v,c] of stops)s.addColorStop(v,c)
          ctx.fillStyle=s;ctx.fillRect(x-r,y-r,r*2,r*2)
        }
        function vertical(y,h,stops){
          const s=ctx.createLinearGradient(0,y,0,y+h)
          for (const [v,c] of stops)s.addColorStop(v,c)
          return s
        }
        function circle(x,y,r,colour,w=0,a=0,b=2*PI){
          ctx.beginPath();ctx.arc(x,y,r,a,b)
          if(w){ctx.lineWidth=w;ctx.strokeStyle=colour;ctx.stroke()}
          else {ctx.fillStyle=colour;ctx.fill()}
        }
        function line(x,y,u,v,c,w){
          ctx.beginPath();ctx.strokeStyle=c;ctx.lineWidth=w;ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.stroke()
        }
        function poly(points,fill){
          ctx.beginPath();for(const [x,y] of points) ctx.lineTo(x,y);ctx.closePath();ctx.fillStyle=fill;ctx.fill()
        }
        function lettering(str,x,y,w,h,fill,outline=0,font='Impact'){
          ctx.save();ctx.translate(x,y)
          ctx.font='240px "'+font+'"';ctx.textAlign='center'
          const b=ctx.measureText(str),sy=h/(b.actualBoundingBoxAscent+b.actualBoundingBoxDescent)
          ctx.scale(w/(b.actualBoundingBoxLeft+b.actualBoundingBoxRight),sy)
          const px=(b.actualBoundingBoxLeft-b.actualBoundingBoxRight)*.5
          if(outline){ctx.lineJoin='round';ctx.lineWidth=outline/sy;ctx.strokeStyle='#0a0806';ctx.strokeText(str,px,b.actualBoundingBoxAscent)}
          if(Array.isArray(fill))fill=vertical(0,h/sy,fill)
          ctx.fillStyle=fill;ctx.fillText(str,px,b.actualBoundingBoxAscent)
          ctx.restore()
        }
        function photo(k,x,y,fx,fy,sz,tilt,halo){
          ctx.save();ctx.translate(x,y);ctx.rotate(tilt)
          ctx.shadowColor=halo;ctx.shadowBlur=60
          const im=pics[k]
          ctx.drawImage(im,-fx*sz,-fy*sz,im.width*sz,im.height*sz)
          ctx.restore()
        }
        let seed=289
        const rand=()=> ((seed=(1664525*seed+1013904223)>>>0)/4294967296)
        ctx.drawImage(pics.skyline,0,0,1280,720)
        if(mode==='duel'){
          ctx.drawImage(pics.skyline,0,0,1280,720,0,-192,1280,785)
          radial(196,262,366,[[0,'#ffbe56'],[.5,'#ff320194'],[1,'#ff160000']])
          radial(1105,255,363,[[0,'#ddff68'],[.52,'#56e60288'],[1,'#33cb0000']])
          photo('guard',208,316,258,444,3.04,.115,'#ff6500')
          photo('warden',1069,281,891,314,1.48,-.145,'#a6ff04')
          ctx.fillStyle=vertical(348,385,[[0,'#00000000'],[.43,'#05020045'],[.88,'#040102e6'],[1,'#000']])
          ctx.fillRect(0,348,1280,385)
        }
        radial(640,305,433,[[0,'#000'],[.54,'#030405fd'],[.72,'#030303d9'],[.87,'#0006'],[1,'#0000']])
        const cx=640,cy=302
        circle(cx,cy,286,'#050807bb')
        circle(cx,cy,292,'#0906019a',12)
        circle(cx,cy,292,'#c89648',2)
        circle(cx,cy,281,'#e5b45988',2)
        for(let j=0;j<100;j++){
          const r=2*PI*j/100-PI/2, l=j%5===0?27:12
          const col=j<17?'#ffc23b':j%5===0?'#f9d28f':'#9e7e4a'
          line(cx+cos(r)*278,cy+sin(r)*278,cx+cos(r)*(278-l),cy+sin(r)*(278-l),col,j%5===0?5:2)
        }
        circle(cx,cy,292,'#ffcb45',9,-PI/2,-PI/6)
        for (const x of [342,938])poly([[x-14,302],[x,288],[x+14,302],[x,316]],'#fce5ac')
        for(let i=0;i<(mode==='dice'?56:225);i++){
          const left=rand()<.5,x=left?rand()*420:1280-rand()*420,y=rand()*720
          if(y>130&&y<362 && Math.abs(x-(left?196:1084))<136)continue
          const v=rand()**3*3+.45
          ctx.save();ctx.shadowColor=left?'#ff4400':'#75ff38';ctx.shadowBlur=4*v
          ctx.globalAlpha=.3+rand()*.7
          line(x,y,x+(left?1:-1)*v,y-v*2,left?'#ffd377':'#c1ff77',v*.59)
          ctx.restore()
        }
        const silver=[[0,'#ffffff'],[.45,'#fffdf1'],[1,'#d5cbbc']]
        const gold=[[0,'#ffeb7a'],[.48,'#ffc52c'],[1,'#eb8305']]
        lettering('40K',640,60,451,185,silver,19)
        line(435,284,582,284,'#fac34f',5);line(697,284,845,284,'#fac34f',5)
        lettering('IN',640,261,69,48,'#fff7d6',6)
        lettering('10',634,324,340,245,gold,19)
        ctx.fillStyle=vertical(569,151,[[0,'#03010100'],[.53,'#070502ee'],[1,'#000']])
        ctx.fillRect(0,569,1280,151)
        lettering('BLOOD ANGELS',391,621,474,66,'#fff5e3',8)
        lettering('VS',686,628,62,53,'#ffc34c',7)
        lettering('NECRONS',900,621,313,66,'#fff5e3',8)
        const mini=document.createElement('canvas')
        mini.width=480;mini.height=270
        const small=mini.getContext('2d');small.imageSmoothingQuality='high';small.drawImage(canvas,0,0,480,270)
        return [canvas.toDataURL('image/jpeg',.94),mini.toDataURL('image/jpeg',.95)]
      },{mode,assets:{skyline:url(mode==='duel'?'cut28/launch/skyline.png':'cut28/launch/dice-bg.png'),...mode==='duel'?
        {guard:url('work/cut04/plates/guard.png'),warden:url('work/cut28/warden.png')}:{}}})
      for (let i=0;i<2;i++) {
        const dest=path.join(i?work:__dirname,file+(i?'-small':'')+'.jpg')
        fs.writeFileSync(dest,Buffer.from(result[i].split(',')[1],'base64'))
        console.log(dest,fs.statSync(dest).size)
      }
    }
  } finally {await browser.close()}
}
main().catch(err=>{console.error(err);process.exitCode=1})
