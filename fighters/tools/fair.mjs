// Does every style that got real habits still win about half? node fighters/tools/fair.mjs   Each meets every other style once. About a minute, three at a time. Fair: 40 to 60%
import { readFileSync } from 'fs'; import { execFile } from 'child_process'; import { fileURLToPath } from 'url'; import { open } from '../fighter.js'
const [, me, part] = process.argv
if (part === undefined) {
  const out = (await Promise.all([0, 1, 2].map(p => new Promise((ok, no) => execFile('node', [fileURLToPath(import.meta.url), p], (e, o) => e ? no(e) : ok(o)))))).join('').trim().split('\n').sort((a, b) => parseFloat(a) - parseFloat(b))
  console.log(out.join('\n')); const bad = out.filter(l => parseFloat(l) < 40 || parseFloat(l) > 60); console.log(out.length, 'styles,', bad.length ? 'NOT fair: ' + bad.join(', ') : 'all between 40 and 60%')
} else {
  const S = open(JSON.parse(readFileSync(new URL('../model.json', import.meta.url)))), all = Object.keys(S.styles).filter(k => S.styles[k].lacks)
  all.filter(k => S.styles[k].lean).forEach((k, i) => { if (i % 3 !== +part) return; let w = 0, n = 0; for (const o of all) if (o !== k) { const B = S.bout(S.style(k), S.style(o), `z${o}`); while (!B.over) B.step(); w += B.winner === 0 ? 1 : B.winner === null ? .5 : 0; n++ } console.log(Math.round(100 * w / n) + '%', k) })
}
