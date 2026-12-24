"""Langkah 2: potong satu lukisan utama jadi lapisan. Bagian yang tertutup benda di depannya diisi lukisan dasar yang warnanya disamakan.
python pisah.py <lukisan.png> <folder keluar>"""
from poles import *
import json,shutil
cv2.setNumThreads(4)
src,out=sys.argv[1:3];os=__import__('os');os.makedirs(out,exist_ok=True)
N=['langit','awan','gunung','tanah','sd','pagar','pohon','depan'];CW,CH=1240,2204
a=cv2.imread(src).astype(np.float32)/255;h0=round(1344*CW/768)
t=cv2.resize(a,(CW,h0),interpolation=cv2.INTER_LANCZOS4);p=round(10*CW/768);A=np.zeros((CH,CW,3),np.float32);A=cv2.copyMakeBorder(t,p,max(0,CH-h0-p),0,0,cv2.BORDER_REPLICATE)[:CH]
A=np.clip(A,0,1);A=kuwahara(A,4)*.6+A*.4;A=np.clip(A+(A-cv2.GaussianBlur(A,(0,0),1.6))*.5,0,1)
box=lambda x,r:cv2.blur(x,(2*r+1,2*r+1))
def pandu(al,I,r=9,e=8e-4): # alpha mengikuti tepi lukisan
    g=I.mean(2);m=box(g,r);n=box(al,r);v=box(g*g,r)-m*m;c=box(g*al,r)-m*n;k=c/(v+e);b=n-k*m;return np.clip((box(k,r)*g+box(b,r)-.12)/.76,0,1)
D={};al={}
for n in N:
    im=cv2.imread(f'A/{n}.png',-1).astype(np.float32)/255;D[n]=im[...,:3];al[n]=im[...,3]
al['langit'][:]=1
atas=np.zeros((CH,CW),np.float32);lab=lambda x:cv2.cvtColor(x.astype(np.float32),cv2.COLOR_BGR2LAB)
for n in N[::-1]:
    tampak=np.clip(al[n]-atas,0,1);inti=cv2.erode((tampak>.9).astype(np.uint8),np.ones((3,3),np.uint8),iterations=7 if n in('langit','awan','gunung','sd','tanah') else 3).astype(np.float32)
    s=inti>.5;L=lab(D[n]);T=lab(A)
    if s.sum()>500:
        ma,sa=T[s].mean(0),T[s].std(0);mb,sb=L[s].mean(0),L[s].std(0)+1e-3;L=(L-mb)*np.clip(sa/sb,.6,1.5)+ma
        w0=cv2.GaussianBlur(inti,(0,0),40)[...,None];d=cv2.GaussianBlur((T-L)*inti[...,None],(0,0),40)/np.maximum(w0,.02);L=L+d*np.clip(w0*6,0,1)
    dasar=np.clip(cv2.cvtColor(L.astype(np.float32),cv2.COLOR_LAB2BGR),0,1);w=cv2.GaussianBlur(inti,(0,0),4)[...,None];w=np.clip(w*1.6-.3,0,1)
    if n in('pohon','depan','pagar'): w=np.maximum(w,(tampak>.5).astype(np.float32)[...,None])
    c=A*w+dasar*(1-w);x=al[n]
    if n not in('langit','tanah'):x=np.where(atas>.5,al[n],pandu(al[n],A)*np.clip(cv2.GaussianBlur(cv2.dilate(al[n],np.ones((9,9))),(0,0),3)*1.2,0,1))
    cv2.imwrite(f'{out}/{n}.png',(np.dstack([np.clip(c,0,1),x])*255+.5).astype(np.uint8));atas=np.maximum(atas,al[n])
for f in ['pagar-ayun.png','pohon-ayun.png','depan-ayun.png','adegan.json']:shutil.copy('A/'+f,out)
