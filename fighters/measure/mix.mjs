// How the master spends his time against strangers (invented characters): node fighters/measure/mix.mjs [bouts], SEED for other ones, run it from the folder whose model.json is meant
import { readFileSync } from 'node:fs'; import { open } from '../fighter.js'
const S = open(JSON.parse(readFileSync(new URL('../model.json', import.meta.url)))), n = +(process.argv[2] ?? 100), seed = process.env.SEED ?? 'mix', use = {}; let steps = 0, won = 0
for (let j = 0; j < n; j++) { const B = S.bout(S.master(), S.card('nobody has met ' + seed + j), seed + j); while (!B.over) { B.step(); const s = B.fighters[0].style; use[s] = (use[s] ?? 0) + 1; steps++ } won += B.winner === 0 }
console.log(`strangers: wins ${(100 * won / n).toFixed(0)}% of ${n} |`, Object.entries(use).sort((a, b) => b[1] - a[1]).map(([k, v]) => `${k} ${(100 * v / steps).toFixed(0)}`).join(', '))
