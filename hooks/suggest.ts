import type { CommandInfo, Register } from 'claude-code'

// Suggests a skill while the person types. Word matching on this computer: the draft is never stored, logged or sent.
const MIN_WORDS = 2
const MIN_SCORE = 0.9
const MAX_ROWS = 2

const COMMON = new Set(('a an the to of and or in on for with my me i is it its this that be can could you your use when user users ' +
  'from by as at are any not no do does if into their them they want wants would should ask asks make made making need needs help please ' +
  'what how why who where using used one all about more up out so we our has have had was were will get got also only just then than ' +
  'work working task tasks thing things such each other these those new claude skill file files trigger covers includes including')
  .split(' '))

export type Skill = { name: string; about: string; words: Map<string, number> }

const stem = (word: string) => word.replace(/(ations?|ing|ies|ed|es|s|e|y)$/, '')

function wordsOf(text: string): string[] {
  return (text.toLowerCase().match(/\p{L}{3,}/gu) ?? []).filter(w => !COMMON.has(w)).map(w => (w.length > 4 ? stem(w) : w))
}

const lastPart = (name: string) => name.slice(name.lastIndexOf(':') + 1)

export function prepare(commands: readonly Pick<CommandInfo, 'name' | 'description' | 'source'>[]): Skill[] {
  const skills: Skill[] = []
  const seen = new Set<string>()
  for (const { name, description, source } of commands) {
    // shortcut: the list does not mark which built-ins are skills, only skills say when to use them; use a real field if one appears.
    const isSkill = source === 'user' || source === 'plugin' || (source === 'builtin' && /\buse (this|when|it|whenever)\b/i.test(description))
    if (!isSkill || seen.has(lastPart(name))) continue
    seen.add(lastPart(name))
    const words = new Map<string, number>()
    for (const w of wordsOf(description)) words.set(w, (words.get(w) ?? 0) + 1)
    for (const w of wordsOf(lastPart(name).replace(/[-_]/g, ' '))) words.set(w, (words.get(w) ?? 0) + 3)
    skills.push({ name, about: description.split(/(?<=[.!?])\s/)[0]!.slice(0, 90), words })
  }
  return skills
}

export function suggest(draft: string, skills: readonly Skill[], uses: Readonly<Record<string, number>> = {}): Skill[] {
  if (/^\s*[/@!#]/.test(draft) || draft.trim().split(/\s+/).length < 3) return []
  if (skills.some(s => draft.includes('/' + s.name))) return []
  const asked = new Set(wordsOf(draft))
  const rarest = Math.log(1 + skills.length)
  const ranked = skills.map(skill => {
    let score = 0
    let hits = 0
    for (const w of asked) {
      const count = skill.words.get(w)
      if (!count) continue
      hits += 1
      score += (Math.log(1 + skills.length / skills.filter(s => s.words.has(w)).length) / rarest) * (count / (count + 1.2))
    }
    return { skill, score, hits }
  })
  return ranked
    .filter(r => r.hits >= MIN_WORDS && r.score >= MIN_SCORE)
    .sort((a, b) => b.score - a.score || (uses[b.skill.name] ?? 0) - (uses[a.skill.name] ?? 0))
    .slice(0, MAX_ROWS)
    .map(r => r.skill)
}

export const register: Register = (on, options) => {
  if (options.coach !== true) return
  let skills: Skill[] | undefined
  let uses: Record<string, number> = {}

  on('prompt.autocomplete', async ($, e, next) => {
    const below = await next(e)
    if (!skills) {
      skills = prepare(await $.command.list())
      uses = ((await $.store.get('uses')) as Record<string, number> | undefined) ?? {}
    }
    const rows = suggest(e.text, skills, uses).map(s => ({ text: `${e.token} /${s.name} `, label: `/${s.name}`, description: s.about }))
    return { suggestions: [...below.suggestions, ...rows] }
  })

  // Skill names and counts only, to break ties between equal matches.
  on('tool.call', { tool: 'Skill' }, async ($, e, next) => {
    const result = await next(e)
    const name = (e as { skill?: unknown }).skill
    if (typeof name === 'string') {
      try {
        uses = { ...((await $.store.get('uses')) as Record<string, number> | undefined) }
        uses[name] = (uses[name] ?? 0) + 1
        await $.store.set('uses', uses)
      } catch {
        // A lost count only affects ties; it must never fail the skill that just ran.
      }
    }
    return result
  })
}
