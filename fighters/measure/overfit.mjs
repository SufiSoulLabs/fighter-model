// Has the MMA master only learned his opponents by heart? node fighters/measure/overfit.mjs [bouts]
// Against invented characters (random cards, never in any style list), he is laid beside: one single style all the time, and the same master choosing blindly (heat 1000). All with the same average body and the same seeds
import { readFileSync } from 'fs'; import { open } from '../fighter.js'
const m = JSON.parse(readFileSync(new URL('../model.json', import.meta.url))), n = +(process.argv[2] ?? 400), S = open(m), blind = open({ ...m, mma: { ...m.mma, heat: 1000 } }), all = Object.keys(S.styles).filter(k => S.styles[k].lean && !m.mma.styles.includes(k))
const run = (Z, him, foe) => { let w = 0; for (let j = 0; j < n; j++) { const B = Z.bout(him(Z), foe(Z, j), 'of' + j); while (!B.over) B.step(); w += B.winner === 0 ? 1 : B.winner === null ? .5 : 0 } return (100 * w / n).toFixed(0).padStart(4) + '%' }
const one = s => Z => Z.card({ ...Z.styles[s], name: s, weight: 0, size: 0 }), foes = { 'invented characters': (Z, j) => Z.card('nobody has met ' + j), 'other real styles': (Z, j) => Z.style(all[j % all.length]), 'his own six styles': (Z, j) => Z.style(m.mma.styles[j % 6]) }
console.log('against'.padEnd(22), ['master', 'blind', ...m.mma.styles].map(x => x.split(' ').pop().slice(0, 9).padStart(10)).join('')); for (const [k, f] of Object.entries(foes)) console.log(k.padEnd(22), [run(S, Z => Z.master(), f), run(blind, Z => Z.master(), f), ...m.mma.styles.map(s => run(S, one(s), f))].map(x => x.padStart(10)).join(''))
console.log('other real styles:', all.join(', '))
