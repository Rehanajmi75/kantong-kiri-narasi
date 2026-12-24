import sys;sys.path.insert(0,'/tmp/kerja')
import cv2,numpy as np
from kuw import kuwahara
cv2.setNumThreads(1)
W,H=1080,1920
rs=np.random.RandomState(4)
def derau(w,h,skala,sd,okt=3,sx=1.0):
    w,h=int(w),int(h)
    r=np.random.RandomState(sd);o=np.zeros((h,w),np.float32);a=1;s=0
    for i in range(okt):
        k=max(2,skala/2**i);g=r.rand(int(h/k)+3,int(w/(k*sx))+3).astype(np.float32);o+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);s+=a;a*=.5
    o/=s;return o-o.mean()
def guratan(w,h,sd,n=5200,al=1.0):  # sapuan kuas: goresan pendek terang dan gelap
    r=np.random.RandomState(sd);g=np.zeros((h,w),np.float32)
    for i in range(n):
        x,y=r.rand()*w,r.rand()*h;a=r.normal(-.35,.35);l=r.uniform(26,90);v=r.uniform(-1,1)
        t=np.zeros((1,),np.float32);cv2.line(g,(int(x-np.cos(a)*l/2),int(y-np.sin(a)*l/2)),(int(x+np.cos(a)*l/2),int(y+np.sin(a)*l/2)),float(v),int(r.uniform(3,11)),cv2.LINE_AA)
    return cv2.GaussianBlur(g,(0,0),1.1)
class Tokoh:
    """Menyatukan lapisan tokoh dengan latar: sapuan guas, tepi tidak rata, cahaya daun, nada warna latar."""
    def __init__(s,S=2):
        s.S=S;w,h=W,H;s.pig=derau(w,h,150,11,4);s.hue=derau(w,h,210,12,3);s.gur=guratan(w,h,13)
        s.dx=(derau(w*S,h*S,26*S,14,2)*3*S).astype(np.float32);s.dy=(derau(w*S,h*S,26*S,15,2)*3*S).astype(np.float32)
        yy,xx=np.mgrid[0:int(h*S),0:int(w*S)].astype(np.float32);s.mx=xx+s.dx;s.my=yy+s.dy
        s.teduh=(derau(w+200,h+200,190,16,4),derau(w+200,h+200,120,17,3))
    def cahaya(s,t):  # bercak matahari lewat daun, bergoyang pelan
        a,b=s.teduh;ox,oy=60+22*np.sin(t*.55),60+14*np.sin(t*.43+1);px,py=60+16*np.sin(t*.8+2),60+18*np.cos(t*.6)
        M=lambda x,y:np.float32([[1,0,-x],[0,1,-y]]);A=cv2.warpAffine(a,M(ox,oy),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);B=cv2.warpAffine(b,M(px,py),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        return np.clip(((A+B*.75)-.012)/.05,0,1)
    def __call__(s,g,t,teduh=(.80,.74,.70),terang=(.99,1.06,1.11),kuat=1.0):  # g: BGRA uint8 ukuran S kali; warna BGR
        S=s.S;g=g.astype(np.float32)/255;g[...,:3]*=g[...,3:]
        if __import__('os').environ.get('ASLI'):  # gambar tokoh dibiarkan apa adanya, hanya nada cahaya sekitar yang rata
            g=cv2.resize(g,(round(g.shape[1]/1.5),round(g.shape[0]/1.5)),interpolation=cv2.INTER_AREA);n=(np.float32(teduh)+np.float32(terang))/2;return np.dstack([np.clip(g[...,:3]*n,0,g[...,3:]),g[...,3]])
        g=cv2.remap(g,s.mx,s.my,cv2.INTER_LINEAR);k=kuwahara(g,int(3.2*S));K_=float(__import__("os").environ.get("SAPU",".8"));k=k*K_+g*(1-K_)
        g=cv2.resize(k,(W,H),interpolation=cv2.INTER_AREA);a=g[...,3:];c=g[...,:3]/np.maximum(a,1e-3)
        lum=c.mean(2,keepdims=True)
        blur=cv2.GaussianBlur(g[...,:3],(0,0),5)/np.maximum(cv2.GaussianBlur(a[...,0],(0,0),5)[...,None],1e-2)
        tepi=np.clip((blur-c).mean(2,keepdims=True),-.12,.2);c=c-tepi*.22                      # pigmen menggenang di tepi
        c=c*(1+s.pig[...,None]*.42)*(1+s.gur[...,None]*.055);c[...,0:1]*=1+s.hue[...,None]*.5;c[...,2:3]*=1-s.hue[...,None]*.32
        L=s.cahaya(t)[...,None];mul=np.float32(teduh)*(1-L)+np.float32(terang)*L;c=c*(mul*kuat+(1-kuat))
        c=np.clip(c,0,1);return np.dstack([c*a,a[...,0]])
