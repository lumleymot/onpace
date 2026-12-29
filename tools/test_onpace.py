"""Onpace 2.0, both copies. Needs the version before (git show) for the paces that must not change."""
import os,json,subprocess,tempfile,re
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SHOT=os.environ.get('SHOT')
def ok(c,n,g=''): print(('PASS ' if c else 'FAIL ')+n+('' if c else '  got '+str(g)[:400]))
CON="""()=>{const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]};const P=c=>c.match(/[\\d.]+/g).map(Number);const out=[];
document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent&&getComputedStyle(e).position!=='fixed'||e.closest('svg')||e.disabled||e.closest('[disabled]')||e.tagName==='OPTION'||![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))return;let r0=e.getBoundingClientRect();if(!r0.width)return;let b=e,bg=[255,255,255];while(b){const q=P(getComputedStyle(b).backgroundColor);if(q.length<4||q[3]>.9){bg=q.slice(0,3);break}b=b.parentElement}const a=L(P(getComputedStyle(e).color).slice(0,3)),c=L(bg),r=(Math.max(a,c)+.05)/(Math.min(a,c)+.05);if(r<4.5)out.push([e.textContent.trim().slice(0,24),getComputedStyle(e).color,bg.join(),r.toFixed(2)])});return out.slice(0,8)}"""
TX="(()=>{const o=CanvasRenderingContext2D.prototype.fillText;window.TX=[];CanvasRenderingContext2D.prototype.fillText=function(t){TX.push(t);return o.apply(this,arguments)}})()"
SU={'mode':'race','len':12,'race':'half','raceName':'Bath Half','raceDate':'2027-03-14','start':'2026-12-28','created':'2026-12-29','nowKey':'half','nowMi':13.109,'nowSec':7200,'weekly':12,'longest':6,'runs':'three','longDay':'Sun','unit':'mi','watch':'garmin','goalSec':6840}
LOG={'r01-tue':{'done':True,'miles':4.2,'time':None,'at':1},'r01-thu':{'done':False,'skip':'busy','at':2}}
with sync_playwright() as pw:
    b=pw.chromium.launch(); er=[]
    old=tempfile.mkdtemp(); base=os.environ.get('OLD','HEAD')
    for f in ('index.html','start/index.html'): open(old+'/'+f.replace('/','_'),'w').write(subprocess.run(['git','-C',R,'show',base+':'+f],capture_output=True,text=True).stdout)
    def new(own,w=390,seed=None,path=None,scheme='light',init=TX):
        c=b.new_context(viewport={'width':w,'height':844},color_scheme=scheme,accept_downloads=True,has_touch=True); p=c.new_page(); p.on('pageerror',lambda e:er.append(str(e))); p.add_init_script(init)
        u='http://on.test/'; body=open(path or R+('/index.html' if own else '/start/index.html')).read(); p.route('**/*',lambda r:r.fulfill(path=R+'/lib/'+r.request.url.split('/lib/')[1]) if r.request.url.startswith(u+'lib/') else r.fulfill(body=body,content_type='text/html') if r.request.url.startswith(u) else r.abort()); p.goto(u)
        if seed is not None: p.evaluate('s=>{for(const k in s)localStorage.setItem(k,typeof s[k]==="string"?s[k]:JSON.stringify(s[k]))}',seed); p.goto(u)
        p.wait_for_timeout(150); return p
    T=lambda p,s:p.inner_text(s)
    KEY={True:'leeds-half-plan-log',False:'onpace-start-log'}
    def seed(own): return {KEY[own]:LOG} if own else {KEY[own]:LOG,'onpace-start-setup':SU,'onpace-start-unit':'mi','onpace-start-runs':'three'}
    steps=lambda p:p.evaluate("PLAN.weeks.flatMap(w=>w.sessions).map(s=>[s.id,s.kind,s.o.steps.join('|'),s.o.note])")
    slide=lambda p,g:p.evaluate("g=>{const e=document.getElementById('gp-s');e.value=GMAX-g;e.dispatchEvent(new Event('input',{bubbles:true}))}",g)
    for own in (True,False):
        n='own' if own else 'shared'; o=new(own,seed=seed(own),path=old+('/index.html' if own else '/start_index.html')); p=new(own,seed=seed(own))
        nx=lambda q:[x for x in steps(q) if x[0]!='r04-sun']; ok(nx(o)==nx(p) if own else [x[0] for x in steps(o)]==[x[0] for x in steps(p)],f'{n} A1 the same runs on the same days, and only the cutback week differs in his copy'); ok(p.locator('.card.done').count()==1 and p.locator('.card.skip').count()==1 and T(o,'.dial-c b')==T(p,'.dial-c b'),f'{n} A2 logged and skipped runs are still there, same dial'); ok(p.locator('.hb-top svg').count()>=3 and p.locator('.tabs button').count()==3,f'{n} A3 logo, share and gear in the bar, three tabs')
        bad=p.evaluate("[...document.querySelectorAll('.ib')].filter(e=>e.offsetParent&&(!e.getAttribute('aria-label')||e.offsetWidth<44||e.offsetHeight<44)).length"); ok(bad==0 and p.locator('.card .ib').count()>=4,f'{n} A4 symbols are named and 44 square',bad)
        p.locator('.card .ib[data-t=move]').first.click(); ok(p.locator('.days').count()==1,f'{n} A5 the move symbol works'); p.click('[data-t=""]')
        # goal slider
        p.click('[data-tab=paces]'); g0=p.evaluate('GOAL'); ok(p.is_disabled('#gp-set') and T(p,'#gp-t')==p.evaluate('longT(GOAL)'),f'{n} B1 opens on the goal you have')
        h=p.locator('#gp-s'); p.evaluate("window.E=document.getElementById('gp-s');E.scrollIntoView({block:'center'})"); q=h.bounding_box(); x=q['x']+15+(q['width']-30)*(p.evaluate('GMAX-GOAL')/p.evaluate('GMAX-GMIN')); p.mouse.move(x,q['y']+22); p.mouse.down(); seen=[]; ys=set()
        for k in (12,24,36,48): p.mouse.move(x+k,q['y']+22); seen.append(T(p,'[data-gp="1"]')+T(p,'#gp-t')); ys.add(round(h.bounding_box()['y']))
        p.mouse.up(); ok(len(set(seen))==4 and len(ys)==1 and p.evaluate("E===document.getElementById('gp-s')"),f'{n} B2 paces follow the finger and nothing jumps',(seen,ys))
        p.click('[data-x=goalback]'); ok(p.is_disabled('#gp-set'),f'{n} B3 the arrow goes back')
        g1=g0-240; slide(p,g1); want=[T(p,f'[data-gp="{i}"]') for i in range(4)]; ok(p.evaluate('GOAL')==g0,f'{n} B4 trying a goal changes nothing yet'); p.click('#gp-set'); p.wait_for_timeout(400)
        ok(p.evaluate('GOAL')==g1 and 'Your goal is now' in T(p,'#toast') and [T(p,f'[data-gp="{i}"]') for i in range(4)]==want,f'{n} B5 kept, and the page agrees',p.evaluate('GOAL'))
        a,z=steps(o),steps(p); easy=lambda s:re.findall(r'(?:easy|steady) @ [^,)|]+',s); hard=lambda s:re.findall(r'(?:threshold|hard|800 m|1 km|race pace|half pace|race|stride) @ (\d+:\d\d)',s); sec=lambda t:int(t.split(':')[0])*60+int(t.split(':')[1])
        ok([i[0] for i in a]==[i[0] for i in z] and (all(easy(i[2])==easy(j[2]) for i,j in zip(a,z) if i[0]!='r04-sun') if own else {x.split(' @ ')[1] for i in a for x in easy(i[2])}=={x.split(' @ ')[1] for i in z for x in easy(i[2])}),f'{n} B6 same runs, and easy and steady paces have not moved')
        d=[sec(v)-sec(u) for i,j in zip(a,z) for u,v in zip(hard(i[2]),hard(j[2]))]; ok(len(d)>=8 and set(d)<={-15,-20},f'{n} B7 hard paces are 18 seconds a mile quicker, to the nearest 5',set(d)); ok(p.evaluate("Object.keys(state.log).length")==2,f'{n} B8 the log is untouched')
        thr=[j[2] for j in z if 'hreshold @' in j[2]][0]; ok(want[1].split('–')[0] in thr,f'{n} B9 the slider and the plan give the same threshold pace',(want,thr))
        r=p.evaluate("PLAN.weeks.flatMap(w=>w.sessions).map(s=>{const f=fitBytes(s);const v=new DataView(f.buffer);return [s.id,f.length===v.getUint32(4,true)+16,s.st.length===s.steps.length]})"); ok(all(i[1] and i[2] for i in r) and (not own or p.evaluate("PLAN.weeks.every(w=>w.sessions.every(s=>s.fit===null))")),f'{n} B10 every Garmin file is rebuilt for the new goal',[i for i in r if not(i[1] and i[2])][:4])
        if own:
            m=p.evaluate("PLAN.weeks.flatMap(w=>w.sessions).map(s=>[s.id,s.miles,Math.round(s.st.reduce(function f(a,x){return a+(x.k==='r'?x.n*x.steps.reduce(f,0):x.k==='d'?x.mi:x.sec/(x.pace?(x.pace[0]+x.pace[1])/2:/hill/i.test(x.name)?420:570))},0)*10)/10])"); ok(all(abs(i[1]-i[2])<=.35 for i in m),'own B11 rebuilt workouts add up to the planned miles',[i for i in m if abs(i[1]-i[2])>.35]); t=' '.join(i[3] for i in z); ok('1:38 is on' in t and '1:42' not in t and '7:44' not in t,'own B12 test targets and race notes follow',t[-600:])
        # settings
        p.click('[data-x=settings]'); p.click('[data-x=unit][data-v=km]'); p.click('[data-x=runs][data-v=four]'); p.click('[data-x=back]'); p.click('[data-tab=week]'); ok('km' in T(p,'.miles') and p.evaluate("state.runs")=='four','%s C1 units and runs a week work from Settings'%n); p.click('[data-x=settings]')
        with p.expect_download() as dl: p.click('[data-x=save]')
        f=dl.value.path(); J=json.load(open(f)); ok(J['app']=='Onpace' and len(J['log'])==2,f'{n} D1 the log saves to a file'); p.click('[data-x=clear]'); ok(p.evaluate('Object.keys(state.log).length')==2,f'{n} D2 clearing asks first'); p.click('[data-x=clearyes]'); ok(p.evaluate(f"localStorage.getItem('{KEY[own]}')")=='{}',f'{n} D3 and clears')
        def load(txt):
            fp=tempfile.mktemp('.json'); open(fp,'w').write(txt)
            with p.expect_file_chooser() as fc: p.click('[data-x=load]')
            fc.value.set_files(fp); p.wait_for_timeout(450)
        load('hello'); ok('not an Onpace file' in T(p,'#toast'),f'{n} D4 a wrong file is refused'); load(json.dumps({**J,'copy':'other'})); ok('different Onpace plan' in T(p,'#toast') and p.evaluate("Object.keys(state.log).length")==0,f'{n} D5 so is one from another plan'); load(json.dumps(J)); ok(p.evaluate('Object.keys(state.log).length')==2 and p.evaluate('GOAL')==g1 and 'back' in T(p,'#toast'),f'{n} D6 the right one brings it all back',T(p,'#toast'))
        # picture
        p.click('[data-x=share]'); p.wait_for_timeout(500); t=p.evaluate("TX.join(' ')"); ok(p.evaluate("document.getElementById('shot').naturalWidth")==1080 and 'On track for' in t and 'onpace/start' in t,f'{n} E1 a picture with the address',t); p.evaluate('TX.length=0'); p.click('[data-x=times][data-v="0"]'); p.wait_for_timeout(500); t=p.evaluate("TX.join(' ')"); ok(not re.search(r'\d:\d\d',t) and 'Key runs done' in t,f'{n} E2 no times when left out',t)
        with p.expect_download() as dl: p.click('[data-x=sharego]')
        ok(dl.value.suggested_filename=='onpace-progress.png',f'{n} E3 it saves'); p.click('[data-x=shut]'); ok(p.locator('#shp').count()==0,f'{n} E4 and closes')
        p.click('[data-x=settings]'); p.click('[data-x=look][data-v=dark]'); p.click('[data-x=size][data-v="1"]'); p.reload(); ok(p.evaluate("document.documentElement.dataset.theme")=='dark' and p.evaluate("document.documentElement.classList.contains('bigger')"),f'{n} F1 look and text size are kept')
        for w in (390,320):
            for sch in ('light','dark'):
                for size in ('0','1'):
                    p=new(own,w,{**seed(own),('lhp-big' if own else 'onpace-start-big'):size},scheme=sch); bad=[]
                    for t in ('week','plan','paces','settings','share')+(() if own else ('setup',)):
                        if t in('week','plan','paces'): p.click(f'[data-tab={t}]')
                        elif t=='settings': p.click('[data-x=settings]'); p.click('[data-x=clear]'); p.click('[data-x=how]')
                        elif t=='share': p.click('[data-x=share]'); p.wait_for_timeout(200)
                        else: p.click('[data-x=settings]'); p.click('[data-x=replan]')
                        c=p.evaluate(CON); wd=p.evaluate("Math.max(document.documentElement.scrollWidth,document.body.scrollWidth,...[...document.querySelectorAll('.app *')].filter(e=>!e.closest('.tablewrap')&&!e.closest('svg')&&!e.classList.contains('hid')).map(e=>e.getBoundingClientRect().right))"); 
                        if c or wd>w+1: bad.append((t,c,wd))
                        if SHOT and size=='0' and w==390 and sch=='light': p.screenshot(path=f'{SHOT}/{n}_{t}.png',full_page=True)
                    ok(not bad,f'{n} G {w} {sch} text {size}: readable and fits',bad)
    # the shared copy from nothing, and with no race
    p=new(False); ok(p.locator('.su').count()==1 and p.locator('.tabs').is_hidden() and p.locator('.hb-top .who svg').count()==1,'H1 a first visit opens on set-up with the logo'); p.click('[data-set=su-mode][data-v=time]'); p.click('[data-check]'); p.click('[data-set=su-ndist][data-v=fivek]'); p.fill('#su-ntime','2530'); p.click('[data-check]'); p.click('[data-check]'); p.click('[data-a=build]'); p.wait_for_timeout(400); ok(p.locator('.card').count()>=3,'H2 and builds a plan'); p.click('[data-tab=paces]'); ok('Goal pace' in T(p,'.gp') and 'Race pace' not in T(p,'#main'),'H3 with no race it says goal pace, not race pace'); g=p.evaluate('GOAL'); slide(p,g-60); ok(T(p,'#gp-t')==p.evaluate(f'longT({g}-60)'),'H4 the slider works there too'); p.click('[data-x=settings]'); p.click('[data-x=replan]'); ok(p.locator('.su').count()==1 and p.locator('.tabs').is_visible(),'H5 Change your plan opens set-up, with the tabs to get back')
    # set-up: every field the same, every name under its dot, Next in one place
    for w in (390,320):
        for have in (False,True):
            for big in ('0','1'):
                p=new(False,w,{'onpace-start-big':big,**(seed(False) if have else {})}); 
                if have: p.click('[data-x=settings]'); p.click('[data-x=replan]')
                nx=set(); bad=[]
                for k in range(4):
                    m=p.evaluate("""()=>{const z=document.documentElement.classList.contains('bigger')?1.12:1,v=e=>e.offsetParent,R=e=>e.getBoundingClientRect();const F=[...document.querySelectorAll('.su select,.su .two>label>input,.su .tm,.su .dst')].filter(e=>v(e)&&!e.classList.contains('hid'));
                    const names=[...document.querySelectorAll('.stepnames button')].map(e=>R(e)),dots=[42.5,127.5,212.5,297.5].map(x=>{const s=R(document.querySelector('.lane svg'));return s.x+s.width*x/340});
                    const L=[...document.querySelectorAll('.su .fld>label,.su .q>label,.su .two>label')].filter(v);const n=R([...document.querySelectorAll('.sunav .btn')].pop());
                    return {h:[...new Set(F.map(e=>Math.round(R(e).height/z)))],r:[...new Set(F.map(e=>getComputedStyle(e).borderRadius+getComputedStyle(e).borderColor))].length,fs:[...new Set([...document.querySelectorAll('.su input:not(.hid),.su select:not(.hid)')].filter(v).map(e=>getComputedStyle(e).fontSize+getComputedStyle(e).fontFamily.slice(0,9)))].length,ls:[...new Set(L.map(e=>getComputedStyle(e).fontSize))].length,off:Math.max(...names.map((r,i)=>Math.abs(r.x+r.width/2-dots[i]))),next:[Math.round(n.right),Math.round(n.y)].join(),left:[...new Set(F.concat([...document.querySelectorAll('.su .q>b')].filter(v)).map(e=>Math.round(R(e).x)))].length,wide:Math.ceil(Math.max(...[...document.querySelectorAll('.su *,.suhb *,.sunav *')].filter(e=>v(e)&&!e.classList.contains('hid')&&!e.closest('svg')).map(e=>R(e).right)))+(document.querySelector('.suhb .who b').scrollWidth>document.querySelector('.suhb .who b').clientWidth?999:0),small:[...document.querySelectorAll('.su button,.sunav button,.suhb button')].filter(e=>v(e)&&(R(e).height<43||R(e).width<36)).map(e=>e.textContent)}}""")
                    nx.add(m['next']); c=p.evaluate(CON)
                    if m['h'] not in([],[52]) or m['r']>1 or m['fs']>1 or m['ls']>1 or m['off']>1 or m['wide']>w or m['small'] or c: bad.append((k,m,c))
                    if k==0 and not have: p.select_option('#su-pick',index=8)
                    if k==1: p.fill('#su-ntime','15800'); p.fill('#su-weekly','12'); p.press('#su-weekly','Tab'); p.click('[data-dstep="1"][data-for=su-longest]')
                    if k==2: ok(p.get_attribute('#su-goal','placeholder') in p.inner_text('#su-sum') or have,f'S2 the target box shows the suggestion {w}'); ok(have or (p.evaluate("gapTxt(7080,6720,13.109,false)")=='6:00 quicker, or about 27 seconds a mile.' and re.search(r'\d+:\d\d quicker, or about \d+ seconds a mile\.',p.inner_text('#su-sum')) and p.locator('#su-sum svg').count()==0),f'S9 what the target means, in words {w}',p.inner_text('#su-sum'))
                    if k<3: p.click('.sunav [data-check]')
                ok(not bad and len(nx)==1 if not have else not bad,f'S1 set-up {w} {"with a plan" if have else "first time"} text {big}: fields match, names under dots, Next stays put',(bad,nx))
    for w in (390,320):
        for big in ('0','1'):
            p=new(False,w,{'onpace-start-big':big}); y0=p.locator('.lane').bounding_box()['y']; p.evaluate('scrollTo(0,260)'); p.wait_for_timeout(80); r=p.locator('.lane').bounding_box(); g=p.locator('.here').bounding_box(); ok(0<=r['y']<=9 and g['y']>=0 and p.locator('.stepnames button').first.is_visible() and p.evaluate("document.elementFromPoint(%d,%d).closest('.stepnames')!==null"%(w//8,r['y']+r['height']-15)),f'S4 {w} text {big}: the lane and its names stay in view, marker whole',(y0,r,g))
    p=new(False); n=lambda:p.locator('.stepnames button').all_inner_texts(); ok(n()==['Race','Current','Target','Routine'],'S5 step names'); p.click('[data-set=su-mode][data-v=time]'); ok(n()[0]=='Distance','S6 with no race the first step is Distance',n()); p.click('[data-set=su-mode][data-v=race]'); ok(n()[0]=='Race','S7 and back')
    C=p.evaluate("""()=>{const L=h=>{const a=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255).map(v=>v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4));return .2126*a[0]+.7152*a[1]+.0722*a[2]},c=(a,b)=>{const x=[L(a),L(b)].sort((p,q)=>q-p);return (x[0]+.05)/(x[1]+.05)},g=k=>getComputedStyle(document.documentElement).getPropertyValue(k).trim();const o={};for(const t of ['light','dark']){document.documentElement.dataset.theme=t;o[t]=['--accent','--now','--blue'].map(k=>+c(g(k),g('--bg')).toFixed(1))}return o}"""); ok(all(v>=3 for k in C for v in C[k]),'S8 the three colours that carry meaning stand out in light and dark',C)
    p=new(False); p.click('.sunav [data-check]'); e=p.locator('#su-err'); ok(e.is_visible() and e.bounding_box()['y']<760,'S3 a missing answer shows above the buttons',e.bounding_box())
    ok(not er,'Z1 no page errors',er[:3]); b.close()
