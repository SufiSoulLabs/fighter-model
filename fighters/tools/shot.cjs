// Photographs one blow, so a person can judge it: node fighters/tools/shot.cjs "shotokan" "goju-ryu" cross OUT   -> OUT-0.png to OUT-5.png, and what happened. Slowed down to a third.
// Or the whole test page, wide and phone: node fighters/tools/shot.cjs page OUT   Says how wide the page is against the screen, and every error.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), D = path.join(__dirname, '..'), a = process.argv.slice(2), T = { js: 'text/javascript', html: 'text/html', json: 'application/json' }
const s = http.createServer((q, r) => { const p = path.join(D, q.url === '/' ? 'index.html' : path.normalize(q.url.split('?')[0])); fs.readFile(p, (e, b) => { if (e) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': T[p.split('.').pop()] ?? 'text/plain' }); r.end(b) }) }).listen(0, async () => {
  const U = `http://localhost:${s.address().port}/`, b = await chromium.launch(), errs = []
  const open = async (width, height) => { const p = await b.newPage({ viewport: { width, height } }); p.on('pageerror', e => errs.push(e.message)); await p.goto(U); return p }
  if (a[0] === 'page') await Promise.all([[1200, 800], [390, 844]].map(async ([w, h]) => { const p = await open(w, h); await p.waitForTimeout(2500); await p.screenshot({ path: `${a[1]}-${w}.png` }); console.log('screen', w, 'page', await p.evaluate(() => document.documentElement.scrollWidth)) }))
  else {
    const [one, two, act, out] = a, p = await open(900, 420); await p.setContent('<body style="margin:0"><canvas id=c style="width:900px;height:420px"></canvas>')
    await p.evaluate(async ([one, two, act]) => {
      const { load } = await import('/fighter.js'), { theatre } = await import('/shadow.js'), S = await load('/model.json'), get = async u => (await fetch(u)).json(), raw = await get('/model.json')
      if (!S.actions.includes(act)) throw Error('no such blow: ' + act + '. There are: ' + S.actions.join(' '))
      const T = theatre(document.getElementById('c'), Object.assign(await get('/poses.json'), { stances: S.stances, body: await get('/body.json') })), B = S.bout(S.style(one), S.style(two), 'q3'), st = B.step.bind(B); let n = 0, hit = 0; window.log = []
      B.step = () => { n++; const gap = B.fighters[1].x - B.fighters[0].x, m = hit ? (n < hit + 14 ? 'wait' : null) : gap > 1 ? 'in' : (hit = n, window.at = 1, act), e = st(m ? { 0: m, 1: 'wait' } : {}); log.push(...e.map(x => x.what + ':' + (x.move ?? ''))); return e }; T.play(B, raw.moves, { pace: .3 })
    }, [one, two, act]); await p.waitForFunction(() => window.at, null, { polling: 10, timeout: 30000 })
    for (let i = 0; i < 6; i++) { await p.screenshot({ path: `${out}-${i}.png` }); await p.waitForTimeout(190) } console.log((await p.evaluate(() => log.slice(0, 4))).join(' '))
  }
  console.log(errs.length ? errs : 'no errors'); await b.close(); s.close() })
