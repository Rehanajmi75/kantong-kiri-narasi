"""Satukan latar lukisan dan kelompok tokoh. python satukan.py <nama> <latar.png> <keluar.jpg> [balik]   (dari susun/diam.py)"""
import os,sys
os.environ['SAPU']='.35';os.environ['ASLI']='1'
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../susun'))
from susun import *
import tempfile
cv2.setNumThreads(2)
n,lat,out=sys.argv[1:4];CW,CH=1240,2204
a=cv2.imread(lat).astype(np.float32)/255
if len(sys.argv)>4:a=a[:,::-1]
t=cv2.resize(a,(CW,round(1344*CW/768)),interpolation=cv2.INTER_LANCZOS4);p=round(10*CW/768);a=cv2.copyMakeBorder(t,p,CH-t.shape[0]-p,0,0,cv2.BORDER_REPLICATE)
a=np.clip(a,0,1);a=kuwahara(a,4)*.45+a*.55;a=np.clip(a+(a-cv2.GaussianBlur(a,(0,0),1.5))*.55,0,1)
a=np.clip(a*(1+guratan(CW,CH,5,6500)[...,None]*.025)*(1+derau(CW,CH,150,6,4)[...,None]*.12),0,1).astype(np.float32)
d=tempfile.mkdtemp();cv2.imwrite(d+'/l.png',(a*255+.5).astype(np.uint8))
siang=dict(teduh=[.93,.93,.92],terang=[.98,1.03,1.06],sinar={"garis":[[330,120,.12],[700,150,.12]],"miring":-420,"bawah":1500})
sore=dict(teduh=[.80,.80,.90],terang=[.80,.97,1.10],sinar={"garis":[[-40,200,.12],[260,120,.08]],"miring":560,"bawah":1500})
ruang=dict(teduh=[.90,.91,.92],terang=[.94,1.01,1.05],sinar={"garis":[[660,130,.14],[860,110,.12]],"miring":-420,"bawah":1500})
ruang2=dict(teduh=[.92,.93,.92],terang=[.96,1.02,1.05],sinar={"garis":[[120,130,.13],[320,110,.11]],"miring":420,"bawah":1500})
malam=dict(teduh=[.84,.78,.82],terang=[.86,.88,.98],sinar={"garis":[],"miring":0,"bawah":10})
C={'jahit1':siang,'jahit2':sore,'jahit3':siang,'uang':siang,'mi':ruang,'kaleng':ruang2,'jagung':malam}[n]
json.dump({"durasi":8,"geser":0,"dekat":0,"horizon":1000,"S":1.5,"sinar":C['sinar'],"lapisan":[{"file":"l.png","jenis":"gambar","par":0},{"file":"l.png","jenis":"grup","par":0,"bayang":[],"teduh":C['teduh'],"terang":C['terang'],"uap":[-900,-900]}]},open(d+'/adegan.json','w'))
A=Adegan(d)
if n in('mi','kaleng','jagung'):A.daun=[]
o=A(1.2,cv2.imread(f'/tmp/kerja/kel/{n}.png',-1));cv2.imwrite(out,o,[cv2.IMWRITE_JPEG_QUALITY,95])
