// Everybody is equally strong; only skill differs (the owner, 28 December: "all are equal and only their skills are different"). node fighters/par.mjs   The character net (odds.py) would make some styles hit harder than others; par undoes exactly that for every style with real habits: par = 1 / even. Writes par.json, stances.py puts it on the cards. Until 28 December par was turned until a style won half: that hid who fought badly (Greco-Roman wrestling hit nearly 7 times as hard, MMA 0.3). Who loses too often is taught (sense.json, tools/school.mjs), never made stronger
import { readFileSync, writeFileSync } from 'fs'; import { open } from './fighter.js'
const S = open(JSON.parse(readFileSync(new URL('model.json', import.meta.url)))), out = {}
for (const k of Object.keys(S.styles)) if (S.styles[k].lacks && S.styles[k].lean) out[k] = +(1 / S.even(S.style(k))).toFixed(3)
writeFileSync(new URL('par.json', import.meta.url), JSON.stringify(out, null, 1) + '\n')
