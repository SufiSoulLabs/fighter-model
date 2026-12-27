// Does a rule of ours cripple one of the master's styles? node fighters/measure/alone.mjs [opponent style]   each of his six styles pure, and the master kept in that one style, 150 bouts each. A big gap = one of OUR rules for the master hurts it there
import { readFileSync } from 'fs'; import { open } from '../fighter.js'
const raw=readFileSync(new URL('../model.json', import.meta.url)),n=150,[o='boxing']=process.argv.slice(2)
const m0=JSON.parse(raw);for(const k of m0.mma.styles){const S=open(m0);let w=0;for(let j=0;j<n;j++){const B=S.bout(S.style(k),S.style(o),'al'+j);while(!B.over)B.step();w+=B.winner===0?1:B.winner===null?.5:0}
const m=JSON.parse(raw);m.mma.taste=m.mma.styles.map(s=>s===k?50:0);const Z=open(m);let v=0;for(let j=0;j<n;j++){const B=Z.bout(Z.master(),Z.style(o),'al'+j);while(!B.over)B.step();v+=B.winner===0?1:B.winner===null?.5:0}
console.log(o,'|',k,'pure',(100*w/n).toFixed(0),'| master only in it',(100*v/n).toFixed(0))}
