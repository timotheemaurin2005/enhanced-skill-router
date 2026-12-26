import { expect, test } from 'claude-code/testing'

import { prepare, suggest } from '../hooks/suggest.ts'
import cases from './prompts.ts'

type Case = { prompt: string; skill: string[] }
const skills = prepare(cases.skills as never)
const half = (text: string) => text.slice(0, Math.ceil(text.length * 0.6))

function score(set: Case[], cut: (text: string) => string) {
  const first = (c: Case) => suggest(cut(c.prompt), skills)[0]?.name
  const shown = set.filter(c => c.skill.length && first(c))
  const quiet = set.filter(c => !c.skill.length)
  const result = {
    fits: set.length - quiet.length,
    shown: shown.length,
    right: shown.filter(c => c.skill.includes(first(c)!)).length,
    noise: quiet.filter(first).length,
    quiet: quiet.length,
  }
  console.log(JSON.stringify(result))
  return result
}

for (const [name, set] of [['tuning', cases.tune], ['held-out', cases.held_out]] as const)
  for (const [typed, cut] of [['full', (t: string) => t], ['half-typed', half]] as const)
    test(`${name} prompts, ${typed}: right when shown, quiet when nothing fits`, () => {
      const r = score(set, cut)
      expect(r.shown).toBeGreaterThan(0)
      expect(r.right / r.shown).toBeGreaterThanOrEqual(0.8)
      expect(r.noise / r.quiet).toBeLessThanOrEqual(0.1)
    })

test('a lookup among 245 skills takes under 5 ms', () => {
  const many = prepare(Array.from({ length: 7 }, (_, i) => cases.skills.map(s => ({ ...s, name: s.name + i }))).flat() as never)
  expect(many.length).toBe(245)
  const start = performance.now()
  for (const c of cases.tune) suggest(c.prompt, many)
  expect((performance.now() - start) / cases.tune.length).toBeLessThan(5)
})

test('no rows for commands, very short text, or once the skill is in the prompt', () => {
  for (const text of ['/pdf-tools merge two pdf files', '@merge two pdf files', '!merge pdf files now', 'pdf files', 'merge pdf files /pdf-tools '])
    expect(suggest(text, skills)).toEqual([])
})

const typed = (text: string) => {
  const start = text.lastIndexOf(' ') + 1
  return { text, cursor: text.length, token: text.slice(start), start }
}

test('taking a row keeps the word being typed, and the draft is stored nowhere', { options: { coach: true } }, async ($, on) => {
  const stored: unknown[] = []
  on('prompt.autocomplete', () => ({ suggestions: [{ text: 'other' }] }))
  on('command.list', () => ({ value: cases.skills as never }))
  on('store.get', () => ({ value: undefined }))
  on('store.set', (_, e) => (stored.push(e), { value: undefined }))
  on('tool.call', () => ({ result: {} }))

  const { suggestions } = await $.prompt.autocomplete(typed('poke holes in my plan'))
  expect(suggestions[0]?.text).toBe('other')
  expect(suggestions[1]?.text).toBe('plan /grill-me ')
  expect(stored).toEqual([])

  await $.tool.call({ tool: 'Skill', skill: 'grill-me', args: 'secret plan' } as never)
  expect(JSON.stringify(stored)).toContain('grill-me')
  expect(JSON.stringify(stored)).not.toContain('secret')
})

test('a failing store never blocks a skill', { options: { coach: true } }, async ($, on) => {
  on('store.get', () => ({ deny: 'disk full' }) as never)
  on('tool.call', () => ({ result: 'skill ran' }) as never)
  expect(JSON.stringify(await $.tool.call({ tool: 'Skill', skill: 'grill-me' } as never))).toContain('skill ran')
})

test('coach off: nothing is added', { options: { coach: false } }, async ($, on) => {
  on('prompt.autocomplete', () => ({ suggestions: [] }))
  expect((await $.prompt.autocomplete(typed('poke holes in my plan'))).suggestions).toEqual([])
})
