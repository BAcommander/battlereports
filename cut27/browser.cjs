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
      if (/\.(m4a|mp3|mp4)/i.test(r.url()) && !r.url().endsWith('Necrons-Cut27.mp4')) faults.push(r.url())
    })
    page.setDefaultTimeout(9000)
    await page.goto(pathToFileURL(path.join(__dirname,'review','Review.html')).href)
    await page.waitForFunction(() => document.querySelector('video').readyState >= 1)
    assert.equal(await page.locator('audio').count(), 0)
    assert.equal(await page.locator('#chapters option').count(), 33)
    assert.equal(await page.locator('video').evaluate(v => v.duration), 599)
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
    assert.ok(['Cut 27','R015','R020'].every(s => text.includes(s)))
    await page.click('#teleport')
    await page.waitForFunction(() => v.currentTime>115 && v.currentTime<118 && !v.paused)
    await page.click('#roster')
    assert.equal(await page.locator('#list button').count(), 23)
    assert.deepEqual(faults, [])
    console.log('Cut 27 player passed. Single media source, playback, chapters, script, new VOX labels, notes and roster.')
  } finally {
    await browser.close()
  }
})().catch(e => { console.error(e); process.exitCode=1 })
