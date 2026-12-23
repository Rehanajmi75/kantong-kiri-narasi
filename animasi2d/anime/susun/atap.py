"""Atap jerami di lukisan lapak sepi dijadikan genteng: susunan genteng digambar hanya di bidang atap berwarna jingga."""
import cv2,numpy as np,sys
a=cv2.imread('/tmp/ai/s55a.png').astype(np.float32)/255;H,W=a.shape[:2];S=4
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h,s,v=cv2.split(hsv)
def bidang(tl,tr,br,bl,baris):
    L=np.zeros((H*S,W*S,3),np.float32);pt=lambda u,w:(np.array(tl)*(1-u)+np.array(tr)*u)*(1-w)+(np.array(bl)*(1-u)+np.array(br)*u)*w
    r=np.random.RandomState(5);P=[(.24,.36,.72),(.28,.42,.78),(.22,.33,.66),(.33,.50,.84)];lebar=abs(br[0]-bl[0]);n=int(lebar/13)
    for j in range(baris):
        w0,w1=j/baris,(j+1)/baris
        for i in range(-1,n+1):
            u0,u1=(i+.5*(j%2))/n,(i+1+.5*(j%2))/n;c=np.array(P[r.randint(4)])*r.uniform(.93,1.06)*(1.12-.22*w0)
            q=np.array([pt(u0,w0),pt(u1,w0),pt(u1,w1),pt((u0+u1)/2,w1+.35/baris),pt(u0,w1)])*S;cv2.fillPoly(L,[np.int32(q)],tuple(float(x) for x in c),cv2.LINE_AA)
            cv2.polylines(L,[np.int32(q[1:])],False,(.14,.18,.40),3,cv2.LINE_AA)
            m=(pt(u0,w0)*.7+pt(u1,w0)*.3)*S;k=(pt(u0,w1)*.7+pt(u1,w1)*.3)*S;cv2.line(L,tuple(int(x) for x in m),tuple(int(x) for x in k),(.50,.70,.97),2,cv2.LINE_AA)
    L=cv2.resize(L,(W,H),interpolation=cv2.INTER_AREA);M=np.zeros((H*2,W*2),np.uint8);cv2.fillPoly(M,[np.int32(np.array([tl,tr,br,bl])*2)],255,cv2.LINE_AA);return L,cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
o=a.copy()
j=((h<44)|(h>345))&(s>.30)&(v>.2)
j=cv2.morphologyEx(j.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(np.float32);j=cv2.GaussianBlur(j,(0,0),.8)
lum=cv2.GaussianBlur(a.mean(2),(0,0),14)
for q in(([-60,544],[152,544],[230,684],[-90,688],8),([742,526],[900,500],[900,692],[604,688],9)):
    L,M=bidang(*q);k=(M*j)[...,None]*.82;sh=np.clip(lum/ .50,.75,1.25)[...,None];o=o*(1-k)+np.clip(L*sh,0,1)*k
cv2.imwrite('/tmp/ai/s55g.png',(np.clip(o,0,1)*255).astype(np.uint8));z=np.hstack([a[480:860],o[480:860]]);cv2.imwrite('/tmp/kerja/z.jpg',z*255)
