"""Nothing is asked of any other company, and fonts and the Garmin zip work with no signal."""
import http.server,threading,os,json,zipfile
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ok(c,n,g=''): print(('PASS ' if c else 'FAIL ')+n+('' if c else '  got '+str(g)))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=R,**k)
    def log_message(s,*a): pass
SU={'mode':'race','len':12,'race':'half','raceName':'Bath Half','raceDate':'2027-03-14','start':'2026-12-28','created':'2026-12-29','nowKey':'half','nowMi':13.109,'nowSec':7200,'weekly':12,'longest':6,'runs':'three','longDay':'Sun','unit':'mi','watch':'garmin','goalSec':6840}
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for d in ('','start/'):
        sv=http.server.ThreadingHTTPServer(('localhost',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); u='http://localhost:%d/%s'%(sv.server_port,d); c=b.new_context(accept_downloads=True,viewport={'width':390,'height':844}); out=[]; c.on('request',lambda r:out.append(r.url)); p=c.new_page(); p.goto(u); p.evaluate("s=>localStorage.setItem('onpace-start-setup',JSON.stringify(s))",SU); p.goto(u); p.evaluate('navigator.serviceWorker.ready.then(()=>1)'); p.wait_for_timeout(1200)
        ok(all(x.startswith(('http://localhost','data:','blob:')) for x in out),'N1 nothing leaves the site '+d,[x for x in out if 'localhost' not in x][:3])
        c.set_offline(True); sv.shutdown(); p.reload(); p.wait_for_timeout(500); f=p.evaluate("document.fonts.ready.then(()=>[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family.replace(/\"/g,'')))"); ok(set(f)=={'Public Sans','Big Shoulders Display'},'N2 both typefaces with no signal '+d,f)
        with p.expect_download() as dl: p.click('[data-a=weekdl]')
        z=zipfile.ZipFile(dl.value.path()); ok(len(z.namelist())>=3 and all(n.endswith('.fit') for n in z.namelist()),'N3 a week of Garmin files with no signal '+d,z.namelist())
