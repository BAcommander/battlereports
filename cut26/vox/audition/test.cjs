// Local smoke test. Each run has an isolated browser profile and muted output.
const {chromium}=require('playwright')
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']})
 try{
  const combat=process.argv.includes('--combat')
  const folder=path.resolve(__dirname,'../../../work/vox6',combat?'combat':'')
  const modes=combat?['combat','grim','dry','ref']:['grim','dry','ref']
  const page=await browser.newPage({acceptDownloads:true})
  const faults=[]
  page.on('pageerror',e=>faults.push(String(e)))
  page.setDefaultTimeout(5000)
  await page.goto(pathToFileURL(path.join(__dirname,combat?'Combat.html':'Listen.html')).href)
  await page.waitForFunction(()=>document.querySelector('audio').readyState>=1)
  assert.equal(await page.locator('[data-mode][aria-pressed=true]').getAttribute('data-mode'),modes[0])
  for(const [w,h] of [[1380,870],[1000,900],[805,870],[790,840],[390,855],[340,810]]){
   await page.setViewportSize({width:w,height:h})
   await page.screenshot({path:path.join(folder,w+'.png'),fullPage:true})
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+w)
  }
  assert.equal(await page.locator('#list button').count(),6)
  await page.setViewportSize({width:1270,height:890})
  for(let j=0;j<6;j++){
   await page.click('#unit'+j)
   await page.waitForFunction(()=>!player.paused&&player.currentTime>0)
   await page.keyboard.press('Escape')
   if(j>0)await page.screenshot({path:path.join(folder,'voice'+j+'.png')})
  }
  await page.click('#unit0')
  for(const scene of [false,true]){
   if(scene)await page.check('#ctx')
   for(const mode of modes){
    await page.click('[data-mode='+mode+']')
    await page.waitForFunction(()=>!player.paused&&player.currentTime>0)
    const d=await page.locator('audio').evaluate(a=>a.duration)
    assert.ok(scene?d>7:d<2)
   }
  }
  await page.uncheck('#ctx')
  await page.click('[data-mode='+modes[0]+']')
  await page.click('#loop')
  await page.waitForFunction(()=>player.currentTime>1.35)
  await page.waitForFunction(()=>player.currentTime>0&&player.currentTime<.45)
  await page.keyboard.press('Escape')
  if(combat){
   await page.click('#unit3')
   for(let k=0;k<modes.length;k++){
    await page.keyboard.press(String(k+1))
    await page.waitForFunction(()=>!player.paused&&player.currentTime>0)
    assert.equal(await page.locator('[data-mode][aria-pressed=true]').getAttribute('data-mode'),modes[k])
    assert.equal(await page.locator('#cue').textContent(),'R014')
   }
   await page.click('#first')
   await page.keyboard.press('1')
   await page.click('#unit0')
   await page.keyboard.press('Escape')
  }
  await page.click('#keep')
  await page.fill('#notes','Test export')
  const prom=page.waitForEvent('download')
  await page.click('#save')
  const file=await (await prom).path()
  const marks=JSON.parse(fs.readFileSync(file,'utf8'))
  assert.equal(marks.calls[0].verdict,'keep')
  assert.equal(marks.calls[0].notes,'Test export')
  if(combat){
   assert.equal(marks.calls[3].verdict,'first')
   assert.equal(marks.verdictKey.first,'Take 1')
  }
  await page.reload()
  assert.equal(await page.locator('#notes').inputValue(),'Test export')
  await page.click('#retake')
  page.once('dialog',d=>d.accept())
  await page.setInputFiles('#file',file)
  await page.waitForFunction(()=>document.getElementById('keep').getAttribute('aria-pressed')==='true')
  await page.click('#all')
  await page.waitForFunction(()=>document.getElementById('cue').textContent==='R021'&&player.ended,null,{timeout:22000})
  assert.deepEqual(faults,[])
  console.log('Six voices, '+modes.length+' modes, scene toggle, looping, sequencing, responsive widths, persistence and JSON round trip passed.')
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
