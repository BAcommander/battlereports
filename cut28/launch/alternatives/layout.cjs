/* Reusable 16:9 cover layout. The model layers come directly from the film. */
const { chromium } = require('playwright')
const path = require('node:path')
const fs = require('node:fs')
const root = path.resolve(__dirname, '../../..')
const work = path.join(root,'work','cut28')
const url = f => 'data:image/png;base64,'+fs.readFileSync(path.resolve(root,f)).toString('base64')

async function main(){
  const browser = await chromium.launch({channel:'chrome', headless:true})
  try {
    const page = await browser.newPage({viewport:{width:1280,height:720}})
    await page.setContent('<!doctype html><title>BA Commander cover proof</title>')
    for (const mode of ['Breach','Undying','Score']){
      const file = mode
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
          ctx.shadowColor=halo;ctx.shadowBlur=96
          const im=pics[k]
          ctx.drawImage(im,-fx*sz,-fy*sz,im.width*sz,im.height*sz)
          ctx.restore()
        }
        let seed=289
        const rand=()=> ((seed=(1664525*seed+1013904223)>>>0)/4294967296)
        const cream=[[0,'#fff'],[.57,'#fffffa'],[1,'#ece4d7']]
        const gold=[[0,'#fff569'],[.51,'#ffdf00'],[1,'#ffa907']]
        const statBold="Impact"
        const field=(y,h,stops)=>{ctx.fillStyle=vertical(y,h,stops);ctx.fillRect(0,y,1280,h)}
        function plume(x,y,r,left){
          const a=left?'#ffaa28':'#aaff37', b=left?'#ff1b00':'#00ed78'
          radial(x,y,r,[[0,a],[.47,b+'d1'],[.75,b+'76'],[1,b+'00']])
        }
        function sparks(n,greenSide){
          ctx.save()
          for(let i=0;i<n;i++){
            const x=rand()*1280,y=rand()*720,a=rand()**5*3+.6
            const g=(x<600)===greenSide
            ctx.globalAlpha=.25+rand()*.66
            ctx.shadowBlur=7*a;ctx.shadowColor=g?'#5cff66':'#ff4b00'
            line(x,y,x+(g?1:-1)*a,y-2*a,g?'#cbff9b':'#ffdc60',a*.55)
          }
          ctx.restore()
        }
        function word(str,x,y,w,h,fill,r=0,stroke=18){
          ctx.save();ctx.translate(x,y);ctx.rotate(r*Math.PI/180)
          ctx.shadowColor='#000';ctx.shadowBlur=24;ctx.shadowOffsetY=16
          lettering(str,0,0,w,h,'#020206',stroke,statBold)
          ctx.shadowBlur=ctx.shadowOffsetY=0;ctx.shadowColor='#0000'
          lettering(str,0,0,w,h,fill,0,statBold)
          ctx.restore()
        }
        function brand(x,y){
          ctx.save();ctx.translate(x,y);ctx.transform(1,0,-.14,1,0,0)
          ctx.fillStyle='#030505';ctx.fillRect(0,0,231,60)
          ctx.fillStyle='#ffcd13';ctx.fillRect(0,0,7,60)
          lettering('40K IN',87,11,119,38,cream)
          lettering('10',183,11,53,38,gold)
          ctx.restore()
        }
        function darkBottom(start){
          field(start,720-start,[[0,'#01020400'],[.6,'#030307a5'],[1,'#000207e0']])
        }
        function arrow(){
          ctx.save();ctx.translate(0,0);ctx.shadowColor='#000';ctx.shadowBlur=32;ctx.shadowOffsetY=13
          const p=new Path2D('M 526 170 Q 745 -4 980 140 L 1005 99 L 1049 229 L 888 232 L 929 191 Q 795 54 526 170Z')
          ctx.lineWidth=18;ctx.lineJoin='round';ctx.strokeStyle='#130e08';ctx.stroke(p)
          ctx.shadowColor='#0000';ctx.fillStyle=vertical(80,160,gold);ctx.fill(p)
          ctx.restore()
        }
        if(mode==='Breach'){
          ctx.save();ctx.translate(1280,0);ctx.scale(-1,1)
          ctx.drawImage(pics.skyline,0,-125,1280,845);ctx.restore()
          // The actual landing lane at 01:37.208, before the shard appears.
          ctx.save()
          const board=document.createElement('canvas');board.width=1920;board.height=1080
          const b=board.getContext('2d')
          b.scale(1.5,1.5)
          b.translate(1090,285);b.rotate(.109)
          const z=.56
          b.drawImage(pics.zone,-1075*z,-392*z,1212*z,938*z)
          // Fade the screen edges into the background but keep the unit positions.
          b.globalCompositeOperation='destination-in'
          let v=b.createLinearGradient(0,-392*z,0,546*z)
          v.addColorStop(0,'transparent');v.addColorStop(.3,'black');v.addColorStop(.74,'black');v.addColorStop(1,'transparent')
          b.fillStyle=v;b.fillRect(-820,-400,1150,1200)
          v=b.createLinearGradient(0,0,137*z,0)
          v.addColorStop(0,'black');v.addColorStop(1,'transparent');b.fillStyle=v;b.fillRect(-820,-400,1150,1200)
          b.globalCompositeOperation='destination-in'
          const fade=b.createLinearGradient(-601,0,-535,0)
          fade.addColorStop(0,'transparent');fade.addColorStop(1,'black')
          b.fillStyle=fade;b.fillRect(-1350,-800,1920,1750)
          ctx.drawImage(board,0,0,1280,720)
          ctx.restore()
          // Enlarge the actual board markers in place.
          ctx.save();ctx.translate(1090,285);ctx.rotate(.109)
          function disc(u,v,r,sz){
            const x=(u-1075)*z, y=(v-392)*z
            ctx.save();ctx.shadowColor='#0b0202';ctx.shadowBlur=35
            circle(x,y,sz+12,'#0a0000')
            ctx.shadowBlur=0;circle(x,y,sz+6,'#ff3726')
            circle(x,y,sz,'#070304');ctx.clip()
            ctx.drawImage(pics.zone,u-r,v-r,2*r,2*r,x-sz,y-sz,2*sz,2*sz)
            ctx.restore()
          }
          disc(284,663,71,61);disc(493,677,53,49)
          ctx.restore()
          radial(1090,285,215,[[0,'#eefffb'],[.09,'#a6fff4'],[.24,'#4fffa2ac'],[.5,'#12ff8644'],[1,'#00ff9900']])
          // Continue the green arrival flash into the point of interest.
          ctx.save()
          ctx.shadowColor='#69ffbd';ctx.shadowBlur=24
          for(let j=0;j<15;j++){
            ctx.beginPath();ctx.moveTo(1090,285)
            const t=j*2*PI/15
            for(let i=0;i<7;i++){
              const a=t+(rand()-.5)*.36, r=18+i*13
              ctx.lineTo(1090+r*cos(a),285+r*sin(a))
            }
            ctx.lineWidth=2.9;ctx.strokeStyle='rgba(173,255,225,.84)';ctx.stroke()
          }
          ctx.restore()
          plume(187,304,378,false)
          ctx.save();ctx.translate(1090,285);ctx.rotate(.12)
          ctx.lineWidth=17;ctx.strokeStyle='#ff2526';ctx.shadowBlur=25;ctx.shadowColor='#320000'
          ctx.beginPath()
          ctx.ellipse(0,0,115,110,0,-1.39,5.50)
          ctx.stroke();ctx.restore()
          sparks(130,true)
          photo('night',240,264,378,350,3.21,-.155,'#19ff89')
          darkBottom(465)
          ctx.save();ctx.translate(0,-32);arrow();ctx.restore()
          word('TURN',323,497,499,174,cream,-3,24)
          word('2?!',768,464,318,204,gold,-3,23)
          brand(1018,22)
        }
        if(mode==='Undying'){
          ctx.drawImage(pics.skyline,0,-115,1280,855)
          plume(944,290,531,false)
          sparks(265,false)
          radial(261,316,454,[[0,'#100001'],[.55,'#230400be'],[1,'#390d0000']])
          photo('night',958,285,378,350,4.44,.105,'#19ed8a')
          darkBottom(472)
          word('STILL',316,118,494,178,cream,-5,23)
          word('ALIVE?!',363,312,625,201,gold,-5,25)
          ctx.save();ctx.translate(74,571);ctx.rotate(-5*PI/180)
          ctx.shadowBlur=43;ctx.shadowColor='#000000'
          ctx.fillStyle='#050405';ctx.fillRect(-12,-12,683,89)
          ctx.shadowColor='#ff0012'
          for(let j=0;j<16;j++){
            ctx.shadowBlur=j<3?40:0
            ctx.fillStyle=j<3?'#ff1c0c':'#36343b'
            ctx.fillRect(41.5*j,0,36,65)
            ctx.fillStyle=j<3?'#ff7355':'#524f51'
            ctx.fillRect(41.5*j,0,36,7)
          }
          ctx.restore()
          brand(47,20)
        }
        if(mode==='Score'){
          ctx.drawImage(pics.skyline,0,-90,1280,840)
          plume(240,258,460,true);plume(1038,280,450,false)
          sparks(210,false)
          photo('guard',210,269,258,444,3.07,.108,'#ff4d02')
          photo('warden',1053,260,891,314,1.44,-.165,'#62ff13')
          radial(634,302,353,[[0,'#000'],[.7,'#030104f4'],[1,'#0000']])
          ctx.save()
          ctx.translate(640,0)
          ctx.fillStyle='#040406'
          ctx.fillRect(-280,114,560,298)
          ctx.fillStyle='#ff311f';ctx.fillRect(-280,114,275,10)
          ctx.fillStyle='#7bff32';ctx.fillRect(5,114,275,10)
          lettering('BLOOD ANGELS',-142,148,223,36,'#ff806c')
          lettering('NECRONS',142,148,149,36,'#93ff84')
          lettering('34',-144,208,213,175,cream)
          lettering('56',144,208,213,175,cream)
          ctx.restore()
          darkBottom(338)
          word('GAME',398,476,458,177,cream,-3,22)
          word('OVER?',912,449,506,177,gold,-3,22)
          brand(539,31)
        }
        const mini=document.createElement('canvas')
        mini.width=480;mini.height=270
        const small=mini.getContext('2d');small.imageSmoothingQuality='high';small.drawImage(canvas,0,0,480,270)
        return [canvas.toDataURL('image/jpeg',.94),mini.toDataURL('image/jpeg',.95)]
      },{mode,assets:{skyline:url('cut28/launch/skyline.png'),guard:url('work/cut04/plates/guard.png'),
        night:url('work/cut28/night.png'),warden:url('work/cut28/warden.png'),
        zone:url('work/cut28/dropzone.png')}})
      for (let i=0;i<2;i++) {
        const dest=path.join(i?work:__dirname,file+(i?'-small':'')+'.jpg')
        fs.writeFileSync(dest,Buffer.from(result[i].split(',')[1],'base64'))
        console.log(dest,fs.statSync(dest).size)
      }
    }
  } finally {await browser.close()}
}
main().catch(err=>{console.error(err);process.exitCode=1})
