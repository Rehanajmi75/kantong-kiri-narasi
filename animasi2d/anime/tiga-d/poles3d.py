"""python poles3d.py <vid> <mentah-dir> <keluar-dir> <mulai> <langkah>   uap wajan, pendar lampu, kartu, teks ucapan, serat kertas. Sama dengan olahan akhir video anime."""
import sys,os,json,math,importlib,cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H+'/../rakit'];cv2.setNumThreads(1);v,i_,o,m,st=sys.argv[1:6];K_=os.environ.get('KERJA','/tmp/kerja');O=f'{K_}/v{v}';J=json.load(open(O+'/video.json'));M=J['mulai'];C=importlib.import_module('v'+v);W,Ht=1080,1920;os.makedirs(o,exist_ok=True);WJ=getattr(C,'UAP',None);MALAM=getattr(C,'PENDAR',1);BERSIH=os.environ.get('BERSIH')  # tanpa kartu dan teks, untuk sampul
def derau(w,h,sk,sd,okt=3,sx=1.0):
    r=np.random.RandomState(sd);q=np.zeros((h,w),np.float32);a=1;s=0
    for i in range(okt):k=max(2,sk/2**i);g=r.rand(int(h/k)+3,int(w/(k*sx))+3).astype(np.float32);q+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);s+=a;a*=.5
    q/=s;return q-q.mean()
KT=(derau(W,Ht,3.2,40,2,1.3)*.5+derau(W,Ht,9,41,2,1.5)*.4)[...,None];tk=[cv2.imread(f'{O}/teks/{i}.png',-1).astype(np.float32)/255 for i in range(len(J['teks']))]
def layar(p,n,tl):
    u=min(1,max(0,tl/(M[n+1]-M[n])));u=u*.35+.65*u*u*(3-2*u);k=[x+(y-x)*u for x,y in zip(*C.KAM[n])];a=math.atan2(k[3]-k[0],k[4]-k[1]);dx,dy=p[0]-k[0],p[1]-k[1];X=dx*math.cos(a)-dy*math.sin(a);D=dx*math.sin(a)+dy*math.cos(a);return 540+X/D*k[5],k[6]-(p[2]-k[2])/D*k[5],k[5]/D/100
def tumpuk(I,g,al=1):return I*(1-g[...,3:]*al)+g[...,:3]*al
for f in [int(x[:-4]) for x in sorted(os.listdir(i_)) if x.endswith('.png')][int(m)::int(st)]:
    t=f/60;n=max(i for i in range(len(M)-1) if t>=M[i]-1e-9);tl=t-M[n];I=cv2.imread(f'{i_}/{f:05d}.png')[...,:3].astype(np.float32)/255
    if I.shape[0]!=Ht:I=cv2.resize(I,(W,Ht),interpolation=cv2.INTER_CUBIC)
    if WJ and any(q[0]=='masak' and len(q)>1 for q in C.GERAK[n]):
        x0,y0,k=layar((WJ[0],WJ[1],WJ[2]+.3),n,tl);a=np.zeros((Ht//4,W//4),np.float32);yy,xx=np.ogrid[0:Ht//4,0:W//4]
        for q in range(12):u=(t*.24+q/12)%1;x=x0+math.sin(u*5+q*1.7+t*.5)*30*k*(.3+u)+(q%3-1)*30*k;y=y0-u*250*k;r=(20+u*58)*k;a+=.13*math.sin(math.pi*u)**1.2*np.exp(-(((xx*4-x)/r)**2+((yy*4-y)/(r*1.25))**2))
        a=cv2.resize(np.clip(a,0,.5),(W,Ht),interpolation=cv2.INTER_CUBIC)[...,None];I=I*(1-a)+np.float32([.86,.93,1.0])*a
    if MALAM:s=cv2.resize(I,(W//4,Ht//4),interpolation=cv2.INTER_AREA);hg=np.clip((s[...,2]-.80)*4,0,1)*np.clip((s[...,2]-s[...,0]-.18)*4,0,1);b=s*hg[...,None];B=cv2.resize(cv2.GaussianBlur(b,(0,0),5)*.30+cv2.GaussianBlur(b,(0,0),22)*.42,(W,Ht),interpolation=cv2.INTER_LINEAR);I=1-(1-np.clip(I,0,1))*(1-np.clip(B*np.float32([.55,.85,1.05])*MALAM,0,1))
    fl=f'{O}/ly/{f:05d}.png'
    if os.path.exists(fl) and not BERSIH:g=cv2.imread(fl,-1).astype(np.float32)/255;g[...,:3]*=g[...,3:]*np.float32([.95,.97,.98]);I=tumpuk(I,g)
    I=I*(1+KT*.10);I=np.clip(I,0,1);I=I+(I*I*(3-2*I)-I)*.18
    for k,q in enumerate([] if BERSIH else J['teks']):
        if q['a']<=t<q['b']:u=np.clip((t-q['a'])/.13,0,1);s=.78+.22*(1+1.9*(u-1)**3+.9*(u-1)**2);g=tk[k].copy();g[...,:3]*=g[...,3:];g=cv2.warpAffine(g,np.float32([[s,0,540*(1-s)],[0,s,150*(1-s)]]),(1080,300),flags=cv2.INTER_LINEAR);R=I[20:320];R[:]=tumpuk(R,g,min(1,u*2+.2))
    cv2.imwrite(f'{o}/{f:05d}.png',(np.clip(I,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
