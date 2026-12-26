// The director of a fight for the camera. Plays many takes of the same two fighters, keeps the best one, and plans every shot before it is filmed.
//   const take = best(school, school.master(), school.style('muay thai'), { seconds: 60 })   -> { seed, seconds, ev, len, winner, score }
//   const shots = plan(take)                                                                   -> [{ from, to, kind, ... }], slow(take) -> moments in slow motion
// Where it comes from: Hong Kong fights are built as pause, burst, pause, out of pictures nobody can misread (David Bordwell, Planet Hong Kong, chapter 8; davidbordwell.net/blog/?p=3208, read through a search only).
// Jackie Chan's wide pictures hold the blow and what it does in the same frame (thedailystar.net/shout/news/jackie-chan-maestro-comedy-action-3130776). Real MMA rests 2 to 4 times as long as it strikes (Del Vecchio and others, 2011).
// All the numbers below are OUR OWN RULES, to be judged by eye.
const BIG = new Set(['throw', 'turn'])
export function play(S, a, b, seed, seconds) { const B = S.bout(a, b, seed, 3.2, { seconds }), ev = []; while (!B.over) for (const e of B.step()) ev.push({ ...e, t: B.t, hp: B.fighters.map(f => f.hp) }); return { a, b, seed, seconds, ev, len: B.t, winner: B.winner } }
/** What makes a take worth filming: many different moves that land, throws, the lead changing hands, an ending with a big blow, close to the length asked for, few blows at nothing */
export function score(k) {
  const of = w => k.ev.filter(e => e.what === w), land = [...of('hit'), ...of('throw')], kinds = new Set(land.map(e => e.move)).size, tries = of('miss').length + land.length + of('blocked').length + of('ducked').length; let lead = 0, was = 0; for (const e of land) { const d = Math.sign(e.hp[0] - e.hp[1]); if (d && was && d !== was) lead++; if (d) was = d }
  const last = [...k.ev].reverse().find(e => ['hit', 'throw', 'tap'].includes(e.what)), end = !last || k.winner === null ? -6 : last.what === 'throw' ? 3 : last.what === 'tap' ? 1 : last.damage > 7 ? 3 : 0
  return kinds * 1.2 + Math.min(4, of('throw').length) * 1.2 + Math.min(2, of('turn').length) * 1.5 + Math.min(3, lead) * 1.5 + end + 4 * land.length / Math.max(1, tries) - Math.abs(k.len - k.seconds) / 6 - Math.max(0, of('hold').length - 3)
}
export function best(S, a, b, { seconds = 60, takes = 40, name = 'take', winner } = {}) { let top = null; for (let i = 0; i < takes; i++) { const k = play(S, a, b, `${name}${i}`, seconds); k.score = score(k) - (winner != null && k.winner !== winner ? 50 : 0); if (!top || k.score > top.score) top = k } return top }
/** The moments shown slowly: the last blow and at most two before it, well apart. rate: how much slower */
export function slow(k) {
  const land = k.ev.filter(e => e.what === 'throw' || e.what === 'hit' && e.damage > 5), last = [...k.ev].reverse().find(e => ['hit', 'throw'].includes(e.what)), out = k.ev.some(e => e.what === 'tap') ? [] : [{ t: last.t, rate: .28, from: .25, to: .55 }]
  for (const e of land.sort((x, y) => (BIG.has(y.what) - BIG.has(x.what)) || y.damage - x.damage)) { if (out.length >= 3) break; if (out.every(o => Math.abs(o.t - e.t) > 9)) out.push({ t: e.t, rate: .4, from: .15, to: .4 }) } return out
}
export const pace = L => t => { let v = 1; for (const s of L) { const k = t < s.t - s.from ? (s.t - s.from - t) / .15 : t > s.t + s.to ? (t - s.t - s.to) / .3 : 0; v = Math.min(v, s.rate + (1 - s.rate) * Math.min(1, k)) } return v }
/** The shots. az: how far round from the pure side view, degrees (never past 75 either way: the camera stays on one side of the two, so left stays left). up: height of the camera. room: metres seen beside them. on: who is looked at */
const LOOK = {
  open: { az: -24, up: .5, room: 2.2, lens: 34, push: -.9 }, side: { az: 6, up: 1.05, room: .75, lens: 38, push: -.12 }, low: { az: -30, up: .38, room: .65, lens: 34, push: -.1 }, three: { az: 34, up: 1.45, room: .7, lens: 36, push: -.1 }, wide: { az: 14, up: .7, room: 1.2, lens: 36, push: -.2 },
  over0: { az: -66, up: 1.5, room: .55, lens: 32, on: 1, push: -.15 }, over1: { az: 66, up: 1.5, room: .55, lens: 32, on: 0, push: -.15 }, round: { az: -20, up: .9, room: .8, lens: 34, turn: 9, push: -.2 }, close: { az: 20, up: 1.5, room: -.1, lens: 26, on: 0, near: true }, end: { az: 22, up: .45, room: 1.5, lens: 34, push: -.5 }
}
export function plan(k) {
  const cuts = [{ t: -9, kind: 'open' }], beats = k.ev.filter(e => e.what === 'burst' || e.what === 'pause'), busy = t => k.ev.some(e => ['hit', 'blocked', 'throw', 'hold', 'turn', 'start', 'miss', 'ducked'].includes(e.what) && e.t > t - .45 && e.t < t + .35 || ['throw', 'turn', 'hold'].includes(e.what) && t > e.t && t < e.t + (e.down ?? e.lasts ?? 0))
  const quiet = (t, far = 1.2) => { for (let d = 0; d < far; d += .1) if (!busy(t + d)) return t + d; return null }, B = ['side', 'low', 'three', 'wide'], P = ['over0', 'round', 'over1', 'round']; let b = 0, p = 0
  const cut = (t, kind) => { if (t !== null && t - cuts.at(-1).t > 1.6 && kind !== cuts.at(-1).kind) { cuts.push({ t, kind }); return true } }
  beats.forEach((e, i) => { const next = beats[i + 1]?.t ?? k.len, down = k.ev.some(x => (x.what === 'throw' || x.what === 'turn') && x.t >= e.t && x.t < next)
    if (e.what === 'burst') { cut(e.t - .25, down ? (b++ % 2 ? 'low' : 'wide') : B[b++ % 4]); if (next - e.t > 5) cut(quiet(e.t + 3, 1.5), B[b++ % 4]) } else if (next - e.t > 1.8) { const t = quiet(e.t + .5); cut(t, P[p++ % 4]); if (next - e.t > 5.5) cut(e.t + 3.4, P[p++ % 4]) } })
  const final = k.ev.at(-1).t; while (cuts.length > 1 && cuts.at(-1).t > final - 1.2) cuts.pop(); if (!['wide', 'low'].includes(cuts.at(-1).kind)) cut(quiet(final - 2.2, 1), 'low')
  return cuts.map((c, i) => ({ ...LOOK[c.kind], kind: c.kind, from: c.t, to: cuts[i + 1]?.t ?? final + 3 }))
}
