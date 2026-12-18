// Offline smoke test in a disposable browser profile.
const {chromium}=require('playwright')
const assert=require('node:assert/strict'), path=require('node:path'), fs=require('node:fs')
const {pathToFileURL}=require('node:url')
const output=path.resolve(__dirname,'../work/cut26')
const full=process.argv.includes('--full')
const portable=process.argv.includes('--portable'), six=full||portable||process.argv.includes('--six')
const playerfile=portable?path.join(output,full?'portable-full':'portable','Review.html'):path.join(__dirname,'review',full?'Full.html':six?'SixMinutes.html':'Review.html')
const prefix=full?(portable?'full-portable-':'full-'):portable?'portable-':six?'six-':''
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']})
 try{
  const page=await browser.newPage({acceptDownloads:true,viewport:{width:1440,height:900}})
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  page.setDefaultTimeout(15000)
  await page.goto(pathToFileURL(playerfile).href)
  const player=page.locator('#player')
  await page.waitForFunction(()=>document.querySelector('#player').readyState>=1)
  const master=full?'Sawyer-Full.mp4':six?'Sawyer-Six-Minutes.mp4':'Sawyer-Three-Minutes.mp4'
  const fallback=portable||!fs.existsSync(path.join(path.dirname(playerfile),master))
  assert.equal(await player.evaluate(v=>v.videoHeight),fallback?720:1080)
  if(six)assert.ok(await player.evaluate(v=>document.querySelector('header a').href===v.currentSrc))
  assert.ok(Math.abs(await player.evaluate(v=>v.duration)-(full?599:six?8600/24:187.375))<.04)
  assert.equal(await page.locator('#chapters option').count(),full?33:six?22:12)
  fs.mkdirSync(output,{recursive:true})
  await page.screenshot({path:path.join(output,prefix+'desktop.png')})
  const tabs=full?{stages:13,rolls:193,cues:34,roster:23,scenes:54}:six?{stages:8,rolls:118,cues:25,roster:20,scenes:34}:{stages:6,rolls:59,cues:16,roster:15,scenes:17}
  for(const [tab,count] of Object.entries(tabs)){
   await page.click('#'+tab)
   assert.equal(await page.locator('#list button').count(),count,tab)
  }
  if(six){
   await page.click('#teleport')
   await page.waitForFunction(()=>{const v=document.querySelector('#player');return !v.paused&&v.currentTime>115.1&&v.currentTime<116.5})
  }
  if(full){
   await page.click('#blow')
   await page.waitForFunction(()=>{const v=document.querySelector('#player');return !v.paused&&v.currentTime>287.4&&v.currentTime<289})
   for(const [second,phrase] of [[292.5,'Five points for A Grievous Blow'],[295.85,'abomination'],[300.1,'five attacks']]){
    await player.evaluate((v,t)=>{v.pause();v.currentTime=t},second)
    await page.waitForFunction(p=>document.querySelector('#line').textContent.includes(p),phrase)
   }
  }
  await page.click('#new')
  await page.waitForFunction(t=>{const v=document.querySelector('#player');return !v.paused&&v.currentTime>t+.07&&v.currentTime<t+2},full?357.54:six?187.375:33)
  await page.click('#female')
  await page.waitForFunction(()=>{
   const v=document.querySelector('#player'),a=document.querySelector('#alternate')
   return !a.paused&&v.muted&&Math.abs(a.currentTime-v.currentTime)<.15&&a.currentTime>33.2
  })
  await page.click('#male')
  assert.ok(await player.evaluate(v=>!v.muted&&document.querySelector('#alternate').paused))
  if(six){
   await player.evaluate(v=>{v.pause();v.currentTime=307.91})
   await page.waitForFunction(()=>document.querySelector('#line').textContent.includes('four ones'))
   assert.match(await page.getAttribute('#source','href'),/t=8021s/)
   await page.click('#note')
   assert.match(await page.inputValue('#notes'),/T012 .*02:13:41/)
  }
  await page.selectOption('#moments','89.24')
  await page.waitForFunction(()=>document.querySelector('#line').textContent.includes('gives Andrew'))
  await player.evaluate(v=>{v.pause();v.currentTime=91.55})
  await page.waitForFunction(()=>!document.querySelector('#player').seeking)
  await page.click('#note')
  const note=await page.inputValue('#notes')
  assert.match(note,/N024 .*Sawyer · Grimdark/)
  await page.click('#next')
  assert.equal(await page.textContent('#clock'),'01:31:14')
  await page.click('#prev')
  assert.equal(await page.textContent('#clock'),'01:31:13')
  const [file]=await Promise.all([page.waitForEvent('download'),page.click('#save')])
  assert.equal(file.suggestedFilename(),'Blood-Angels-Necrons-Cut-26-Sawyer'+(full?'-Full':six?'-Six':'')+'-notes.txt')
  assert.ok(fs.readFileSync(await file.path(),'utf8').includes(note))
  await page.reload()
  assert.equal(await page.inputValue('#notes'),note)
  await page.setViewportSize({width:390,height:844})
  await page.click('#rolls')
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  await page.screenshot({path:path.join(output,prefix+'phone.png'),fullPage:true})
  await page.locator('#list button').last().click()
  await page.waitForFunction(t=>document.querySelector('#player').currentTime>t,full?593:six?355:185)
  await page.waitForFunction(()=>document.querySelector('#player').ended)
  assert.equal(await page.textContent('#message'),'')
  assert.deepEqual(errors,[])
  console.log(playerfile, fallback?'720p':'1080p', 'verified jumps, tabs, audio switch, captions, notes, frames, mobile width and ending.')
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
