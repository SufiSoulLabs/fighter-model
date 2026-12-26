// A real human body on the 22 points of a recording. body.json (body.py) holds the skin at rest for each measured build; here every bone turns with its points and takes the skin along.
// const f = flesh(bodyJson, bones); const b = f.build(card, 'sumo'); b.put(points) -> x y z of every skin point, metres, forward up left; f.faces: triangles
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], len = a => Math.hypot(a[0], a[1], a[2]), unit = a => { const l = len(a) || 1e-6; return [a[0] / l, a[1] / l, a[2] / l] }
const mul = (A, v) => [A[0] * v[0] + A[1] * v[1] + A[2] * v[2], A[3] * v[0] + A[4] * v[1] + A[5] * v[2], A[6] * v[0] + A[7] * v[1] + A[8] * v[2]], mm = (A, B) => { const o = new Array(9); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o[i * 3 + j] = A[i * 3] * B[j] + A[i * 3 + 1] * B[3 + j] + A[i * 3 + 2] * B[6 + j]; return o }, flip = A => [A[0], A[3], A[6], A[1], A[4], A[7], A[2], A[5], A[8]]
/** columns: forward, up, left */
const frame = (up, left) => { const u = unit(up), f = unit(cross(u, left)), l = cross(f, u); return [f[0], u[0], l[0], f[1], u[1], l[1], f[2], u[2], l[2]] }
/** the shortest turn from a to b */
const swing = (a, b) => { const c = cross(a, b), d = dot(a, b); if (d < -.9999) return [1, 0, 0, 0, -1, 0, 0, 0, -1]; const k = 1 / (1 + d), [x, y, z] = c; return [1 - k * (y * y + z * z), k * x * y - z, k * x * z + y, k * x * y + z, 1 - k * (x * x + z * z), k * y * z - x, k * x * z - y, k * y * z + x, 1 - k * (x * x + y * y)] }
const NEXT = { pelvis: 'spine_01', spine_01: 'spine_02', spine_02: 'spine_03', spine_03: 'neck_01', neck_01: 'Head' }, FROM = {}
for (const s of ['_l', '_r']) for (const [b, to, from] of [['clavicle', 'upperarm', 'spine_03'], ['upperarm', 'lowerarm', 'clavicle_'], ['lowerarm', 'hand', 'upperarm_'], ['thigh', 'calf', 'pelvis'], ['calf', 'foot', 'thigh_'], ['foot', 'ball', 'calf_']]) { NEXT[b + s] = to + s; FROM[b + s] = from.endsWith('_') ? from.slice(0, -1) + s : from }
FROM.neck_01 = 'spine_03'; const LIKE = { Head: 'neck_01', hand_l: 'lowerarm_l', hand_r: 'lowerarm_r', ball_l: 'foot_l', ball_r: 'foot_r' }, TRUNK = { pelvis: 1, spine_01: .7, spine_02: .35, spine_03: 0 }
const ORDER = [...Object.keys(TRUNK), 'neck_01', 'Head', ...['_l', '_r'].flatMap(s => ['clavicle', 'upperarm', 'lowerarm', 'hand', 'thigh', 'calf', 'foot', 'ball'].map(b => b + s))]
/** He keeps his eyes on the other one: nobody recorded where he looked, so the head turns towards forward on its neck, at most 70 degrees (healthy necks turn 73 to 75: pmc.ncbi.nlm.nih.gov/articles/PMC8029663), and less the more he lies */
const look = (N, rest) => {
  const up = mul(N, [0, 1, 0]), upright = Math.max(0, Math.min(1, up[1] * 1.5)), U = unit([up[0], up[1] + 1, up[2]]), T = mm(frame(U, cross([1, 0, 0], U)), flip(rest.F.spine_03)), D = mm(T, flip(N)), a = Math.acos(Math.max(-1, Math.min(1, (D[0] + D[4] + D[8] - 1) / 2))), k = Math.min(1.22, a) * upright
  if (a < .01) return N; const [x, y, z] = unit([D[7] - D[5], D[2] - D[6], D[3] - D[1]]), c = Math.cos(k), s = Math.sin(k), q = 1 - c; return mm([c + q * x * x, q * x * y - s * z, q * x * z + s * y, q * x * y + s * z, c + q * y * y, q * y * z - s * x, q * x * z - s * y, q * y * z + s * x, c + q * z * z], N)
}
export function flesh(J, bones) {
  const I = Object.fromEntries(bones.map((b, i) => [b, i])), m = J.bones.map(b => I[b]), N = J.bone.length / 3, bone = J.bone.map(b => m[b]), much = J.much.map(x => x / 100), P = (q, b) => { const k = I[b] * 3; return [q[k], q[k + 1], q[k + 2]] }
  const HIPS = q => sub(P(q, 'thigh_l'), P(q, 'thigh_r')), SHO = q => sub(P(q, 'upperarm_l'), P(q, 'upperarm_r')), names = Object.keys(J.builds)
  /** how every bone is turned, and how long it is */
  function turns(q, rest) {
    const R = {}, L = {}, h = unit(HIPS(q)), s = unit(SHO(q))
    for (const b of ORDER) {
      if (LIKE[b]) { R[b] = rest && b === 'Head' ? look(R.neck_01, rest) : R[LIKE[b]]; L[b] = 1; continue }
      const d = sub(P(q, NEXT[b]), P(q, b)); L[b] = len(d)
      if (b in TRUNK) { const w = TRUNK[b], F = frame(d, [h[0] * w + s[0] * (1 - w), h[1] * w + s[1] * (1 - w), h[2] * w + s[2] * (1 - w)]); R[b] = rest ? mm(F, flip(rest.F[b])) : F }
      else if (rest) { const up = R[FROM[b]]; R[b] = mm(swing(unit(mul(up, rest.d[b])), unit(d)), up) }
    }
    return { R, L }
  }
  function make(v, at, g) {      // v: skin at rest, at: joints at rest, g: size of this body beside the recorded one
    const q = new Float32Array(bones.length * 3); J.bones.forEach((b, i) => { for (let k = 0; k < 3; k++) q[I[b] * 3 + k] = at[i * 3 + k] }); const F0 = turns(q), rest = { F: F0.R, d: {}, L: {} }; for (const b in NEXT) { const d = sub(P(q, NEXT[b]), P(q, b)); rest.L[b] = len(d); rest.d[b] = unit(d) }
    const o = new Float32Array(N * 9), al = new Float32Array(N * 3), out = new Float32Array(N * 3), M = new Float32Array(bones.length * 9), D = new Float32Array(bones.length * 3), dir = bones.map(b => rest.d[b])
    const load = v => { for (let i = 0; i < N; i++) for (let k = 0; k < 3; k++) { const b = bone[i * 3 + k], x = v[i * 3] - q[b * 3], y = v[i * 3 + 1] - q[b * 3 + 1], z = v[i * 3 + 2] - q[b * 3 + 2], j = i * 9 + k * 3, d = dir[b], a = d ? x * d[0] + y * d[1] + z * d[2] : 0; al[i * 3 + k] = a; o[j] = d ? (x - a * d[0]) * g : x * g; o[j + 1] = d ? (y - a * d[1]) * g : y * g; o[j + 2] = d ? (z - a * d[2]) * g : z * g } }; load(v)
    return { load, put(p) {
      const { R, L } = turns(p, rest); for (const b of ORDER) { const i = I[b], r = R[b]; for (let k = 0; k < 9; k++) M[i * 9 + k] = r[k]; if (rest.d[b]) { const e = mul(r, rest.d[b]), s = L[b] / rest.L[b]; for (let k = 0; k < 3; k++) D[i * 3 + k] = e[k] * s } }
      for (let i = 0; i < N; i++) { let X = 0, Y = 0, Z = 0; for (let k = 0; k < 3; k++) { const w = much[i * 3 + k]; if (!w) continue; const b = bone[i * 3 + k], j = i * 9 + k * 3, x = o[j], y = o[j + 1], z = o[j + 2], c = b * 9, a = al[i * 3 + k], e = b * 3; X += w * (p[e] + M[c] * x + M[c + 1] * y + M[c + 2] * z + a * D[e]); Y += w * (p[e + 1] + M[c + 3] * x + M[c + 4] * y + M[c + 5] * z + a * D[e + 1]); Z += w * (p[e + 2] + M[c + 6] * x + M[c + 7] * y + M[c + 8] * z + a * D[e + 2]) } out[i * 3] = X; out[i * 3 + 1] = Y; out[i * 3 + 2] = Z }
      return out } }
  }
  return { faces: J.faces, points: N, names,
    /** the measured build of his style; else between judo and sumo by the weight on the card. open: hands that take hold, not fists. legs: thigh and shin of the recorded body together */
    build(card, style, { open = false, legs = .886 } = {}) {
      const own = names.find(n => J.builds[n].styles.includes(style)), w = own ? 0 : Math.max(0, Math.min(1, card.weight ?? 0)), a = J.builds[own ?? 'judo'], b = J.builds.sumo, blend = (x, y) => x.map((k, i) => (k + (y[i] - k) * w) / 1000), at = blend(a.at, b.at), v = blend(a.fist, b.fist), o = blend(a.open, b.open), q = b => J.bones.indexOf(b) * 3, far = (x, y) => Math.hypot(at[q(x)] - at[q(y)], at[q(x) + 1] - at[q(y) + 1], at[q(x) + 2] - at[q(y) + 2]), g = legs / (far('thigh_l', 'calf_l') + far('calf_l', 'foot_l'))
      const spread = v.slice(); J.hand.forEach((i, k) => { for (let j = 0; j < 3; j++) spread[i * 3 + j] = o[k * 3 + j] }); const B = make(open ? spread : v, at, g); let now = open; return { put: B.put, hands(o) { if (o !== now) { B.load(o ? spread : v); now = o } } }
    } }
}
