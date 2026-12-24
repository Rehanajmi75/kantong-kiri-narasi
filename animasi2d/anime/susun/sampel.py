"""python sampel.py <keluar> <mulai> <langkah> [frame,frame..]"""
import os;os.environ['ASLI']='1'
from susun import *
J=json.load(open('sampel.json'));out,m,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(out,exist_ok=True);A={}
tk=[cv2.imread(f'teks/{i}.png',-1).astype(np.float32)/255 for i in range(len(J['teks']))]
def adg(n,t):
    if n not in A:A[n]=Adegan(J['adegan'][n]['d'])
    i=max(0,int(round((t-J['adegan'][n]['a']+.15)*60)));return A[n](i/60,cv2.imread(f'gs{n}/{i:04d}.png',-1)).astype(np.float32)
def frame(i):
    t=i/60;n=[k for k,a in enumerate(J['adegan']) if t>=a['a']][-1];o=adg(n,t);X=.075
    for k,a in enumerate(J['adegan'][1:],1):
        if abs(t-a['a'])<X:
            u=halusk((t-a['a']+X)/(2*X));p=adg(k-1,t);q=adg(k,t);o=p*(1-u)+q*u
    for k,q in enumerate(J['teks']):
        if q['a']<=t<q['b']:
            u=np.clip((t-q['a'])/.13,0,1);s=.78+.22*(1+1.9*(u-1)**3+.9*(u-1)**2);g=tk[k].copy();g[...,:3]*=g[...,3:];M=np.float32([[s,0,540*(1-s)],[0,s,150*(1-s)]]);g=cv2.warpAffine(g,M,(1080,300),flags=cv2.INTER_LINEAR);al=min(1,u*2+.2)
            y=[40,40,0][n];R_=o[y:y+300];R_[:]=R_*(1-g[...,3:]*al)+g[...,:3]*255*al
    return np.clip(o,0,255).astype(np.uint8)
F=[int(x) for x in sys.argv[4].split(',')][m::st] if len(sys.argv)>4 else range(m,int(J['T']*60),st)
for i in F:cv2.imwrite(f'{out}/{i:04d}.png',frame(i),[cv2.IMWRITE_PNG_COMPRESSION,1])
