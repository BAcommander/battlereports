const {chromium}=require('playwright'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url'),path=require('node:path')
;(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']})
try{
 const p=await browser.newPage({viewport:{width:1280,height:820}}),errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('Unexpected remote request')})
 await p.goto(pathToFileURL(path.resolve(__dirname,'Compare.html')).href)
 await p.waitForFunction(()=>!document.querySelector('#play').disabled,{},{timeout:6000})
 console.log('Decoded',await p.evaluate(()=>Object.entries(buffers).map(([k,v])=>[k,v.duration])))
 await p.click('#play')
 await p.waitForFunction(()=>v.currentTime>.6&&current&&ctx.state==='running')
 for(const i of [1,4,3,2,1]){
  await p.keyboard.press(String(i))
  for (const type of ['Solo','Mix','Dark']){
   if(i===4&&type==='Dark')continue
   await p.click('[data-mode="'+type+'"]')
   assert(await p.evaluate(()=>current.src.buffer===buffers[voice+'-'+effective()]&&!v.paused))
  }
 }
 await p.keyboard.press('Space')
 await p.waitForFunction(()=>v.paused&&!current)
 await p.click('#loop')
 await p.evaluate(()=>v.currentTime=12.65)
 await p.click('#play')
 await p.waitForFunction(()=>v.currentTime<1&&current&&!v.paused)
 await p.click('#restart')
 await p.waitForFunction(()=>v.currentTime>.8&&current)
 if(process.argv[2])await p.screenshot({path:path.join(process.argv[2],'desktop.jpg')})
 await p.setViewportSize({width:390,height:840})
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 if(process.argv[2])await p.screenshot({path:path.join(process.argv[2],'mobile.jpg')})
 assert.deepEqual(errors,[])
 console.log('Local video, all 11 tracks, switches, looping, mobile width and restart passed.')
} finally{await browser.close()}
})().catch(e=>{console.error(String(e).slice(0,450));process.exit(1)})
