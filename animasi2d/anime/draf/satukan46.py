"""Gambar kunci Short 46 sampai 57 versi anime: latar lukisan + kelompok tokoh. python satukan46.py <kelompok-dir> <latar-dir> <keluar-dir> [nomor...]
Latar dicari di <latar-dir>/<nama>.png (768x1344)."""
import os,sys,json,tempfile
os.environ['SAPU']='.35';os.environ['ASLI']='1'
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../susun'))
from susun import *
cv2.setNumThreads(4);CW,CH=1240,2204
C=dict(siang=dict(teduh=[.93,.93,.92],terang=[.98,1.03,1.06],sinar=dict(garis=[[330,120,.12],[700,150,.12]],miring=-420,bawah=1500)),
 subuh=dict(teduh=[.90,.88,.92],terang=[.90,.99,1.08],sinar=dict(garis=[[560,220,.10]],miring=300,bawah=1500)),
 hujan=dict(teduh=[.94,.90,.86],terang=[1.03,1.0,.97],sinar=dict(garis=[],miring=0,bawah=10)),
 ruang=dict(teduh=[.92,.93,.92],terang=[.96,1.02,1.05],sinar=dict(garis=[[420,130,.09],[640,110,.08]],miring=-300,bawah=1500)))
L={'46':('subuh27','subuh',0),'47':('museum','ruang',0),'48':('pom74','siang',0),'50':('hujankota','hujan',0),'51':('tokosepatu','ruang',0),'52':('kebun','siang',0),'53':('pangkas','ruang',0),'54':('pom74','siang',1),'56':('tenun','ruang',0),'57':('kota99','siang',0)}
kd,ld,od=sys.argv[1:4];os.makedirs(od,exist_ok=True)
for n in sys.argv[4:] or L:
    nm,cy,bl=L[n];a=cv2.imread(f'{ld}/{nm}.png').astype(np.float32)/255
    if bl:a=a[:,::-1]
    t=cv2.resize(a,(CW,round(1344*CW/768)),interpolation=cv2.INTER_LANCZOS4);p=round(10*CW/768);a=np.clip(cv2.copyMakeBorder(t,p,CH-t.shape[0]-p,0,0,cv2.BORDER_REPLICATE),0,1)
    a=kuwahara(a,4)*.45+a*.55;a=np.clip(a+(a-cv2.GaussianBlur(a,(0,0),1.5))*.55,0,1)
    a=np.clip(a*(1+guratan(CW,CH,5,6500)[...,None]*.025)*(1+derau(CW,CH,150,6,4)[...,None]*.12),0,1).astype(np.float32)
    d=tempfile.mkdtemp();cv2.imwrite(d+'/l.png',(a*255+.5).astype(np.uint8));c=C[cy]
    json.dump({"durasi":8,"geser":0,"dekat":0,"horizon":1000,"S":1.5,"sinar":c['sinar'],"lapisan":[{"file":"l.png","jenis":"gambar","par":0},{"file":"l.png","jenis":"grup","par":0,"bayang":[],"teduh":c['teduh'],"terang":c['terang'],"uap":[-900,-900]}]},open(d+'/adegan.json','w'))
    A=Adegan(d)
    if cy in('ruang','hujan'):A.daun=[]
    o=A(1.2,cv2.imread(f'{kd}/{n}.png',-1));cv2.imwrite(f'{od}/{n}.png',o);print(n,flush=True)
