"""Potong lukisan teras (T) dan lapak sepi (S) jadi lapisan untuk susun.py. python pisah3.py"""
from poles import *
import json,os
cv2.setNumThreads(4);CW,CH=1240,2204;k=CW/768;py=round(10*k)
gur=guratan(CW,CH,5,6500)[...,None];pig=derau(CW,CH,150,6,4)[...,None]
def siap(f):
    a=cv2.imread(f).astype(np.float32)/255;t=cv2.resize(a,(CW,round(1344*k)),interpolation=cv2.INTER_LANCZOS4);A=np.clip(cv2.copyMakeBorder(t,py,CH-t.shape[0]-py,0,0,cv2.BORDER_REPLICATE),0,1)
    A=kuwahara(A,4)*.45+A*.55;A=np.clip(A+(A-cv2.GaussianBlur(A,(0,0),1.5))*.55,0,1);return np.clip(A*(1+gur*.025)*(1+pig*.12),0,1).astype(np.float32)
def pol(p):m=np.zeros((CH,CW),np.uint8);cv2.fillPoly(m,[np.int32([[x*k*8,(y*k+py)*8] for x,y in p])],255,cv2.LINE_AA,3);return m.astype(np.float32)/255
E_=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
besar=lambda m,r:cv2.dilate(m,E_(r))
halus=lambda m,s=1.0:np.clip(cv2.GaussianBlur(m.astype(np.float32),(0,0),s)*1.5-.25,0,1)
def bersih(m,n=220):
    _,lb,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8));m=m.copy();m[np.isin(lb,np.where(st[:,4]<n)[0])]=0;return m
def isi(im,lubang,r=7,q=6):
    s=cv2.resize(im,None,fx=1/q,fy=1/q,interpolation=cv2.INTER_AREA);m=(cv2.resize(lubang,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_AREA)>.02).astype(np.uint8)
    f=cv2.inpaint((s*255).astype(np.uint8),m,r,cv2.INPAINT_TELEA).astype(np.float32)/255;f=cv2.GaussianBlur(cv2.resize(f,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),5);f=np.clip(f*(1+gur*.04)*(1+pig*.12),0,1)
    w=cv2.GaussianBlur(lubang,(0,0),2)[...,None];return (im*(1-w)+f*w).astype(np.float32)
def simpan(d,n,c,al):cv2.imwrite(f'{d}/{n}.png',(np.dstack([np.clip(c,0,1),np.clip(al,0,1)])*255+.5).astype(np.uint8))
yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32);my=(yy-py)/k;mx=xx/k;satu=np.ones((CH,CW),np.float32)
# ---------------- teras
d='T';os.makedirs(d,exist_ok=True);A=siap('/tmp/ai/t55a.png');h,s,v=cv2.split(cv2.cvtColor(A,cv2.COLOR_BGR2HSV))
D=np.maximum(pol([(-9,-12),(342.5,-12),(342.5,1110),(-9,1110)]),(my<73).astype(np.float32));D=np.maximum(D,(my>985).astype(np.float32))
hijau=((h>62)&(h<170)&(s>.24)&(my>385)&~((v>.80)&(s<.30))).astype(np.float32)
batang=pol([(512,650),(552,650),(550,760),(536,860),(528,950),(508,940),(514,800)])
bunga=((v>.75)&(my>868)&(mx>340)).astype(np.float32)
K=np.maximum.reduce([hijau,batang,bunga,(my>870).astype(np.float32)*(mx>340)])*(mx>330)
K=halus(bersih(cv2.morphologyEx(K,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),400))
L=isi(A,np.maximum(besar((D>.02).astype(np.float32),6),besar((K>.02).astype(np.float32),7)))
L=np.clip(kuwahara(kuwahara(L,8),6),0,1);Kc=isi(A,besar((D>.02).astype(np.float32),5)*(mx<420));  # daun di balik tiang diteruskan
simpan(d,'langit',L,satu);simpan(d,'kebun',Kc,np.maximum(K,np.maximum(0,(mx<345)*(my>640)*(my<1000)*1.0)));simpan(d,'dinding',A,D)
cv2.imwrite(d+'/kebun-ayun.png',(np.clip(cv2.GaussianBlur((hijau>.5).astype(np.float32),(0,0),9)*np.clip((950-my)/300,0.15,1),0,1)*255).astype(np.uint8))
json.dump({"durasi":3.6,"geser":20,"dekat":.05,"horizon":1000,"S":1.5,"kecil":1,"sinar":{"garis":[[760,130,.16],[930,80,.12],[1060,150,.16]],"miring":-520,"bawah":1350},"lapisan":[
 {"file":"langit.png","jenis":"gambar","par":.10},{"file":"kebun.png","jenis":"gambar","par":.36,"goyang":"kebun-ayun.png","ayun":4.5,"tepi":"kosong"},{"file":"dinding.png","jenis":"gambar","par":.66,"tepi":"kosong"},
 {"file":"langit.png","jenis":"grup","par":1.0,"bayang":[],"teduh":[.95,.93,.92],"terang":[1.0,1.04,1.06],"uap":[-900,-900]}]},open(d+'/adegan.json','w'),indent=1)
# ---------------- lapak sepi
d='S';os.makedirs(d,exist_ok=True);A=siap('/tmp/ai/s55g.png');h,s,v=cv2.split(cv2.cvtColor(A,cv2.COLOR_BGR2HSV))
hijau=((h>58)&(h<175)&(s>.20)&(my>250)&(my<850)).astype(np.float32)
hijau=np.maximum(hijau,((h>44)&(h<175)&(s>.30)&(v<.86)&(my>250)&(my<560)&(mx>85)&(mx<412)).astype(np.float32));hijau=np.where((my<470)&(mx>412),0,hijau)
atap=np.maximum(pol([(-9,542),(153,542),(162,556),(232,690),(-9,690)]),pol([(777,502),(742,526),(700,578),(655,620),(604,690),(777,690)]))
kuningtepi=((h>28)&(h<64)&(s>.42)&(v<.93)&(my>560)&(my<690)).astype(np.float32)
bawah=((my>690)&(my<850)).astype(np.float32)
tiang=pol([(502,288),(514,288),(515,640),(503,640)]);ab=A.mean(2);gel=np.clip((cv2.GaussianBlur(ab,(0,0),7)-ab-.045)/.06,0,1)
kabel=gel*((my>262)&(my<352)).astype(np.float32);kabel=np.maximum(kabel,gel*pol([(470,285),(565,285),(565,352),(470,352)]))
K0=np.maximum.reduce([hijau,atap,kuningtepi,bawah]);K0=halus(bersih(cv2.morphologyEx(K0,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),500))
kabel=np.where(cv2.GaussianBlur(hijau,(0,0),3)>.3,0,kabel);kb=bersih((kabel>.25).astype(np.float32),60);kabel=kabel*besar(kb,2)
lama=kabel;kw=np.zeros((CH,CW),np.float32) # kabel dilukis ulang utuh
for y0,xm,ym,x1,y1 in[(272,240,350,478,309),(281,240,362,478,325),(291,240,372,482,343)]+[(326,660,342,562,312),(333,660,352,562,327),(341,660,362,560,342)]:
    xs=-20 if x1<500 else 790;u=np.linspace(0,1,60);X=(1-u)**2*xs+2*u*(1-u)*xm+u*u*x1;Y=(1-u)**2*y0+2*u*(1-u)*ym+u*u*y1
    m=np.zeros((CH,CW),np.uint8);cv2.polylines(m,[np.int32(np.stack([X*k,Y*k+py],1)*16)],False,255,2,cv2.LINE_AA,4);kw=np.maximum(kw,m.astype(np.float32)/255)
lengan=gel*pol([(470,285),(565,285),(565,352),(470,352)]);kw=np.where((mx>478)&(mx<562),0,kw)
K=np.maximum.reduce([K0,tiang,halus(besar((lengan>.3).astype(np.float32),1)),kw*.9])
G=np.clip((my-826)/3,0,1)
L=isi(A,np.maximum(np.maximum(besar((K0>.02).astype(np.float32),7),besar((np.maximum(tiang,np.maximum(lama,lengan))>.05).astype(np.float32),3)),(my>690).astype(np.float32)))
Tn=isi(A,(my<836).astype(np.float32)*(my>780))
Kc=A*(1-kw[...,None]*(1-K0[...,None])*(1-tiang[...,None]))+np.float32([.20,.17,.24])*kw[...,None]*(1-K0[...,None])*(1-tiang[...,None]);Kc=Kc*(1-(kw*K0)[...,None]*.7)+np.float32([.20,.17,.24])*(kw*K0)[...,None]*.7;simpan(d,'langit',L,satu);simpan(d,'kampung',Kc,K*(1-np.clip((my-838)/3,0,1)));simpan(d,'tanah',Tn,G)
cv2.imwrite(d+'/kampung-ayun.png',(np.clip(cv2.GaussianBlur((hijau>.5).astype(np.float32),(0,0),8)*np.clip((810-my)/160,0,1),0,1)*255).astype(np.uint8))
json.dump({"durasi":6.4,"geser":34,"dekat":.05,"horizon":1010,"S":1.5,"sinar":{"garis":[[-40,200,.12],[260,120,.08]],"miring":560,"bawah":1500},"lapisan":[
 {"file":"langit.png","jenis":"gambar","par":.10},{"file":"kampung.png","jenis":"gambar","par":.36,"goyang":"kampung-ayun.png","ayun":4,"tepi":"kosong"},{"file":"tanah.png","jenis":"tanah","par":.36,"par2":1.2,"tepi":"kosong"},
 {"file":"langit.png","jenis":"grup","par":1.0,"bayang":[[250,1440,300,28,.65],[860,1516,300,26,.7],[352,1590,165,17,.65]],"teduh":[.80,.80,.90],"terang":[.80,.97,1.10],"uap":[-900,-900]}]},open(d+'/adegan.json','w'),indent=1)
def lihat(d,n):
    o=[]
    for x in n:
        q=cv2.imread(f'{d}/{x}.png',-1).astype(np.float32);a=q[...,3:]/255;o.append(cv2.resize(q[...,:3]*a+np.float32([255,0,255])*(1-a),(400,711)))
    return cv2.hconcat(o)
cv2.imwrite('u.jpg',cv2.hconcat([lihat('T',['langit','kebun','dinding']),lihat('S',['langit','kampung'])]))
