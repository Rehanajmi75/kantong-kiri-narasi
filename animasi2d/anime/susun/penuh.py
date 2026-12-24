"""python penuh.py <keluar> <mulai> <langkah> [frame,...]  menyusun short 33"""
import os;os.environ['ASLI']='1'
from susun import *
J=json.load(open('penuh.json'));M=J['mulai'];out,m,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(out,exist_ok=True);A={};X=.075
tk=[cv2.imread(f'teks33/{i}.png',-1).astype(np.float32)/255 for i in range(len(J['teks']))]
def adg(n,t):
    d,g0,g1,z0,z1,y0,y1=J['cam'][n]
    if d not in A:
        A[d]=Adegan(d)
        for l in A[d].L:
            if l['jenis']=='grup':l['bayang']=[];l['uap']=[-900,-900]
    a=A[d];D=M[n+1]-M[n];u=np.clip((t-M[n]+.1)/(D+.2),0,1);u=.55*u+.45*halusk(u);a.cam=(g0+(g1-g0)*u,z0+(z1-z0)*u,y0+(y1-y0)*u+np.sin(t*.7)*3)
    i=max(0,int(round((t-M[n]+.1)*60)));return a(t,cv2.imread(f'gp/{n}/{i:04d}.png',-1)).astype(np.float32)
def frame(i):
    t=i/60;n=max(k for k in range(len(M)-1) if t>=M[k]-1e-9);o=adg(n,t)
    for k in range(1,len(M)-1):
        if abs(t-M[k])<X:u=halusk((t-M[k]+X)/(2*X));p=o if n==k-1 else adg(k-1,t);q=o if n==k else adg(k,t);o=p*(1-u)+q*u;break
    for k,q in enumerate(J['teks']):
        if q['a']<=t<q['b']:
            u=np.clip((t-q['a'])/.13,0,1);s=.78+.22*(1+1.9*(u-1)**3+.9*(u-1)**2);g=tk[k].copy();g[...,:3]*=g[...,3:];g=cv2.warpAffine(g,np.float32([[s,0,540*(1-s)],[0,s,150*(1-s)]]),(1080,300),flags=cv2.INTER_LINEAR);al=min(1,u*2+.2)
            y=0 if J['cam'][n][0]=='S' else 40;R_=o[y:y+300];R_[:]=R_*(1-g[...,3:]*al)+g[...,:3]*255*al
    return np.clip(o,0,255).astype(np.uint8)
F=[int(x) for x in sys.argv[4].split(',')][m::st] if len(sys.argv)>4 else range(m,int(round(J['T']*60)),st)
for i in F:cv2.imwrite(f'{out}/{i:04d}.png',frame(i),[cv2.IMWRITE_PNG_COMPRESSION,1])
