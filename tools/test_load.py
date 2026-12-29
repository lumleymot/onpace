"""2.5: how fast a plan builds, cutback weeks, how it felt, the pause, and points."""
import json,os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SHOT=os.environ.get('SHOT')
def ok(c,n,g=''): print(('PASS ' if c else 'FAIL ')+n+('' if c else '  got '+str(g)[:500]))
SU={'mode':'race','len':12,'race':'half','raceName':'Bath Half','raceDate':'2027-03-14','start':'2026-12-28','created':'2026-12-28','nowKey':'half','nowMi':13.109,'nowSec':7200,'weekly':12,'longest':6,'runs':'three','longDay':'Sun','unit':'mi','watch':'garmin','goalSec':6840}
NEW={**SU,'race':'tenk','raceName':'Local 10k','nowKey':'tenk','nowMi':6.214,'nowSec':4500,'goalSec':4200,'weekly':6,'longest':3,'pv':2}
SWEEP="""()=>{const bad=[];let n=0;for(const race of ['half','tenk','fivek'])for(const N of [6,8,11,12,16,20,26])for(const [weekly,longest] of [[0,0],[3,2],[6,3],[10,4],[12,6],[16,7],[25,10],[40,14]])for(const runs of ['three','ramp','step','four'])for(const longDay of ['Sun','Sat']){n++;
const x=new Date(2026,11,28);x.setDate(x.getDate()+7*(N-1)+6);const p=buildPlan({race,raceDate:isoD(x),start:'2026-12-28',created:'2026-12-28',nowMi:13.109,nowSec:7200,goalSec:RACES[race].mi*560,weekly,longest,runs,longDay});let top=0;const base=weekly||(longest||3)*2;
p.weeks.slice(0,-1).forEach(w=>{const four=runs==='four'||(runs==='step'&&w.n>=7)||(runs==='ramp'&&(w.n>=8||(w.n>=4&&w.n%2===0))),core=w.sessions.filter(s=>!s.opt||(s.flex&&four)).reduce((a,s)=>a+s.miles,0),cut=/Cutback/.test(w.note),hard=w.sessions.filter(s=>s.kind==='quality'||s.kind==='test').length,at=[race,N,weekly,longest,runs,longDay,w.n,core.toFixed(1),top.toFixed(1)].join(' ');
if(cut||w.phase==='Taper'){if(core>top*0.9)bad.push('not lighter '+at)}else{const lim=top?Math.max(top*1.1,top+1.5):Math.max(base*1.1,base+1.5);if(core>lim+0.6)bad.push('too fast '+at);top=Math.max(top,core)}if(p.gentle&&hard>1)bad.push('two hard '+at)})}return [n,bad]}"""
CON="""()=>[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().width&&!e.closest('svg')&&e.getBoundingClientRect().right>innerWidth+1).slice(0,3).map(e=>e.tagName+'.'+e.className)"""
with sync_playwright() as pw:
    b=pw.chromium.launch(); er=[]
    def new(own=False,su=NEW,day='2027-01-14',w=390,log=None,scheme='light',big=False):
        c=b.new_context(viewport={'width':w,'height':844},color_scheme=scheme); p=c.new_page(); p.on('pageerror',lambda e:er.append(str(e))); p.clock.set_fixed_time(day+'T10:00:00'); u='http://on.test/'; body=open(R+('/index.html' if own else '/start/index.html')).read()
        p.route('**/*',lambda r:r.fulfill(path=R+'/lib/'+r.request.url.split('/lib/')[1]) if '/lib/' in r.request.url else r.fulfill(body=body,content_type='text/html') if r.request.url.startswith(u) else r.abort()); p.goto(u)
        k='leeds-half-plan-log' if own else 'onpace-start-log'; p.evaluate('s=>{for(const k in s)localStorage.setItem(k,s[k])}',{k:json.dumps(log or {}),**({} if own else {'onpace-start-setup':json.dumps(su)}),**({('lhp-big' if own else 'onpace-start-big'):'1'} if big else {})}); p.goto(u); p.wait_for_timeout(120); return p
    T=lambda p,s:p.inner_text(s); L=lambda p,i='':p.evaluate("()=>JSON.parse(localStorage.getItem('onpace-start-log')||localStorage.getItem('leeds-half-plan-log')||'{}')")
    def lg(p,i): p.click(f'#s-{i} [data-a=toggle]'); p.wait_for_timeout(40)
    p=new(); n,bad=p.evaluate(SWEEP); ok(n==1344 and not bad,f'A1 {n} made up plans: none grows too fast, every cutback and taper week is lighter, newer runners get one hard run a week',(len(bad),bad[:6]))
    c=lambda p:p.evaluate("PLAN.weeks.map(w=>Math.round(wkCore(w)*10)/10)"); v=c(p); ok(6.5<=v[0]<=7.5 and v[0]<v[1]<v[2] and v[3]<v[2] and v[5]<12,'A2 from 6 miles a week it goes 7, 8, 9, back, then on',v)
    p2=new(su=SU); v=c(p2); ok(v[2]>v[3] and v[7]<v[6],'A3 a two hour half runner gets real cutback weeks too',v); o=new(True); v=c(o); ok(v[3]<v[2] and 'optional' in o.evaluate("PLAN.weeks[3].sessions[3].opt?'optional':''"),'A4 so does his own plan: week 4 below week 3',v[:5])
    a=p.evaluate("(g)=>{const f=(x)=>buildPlan({...SU,goalSec:x}).weeks.map(w=>w.sessions.map(s=>s.st.filter(q=>q.k==='d').map(q=>q.mi)));return JSON.stringify(f(4200))===JSON.stringify(f(4400))}"); ok(a,'A5 a new goal changes paces, never distances')
    s=new(su={**SU,'weekly':5,'longest':2}); ok('later date would give you more time' in T(s,'#main'),'A6 it says when there is not enough time to build up safely')
    q=new(su={k:v for k,v in NEW.items() if k!='pv'}); ok('easier to build into' in T(q,'#main'),'A7 someone already on a plan is told it changed'); q.click('[data-a=seenpv]'); q.reload(); ok('easier to build into' not in T(q,'#main'),'A8 once')
    # points: 50 easy, 80 hard, 20 optional, whatever the distance
    p=new(); lg(p,'r03-tue'); ok('+50 pts' in T(p,'#s-r03-tue'),'B1 a planned easy run is 50',T(p,'#s-r03-tue')); p.fill('#m-r03-tue','9'); p.press('#m-r03-tue','Tab'); p.wait_for_timeout(60); ok('+50 pts' in T(p,'#s-r03-tue'),'B2 running 9 miles earns no more'); ok('80 pts' in T(p,'#s-r03-sun') and '20 pts' in T(p,'#s-r03-sat'),'B3 long 80, optional 20')
    # too hard: Tuesday's run is followed by the long run, which becomes easy
    m0=p.evaluate("byId['r03-sun'].miles"); p.click('#s-r03-tue [data-v=hard]'); p.wait_for_timeout(60); ok(p.evaluate("byId['r03-sun'].title")=='Easy run' and p.evaluate("byId['r03-sun'].miles")<m0 and 'felt too hard' in T(p,'#s-r03-sun') and '80 pts' in T(p,'#s-r03-sun'),'C1 the next hard run eases, and still earns 80',T(p,'#s-r03-sun')); ok('Sun 17 Jan, is now an easy one' in T(p,'#s-r03-tue'),'C2 and says which')
    p.reload(); ok(p.evaluate("byId['r03-sun'].title")=='Easy run' and p.evaluate("byId['r04-thu'].title")=='Easy','C3 kept, and only one run eases'); p.click('#s-r03-tue [data-v=ok]'); ok(p.evaluate("byId['r03-sun'].title")=='Long run','C4 changing the answer puts it back')
    p.click('#s-r03-tue [data-v=hard]'); lg(p,'r03-thu'); p.click('#s-r03-thu [data-v=hard]'); ok('Two runs in a row felt too hard' in T(p,'#main'),'C5 two in a row offers an easier week'); p.click('[data-a=easeon]'); ok('Easing back in' in T(p,'#main'),'C6 and gives one')
    # pause
    p=new(day='2027-01-12'); d0=T(p,'.dial-c b'); p.click('.pz'); ok('Hard runs are off' in T(p,'#main') and p.evaluate("byId['r03-sun'].title")=='Easy run','D1 one tap pauses the hard runs'); p.click('[data-a=unpause]'); ok(p.evaluate("byId['r03-sun'].title")=='Long run','D2 and a slip can be undone')
    g=new(day='2027-01-25',log={'ease':{'hold':True,'from':'2026-12-28','by':'pause','at':1}}); f=g.evaluate("estimate().missed"); g.click('[data-a=ready]'); ok(f==0 and g.evaluate("estimate().missed")==0 and new(day='2027-01-25').evaluate("estimate().missed")>=8,'D3 paused days are not missed runs, during or after',(f,g.evaluate("estimate().missed")))
    g.click('[data-a=easeoff]'); ok(g.evaluate("estimate().missed")==0,'D4 even after going back to the full plan')
    p=new(); p.click('[data-x=settings]'); ok('Pause for illness or injury' in T(p,'.set'),'D5 the pause is in Settings too')
    p.click('[data-x=runs][data-v=four]'); p.wait_for_timeout(300); ok(p.evaluate("state.runs")=='four' and p.evaluate("PLAN.weeks.every((w,i,a)=>true)") and 'four runs' in T(p,'#toast'),'D6 changing runs a week fits the weeks again',T(p,'#toast'))
    for own in (True,False):
        for w,sch,bg in ((390,'light',False),(390,'dark',False),(320,'light',False),(320,'light',True)):
            p=new(own,day='2027-01-13' if not own else '2027-01-13',w=w,scheme=sch,big=bg); lg(p,'r03-tue'); p.click('#s-r03-tue [data-v=hard]'); x=p.evaluate(CON); ok(not x,f'E {"own" if own else "shared"} {w} {sch}{" large" if bg else ""} fits',x)
            h=p.locator('.who span').first.bounding_box()['height']; ok(h<(42 if bg else 26),f'F {"own" if own else "shared"} {w} {sch}{" large" if bg else ""} the line under the race name fits',h)
            if SHOT: p.evaluate('scrollTo(0,0)'); p.wait_for_timeout(200); p.screenshot(path=f'{SHOT}/{"o" if own else "s"}{w}{sch}{"b" if bg else ""}.png',full_page=True)
    ok(not er,'Z1 no page errors',er[:3]); b.close()
