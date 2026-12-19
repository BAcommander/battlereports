/* BA Commander. Photo-led 16:9 covers for the short match replay.
 * Preserve source colour, lighting and tabletop detail. Use the native film,
 * live camera and original miniature photographs without a generative layer.
 */
const {chromium} = require('playwright')
const fs = require('node:fs')
const path = require('node:path')
const {execFileSync} = require('node:child_process')
const root=path.resolve(__dirname,'../../..')
const w=path.join(root,'work','cut28')
const bytes=(file,kind='image/png')=>'data:'+kind+';base64,'+fs.readFileSync(file).toString('base64')
const font=name=>bytes(path.join(process.env.WINDIR,'Fonts',name),'font/ttf')
const original=p=>bytes(path.join(root,p),'image/jpeg')
function grab(file,t,name,crop){
  execFileSync('ffmpeg',['-v','error','-nostdin','-y','-ss',String(t),'-i',file,'-frames:v','1',...(crop?['-vf',crop]:[]),path.join(w,name)])
}
async function render(){
  fs.mkdirSync(w,{recursive:true})
  const native=path.join(w,'final/Blood-Angels-vs-Necrons-Cut28-1080p.mp4')
  if(process.argv.includes('--refresh')||!fs.existsSync(path.join(w,'squads.png')))
    grab(path.join(root,'cut08/shots/models.mp4'),3.91666,'squads.png')
  if(process.argv.includes('--refresh')||!fs.existsSync(path.join(w,'replay-arrival.png')))
    grab(native,210.125,'replay-arrival.png','crop=1210:938:36:34')
  const browser=await chromium.launch({channel:'chrome',headless:true})
  try{
    const page=await browser.newPage()
    const input={
      shots:{
        squad:bytes(path.join(w,'squads.png')),
        dread:original('cut03/photos/dread.jpg'),
        canoptek:original('cut04/photos/reanimator.jpg'),
        board:bytes(path.join(w,'replay-arrival.png')),
      },
      type:{osw:font('Oswald-Heavy.ttf'),bold:font('Oswald-Bold.ttf'),inter:font('Inter_FXH-Bold.ttf'),narrow:font('Antonio-Bold.ttf')}
    }
    const covers=await page.evaluate(async ({shots,type})=>{
      for(const [family,url] of Object.entries(type)){
        const font=await new FontFace(family,'url('+url+')').load()
        document.fonts.add(font)
      }
      const art={}
      for(const [k,url] of Object.entries(shots)){
        const img=new Image()
        img.src=url
        await img.decode()
        art[k]=img
      }
      const c=document.createElement('canvas')
      c.width=3840; c.height=2160
      const g=c.getContext('2d',{alpha:false})
      g.scale(3,3)
      g.imageSmoothingQuality='high'
      const W=1280,H=720
      const milk='#fffdf3', ink='#0e1011', yellow='#ffda2a', red='#ee2822'
      const covers={}
      function rect(x,y,w,h,color){g.fillStyle=color;g.fillRect(x,y,w,h)}
      function area(p,fill){g.beginPath();p.forEach(([x,y])=>g.lineTo(x,y));g.closePath();if(fill){g.fillStyle=fill;g.fill()}}
      function clip(p,fn){g.save();area(p);g.clip();fn();g.restore()}
      function fade(x,y,x1,y1,stops){
        const paint=g.createLinearGradient(x,y,x1,y1)
        stops.forEach(([t,s])=>paint.addColorStop(t,s))
        rect(0,0,W,H,paint)
      }
      function place(k,x,y,w){
        const pic=art[k]
        g.drawImage(pic,x,y,w,w*pic.height/pic.width)
      }
      function inkText(text,x,y,w,h,font='osw',color=milk){
        g.save()
        g.font='240px '+font
        const m=g.measureText(text)
        g.translate(x,y)
        g.scale(w/(m.actualBoundingBoxRight+m.actualBoundingBoxLeft),h/(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent))
        g.fillStyle=color
        g.fillText(text,m.actualBoundingBoxLeft,m.actualBoundingBoxAscent)
        g.restore()
      }
      function speed(x,y,w,h,fill){
        for(const n of [0,1]){
          const xx=x+w*.48*n
          area([[xx,y],[xx+w*.26,y],[xx+w*.52,y+h*.5],[xx+w*.26,y+h],[xx,y+h],[xx+w*.26,y+h*.5]],fill)
        }
      }
      function snapshot(name){
        const mini=document.createElement('canvas');mini.width=480;mini.height=270
        const s=mini.getContext('2d');s.imageSmoothingQuality='high';s.drawImage(c,0,0,480,270)
        covers[name]=[c.toDataURL('image/jpeg',.945),mini.toDataURL('image/jpeg',.96)]
        rect(0,0,W,H,ink)
      }
      // D. Keep the channel's close-in handheld camera shot intact.
      rect(0,0,W,H,ink)
      place('squad',-83,-18,1360)
      fade(475,0,957,0,[[0,'#090c0e00'],[.51,'#0a0d10c9'],[1,'#080b0ef4']])
      g.save()
      g.translate(672,54)
      inkText('3½ HOURS',13,0,512,102,'osw','#fffaf0')
      g.save();g.translate(-8,58);g.rotate(-.096)
      g.fillStyle='#fa362c'
      g.fill(new Path2D('M0 5 Q155 -3 554 10 L542 13 L561 16 L514 17 Q153 9 3 23 L10 17 L0 17 Z'))
      g.restore()
      inkText('1',60,140,146,273,'osw',yellow)
      inkText('0',242,140,237,273,'osw',yellow)
      inkText('MINUTES',16,440,504,100,'osw',milk)
      g.restore()
      snapshot('TenMinutes')
      // E. Two studio photos printed side by side, with a single cut line.
      place('dread',-122,-4,902)
      clip([[740,-1],[W+1,-1],[W+1,721],[535,721]],()=>{
        place('canoptek',599,-12,763)
      })
      area([[731,0],[747,0],[543,H],[527,H]],milk)
      fade(0,302,0,670,[[0,'#0000'],[.77,'#0008'],[1,'#000e']])
      g.save();g.translate(79,455);g.transform(1,-.027,-.114,1,0,0)
      rect(-13,-16,1165,210,'#101010')
      rect(-13,-16,515,210,red)
      inkText('10 MIN',19,4,451,166,'osw','#ffffff')
      speed(536,31,126,108,yellow)
      inkText('40K',699,4,389,166,'osw','#fff')
      g.restore()
      snapshot('FastForward')
      // F. Use the exact battle map alongside a match timer.
      place('board',387,-76,1236)
      fade(342,0,760,0,[[0,'#111416'],[.30,'#111416fa'],[1,'#12151600']])
      rect(50,90,457,66,red)
      inkText('40K BATTLE REPORT',68,103,419,39,'inter','#fff')
      inkText('5 ROUNDS',55,191,509,120,'narrow')
      inkText('9:59',48,348,535,212,'osw',yellow)
      for(let i=0;i<5;i++)rect(52+i*108,601,92,13,i===4?yellow:milk)
      snapshot('FiveRounds')
      return covers
    },input)
    for(const [stem,outputs] of Object.entries(covers)){
      for(let i=0;i<outputs.length;i++){
        const jpg=Buffer.from(outputs[i].split(',')[1],'base64')
        if(jpg.length>2000000)throw Error(stem+' is too large')
        fs.writeFileSync(path.join(i?w:__dirname,stem+(i?'-small':'')+'.jpg'),jpg)
        if(!i) console.log(stem,jpg.length)
      }
    }
  }finally{await browser.close()}
}
render().catch(e=>{console.error(e);process.exitCode=1})
