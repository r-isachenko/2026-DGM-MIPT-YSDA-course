import assert from 'node:assert/strict'
import { test } from 'node:test'
import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import { PDFDocument } from 'pdf-lib'
import { lecturePaths, root, parseSlides, readSlides, checkSectionSchedule } from './course.mjs'

const lectureNumbers = Array.from({ length: 14 }, (_, i) => i + 1)

test('slide parsing respects YAML, code fences and notes', () => {
  const slides = parseSlides(`---\nid: first\nclicks: 2\n---\n# First\n\n\`\`\`text\n---\n\`\`\`\n\n<!-- speaker note -->\n\n---\nid: second\nclicks: 0\n---\n# Second\n`)
  assert.equal(slides.length, 2)
  assert.equal(slides[0].clicks, 2)
  assert.equal(slides[1].title, 'Second')
  assert.equal(slides[1].id, 'second')
  assert.throws(() => parseSlides('---\nclicks: -1\n---\n# Bad'), /Invalid clicks/)
})

test('schedule check uses section transitions, not ordinary slide titles', () => {
  const slides = [{ section: 'Normalizing Flows' }, { title: 'A worked example' }]
  assert.doesNotThrow(() => checkSectionSchedule(slides, '<li>Normalizing Flows</li>'))
  assert.throws(() => checkSectionSchedule(slides, '<li>Something else</li>'), /README section mismatch/)
})

test('Materials pairs each dated lecture with its undated seminar', () => {
  const readme = readFileSync(join(root, '../README.md'), 'utf8').replace(/<!--[\s\S]*?-->/g, '')
  const materials = readme.split(/^## Materials\r?$/m)[1].split(/^## /m)[0]
  const rows = materials.split('\n').filter(line => line.startsWith('|')).slice(2)
  const entries = rows.map(row => {
    const [, , date, description] = row.split('|')
    return { title: description.match(/<b>(.+?):<\/b>/)?.[1], dated: Boolean(date.trim()) }
  })
  assert.deepEqual(entries, lectureNumbers.flatMap(n => [
    { title: `Lecture ${n}`, dated: true },
    { title: `Seminar ${n}`, dated: false },
  ]))
})

test('lecture paths validate input', () => {
  assert.equal(lecturePaths('1').entry, join(root, 'lecture1/slides.md'))
  for (const value of ['../1', '01', '-1', '0', '1;echo'])
    assert.throws(() => lecturePaths(value), /Expected a lecture number/)
})

test('all course PDFs contain one page per logical slide', async () => {
  for (const number of lectureNumbers) {
    const lecture = lecturePaths(number)
    const slides = readSlides(lecture)
    assert.equal(new Set(slides.map(s => s.id)).size, slides.length)
    const pdf = await PDFDocument.load(readFileSync(join(lecture.dir, `Lecture${number}.pdf`)))
    assert.equal(pdf.getPageCount(), slides.length, lecture.name)
  }
})
