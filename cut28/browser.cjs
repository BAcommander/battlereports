/* Local playback test, isolated Chrome profile. */
const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const path = require('node:path')
const fs = require('node:fs')
const { pathToFileURL } = require('node:url')

;(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true, args: ['--mute-audio'] })
  try {
    const page = await browser.newPage({ acceptDownloads: true })
    const faults = []
    page.on('pageerror', e => faults.push(e.message))
    page.on('request', r => {
      if (/\.(m4a|mp3|mp4)/i.test(r.url()) && !r.url().endsWith('Necrons-Cut28-720p.mp4')) faults.push(r.url())
    })
    page.setDefaultTimeout(9000)
    await page.goto(pathToFileURL(path.resolve(process.argv[2] || path.join(__dirname,'review','Review.html'))).href)
    await page.waitForFunction(() => document.querySelector('video').readyState >= 1)
    assert.equal(await page.locator('audio').count(), 0)
    assert.equal(await page.locator('#chapters option').count(), 33)
    assert.equal(await page.locator('video').evaluate(v => v.duration), 599)
    assert.deepEqual(
      await page.locator('video').evaluate(v => [v.videoWidth, v.videoHeight]), [1280, 720])
    for (const t of [14,44,49,105]) {
      await page.selectOption('#moments', String(t))
      await page.waitForFunction(t => !v.seeking && Math.abs(v.currentTime-t)<0.8 && v.readyState>=2,t)
      await page.evaluate(() => v.pause())
    }
    await page.click('#rolls')
    assert.equal(await page.locator('#list button').count(), 193)
    const calls = await page.locator('#list').innerText()
    assert.match(calls, /No Mercy!/i)
    assert.doesNotMatch(calls, /Forward!/i)
    await page.click('#cues')
    assert.equal(await page.evaluate(() => edit.cues.find(c => c.sec===413.81).description), 'No Mercy!')
    for (const [id,t,label] of [['blow',295,'[CHAPLAIN]'],['new',414,'No Mercy!']]) {
      await page.click('#'+id)
      await page.waitForFunction(() => !v.paused && v.readyState>=2)
      await page.evaluate(t => {v.pause(); v.currentTime=t}, t)
      await page.waitForFunction(label => !v.seeking && el('line').textContent.includes(label), label)
      await page.click('#note')
    }
    const download = page.waitForEvent('download')
    await page.click('#save')
    const text = fs.readFileSync(await (await download).path(), 'utf8')
    assert.ok(['Cut 28','R015','R020'].every(s => text.includes(s)))
    await page.click('#teleport')
    await page.waitForFunction(() => v.currentTime>115 && v.currentTime<118 && !v.paused)
    await page.click('#roster')
    assert.equal(await page.locator('#list button').count(), 23)
    assert.equal(await page.locator('.roster b').count(),23)
    assert.ok(await page.evaluate(() => document.querySelector('video').poster.endsWith('Poster.jpg')))
    const localFiles = await page.locator('a[href], script[src]').evaluateAll(nodes =>
      nodes.map(n=>n.href || n.src).filter(s => s && s.startsWith('file:')))
    for (const file of localFiles) assert.ok(fs.existsSync(new URL(file)), file)
    const title = fs.readFileSync(path.join(__dirname,'launch','title.txt'),'utf8').trim()
    assert.ok((await page.title()).includes(title))
    const kit = process.argv[3] || path.join(__dirname,'launch','Kit.html')
    await page.goto(pathToFileURL(path.resolve(kit)).href)
    assert.equal(await page.title(), title)
    assert.equal(await page.locator('h1').innerText(), title)
    assert.equal(await page.locator('img').count(), 1)
    assert.equal(await page.locator('nav a[download]').getAttribute('href'), 'Thumbnail.jpg')
    assert.equal(await page.locator('img').getAttribute('src'), 'Thumbnail.jpg')
    assert.equal(await page.locator('textarea').count(),7)
    assert.ok(await page.evaluate(() => Array.from(document.images).every(im=>im.naturalWidth===3840)))
    const fields = ['title','description','tags','pinned-comment','community-post','short-description','playlist']
    for (const [i, field] of fields.entries()) {
      const actual=await page.locator('textarea').nth(i).inputValue()
      assert.equal(actual, fs.readFileSync(path.join(__dirname,'launch',field+'.txt'),'utf8').trim().replaceAll('\r',''))
    }
    await page.getByRole('button',{name:'Copy title',exact:true}).click()
    await page.getByText('Copied',{exact:true}).waitFor()
    await page.goto(pathToFileURL(path.join(__dirname,'launch','quick','Compare.html')).href)
    assert.equal(await page.locator('#hero').getAttribute('src'), 'FiveRounds.jpg')
    assert.equal(await page.getByLabel('Video title', {exact: true}).inputValue(), title)
    assert.equal(await page.locator('.card[aria-pressed=true]').count(), 1)
    assert.deepEqual(faults, [])
    console.log('Cut 28 player passed. Single media source, playback, chapters, script, new VOX labels, notes, roster and launch kit.')
  } finally {
    await browser.close()
  }
})().catch(e => { console.error(e); process.exitCode=1 })
