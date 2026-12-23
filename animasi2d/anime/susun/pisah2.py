"""Langkah 2 untuk lukisan utama r55b: potong jadi 8 lapisan, isi semua bagian yang tertutup dari lukisan itu sendiri."""
from poles import *
import json,shutil,os
cv2.setNumThreads(4);out='C';os.makedirs(out,exist_ok=True);CW,CH=1240,2204;k=CW/768;py=round(10*k)
a=cv2.imread(sys.argv[1]).astype(np.float32)/255;t=cv2.resize(a,(CW,round(1344*k)),interpolation=cv2.INTER_LANCZOS4)
A=cv2.copyMakeBorder(t,py,CH-t.shape[0]-py,0,0,cv2.BORDER_REPLICATE);A=np.clip(A,0,1);A=kuwahara(A,4)*.55+A*.45;A=np.clip(A+(A-cv2.GaussianBlur(A,(0,0),1.5))*.55,0,1).astype(np.float32)
gur=guratan(CW,CH,5,6500)[...,None];pig=derau(CW,CH,150,6,4)[...,None];A=np.clip(A*(1+gur*.025)*(1+pig*.12),0,1)
def pol(p):m=np.zeros((CH,CW),np.uint8);cv2.fillPoly(m,[np.int32([[x*k*8,(y*k+py)*8] for x,y in p])],255,cv2.LINE_AA,3);return m.astype(np.float32)/255
def kode(n):return cv2.imread(f'A/{n}.png',-1)[...,3].astype(np.float32)/255
def besar(m,r):return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
def kecil(m,r):return cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
hsv=cv2.cvtColor(A,cv2.COLOR_BGR2HSV);Hh,S,V=cv2.split(hsv);yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32);my=(yy-py)/k;mx=xx/k
def isi(im,lubang,r=5,q=4): # isi lubang dari sekelilingnya, resolusi rendah lalu diberi tekstur kuas
    s=cv2.resize(im,None,fx=1/q,fy=1/q,interpolation=cv2.INTER_AREA);m=(cv2.resize(lubang,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_AREA)>.02).astype(np.uint8)
    f=cv2.inpaint((s*255).astype(np.uint8),m,r,cv2.INPAINT_TELEA).astype(np.float32)/255;f=cv2.resize(f,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC);f=np.clip(f*(1+gur*.05)*(1+pig*.2),0,1)
    w=cv2.GaussianBlur(lubang,(0,0),2)[...,None];return im*(1-w)+f*w
def simpan(n,c,al):cv2.imwrite(f'{out}/{n}.png',(np.dstack([np.clip(c,0,1),np.clip(al,0,1)])*255+.5).astype(np.uint8))
# --- pohon: warna daun dan batang di sekitar bentuk dasar
hijau=((Hh>70)&(Hh<186)&(S>.20)&~((V>.72)&(S<.36)));gelap=V<.50;coklat=((Hh<50)|(Hh>330))&(V<.86)&(S>.14)&(my>440)
langitmirip=((V>.70)&(Hh>178)&(Hh<290))|((V>.80)&(S<.20))
tajuk=((hijau|gelap|coklat)&~langitmirip&(my<640)).astype(np.float32)*besar(kode('pohon'),40)*(my<615)
tajuk=np.where((my>505)&(mx<470),0,tajuk)
batang=pol([(470,470),(500,497),(533,511),(558,530),(592,565),(627,598),(648,623),(665,665),(675,715),(680.5,773),(681,811),(686,836),(686,882),(682,911),(672,940),(659,967),(640,983),(700,990),(768,990),(768,749),(758,707),(752.5,657),(754.5,623),(768,592),(768,430),(640,430)])*(1-((langitmirip)&(my<640)).astype(np.float32))
rp=((hijau)&(my>966+np.clip(640-mx,0,60)*.25)&(my<1002)&(mx>578)).astype(np.float32)
n_,lb,st,_=cv2.connectedComponentsWithStats((tajuk>.5).astype(np.uint8));buang=np.isin(lb,np.where(st[:,4]<260)[0]);tajuk[buang]=0
P=np.clip(cv2.GaussianBlur(np.maximum(np.maximum(cv2.morphologyEx(tajuk,cv2.MORPH_CLOSE,np.ones((3,3))),batang),rp),(0,0),1.0)*1.5-.25,0,1)
Pb=besar((P>.05).astype(np.float32),5)
# --- rumput depan
D=besar(kode('depan'),26);rd=((((Hh>62)&(Hh<190)&(S>.16))|((D>.9)&(kecil(kode('depan'),16)>.5)))&(my>1080)).astype(np.float32)*D
n_,lb,st,_=cv2.connectedComponentsWithStats((rd>.5).astype(np.uint8));rd[np.isin(lb,np.where(st[:,4]<200)[0])]=0
rd=np.clip(cv2.GaussianBlur(rd,(0,0),1.0)*1.5-.25,0,1);Db=besar((rd>.05).astype(np.float32),6)
Dl=((Hh>62)&(Hh<190)&(S>.14)&(my>1000)).astype(np.float32);Db=np.maximum(Db,besar(Dl,4))
# --- tembok, sekolah, bukit
tb=pol([(-5,800),(768,800),(772,972),(-5,972)])
for x0,x1 in[(37,68),(171,205),(309,337),(441,473),(581,610)]:tb=np.maximum(tb,pol([(x0-1,778),(x1+1,778),(x1+1,806),(x0-1,806)]))
rt=((Hh>70)&(Hh<186)&(S>.2)&(my>925)&(my<985)).astype(np.float32);tb=np.maximum(tb,np.clip(cv2.GaussianBlur(rt,(0,0),.8)*1.4-.2,0,1))
sk=pol([(93,717),(150,624.5),(772,622),(772,840),(130,840),(130,721)])
bk=pol([(-5,714),(35,700),(64,692),(86,704),(108,690),(130,652),(160,628),(182,588),(212,564),(236,559),(262,572),(288,596),(306,610),(316,632),(330,850),(-5,850)])
bk=bk*(1-cv2.GaussianBlur((((V>.80)&(S<.20))|((V>.80)&((Hh<60)|(Hh>250)))).astype(np.float32)*(my<722),(0,0),1.0))
def salin(c,m,x0,p): # lanjutkan pola ke kanan di balik pohon
    c=c.copy();P_=int(p*k);X0=int(x0*k)
    for x in range(X0,CW):
        s=x-P_*((x-X0)//P_+1);w=m[:,x:x+1];c[:,x]=c[:,x]*(1-w)+c[:,s]*w
    return c
hut=np.maximum(Pb,0)
tb_c=salin(A,Pb,560,132);tb=np.maximum(tb,0)*1.0
sk_c=salin(A,Pb,560,128);sk_c=isi(sk_c,besar((tb>.05).astype(np.float32),3)*(my<845))
bk_c=isi(A,np.maximum(besar((sk>.05).astype(np.float32),4),besar((tb>.05).astype(np.float32),4))*(my>540))
# --- tanah
tn=(my>962).astype(np.float32);tn_c=isi(A,np.maximum(np.maximum(Pb,Db),(my<974).astype(np.float32)*(my>930)),7);tn[:]=np.clip((my-938)/3,0,1)
# --- langit dan awan
tutup=np.maximum.reduce([Pb,besar((bk>.05).astype(np.float32),5),besar((sk>.05).astype(np.float32),5),(my>690).astype(np.float32)])
L_c=isi(A,tutup,9,6)
biru=np.clip(((Hh>185)&(Hh<232)).astype(np.float32)*np.clip((S-.26)/.22,0,1),0,1)*(1-tutup)*(my<560)
baris=np.zeros((CH,3),np.float32);akhir=None
for y in range(CH):
    w=biru[y]>.8
    if w.sum()>60:akhir=np.median(A[y][w],0)
    baris[y]=akhir if akhir is not None else A[0,0]
bawah=np.median(A[int(590*k):int(612*k),int(330*k):int(520*k)].reshape(-1,3),0)
for i in range(3):baris[:,i]=np.convolve(np.pad(baris[:,i],150,mode="edge"),np.hanning(301)/np.hanning(301).sum(),"valid")
u=np.clip((np.arange(CH)/k-300)/280,0,1)[:,None];baris=baris*(1-u)+bawah*u
G=np.repeat(baris[:,None],CW,1);G=np.clip(G*(1+gur*.02)*(1+pig*.07),0,1).astype(np.float32);simpan('langit',G,np.ones((CH,CW),np.float32))
beda=np.abs(cv2.cvtColor(L_c.astype(np.float32),cv2.COLOR_BGR2LAB)-cv2.cvtColor(G,cv2.COLOR_BGR2LAB)).sum(2);aw=cv2.GaussianBlur(np.clip((beda-7)/16,0,1),(0,0),1.2)*np.clip((640-my)/60,0,1);simpan('awan',L_c,aw)
simpan('gunung',bk_c,bk);simpan('tanah',tn_c,tn);simpan('sd',sk_c,sk);simpan('pagar',tb_c,tb);simpan('pohon',A,P);simpan('depan',A,rd)
g=cv2.GaussianBlur((tajuk>.5).astype(np.float32),(0,0),9)*(my<520);cv2.imwrite(f'{out}/pohon-ayun.png',(np.clip(g,0,1)*255).astype(np.uint8));cv2.imwrite(f'{out}/pagar-ayun.png',(np.clip(cv2.GaussianBlur(rt,(0,0),5)*np.clip((968-my)/40,0,1),0,1)*255).astype(np.uint8))
cv2.imwrite(f'{out}/depan-ayun.png',(np.clip(1.2-(my-1105)/190,0,1)*255).astype(np.uint8))
j=json.load(open('A/adegan.json'))
for l in j['lapisan']:
    if l['file']=='depan.png':l['naik']=70;l['ayun']=8
json.dump(j,open(f'{out}/adegan.json','w'),indent=1)
