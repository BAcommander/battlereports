// Local browser integration test. Uses an isolated, temporary profile.
const {chromium}=require('playwright')
const assert=require('node:assert/strict')
const path=require('node:path'),fs=require('node:fs')
const {pathToFileURL}=require('node:url')
const dir=path.resolve(process.argv[2])
const version=Number(process.argv[3])
const portable=process.argv.includes('--portable')||!fs.existsSync(path.join(dir,'Blood-Angels-vs-Necrons-Cut'+version+'.mp4'))
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']})
 try{
 const page=await browser.newPage({acceptDownloads:true,viewport:{width:1480,height:900}})
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 await page.goto(pathToFileURL(path.join(dir,'Review.html')).href)
 const p=page.locator('#player')
 await page.waitForFunction(()=>document.querySelector('#player').readyState>=1)
 assert.equal(await p.evaluate(v=>v.videoHeight),portable?720:1080)
 assert.equal(await p.evaluate(v=>v.duration),599)
 const click=id=>page.locator('#'+id).click()
 for(const [id,n] of [['scenes',54],['roster',23],['stages',13],['rolls',4],['cues',33]]){
   await click(id);assert.equal(await page.locator('#list button').count(),n)
 }
 async function seek(t){
   await p.evaluate((v,t)=>{v.pause();v.currentTime=t},t)
   await page.waitForFunction(()=>!document.getElementById('player').seeking)
 }
 for(const [t,src] of [[1,2500],[30.4,325],[113,3280],[169,4925],[174.5,4960],[178,5020],[193,5789],[205,5853],[345,8953],[432,11440],[499,12700],[508,12760],[514,12800],[539,2500],[550,12853],[566,12867],[569,version>=19?7220:12720],[594,385]]){
   await seek(t)
   await page.waitForFunction(src=>document.querySelector('#source').href.endsWith('&t='+src+'s'),src,{timeout:4000})
 }
 await page.locator('#moments').selectOption('431.0')
 await page.waitForFunction(()=>document.querySelector('#player').currentTime>431.08)
 await click('male')
 await page.waitForFunction(()=>{let v=document.querySelector('#player'),a=document.querySelector('#alternate');return v.muted&&!a.paused&&a.currentTime>431.2&&Math.abs(v.currentTime-a.currentTime)<.19})
 await click('female')
 assert.equal(await p.evaluate(v=>v.muted),false)
 await seek(342.75)
 await page.waitForFunction(()=>document.querySelector('#clock').textContent==='05:42:18')
 await seek(505)
 await click('next')
 await page.waitForFunction(()=>document.querySelector('#clock').textContent==='08:25:01')
 await click('prev')
 await page.waitForFunction(()=>document.querySelector('#clock').textContent==='08:25:00')
 await click('note')
 const note=await page.inputValue('#notes')
 assert.match(note,/08:25:00.*03:32:40/)
 const download=page.waitForEvent('download')
 await click('save')
 const file=await download
 assert.equal(file.suggestedFilename(),'Blood-Angels-Necrons-Cut-'+version+'-notes.txt')
 assert.ok(fs.readFileSync(await file.path(),'utf8').includes(note))
 await page.reload()
 assert.equal(await page.inputValue('#notes'),note)
 await page.setViewportSize({width:390,height:844})
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 assert.deepEqual(errors,[])
 console.log('Chrome OK',dir,'audio switching, source links, navigation, phone viewport, stepping, notes and export')
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
