import sys,base64,time,http.server,threading,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=__import__('os').path.dirname(__import__('os').path.abspath(__file__))));threading.Thread(target=sv.serve_forever,daemon=True).start()
def page(p):
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.text) if m.type=='error' else 0)
    g.goto(f'http://127.0.0.1:{sv.server_port}/film25.html');t=time.time();g.evaluate('init25()');print('init',round(time.time()-t,1),flush=True);return b,g
def jpg(g,t):return base64.b64decode(g.evaluate("t=>{frame(t);return document.getElementById('c').toDataURL('image/jpeg',.93)}",t).split(',')[1])
if __name__=='__main__':
    import cv2,numpy as np
    ts=[float(x) for x in sys.argv[2:]]
    with sync_playwright() as p:
        b,g=page(p);r=[]
        for t in ts:
            a=time.time();r.append(cv2.imdecode(np.frombuffer(jpg(g,t),np.uint8),1));print(t,round(time.time()-a,2),flush=True)
        k=min(4,len(r));z=[cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA) for i in r]
        while len(z)%k:z.append(np.zeros_like(z[0]))
        cv2.imwrite(sys.argv[1],np.vstack([np.hstack(z[i:i+k]) for i in range(0,len(z),k)]));b.close()
