"""Potong lukisan latar jadi lapisan untuk susun.py. python potong.py <nama> <lukisan.png> <masker-dir> <keluar-dir>
Luar ruang: langit (diisi di balik benda), tengah (bangunan, pohon), tanah. Dalam ruang: luar jendela, dinding, lantai."""
import os,sys,json
S_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../susun');sys.path.insert(0,S_)
from poles import *
cv2.setNumThreads(4);CW,CH=1240,2204;k=CW/768;py=round(10*k);n,f,md,out=sys.argv[1:5];d=f'{out}/{n}';os.makedirs(d,exist_ok=True)
gur=guratan(CW,CH,5,6500)[...,None];pig=derau(CW,CH,150,6,4)[...,None]
a=cv2.imread(f)
# benda dinding yang jatuh tepat di belakang teks dihapus: tempel dinding polos dari sebelahnya. (x0,y0,x1,y1,geser x sumber,mulai y hanya warna cokelat)
SALIN={'bank99':[(462,118,590,242,130,9999)],'ruangtamu':[(500,126,626,364,122,318)]}
for x0,y0,x1,y1,dx,yc in SALIN.get(n,[]):
    m=np.zeros(a.shape[:2],np.uint8);m[y0:y1,x0:x1]=1;b,g_,r=[a[...,i].astype(int) for i in range(3)];ck=((r>g_+24)&(g_<150)).astype(np.uint8);ck=cv2.dilate(ck,np.ones((5,5),np.uint8));m[yc:]&=ck[yc:];w=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.2)[...,None];q=np.roll(a,-dx,1);q[:, -dx:]=a[:, -dx:][:, ::-1];a=(a*(1-w)+q*w).astype(np.uint8)
LB=a.copy();t=cv2.resize(a.astype(np.float32)/255,(CW,round(1344*k)),interpolation=cv2.INTER_LANCZOS4);A=np.clip(cv2.copyMakeBorder(t,py,CH-t.shape[0]-py,0,0,cv2.BORDER_REPLICATE),0,1)
A=kuwahara(A,4)*.45+A*.55;A=np.clip(A+(A-cv2.GaussianBlur(A,(0,0),1.5))*.55,0,1);A=np.clip(A*(1+gur*.025)*(1+pig*.12),0,1).astype(np.float32)
E_=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32);my=(yy-py)/k;mx=xx/k;satu=np.ones((CH,CW),np.float32)
def isi(im,l,q=6):
    s=cv2.resize(im,None,fx=1/q,fy=1/q,interpolation=cv2.INTER_AREA);m=(cv2.resize(l,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_AREA)>.02).astype(np.uint8)
    f=cv2.inpaint((s*255).astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32)/255;f=cv2.GaussianBlur(cv2.resize(f,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),5);w=cv2.GaussianBlur(l,(0,0),2)[...,None];return (im*(1-w)+f*w).astype(np.float32)
def simpan(nm,c,al):cv2.imwrite(f'{d}/{nm}.png',(np.dstack([np.clip(c,0,1),np.clip(al,0,1)])*255+.5).astype(np.uint8))
def pol(p):m=np.zeros((CH,CW),np.uint8);cv2.fillPoly(m,[np.int32([[x*k*8,(y*k+py)*8] for x,y in p])],255,cv2.LINE_AA,3);return m.astype(np.float32)/255
h,s,v=cv2.split(cv2.cvtColor(A,cv2.COLOR_BGR2HSV));hijau=((h>58)&(h<175)&(s>.22)).astype(np.float32)
def ayun(nm,m,y0,y1):cv2.imwrite(f'{d}/{nm}-ayun.png',(np.clip(cv2.GaussianBlur(m,(0,0),8)*np.clip((y1-my)/(y1-y0),0,1),0,1)*255).astype(np.uint8))
SIANG=dict(teduh=[.93,.93,.92],terang=[.98,1.03,1.06],garis=[[330,120,.12],[700,150,.12]],miring=-420)
SORE=dict(teduh=[.80,.80,.90],terang=[.80,.97,1.10],garis=[[-40,200,.12],[260,120,.08]],miring=560)
KA=dict(teduh=[.90,.91,.92],terang=[.94,1.01,1.05],garis=[[660,130,.14],[860,110,.12]],miring=-420);KI=dict(teduh=[.92,.93,.92],terang=[.96,1.02,1.05],garis=[[120,130,.13],[320,110,.11]],miring=420)
MLM=dict(teduh=[.84,.78,.82],terang=[.86,.88,.98],garis=[],miring=0);MD=dict(teduh=[.95,.96,.95],terang=[.98,1.02,1.03],garis=[],miring=0)
SBH=dict(teduh=[.90,.88,.92],terang=[.90,.99,1.08],garis=[[560,220,.10]],miring=300)
LUAR={'pasar':(842,SIANG,.12),'pasarsore':(840,SORE,.12),'kota99':(836,SIANG,.30),'malam':(836,MLM,.12),'subuh27':(835,SBH,.12),'pom74':(836,SIANG,.12),'hujankota':(836,dict(teduh=[.90,.88,.84],terang=[.96,.98,.98],garis=[],miring=0),.12),'kampung':(836,SIANG,.30),'kampunghujan':(836,dict(teduh=[.90,.88,.84],terang=[.96,.98,.98],garis=[],miring=0),.30),'kebun':(878,dict(teduh=[.92,.92,.90],terang=[.96,1.02,1.08],garis=[[330,120,.10]],miring=-420),.12)}
# dalam ruang: garis lantai, cahaya, lubang jendela [poligon di koordinat 768x1344], tambahan
DALAM={'dapur72':(866,KA,[[(417,243),(551,243),(551,565),(417,565)],[(559,243),(694,243),(694,565),(559,565)]]),
 'ruangtamu':(866,KI,[[(114,184),(198,184),(198,358),(110,358)],[(209,184),(294,184),(302,358),(209,358)],[(108,368),(198,368),(198,544),(98,544)],[(209,368),(304,368),(310,544),(209,544)]]),
 'studio72':(866,KA,[[(416,164),(555,164),(555,330),(416,330)],[(568,164),(707,164),(707,330),(568,330)],[(416,342),(555,342),(555,526),(416,526)],[(568,342),(707,342),(707,526),(568,526)]]),
 'kantor84':(866,MD,[[(262,184),(470,184),(470,578),(258,578)],[(483,184),(690,184),(694,578),(483,578)]]),
 'bank99':(866,MD,[[(42,167),(129,167),(129,373),(42,373)],[(141,167),(228,167),(228,373),(141,373)],[(42,383),(129,383),(129,581),(42,581)],[(141,383),(228,383),(228,581),(141,581)]]),
 'pabrik':(859,MD,[]),'tokosepatu':(865,MD,[[(345,214),(430,214),(430,587),(345,587)]]),'tenun':(866,MD,[[(274,235),(391,235),(391,570),(274,570)],[(404,235),(526,235),(526,570),(404,570)]]),'apotek':(864,MD,[[(294,208),(310,190),(340,176),(380,170),(380,599),(294,599)],[(390,170),(425,174),(455,190),(473,208),(473,599),(390,599)]]),'pelabuhan':(857,MD,[]),'minimarket':(864,MD,[]),'museum':(863,MD,[]),'pangkas':(866,MD,[])}
E2=os.environ.get('JENDELA');DALAM.update({q:(y,dict(KA=KA,KI=KI,MD=MD)[c],w) for q,(y,c,w) in (json.loads(E2) if E2 else {}).items()})
if n in LUAR:
    yT,C,pl=LUAR[n];M=cv2.imread(f'{md}/{n}.png',-1)[...,3];M=(M>100).astype(np.uint8)
    if n=='malam':M[:585]=0
    M[yT-4:]=1;fg=cv2.erode(M,E_(9));bg=1-cv2.dilate(M,E_(16));g=np.where(M>0,3,2).astype(np.uint8);g[fg>0]=1;g[bg>0]=0
    if n in('kota99','kampung','kampunghujan'):g[(cv2.erode(M,E_(4))==0)&(M>0)]=3
    B0,F0=np.zeros((1,65)),np.zeros((1,65));cv2.grabCut(LB,g,None,B0,F0,6,cv2.GC_INIT_WITH_MASK);K=((g==1)|(g==3)).astype(np.uint8)
    num,lb,st,_=cv2.connectedComponentsWithStats(K)
    for i in range(1,num):
        if st[i,4]<120:K[lb==i]=0
    K=cv2.resize(cv2.GaussianBlur(K.astype(np.float32),(0,0),.8),(CW,round(1344*k)),interpolation=cv2.INTER_CUBIC);K=cv2.copyMakeBorder(K,py,CH-K.shape[0]-py,0,0,cv2.BORDER_REPLICATE);K=np.clip((K-.5)*3+.42,0,1)
    L=isi(A,cv2.dilate((K>.02).astype(np.float32),E_(7)));L=np.where((my>300)[...,None],np.clip(kuwahara(L,6),0,1),L);G=np.clip((my-yT+3)/3,0,1)
    simpan('langit',L,satu);simpan('tengah',A,K*(1-np.clip((my-yT-1)/3,0,1)));simpan('tanah',isi(A,((my<yT+6)&(my>yT-70)).astype(np.float32)),G);ayun('tengah',hijau*(K>.5)*(my<yT-10),yT-190,yT-20)
    lap=[dict(file='langit.png',jenis='gambar',par=pl),dict(file='tengah.png',jenis='gambar',par=.36,goyang='tengah-ayun.png',ayun=4,tepi='kosong')]
else:
    yT,C,J=DALAM[n];W_=np.maximum.reduce([pol(p) for p in J]+[np.zeros((CH,CW),np.float32)]);G=np.clip((my-yT+3)/3,0,1);simpan('langit',isi(A,1-cv2.erode(W_,E_(3)))if J else A,satu);simpan('tengah',A,(1-W_)*(1-np.clip((my-yT-1)/3,0,1)))
    simpan('tanah',isi(A,((my<yT+6)&(my>yT-70)).astype(np.float32)),G);ayun('langit',hijau*W_,560,900)
    lap=[dict(file='langit.png',jenis='gambar',par=.14,goyang='langit-ayun.png',ayun=3),dict(file='tengah.png',jenis='gambar',par=.40,tepi='kosong')]
lap+=[dict(file='tanah.png',jenis='tanah',par=.36 if n in LUAR else .40,par2=1.2,tepi='kosong'),dict(file='langit.png',jenis='grup',par=1.0,bayang=[],teduh=C['teduh'],terang=C['terang'],uap=[-900,-900])]
json.dump(dict(durasi=8,geser=0,dekat=0,horizon=1000,S=1.5,sinar=dict(garis=C['garis'],miring=C['miring'],bawah=1500),lapisan=lap,daun=int(n in LUAR and n!='malam')),open(d+'/adegan.json','w'))
if len(sys.argv)>5:
    o=[]
    for x in ['langit','tengah','tanah']:q=cv2.imread(f'{d}/{x}.png',-1).astype(np.float32);al=q[...,3:]/255;o.append(cv2.resize(q[...,:3]*al+np.float32([255,0,255])*(1-al),(330,587)))
    cv2.imwrite(sys.argv[5],cv2.hconcat(o))
