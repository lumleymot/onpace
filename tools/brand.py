"""Onpace 2.0: the tortoise, plum and mint, Settings, a goal slider, a share picture and symbols. Applied to both copies."""
import re,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BODY='<g transform="translate(11.5 21.1) scale(.76)"><path d="M12 74V61C12 39 28 22 48 22S84 39 84 61V74Q84 77.5 80.5 77.5H15.5Q12 77.5 12 74Z" fill="#b94a30"/><path d="M39.5 26.5H56.5L61.5 39L48 47L34.5 39Z" fill="#ffb08c"/><path d="M34 28.5L29.5 40.5L18 44C21 37 27 31.5 34 28.5ZM62 28.5L66.5 40.5L78 44C75 37 69 31.5 62 28.5Z" fill="#f0835d"/><path d="M16.5 48.5L28 45L31 58L27 73.5H16V63C16 58 15.7 52.5 16.5 48.5ZM79.5 48.5L68 45L65 58L69 73.5H80V63C80 58 80.3 52.5 79.5 48.5Z" fill="#ffb08c"/><path d="M48 42C61 42 69 50 69 60.5C69 71 61 77.5 48 77.5S27 71 27 60.5C27 50 35 42 48 42Z" fill="#c8f25c"/><path d="M21 77.5C15.5 77.5 14 72.5 17.5 70C21 67.7 26.5 68.5 28.5 72C30 75 28.5 77.5 25.5 77.5ZM75 77.5C80.5 77.5 82 72.5 78.5 70C75 67.7 69.5 68.5 67.5 72C66 75 67.5 77.5 70.5 77.5Z" fill="#8cba36"/><circle cx="38" cy="59.5" r="10.4" fill="#fff6ee"/><circle cx="58" cy="59.5" r="10.4" fill="#fff6ee"/><circle cx="38.6" cy="59.5" r="4.8" fill="#2a1745"/><circle cx="57.4" cy="59.5" r="4.8" fill="#2a1745"/><path d="M44.3 71.5Q48 74.5 51.7 71.5" fill="none" stroke="#2a1745" stroke-width="2.3" stroke-linecap="round"/></g>'
MARK='<path d="M11.8 73.6A37 37 0 1 1 84.1 73.6" fill="none" stroke="#5b4283" stroke-width="7" stroke-linecap="round"/><path d="M11.8 73.6A37 37 0 0 1 70.7 36.8" fill="none" stroke="#6fe0cf" stroke-width="7" stroke-linecap="round"/><circle cx="70.8" cy="36.8" r="8" fill="#fff6ee"/><circle cx="70.8" cy="36.8" r="3.4" fill="#1f8f80"/>'+BODY
if 'icons' in sys.argv:
    from playwright.sync_api import sync_playwright
    from PIL import Image
    with sync_playwright() as pw:
        b=pw.chromium.launch(); p=b.new_page(viewport={'width':512,'height':512},device_scale_factor=2)
        for n,z in (('icon-512',1),('icon-512-maskable',.78)):
            p.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 96 96"><rect width="96" height="96" fill="#2a1745"/><g transform="translate({48-48*z} {48-50*z}) scale({z})">{MARK}</g></svg>'); p.screenshot(path='/tmp/ic.png'); im=Image.open('/tmp/ic.png').convert('RGB')
            for d in (R,R+'/start'):
                im.resize((512,512),Image.LANCZOS).save(f'{d}/{n}.png')
                if z==1: [im.resize((k,k),Image.LANCZOS).save(f'{d}/icon-{k}.png') for k in (180,192)]
        b.close()
CSS='''/* Onpace 2.0 */
.top, .hb { grid-template-columns: minmax(0, 1fr); } .hb-top { min-width: 0; text-transform: none; letter-spacing: 0; font-size: 13px; align-items: center; } .hb-top .who { display: flex; align-items: center; gap: 10px; min-width: 0; flex: 1; } .hb-top .who svg { width: 56px; height: 56px; flex: none; margin: -6px 0 -6px -8px; } .hb-top .who div { min-width: 0; } .hb-top .who b { display: block; font-family: var(--f-display); font-weight: 800; font-size: 24px; line-height: 1.05; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .hb-top .who span { color: #c3b5db; font-weight: 500; }
.ib { width: 44px; height: 44px; flex: none; border: 0; border-radius: 12px; background: none; color: var(--ink); display: inline-grid; place-items: center; padding: 0; } .ib[hidden] { display: none; } .ib svg, .ico { width: 22px; height: 22px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; display: block; flex: none; } .hb .ib { color: #6fe0cf; } .ib:hover { background: color-mix(in srgb, var(--accent) 18%, transparent); } .card .ib { color: var(--muted); }
.card .actions { align-items: center; } .btn .ico { display: inline-block; vertical-align: -5px; margin-right: 6px; width: 20px; height: 20px; }
.seg { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(0, 1fr); gap: 0; border-bottom: 2px solid var(--line); } .seg button { border: 0; border-bottom: 3px solid transparent; margin-bottom: -2px; background: none; color: var(--muted); font-weight: 600; font-size: 15px; min-height: 48px; padding: 0 4px; } .seg button[aria-pressed="true"] { color: var(--ink); border-bottom-color: var(--accent); font-weight: 700; } .seg.col { grid-auto-flow: row; }
.srow { display: flex; align-items: center; gap: 14px; width: 100%; min-height: 60px; border: 0; border-top: 1px solid var(--line); background: none; text-align: left; padding: 8px 0; color: var(--ink); } .srow .ico { color: var(--blue); width: 24px; height: 24px; } .srow b { display: block; font-size: 16px; } .srow span { font-size: 13px; color: var(--muted); } .srow > div { min-width: 0; }
.set { display: grid; gap: 22px; } .set h2 { margin-bottom: 2px; } .set .grp { display: grid; gap: 10px; } .set .grp.t { gap: 0; } .set h3 { margin-bottom: 4px; } .set ol { margin: 0 0 12px; padding-left: 20px; display: grid; gap: 6px; font-size: 14px; } .sure { border-top: 1px solid var(--line); padding: 12px 0; display: grid; gap: 6px; } .btn.danger { color: var(--bad); text-decoration-color: var(--bad); }
.gp { border-top: 0; padding-top: 0; } .gp .big { font-family: var(--f-display); font-weight: 800; font-size: 54px; line-height: 1; font-variant-numeric: tabular-nums; } .gp .rowx { display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; } .gp .fitn { min-height: 42px; font-size: 14px; } .gp .pcs { display: grid; grid-template-columns: 1fr auto auto; gap: 8px 14px; font-size: 14px; font-variant-numeric: tabular-nums; align-items: baseline; } .gp .pcs b { text-align: right; } .gp .pcs span:nth-child(3n+2) { color: var(--muted); text-align: right; } .gp .pcs .h { font-size: 12px; color: var(--muted); font-weight: 600; text-align: right; } .gp .ends { display: flex; justify-content: space-between; font-size: 12px; color: var(--muted); margin-top: -8px; }
.sr { -webkit-appearance: none; appearance: none; width: 100%; height: 44px; margin: 0; background: none; cursor: pointer; touch-action: pan-y; } .sr::-webkit-slider-runnable-track { height: 10px; border-radius: 5px; background: linear-gradient(90deg, #45c9b6 var(--p), var(--rail) var(--p)); } .sr::-moz-range-track { height: 10px; border-radius: 5px; background: linear-gradient(90deg, #45c9b6 var(--p), var(--rail) var(--p)); } .sr::-webkit-slider-thumb { -webkit-appearance: none; width: 30px; height: 30px; margin-top: -10px; border-radius: 50%; border: 2px solid #2a1745; background: radial-gradient(circle, #1f8f80 0 5px, #fff6ee 5.6px); box-shadow: 0 2px 5px rgba(42, 23, 69, .35); } .sr::-moz-range-thumb { width: 26px; height: 26px; border-radius: 50%; border: 2px solid #2a1745; background: radial-gradient(circle, #1f8f80 0 5px, #fff6ee 5.6px); }
.btn:disabled { opacity: .45; cursor: default; }
.shp { display: grid; gap: 12px; } .shp img { width: 100%; border-radius: 14px; display: block; aspect-ratio: 4 / 5; background: #2a1745; }
.bigger .app { zoom: 1.12; } .bigger .hb { margin-inline: -14.2px; } .suhb .hb-top .who b { font-size: 20px; }
@media (max-width: 340px) { .hb { padding-inline: 14px; } .hb-top .who b { font-size: 21px; } }
'''
LIGHT='''  --bg: #f5f2f9;
  --surface: #ffffff;
  --surface-2: #e7e0f1;
  --ink: #201634;
  --muted: #5c5370;
  --line: #d8cfe5;
  --rail: #d3c8e3;
  --accent: #45c9b6;
  --accent-ink: #0e2b28;
  --blue: #6240bd;
  --c-easy: #1c776b;
  --c-quality: #b0482b;
  --c-long: #6240bd;
  --c-parkrun: #665c7c;
  --c-test: #a62d6b;
  --c-race: #201634;
  --ok: #47771a;
  --bad: #b3261e;
'''
DARK='''--bg: #180d2a; --surface: #25163d; --surface-2: #35224f; --ink: #f3edfb; --muted: #b6a9cc; --line: #3d2b5b; --rail: #4d3a6e;
    --accent: #6fe0cf; --accent-ink: #0e2b28; --blue: #b79bff;
    --c-easy: #6fe0cf; --c-quality: #ffab88; --c-long: #b79bff; --c-parkrun: #b6a9cc; --c-test: #ff9ccb; --c-race: #f3edfb; --ok: #b4e04e; --bad: #ff9d92;
'''
JS=open(os.path.join(R,'tools','brand.js')).read()
UPD='''if ('serviceWorker' in navigator) {
    let had = !!navigator.serviceWorker.controller, due = false, reg = null;
    const typing = () => { const a = document.activeElement; return !!a && /^(INPUT|SELECT)$/.test(a.tagName) && a.type !== 'range'; };
    const fresh = () => { if (due && !typing() && state.tab !== 'setup') { due = false; location.reload(); } };
    /* a newer version loads itself, but never while something is being typed or a plan is being set up */
    navigator.serviceWorker.addEventListener('controllerchange', () => { if (had) { due = true; fresh(); } had = true; });
    document.addEventListener('focusout', () => setTimeout(fresh, 400));
    document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && reg) reg.update().catch(() => {}); });
    navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then((r) => { reg = r; r.update().catch(() => {}); }).catch(() => {});
  }'''
def build(path,own):
    s=open(path).read()
    if 'Onpace 2.0' in s: sys.exit(path+' is already done')
    def sub(a,b,n=1):
        nonlocal s
        c=s.count(a); assert c==n,(path,c,a[:100]); s=s.replace(a,b)
    # colours
    i=s.index('  --bg: #edf0f6;'); j=s.index('  --f-display:',i); s=s[:i]+LIGHT+s[j:]
    i=s.index('--bg: #0a111f;'); j=s.index('    color-scheme: dark;',i); s=s[:i]+DARK+s[j:]
    i=s.index('--bg: #0a111f;'); j=s.index('  color-scheme: dark;',i); s=s[:i]+DARK+s[j:]
    for a,b in (('#0a1428','#2a1745'),('#f5c21b','#6fe0cf'),('#e8edf8','#fff6ee'),('#a9b5cc','#c3b5db'),('#1c2947','#4a3370'),('#3a4a6e','#5b4283'),('#2b3a58','#4a3370'),('#6d7b98','#9a8bb8'),('#8b9ab8','#c3b5db')): s=s.replace(a,b)
    assert not re.search('#(edf0f6|0d1a33|f2b705|0a111f|1f4db8|7ea1f5)',s)
    i=s.rindex('</style>'); s=s[:i]+CSS+s[i:]
    # header
    a=s.index('<div class="hb-top"><span><b'); a=s.index('<div class="hb-top"><span><b',s.index('function hero()')); b=s.index('</span></div>\n    <div class="dial">',a)
    name="Leeds Half" if own else "${esc(SU.raceName || RACES[SU.race].name)}"
    s=s[:a]+'<div class="hb-top"><div class="who">${mark()}<div><b>'+name+'</b><span>Onpace · ${days} ${days === 1 ? \'day\' : \'days\'} to go</span></div></div>${ib(\'share\', \'share\', \'Share your progress\')}${state.tab === \'settings\' ? ib(\'back\', \'x\', \'Close settings\') : ib(\'settings\', \'gear\', \'Settings\')}</div>'+s[b+len('</span></div>'):]
    sub('<circle cx="${k[0]}" cy="${k[1]}" r="9" fill="#6fe0cf" stroke="#2a1745" stroke-width="4"/>','<circle cx="${k[0]}" cy="${k[1]}" r="12.5" fill="#2a1745"/><circle cx="${k[0]}" cy="${k[1]}" r="10" fill="#fff6ee"/><circle cx="${k[0]}" cy="${k[1]}" r="4.2" fill="#1f8f80"/>')
    if own:
        sub("const lo = 111 * 60, hi = 99 * 60;","const span = Math.max(BASE - GOAL, GOAL * 0.03), lo = GOAL + span * 1.5, hi = GOAL - span * 0.5;")
        sub('<span class="dl l">1:51</span><span class="dl r">1:39</span><span class="dl g">goal 1:42</span>','<span class="dl l">${hmm(lo)}</span><span class="dl r">${hmm(hi)}</span><span class="dl g">goal ${hmm(GOAL)}</span>')
        sub('against a goal of 1:42"','against a goal of ${hmm(GOAL)}"')
        sub("const BASE = 108 * 60, GOAL = 102 * 60, HALF = 13.109;","const BASE = 108 * 60, HALF = 13.109;")
        # the goal can move, and every pace that hangs off it moves too
        a=s.index('const PLAN = {'); s=s[:a]+OWNGOAL+s[a:]
        a=s.index("\n",s.index('const PLAN = {')); s=s[:a]+"\nregoal(PLAN);"+s[a:]
        a=s.index('function pacesView()'); h,t=s[:a],s[a:]
        for r in ('7:15–7:25','7:30–7:40','7:20–7:30','7:00–7:10','6:55–7:05','7:44–7:52','6:45–7:10','7:50–8:00'): t=t.replace("'"+r+"'","gp('"+r+"')")
        t=t.replace("<b>A</b> · Run 1:42</span><span class=\"mono\">${one('7:47')}","<b>A</b> · Run ${hmm(GOAL)}</span><span class=\"mono\">${one(mmss(GOAL / HALF))}").replace('1:42 is the aim','${hmm(GOAL)} is the aim'); s=h+t
        sub('<span class="mono">1:42 aim · 1:45 likely</span>','<span class="mono">${hmm(GOAL)} aim · 1:45 likely</span>')
    else:
        a=s.index('<div class="hb-top"><span><b',s.index('function suHead()')); b=s.index('</span>\n',a)
        s=s[:a]+'<div class="hb-top"><div class="who">${mark()}<div><b>Onpace</b><span>${SETUP ? \'Change your plan\' : \'Set up your plan\'}</span></div></div>'+s[b+len('</span>'):]
        sub('  <button role="tab" data-tab="setup" aria-selected="false">Set-up</button>\n','')
        sub('      <div class="actions"><button class="btn" data-a="setup">Change set-up</button></div>\n','')
    # runs a week and units live in Settings now
    a=s.index('      <h2 style="margin-top:8px">Runs a week</h2>'); b=s.index('    </div>',a); s=s[:a]+s[b:]
    s=re.sub(r"\n        <li><span>Units</span>.*?</li>","",s,count=1)
    # symbols
    sub('''<button class="btn quiet" data-a="panel" data-id="${s.id}" data-t="move">Move</button>''','''${ib('', 'move', 'Move to another day', `data-a="panel" data-id="${s.id}" data-t="move"`)}''')
    sub('''<button class="btn quiet" data-a="panel" data-id="${s.id}" data-t="skip">Skip</button>''','''${ib('', 'skip', 'Skip this run', `data-a="panel" data-id="${s.id}" data-t="skip"`)}''')
    sub('''<button class="btn" data-a="dl" data-id="${s.id}" ${state.dl && !done ? '' : 'hidden'}>Garmin file</button>''','''${ib('', 'watch', 'Save the Garmin file', `data-a="dl" data-id="${s.id}" ${state.dl && !done ? '' : 'hidden'}`)}''')
    sub(">Save week for Garmin</button>",">${ico('watch')}Week to Garmin</button>")
    sub("/* ---------- rendering ---------- */",JS.replace('@@MARK@@',MARK).replace('@@APP@@',"{ id: 'leeds', log: LS_KEY, unit: 'lhp-unit', runs: 'lhp-runs', look: 'lhp-look', big: 'lhp-big', goal: 'lhp-goal' }" if own else "{ id: 'start', log: LS_KEY, unit: 'onpace-start-unit', runs: 'onpace-start-runs', look: 'onpace-start-look', big: 'onpace-start-big', setup: SETUP_KEY }")+"\n/* ---------- rendering ---------- */")
    # pages
    if own: sub("$('#main').innerHTML = state.tab === 'week' ? weekView() : state.tab === 'plan' ? planView() : pacesView();","$('#main').innerHTML = shareCard() + (state.tab === 'settings' ? settingsView() : state.tab === 'week' ? weekView() : state.tab === 'plan' ? planView() : pacesView()); drawShot();")
    else: sub("gt(state.tab === 'week' ? weekView() : state.tab === 'plan' ? planView() : pacesView());","gt(shareCard() + (state.tab === 'settings' ? settingsView() : state.tab === 'week' ? weekView() : state.tab === 'plan' ? planView() : pacesView())); drawShot();")
    a=s.index('return `<section style="display:grid;gap:14px">',s.index('function pacesView()')); k='return `<section style="display:grid;gap:14px">'; s=s[:a]+k+'\n    ${goalPanel()}'+s[a+len(k):]
    sub("if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});",UPD)
    open(path,'w').write(s)
OWNGOAL='''const GOAL0 = 102 * 60, GOAL = (() => { try { const g = +localStorage.getItem('lhp-goal'); return g >= 4800 && g <= 6480 ? g : GOAL0; } catch (e) { return GOAL0; } })();
const secs = (t) => { const p = t.split(':').map(Number); return p[0] * 60 + p[1]; }, clock = (n) => Math.floor(n / 60) + ':' + String(Math.round(n % 60)).padStart(2, '0'), GSHIFT = Math.round((GOAL - GOAL0) / 13.109 / 5) * 5;
const gp = (r) => r.split('\\u2013').map((t) => clock(secs(t) + GSHIFT)).join('\\u2013');
/* Easy and steady paces follow where you are now, so they stay. Everything else follows the goal. */
function regoal(plan) {
  if (GOAL === GOAL0) return;
  const step = (t) => t.replace(/(\\d+(?:\\.\\d+)? (?:mi|min|s) )([^@,()]+?) @ (\\d:\\d\\d\\u2013\\d:\\d\\d)\\/mi/g, (m, a, n, r) => a + n + ' @ ' + (/easy|steady/.test(n) ? r : gp(r)) + '/mi');
  const eq = (t) => clock(Math.round(secs(t) * GOAL / GOAL0 / 5) * 5), big = Math.floor(GOAL / 3600) + ':' + String(Math.round(GOAL % 3600 / 60)).padStart(2, '0');
  const one = (t, rep) => { const m = t.match(/^(\\d+(?:\\.\\d+)?) (mi|min|s) (.+?)(?: @ (\\d+:\\d\\d)\\u2013(\\d+:\\d\\d)\\/mi)?$/); if (!m) return null; const n = m[3], pace = m[4] ? [secs(m[4]), secs(m[5]), ''] : null, inten = /warm/.test(n) ? 2 : /cool/.test(n) ? 3 : rep ? (/^(easy|jog)$/.test(n) ? 4 : 5) : 0, name = n[0].toUpperCase() + n.slice(1);
    return m[2] === 'mi' ? { k: 'd', name, mi: +m[1], pace, inten } : { k: 't', name, sec: +m[1] * (m[2] === 'min' ? 60 : 1), pace, inten }; };
  plan.weeks.forEach((w) => w.sessions.forEach((s) => {
    s.steps = s.steps.map(step);
    s.note = s.note.replace(/Aim for (\\d\\d:\\d\\d)/, (m, t) => 'Aim for ' + eq(t)).replace(/about (\\d\\d:\\d\\d)/, (m, t) => 'about ' + eq(t)).replace(/(\\d:\\d\\d) to (\\d:\\d\\d)/g, (m, a, b) => clock(secs(a) + GSHIFT) + ' to ' + clock(secs(b) + GSHIFT)).replace(/\\b1:42 is on/, big + ' is on');
    const st = s.steps.map((t) => { const r = t.match(/^(\\d+) \\u00d7 \\((.+)\\)$/); return r ? { k: 'r', n: +r[1], steps: r[2].split(', ').map((x) => one(x, true)) } : one(t); });
    if (st.every((x) => x && (x.k !== 'r' || x.steps.every(Boolean)))) { s.st = st; s.fit = null; }
  }));
}
'''
if 'pages' in sys.argv:
    build(R+'/index.html',True); build(R+'/start/index.html',False)
    for f,a,b in (('sw.js','onpace-11','onpace-12'),('start/sw.js','onpace-start-15','onpace-start-16'),('manifest.webmanifest','#0a1428','#2a1745'),('start/manifest.webmanifest','#0a1428','#2a1745')):
        x=open(f'{R}/{f}').read(); assert a in x,(f,a); open(f'{R}/{f}','w').write(x.replace(a,b))
