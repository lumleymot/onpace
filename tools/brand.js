/* ---------- Onpace 2.0: mark, symbols, settings, goal slider, share picture ---------- */
const VERSION = '2.0.0', APP = @@APP@@, HOME = 'lumleymot.github.io/onpace/start';
const MARK = `@@MARK@@`;
const mark = () => '<svg viewBox="4 20 88 66" aria-hidden="true">' + MARK + '</svg>';
const ICO = {
  gear: '<circle cx="12" cy="12" r="3.2"/><path d="M19.4 15a1.7 1.7 0 00.34 1.87l.06.06a2 2 0 11-2.83 2.83l-.06-.06a1.7 1.7 0 00-2.9 1.2V21a2 2 0 11-4 0v-.09a1.7 1.7 0 00-2.9-1.2l-.06.06a2 2 0 11-2.83-2.83l.06-.06a1.7 1.7 0 00-1.2-2.9H3a2 2 0 110-4h.09a1.7 1.7 0 001.2-2.9l-.06-.06a2 2 0 112.83-2.83l.06.06a1.7 1.7 0 002.9-1.2V3a2 2 0 114 0v.09a1.7 1.7 0 002.9 1.2l.06-.06a2 2 0 112.83 2.83l-.06.06a1.7 1.7 0 001.2 2.9H21a2 2 0 110 4h-.09a1.7 1.7 0 00-1.51 1z"/>',
  x: '<path d="M6 6l12 12M18 6L6 18"/>', share: '<path d="M12 15V3M8 7l4-4 4 4M5 12v8h14v-8"/>', move: '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M9 15h6M13 13l2 2-2 2"/>', skip: '<path d="M5 5l9 7-9 7zM18 5v14"/>', watch: '<rect x="7" y="7" width="10" height="10" rx="3"/><path d="M9 7l.7-4h4.600l.7 4M9 17l.7 4h4.600l.7-4M12 10v4M10.300 12.500L12 14.200l1.700-1.700"/>',
  file: '<path d="M12 3v11M8 10.5l4 4 4-4M4 17v3h16v-3"/>', open: '<path d="M3 19V6h6l2 2h8v3M3 19l3-8h16l-3 8z"/>', bin: '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5"/>', idea: '<path d="M9 18h6M10 21h4M12 3a6 6 0 00-3.6 10.8c.7.5 1.1 1.3 1.1 2.1V16h5v-.1c0-.8.4-1.6 1.1-2.1A6 6 0 0012 3z"/>', pen: '<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>', reset: '<path d="M5 5v5h5M5.6 10A7.5 7.5 0 1112 19.5"/>'
};
const ico = (n) => '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">' + ICO[n] + '</svg>';
const ib = (x, icon, label, attrs) => `<button class="ib" ${x ? `data-x="${x}"` : ''} ${attrs || ''} aria-label="${label}" title="${label}"><svg viewBox="0 0 24 24" aria-hidden="true">${ICO[icon]}</svg></button>`;
const keep = (k, v) => { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); return true; } catch (e) { return false; } };
const got = (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } };

/* look and text size */
let look = ['light', 'dark'].includes(got(APP.look)) ? got(APP.look) : 'auto', big = got(APP.big) === '1';
function dress() { const r = document.documentElement; if (look === 'auto') r.removeAttribute('data-theme'); else r.dataset.theme = look; r.classList.toggle('bigger', big); }
dress();
const seg = (x, opts, on, cls) => `<div class="seg ${cls || ''}" role="group">${opts.map((o) => `<button data-x="${x}" data-v="${o[0]}" aria-pressed="${o[0] === on}">${o[1]}</button>`).join('')}</div>`;
const srow = (x, icon, title, line) => `<button class="srow" data-x="${x}">${ico(icon)}<div><b>${title}</b>${line ? `<span>${line}</span>` : ''}</div></button>`;
const nRuns = () => Object.keys(state.log).filter(isDone).length;
function settingsView() {
  const n = nRuns();
  return `<section class="set"><h2>Settings</h2>
    ${APP.setup ? `<div class="grp t"><h3>Your plan</h3>${srow('replan', 'pen', 'Change your plan', 'A different race, target or week')}</div>` : ''}
    <div class="grp"><h3>Distances</h3>${seg('unit', [['mi', 'Miles'], ['km', 'Kilometres']], state.unit)}</div>
    <div class="grp"><h3>Runs a week</h3>${seg('runs', Object.keys(RUNS).map((k) => [k, RUNS[k]]), state.runs)}<p class="sub">${RUNS_HELP[state.runs]} The dial and points follow this.</p></div>
    <div class="grp"><h3>Look</h3>${seg('look', [['light', 'Light'], ['dark', 'Dark'], ['auto', 'Match phone']], look)}</div>
    <div class="grp"><h3>Text size</h3>${seg('size', [['0', 'Normal'], ['1', 'Larger']], big ? '1' : '0')}</div>
    <div class="grp t"><h3>Your training log</h3><p class="sub">${n ? n + (n === 1 ? ' run' : ' runs') + ' logged, kept on this device only.' : 'Nothing logged yet. Runs are kept on this device only.'}</p>
      ${srow('save', 'file', 'Save a file', 'A backup, or to move to another phone')}${srow('load', 'open', 'Open a file', 'Replaces what is here now')}
      ${n ? (state.sureClear ? `<div class="sure" id="sure"><b>Clear ${n} logged ${n === 1 ? 'run' : 'runs'}?</b><span class="sub">This cannot be undone. Your plan stays.</span><div class="actions"><button class="btn" data-x="clearno">Keep them</button><button class="btn danger" data-x="clearyes">Clear them</button></div></div>` : srow('clear', 'bin', 'Clear logged runs', 'Your plan stays as it is')) : ''}</div>
    <div class="grp t"><h3>Help and sharing</h3>${srow('how', 'idea', 'How it works')}${state.how ? '<ol id="how"><li><b>Week.</b> Run what it says, then tap Log this run.</li><li><b>The dial.</b> It shows the time you are on track for. Test runs move it on, missed key runs pull it back.</li><li><b>Paces.</b> Slide your goal to see what it asks of you.</li></ol>' : ''}${srow('tell', 'share', 'Tell someone about Onpace', 'Sends the link, not your runs')}</div>
    <div class="grp"><h3>About</h3><p class="sub">No sign-up. A planning aid, not coaching or medical advice. If you are new to running or have a health condition, check with a doctor first. Version ${VERSION}.</p></div></section>`;
}

/* the log, in a file */
function saveLog() {
  const o = { app: 'Onpace', v: 1, copy: APP.id, saved: new Date().toISOString(), log: state.log, unit: state.unit, runs: state.runs };
  if (APP.setup) o.setup = SETUP; if (APP.goal) o.goal = GOAL;
  const u = URL.createObjectURL(new Blob([JSON.stringify(o)], { type: 'application/json' })), l = document.createElement('a');
  l.href = u; l.download = 'onpace-' + todayISO + '.json'; document.body.appendChild(l); l.click(); l.remove(); setTimeout(() => URL.revokeObjectURL(u), 4000); toast('Saved ' + l.download + '. Look in your downloads.');
}
function readLog(text) {
  let o; try { o = JSON.parse(text); } catch (e) { return 'That is not an Onpace file.'; }
  if (!o || o.app !== 'Onpace' || !o.log || typeof o.log !== 'object' || Array.isArray(o.log)) return 'That is not an Onpace file.';
  if (o.copy !== APP.id) return 'That file is from a different Onpace plan.';
  if (APP.setup && !(o.setup && /^\d{4}-\d\d-\d\d$/.test(o.setup.raceDate) && /^\d{4}-\d\d-\d\d$/.test(o.setup.start) && o.setup.nowSec > 0 && o.setup.goalSec > 0 && RACES[o.setup.race])) return 'That file has no plan in it.';
  const log = {}; Object.keys(o.log).forEach((k) => { const v = o.log[k]; if ((k === 'ease' || /^r\d\d-[a-z]{3}$/.test(k)) && v && typeof v === 'object') log[k] = v; });
  if (!keep(APP.log, JSON.stringify(log))) return 'This browser will not let Onpace save. Turn off private browsing and try again.';
  if (o.unit === 'km' || o.unit === 'mi') keep(APP.unit, o.unit); if (RUNS[o.runs]) keep(APP.runs, o.runs);
  if (APP.setup) keep(APP.setup, JSON.stringify(o.setup)); if (APP.goal && o.goal > 0) keep(APP.goal, String(o.goal));
  return '';
}
function loadLog() {
  const f = document.createElement('input'); f.type = 'file'; f.accept = 'application/json,.json'; f.id = 'logfile'; f.hidden = true; document.body.appendChild(f);
  f.addEventListener('change', () => { const x = f.files[0]; f.remove(); if (!x) return; x.text().then((t) => { const bad = readLog(t); if (bad) toast(bad); else land('week', 'Your log is back.'); }); }); f.click();
}
/* reload, then open on the right page with a message */
function land(tab, msg) { try { sessionStorage.setItem('onpace-land', JSON.stringify([tab, msg])); } catch (e) { /* opens on the week instead */ } location.replace(location.pathname); }

/* the goal slider. Right is quicker, the same way round as the dial. */
const GSTEP = HALF > 10 ? 30 : 15, GMAX = Math.floor(BASE / GSTEP) * GSTEP, GMIN = Math.ceil(BASE * 0.88 / GSTEP) * GSTEP;
let tryGoal = GOAL;
const longT = (sec) => { const h = Math.floor(sec / 3600), m = Math.floor(sec % 3600 / 60), x = Math.round(sec % 60); return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(x).padStart(2, '0'); };
function goalPaces(goal) {
  const t = goal * Math.pow(13.109 / HALF, 1.06) / 13.109, rp = goal / HALF, r5g = (n) => Math.round(n / 5) * 5, R = (a, b) => conv(mmss(r5g(a)) + '\u2013' + mmss(r5g(b)) + '/mi').replace(/\/(mi|km)$/, '');
  return [['Race pace', conv(mmss(rp) + '\u2013' + mmss(rp) + '/mi').split('\u2013')[0]], ['Threshold', R(t - 17, t - 7)], ['10k effort', R(t - 32, t - 22)], ['5k intervals', R(t - 47, t - 37)]];
}
function goalRead(g) {
  const pc = (BASE - g) / BASE * 100, e = estimate(), gap = e.sec - g;
  const note = pc < 0.5 ? 'The same as where you started.' : (Math.round(pc * 10) / 10) + '% quicker than where you started. ' + (pc < 3 ? 'A steady aim.' : pc <= 6.5 ? 'About what Onpace suggests.' : pc <= 9 ? 'More than Onpace suggests. Expect to need most of the hard runs.' : 'Close to the most Onpace allows. A lot would have to go right.');
  return { note, gap: gap > 30 ? mmss(gap) + ' to find from what you are on track for.' : gap < -30 ? mmss(-gap) + ' slower than you are on track for.' : 'What you are on track for now.' };
}
function goalPanel() {
  const g = tryGoal, a = goalPaces(GOAL), b = goalPaces(g), r = goalRead(g), same = g === GOAL;
  return `<div class="panel gp"><h2>Try a goal</h2><div class="rowx"><div><span class="sub">${same ? 'Your goal now' : 'If you went for'}</span><div class="big" id="gp-t">${longT(g)}</div></div><button class="ib" data-x="goalback" aria-label="Back to your goal" title="Back to your goal" style="visibility:${same ? 'hidden' : 'visible'}"><svg viewBox="0 0 24 24" aria-hidden="true">${ICO.reset}</svg></button></div>
    <input type="range" class="sr" id="gp-s" min="0" max="${GMAX - GMIN}" step="${GSTEP}" value="${Math.min(GMAX - GMIN, Math.max(0, GMAX - g))}" aria-label="Goal time" aria-valuetext="${longT(g)}" style="--p:${(GMAX - g) / (GMAX - GMIN) * 100}%"><div class="ends"><span>${longT(GMAX)}</span><span>${longT(GMIN)}</span></div>
    <p class="fitn" id="gp-n">${r.note} ${r.gap}</p>
    <div class="pcs"><span></span><span class="h">Now</span><span class="h">With this</span>${b.map((p, i) => `<span>${p[0]}</span><span>${a[i][1]}</span><b data-gp="${i}">${p[1]}</b>`).join('')}</div>
    <div class="actions"><button class="btn primary" data-x="goalset" id="gp-set" ${same ? 'disabled' : ''}>Make this my goal</button></div><p class="sub">Your hard run paces, test targets and Garmin files change. Easy runs and logged runs stay as they are.</p></div>`;
}
function goalLive() {
  const g = tryGoal, r = goalRead(g), same = g === GOAL, s = $('#gp-s'); if (!s) return;
  $('#gp-t').textContent = longT(g); $('#gp-t').previousElementSibling.textContent = same ? 'Your goal now' : 'If you went for'; $('#gp-n').textContent = r.note + ' ' + r.gap;
  goalPaces(g).forEach((p, i) => { document.querySelector('[data-gp="' + i + '"]').textContent = p[1]; });
  s.style.setProperty('--p', (GMAX - g) / (GMAX - GMIN) * 100 + '%'); s.setAttribute('aria-valuetext', longT(g)); $('#gp-set').disabled = same; document.querySelector('[data-x=goalback]').style.visibility = same ? 'hidden' : 'visible';
}
function goalSet() {
  if (tryGoal === GOAL) return;
  const ok = APP.setup ? (SETUP ? keep(APP.setup, JSON.stringify({ ...SETUP, goalSec: tryGoal })) : false) : keep(APP.goal, String(tryGoal));
  if (!ok) { toast('That could not be saved on this device.'); return; }
  land('paces', 'Your goal is now ' + longT(tryGoal) + '.');
}

/* a picture of progress */
let shotURL = '';
function shareCard() {
  if (!state.share) return '';
  let can = false; try { can = !!(navigator.canShare && navigator.canShare({ files: [new File([new Blob(['x'], { type: 'image/png' })], 'x.png', { type: 'image/png' })] })); } catch (e) { can = false; }
  return `<section class="shp" id="shp"><div style="display:flex;justify-content:space-between;align-items:center"><h2>Your picture</h2>${ib('shut', 'x', 'Close the picture')}</div>${seg('times', [['1', 'With times'], ['0', 'Leave times out']], state.noTimes ? '0' : '1')}<img id="shot" alt="A picture of your progress, ready to share"><div class="actions"><button class="btn primary" data-x="sharego">${ico('share')}${can ? 'Share' : 'Save the picture'}</button></div><p class="sub">Nothing is sent until you choose who to send it to.</p></section>`;
}
function drawShot() {
  const im = $('#shot'); if (!im) return;
  const logo = new Image(); logo.onload = () => {
    const c = document.createElement('canvas'), x = c.getContext('2d'), F = getComputedStyle(document.body).fontFamily, D = getComputedStyle($('h2')).fontFamily; c.width = 1080; c.height = 1350;
    const say = (t, px, py, sz, w, col, al, fam) => { x.font = w + ' ' + sz + 'px ' + (fam || F); x.fillStyle = col; x.textAlign = al || 'left'; x.fillText(t, px, py); };
    const e = estimate(), t = totals(), days = Math.max(0, Math.round((raceD - today) / DAY_MS)), span = Math.max(BASE - GOAL, GOAL * 0.03), lo = GOAL + span * 1.5, hi = GOAL - span * 0.5, times = !state.noTimes, f = Math.max(0.02, Math.min(1, times ? (lo - e.sec) / (lo - hi) : t.doneReq / Math.max(1, t.req)));
    x.fillStyle = '#2a1745'; x.fillRect(0, 0, 1080, 1350); x.drawImage(logo, 50, 48, 190, 142.5);
    let nm = document.querySelector('.hb-top .who b').textContent; x.font = '800 62px ' + D; while (nm.length > 4 && x.measureText(nm).width > 770) nm = nm.slice(0, -2).trim() + '\u2026';
    say(nm, 262, 122, 62, 800, '#fff', 'left', D); say(days + (days === 1 ? ' day' : ' days') + ' to go', 262, 172, 34, 500, '#c3b5db');
    const cx = 540, cy = 730, r = 370, a0 = Math.PI, a = a0 + Math.PI * f; x.lineCap = 'round'; x.lineWidth = 44; x.strokeStyle = '#5b4283'; x.beginPath(); x.arc(cx, cy, r, a0, 2 * Math.PI); x.stroke(); x.strokeStyle = '#6fe0cf'; x.beginPath(); x.arc(cx, cy, r, a0, a); x.stroke();
    const dot = (px, py, R, col) => { x.fillStyle = col; x.beginPath(); x.arc(px, py, R, 0, 7); x.fill(); }, kx = cx + r * Math.cos(a), ky = cy + r * Math.sin(a); dot(kx, ky, 48, '#2a1745'); dot(kx, ky, 40, '#fff6ee'); dot(kx, ky, 17, '#1f8f80');
    if (times) { say('On track for', cx, 520, 38, 600, '#c3b5db', 'center'); say(hmm(e.sec), cx, 690, 190, 800, '#fff', 'center', D); say('Goal ' + hmm(GOAL), cx, 760, 40, 600, '#6fe0cf', 'center'); }
    else { say('Key runs done', cx, 520, 38, 600, '#c3b5db', 'center'); say(t.doneReq + ' of ' + t.req, cx, 690, 170, 800, '#fff', 'center', D); }
    x.fillStyle = '#f5f2f9'; x.beginPath(); x.moveTo(0, 900); x.arcTo(0, 860, 60, 860, 50); x.lineTo(1030, 860); x.arcTo(1080, 860, 1080, 910, 50); x.lineTo(1080, 1350); x.lineTo(0, 1350); x.closePath(); x.fill();
    const wk = weekOfDate(today), S = [[t.doneReq + ' / ' + t.req, 'key runs'], [String(Math.round(t.miles * (state.unit === 'km' ? KM : 1))), (state.unit === 'km' ? 'km' : 'miles') + ' logged'], [wk + ' / ' + PLAN.weeks.length, 'weeks']];
    S.forEach((q, i) => { const px = 190 + i * 350; say(q[0], px, 1030, 86, 800, '#201634', 'center', D); say(q[1], px, 1086, 32, 500, '#5c5370', 'center'); });
    say('Try Onpace free', 72, 1282, 34, 800, '#201634'); say(HOME, 1008, 1282, 31, 600, '#6240bd', 'right');
    shotURL = c.toDataURL('image/png'); im.src = shotURL;
  };
  logo.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="880" height="660" viewBox="4 20 88 66">' + MARK + '</svg>');
}
function shareGo() {
  if (!shotURL) return; const b = atob(shotURL.split(',')[1]), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
  const f = new File([u], 'onpace-progress.png', { type: 'image/png' });
  let can = false; try { can = !!(navigator.canShare && navigator.canShare({ files: [f] })); } catch (e) { can = false; }
  if (can) { navigator.share({ files: [f] }).catch((e) => { if (e && e.name !== 'AbortError') toast('Your phone would not open the share list. Press and hold the picture to save it.'); }); return; }
  const l = document.createElement('a'); l.href = shotURL; l.download = f.name; document.body.appendChild(l); l.click(); l.remove(); toast('Saved the picture. Look in your downloads.');
}
function tell() {
  const u = 'https://' + HOME + '/?setup';
  if (navigator.share) { navigator.share({ title: 'Onpace', text: 'A running plan built around your race.', url: u }).catch((e) => { if (e && e.name !== 'AbortError') toast('The link is ' + HOME); }); return; }
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(u).then(() => toast('Link copied.'), () => toast('The link is ' + HOME)); else toast('The link is ' + HOME);
}
document.addEventListener('input', (e) => { if (e.target.id === 'gp-s') { tryGoal = GMAX - +e.target.value; goalLive(); } });
let backTo = 'week';
document.addEventListener('click', (e) => {
  const b = e.target.closest('[data-x]'); if (!b || b.disabled) return; const a = b.dataset.x, v = b.dataset.v;
  if (a === 'settings') { backTo = state.tab; state.tab = 'settings'; state.share = false; state.sureClear = false; render(true); }
  else if (a === 'back') { state.tab = backTo; render(true); }
  else if (a === 'unit') { state.unit = v === 'km' ? 'km' : 'mi'; keep(APP.unit, state.unit); render(false); }
  else if (a === 'runs') { state.runs = RUNS[v] ? v : 'three'; keep(APP.runs, state.runs); render(false); }
  else if (a === 'look') { look = v; keep(APP.look, v); dress(); render(false); }
  else if (a === 'size') { big = v === '1'; keep(APP.big, v); dress(); render(false); }
  else if (a === 'replan') { state.tab = 'setup'; render(true); }
  else if (a === 'save') saveLog();
  else if (a === 'load') loadLog();
  else if (a === 'clear' || a === 'clearno') { state.sureClear = a === 'clear'; render(false); }
  else if (a === 'clearyes') { const ids = Object.keys(state.log); state.log = {}; state.sureClear = false; if (state.backend === 'db') ids.forEach(persist); else lsWrite(); toast('Cleared.'); render(false); }
  else if (a === 'how') { state.how = !state.how; render(false); }
  else if (a === 'tell') tell();
  else if (a === 'goalback') { tryGoal = GOAL; $('#gp-s').value = GMAX - GOAL; goalLive(); }
  else if (a === 'goalset') goalSet();
  else if (a === 'share') { state.share = true; if (state.tab === 'settings') state.tab = backTo; render(false); const p = $('#shp'); window.scrollTo(0, p.getBoundingClientRect().top + window.scrollY - 10); }
  else if (a === 'shut') { state.share = false; render(false); }
  else if (a === 'times') { state.noTimes = v === '0'; render(false); }
  else if (a === 'sharego') shareGo();
});
setTimeout(() => { let l = null; try { l = JSON.parse(sessionStorage.getItem('onpace-land')); sessionStorage.removeItem('onpace-land'); } catch (e) { l = null; } if (l && state.tab !== 'setup') { state.tab = l[0]; render(true); toast(l[1]); } }, 0);
