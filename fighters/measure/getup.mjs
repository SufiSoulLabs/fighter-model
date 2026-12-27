// How does the time on the ground end? node fighters/measure/getup.mjs [bouts] [A] [B,B...]   A = master (the usual) or a style. Follows every man who is taken down until both stand again. Real men get up about 7 times for 10 takedowns (mma.txt)
// Each stretch ends one way: "free" = the one below gets up and was never held; "after a hold" = held, then let go, both up; "turned" = he came on top; "tap" / "over" = the bout ended there
import { readFileSync } from 'fs'; import { open } from '../fighter.js'
const m = JSON.parse(readFileSync(new URL('../model.json', import.meta.url))), S = open(m), n = +(process.argv[2] ?? 60), A = process.argv[3] ?? 'master', DOWNS = 8
const who = a => a === 'master' ? S.master() : S.style(a), all = [{}, {}]
const row = (k, o, sec, bouts) => { const t = Object.values(o).reduce((a, b) => a + b, 0), q = [...sec].sort((a, b) => a - b), at = p => (q[Math.floor(p * q.length)] ?? 0).toFixed(1); console.log(k.padEnd(24), `taken down ${(t / bouts).toFixed(1)} a bout |`, ['free', 'after a hold', 'turned', 'tap', 'over'].map(w => `${w} ${t ? (100 * (o[w] ?? 0) / t).toFixed(0) : 0}%`).join(', '), `| seconds: middle ${at(.5)}, one of ten over ${at(.9)}`) }
for (const b of (process.argv[4] ?? [...m.mma.styles, 'mixed martial arts'].join()).split(',')) {
  const res = [{}, {}], sec = [[], []]
  for (let j = 0; j < n; j++) { const B = S.bout(who(A), who(b), (process.env.SEED ?? 'up') + j); let G = null
    while (!B.over) { const ev = B.step(); let end = null
      for (const x of ev) { if (!G && x.down && x.what !== 'turn') G = { low: 1 - x.who, t: B.t, held: false, turned: false }; else if (G) { if (x.what === 'hold') G.held = true; if (x.what === 'turn') G.turned = true; if (x.what === 'tap') end = 'tap' } }
      if (!G) continue
      if (!end && B.over) end = 'over'
      if (!end && B.t > G.t + .11 && B.fighters.every(f => f.phase < DOWNS)) end = G.turned ? 'turned' : G.held ? 'after a hold' : 'free'
      if (end) { all[G.low][end] = (all[G.low][end] ?? 0) + 1; res[G.low][end] = (res[G.low][end] ?? 0) + 1; sec[G.low].push(B.t - G.t); G = null } } }
  row(`${A} by ${b}`, res[0], sec[0], n); row(`${b} by ${A}`, res[1], sec[1], n) }
const T = [0, 1, 2].map(i => { const o = i < 2 ? all[i] : Object.fromEntries(Object.keys({ ...all[0], ...all[1] }).map(k => [k, (all[0][k] ?? 0) + (all[1][k] ?? 0)])), t = Object.values(o).reduce((a, b) => a + b, 0); return `${[A, 'the others', 'together'][i]} ${(100 * ((o.free ?? 0) + (o['after a hold'] ?? 0)) / (t || 1)).toFixed(0)}% of ${t}` })
console.log('GOT UP AGAIN (real MMA men about 70%):', T.join(' | '))
