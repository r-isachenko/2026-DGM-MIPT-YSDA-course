import assert from 'node:assert/strict'
import { mkdirSync } from 'node:fs'
import { resolve } from 'node:path'
import { chromium } from 'playwright-chromium'
import { lecturePaths, readSlides, root } from './course.mjs'

const lecture = lecturePaths(14)
const { slide, clicks } = readSlides(lecture).find(s => s.id === 'one-step-generator')
const base = process.env.SLIDEV_QA_URL || `http://localhost:${lecture.port}`
const output = resolve(root, 'output/qa/lecture14/dmd-pairing')
mkdirSync(output, { recursive: true })
const browser = await chromium.launch({
  executablePath: process.env.SLIDEV_BROWSER_PATH || '/Applications/Yandex.app/Contents/MacOS/Yandex',
  headless: true,
})
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } })
const errors = []
page.on('pageerror', e => errors.push(String(e)))
page.on('response', r => { if (r.status() >= 400) errors.push(r.url()) })
await page.route('**/*', route => {
  const url = new URL(route.request().url())
  if (!['http:', 'https:'].includes(url.protocol) || url.origin === new URL(base).origin)
    return route.continue()
  errors.push(url.href)
  return route.abort()
})
const panel = page.locator('.slidev-layout:visible [data-demo="dmd-pairing"]')
const button = name => panel.getByRole('button', { name, exact: true })
const rows = [
  ['Same signs', '−1', '+1', '50%', '0', '0', '0'],
  ['Flipped signs', '+1', '−1', '50%', '4', '0', '0'],
  ['Always +1', '+1', '+1', '100%', '2', '∞', '0.693'],
]
async function open(suffix = '') {
  await page.goto(`${base}/${slide}?clicks=${clicks}${suffix}`, { waitUntil: 'networkidle' })
  await page.evaluate(() => document.fonts.ready)
}
async function capture(name) {
  const gap = await panel.evaluate(el => {
    const layout = el.closest('.slidev-layout')
    const source = layout.querySelector('.source').getBoundingClientRect()
    const result = layout.querySelector('.takeaway').getBoundingClientRect()
    return Math.min(source.top - result.bottom, result.top - el.getBoundingClientRect().bottom)
  })
  assert.ok(gap >= 10, `${name} leaves too little room for the conclusion`)
  await page.mouse.move(1260, 15)
  await page.screenshot({ path: resolve(output, name + '.png') })
}
async function check(index) {
  const [name, left, right, prob, mse, forward, reverse] = rows[index]
  assert.equal(await panel.locator('[aria-pressed=true]').innerText(), name)
  assert.deepEqual(await panel.locator('.demo-stat strong').allTextContents(), [mse, forward, reverse])
  assert.equal(await panel.locator('.probabilities text').last().textContent(), prob)
  assert.ok((await panel.locator('svg').getAttribute('aria-label')).includes(`${left} and ${right}, respectively`))
  assert.equal(new URL(page.url()).searchParams.get('clicks'), String(clicks))
}

try {
  await open()
  await check(1)
  await capture('flipped')
  await button('Same signs').click()
  await check(0)
  await capture('same')
  await button('Always +1').press('Enter')
  await check(2)
  await capture('constant')
  await page.locator('.slidev-layout:visible h1').click()
  await page.keyboard.press('ArrowLeft')
  await page.waitForURL(u => Number(u.searchParams.get('clicks')) === clicks - 1)
  assert.equal(await panel.evaluate(el => el.inert), false)
  await page.keyboard.press('ArrowLeft')
  await page.waitForURL(u => Number(u.searchParams.get('clicks')) === clicks - 2)
  assert.equal(await panel.evaluate(el => el.inert), true)
  await page.keyboard.press('ArrowRight')
  await page.waitForURL(u => Number(u.searchParams.get('clicks')) === clicks - 1)
  await page.keyboard.press('ArrowRight')
  await check(2)
  await page.keyboard.press('ArrowRight')
  await page.waitForURL(u => u.pathname === '/' + (slide + 1))
  await page.keyboard.press('ArrowLeft')
  await page.waitForURL(u => u.pathname === '/' + slide)
  await check(2)

  await open('&tools')
  const pen = page.getByRole('navigation', { name: 'Lecture annotation tools' }).getByRole('button', { name: 'Pen', exact: true })
  if (await pen.getAttribute('aria-pressed') !== 'true') await pen.click()
  const box = await button('Always +1').boundingBox()
  const cdp = await page.context().newCDPSession(page)
  for (const type of ['mousePressed', 'mouseReleased']) {
    await cdp.send('Input.dispatchMouseEvent', {
      type, pointerType: 'pen', x: box.x + box.width / 2, y: box.y + box.height / 2,
      button: 'left', buttons: type === 'mousePressed' ? 1 : 0, clickCount: 1,
    })
  }
  await cdp.detach()
  await check(2)
  await pen.click()

  await open('&print')
  assert.equal(await panel.locator('button').count(), 0)
  assert.deepEqual((await panel.locator('th').allTextContents()).slice(-3), ['Paired MSE', 'Forward KL', 'Reverse KL'])
  const printed = await panel.locator('tbody tr').evaluateAll(trs =>
    trs.map(tr => [...tr.cells].map(cell => cell.innerText)))
  assert.deepEqual(printed, rows)
  await capture('print')
  assert.deepEqual(errors, [])
  console.log('DMD pairing passed for all three students, navigation, pen input and print.')
} finally {
  await browser.close()
}
