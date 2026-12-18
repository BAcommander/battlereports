// Local review smoke test. Use an isolated browser profile and mute the output.
const { chromium } = require('playwright')
const { pathToFileURL } = require('node:url')
const assert = require('node:assert/strict')
const path = require('node:path')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']})
 try{
  const page=await browser.newPage({viewport:{width:1400,height:900},acceptDownloads:true})
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  await page.goto(pathToFileURL(path.join(__dirname,'Compare.html')).href)
  await page.waitForFunction(()=>[...document.querySelectorAll('video,audio')].every(t=>t.readyState>1))
  await page.getByText('The shard falls',{exact:false}).last().click()
  await page.waitForFunction(()=>picture.currentTime>303)
  await page.keyboard.press('a')
  await page.waitForFunction(()=>!tracks[0].paused&&tracks[0].currentTime>303.1)
  for(const [k,n] of [['a',0],['b',1],['d',2]]){
    await page.keyboard.press(k)
    await page.waitForTimeout(460)
    const s=await page.evaluate(()=>tracks.map(t=>({p:t.currentTime,m:t.muted,r:!t.paused})))
    assert.ok(s[n].r&&!s[n].m&&Math.abs(s[n].p-s[2].p)<.16,JSON.stringify(s))
    assert.equal(s.filter(x=>!x.m).length,1)
  }
  await page.click('#add')
  const val=await page.inputValue('textarea')
  assert.match(val,/05:\d\d:\d\d  The shard falls/)
  await page.keyboard.type('Impact')
  const [file]=await Promise.all([page.waitForEvent('download'),page.click('#save')])
  assert.ok(require('node:fs').readFileSync(await file.path(),'utf8').endsWith('Impact'))
  await page.click('#back')
  await page.click('#play')
  await page.waitForTimeout(380)
  await page.click('#play')
  await page.screenshot({path:'work/score21/v2/player.jpg',quality:80,fullPage:true})
  for(const width of [1366,820,390]){
    await page.setViewportSize({width,height:768})
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth))
  }
  assert.deepEqual(errors,[])
  console.log('OK: seek, three modes, sync, timestamp and export, desktop and mobile widths')
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
