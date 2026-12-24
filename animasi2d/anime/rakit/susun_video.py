"""python susun_video.py <vid> <keluar> <mulai> <langkah> [frame,...]   |   cek: python susun_video.py <vid> daftar t1 t2 ... -> adegan:frame"""
import os,sys,json
os.environ['ASLI']='1';sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../susun'))
K_=os.environ.get('KERJA','/tmp/kerja');v=sys.argv[1];O=f'{K_}/v{v}';J=json.load(open(O+'/video.json'));M=J['mulai'];J['teks']=[] if os.environ.get('SAMPUL') else J['teks'];X=.075;NA=len(M)-1
def perlu(t):
    n=max(k for k in range(NA) if t>=M[k]-1e-9);o=[(n,t)]
    for k in range(1,NA):
        if abs(t-M[k])<X:o=[(k-1,t),(k,t)];break
    return [(n,max(0,int(round((t-M[n]+.1)*60)))) for n,t in o]
if sys.argv[2]=='daftar':print(','.join(f'{n}:{i}' for t in sys.argv[3:] for n,i in perlu(round(float(t)*60)/60)));sys.exit()
from susun import *
out,m,st=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);A={}
tk=[cv2.imread(f'{O}/teks/{i}.png',-1).astype(np.float32)/255 for i in range(len(J['teks']))]
def adg(n,t):
    d,g0,g1,z0,z1,y0,y1=J['cam'][n];b=d.endswith('-');d=d.rstrip('-')
    if d not in A:
        A[d]=Adegan(f'{K_}/lap/{d}')
        if not A[d].c.get('daun',1):A[d].daun=[]
        if A[d].c.get('hz'):A[d].c['horizon']=A[d].c['hz']
    if b and d+'-' not in A: # latar dibalik kiri-kanan
        import copy;q=copy.copy(A[d]);q.L=[{**l,'im':l['im'][:,::-1].copy(),'wt':None if l['wt'] is None else l['wt'][:,::-1].copy()} for l in q.L];A[d+'-']=q
    a=A[d+'-' if b else d];D=M[n+1]-M[n];u=np.clip((t-M[n]+.1)/(D+.2),0,1);u=.55*u+.45*halusk(u);a.cam=(g0+(g1-g0)*u,z0+(z1-z0)*u,y0+(y1-y0)*u+np.sin(t*.7)*3)
    i=max(0,int(round((t-M[n]+.1)*60)));g=cv2.imread(f'{O}/gp/{n}/{i:04d}.png',-1)
    if g is None:raise SystemExit(f'lapisan hilang {n}:{i}')
    return a(t,g).astype(np.float32)
def frame(i):
    t=i/60;n=max(k for k in range(NA) if t>=M[k]-1e-9);o=None
    for k in range(1,NA):
        if abs(t-M[k])<X:u=halusk((t-M[k]+X)/(2*X));o=adg(k-1,t)*(1-u)+adg(k,t)*u;break
    if o is None:o=adg(n,t)
    for k,q in enumerate(J['teks']):
        if q['a']<=t<q['b']:
            u=np.clip((t-q['a'])/.13,0,1);s=.78+.22*(1+1.9*(u-1)**3+.9*(u-1)**2);g=tk[k].copy();g[...,:3]*=g[...,3:];g=cv2.warpAffine(g,np.float32([[s,0,540*(1-s)],[0,s,150*(1-s)]]),(1080,300),flags=cv2.INTER_LINEAR);al=min(1,u*2+.2)
            y=20;R_=o[y:y+300];R_[:]=R_*(1-g[...,3:]*al)+g[...,:3]*255*al
    return np.clip(o,0,255).astype(np.uint8)
F=[int(x) for x in sys.argv[5].split(',')][m::st] if len(sys.argv)>5 else range(m,int(round(J['T']*60)),st)
for i in F:cv2.imwrite(f'{out}/{i:05d}.png',frame(i),[cv2.IMWRITE_PNG_COMPRESSION,1])
