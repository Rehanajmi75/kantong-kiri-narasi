"""Gambar diam adegan dua: satu latar utuh + kelompok tokoh. python diam.py <Brosur|Sepi> <latar.png> <keluar.jpg>"""
import os;os.environ['SAPU']='.35'
from susun import *
import tempfile
cv2.setNumThreads(4)
n,lat,out=sys.argv[1:4];CW,CH=1240,2204
a=cv2.imread(lat).astype(np.float32)/255
if a.shape[1]!=CW:
    t=cv2.resize(a,(CW,round(1344*CW/768)),interpolation=cv2.INTER_LANCZOS4);p=round(10*CW/768);a=cv2.copyMakeBorder(t,p,CH-t.shape[0]-p,0,0,cv2.BORDER_REPLICATE)
a=np.clip(a,0,1);a=kuwahara(a,4)*.45+a*.55;a=np.clip(a+(a-cv2.GaussianBlur(a,(0,0),1.5))*.55,0,1)
a=np.clip(a*(1+guratan(CW,CH,5,6500)[...,None]*.025)*(1+derau(CW,CH,150,6,4)[...,None]*.12),0,1).astype(np.float32)
d=tempfile.mkdtemp();cv2.imwrite(d+'/l.png',(a*255+.5).astype(np.uint8))
C={'Brosur':dict(teduh=[.95,.93,.92],terang=[1.0,1.04,1.06],bayang=[],sinar={"garis":[[760,130,.16],[930,80,.12],[1060,150,.16]],"miring":-520,"bawah":1350}),
   'Sepi':dict(teduh=[.80,.80,.90],terang=[.80,.97,1.10],bayang=[[250,1440,300,28,.65],[860,1516,300,26,.7],[352,1590,165,17,.65]],sinar={"garis":[[-40,200,.12],[260,120,.08]],"miring":560,"bawah":1500})}[n]
json.dump({"durasi":8,"geser":0,"dekat":0,"horizon":1000,"S":1.5,"sinar":C['sinar'],"lapisan":[{"file":"l.png","jenis":"gambar","par":0},{"file":"l.png","jenis":"grup","par":0,"bayang":C['bayang'],"teduh":C['teduh'],"terang":C['terang'],"uap":[-900,-900]}]},open(d+'/adegan.json','w'))
A=Adegan(d);o=A(1.2,cv2.imread(f'g{n}/0072.png',-1));cv2.imwrite(out,o,[cv2.IMWRITE_JPEG_QUALITY,95])
