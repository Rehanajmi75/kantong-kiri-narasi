"""python periksa3d.py [nama,...] [--lembar hasil.jpg]
Membangun setiap isi daftar.txt yang bergaya 3d dan memotretnya ke contoh/<nama>.jpg. Gagal kalau ada yang error, kosong, dobel, tanpa tag, atau fungsinya ada di kode tapi belum masuk daftar."""
import sys,os,ast,inspect;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import benda3d,tempat3d,cahaya3d,gerak3d,alat3d;from benda3d import *;from kamera import kamera
from PIL import Image,ImageDraw,ImageFont
A=sys.argv[1:];il=A.index('--lembar') if '--lembar' in A else -1;lem=A[il+1] if il>=0 else None;A=A[:il]+A[il+2:] if il>=0 else A;mau=set(A[0].split(',')) if A else None
E_=[[q.strip() for q in l.split('|')] for l in open(H+'/../pustaka/daftar.txt') if l.strip() and l[0] not in '#>'];E_=[e for e in E_ if len(e)>1 and e[1]=='3d'];salah=[]
def gagal(n,p):salah.append(n);print('GAGAL',n,p)
JN={'tempat','benda','bangunan','tanaman','langit','cahaya','gerak'};nama=[e[0] for e in E_]
for e in E_:
    if len(e)<5 or e[2] not in JN:gagal(e[0],'baris tidak lengkap atau jenis tidak dikenal')
    elif len(e[3].split())<3:gagal(e[0],'tag kurang dari 3 kata')
for n in {n for n in nama if nama.count(n)>1}:gagal(n,'dobel')
for m in(benda3d,tempat3d,cahaya3d,gerak3d):
    for n,f in vars(m).items():
        if (inspect.isfunction(f) or inspect.isclass(f)) and f.__module__==m.__name__ and n[0]!='_' and n not in nama and n not in('putar_','genggam','Rz','Rx','acak'):gagal(n,f'ada di {m.__name__}.py tapi belum masuk daftar.txt')
def potret(e):
    s=reset();G.clear();GARIS.clear();MATS.clear();LAMPU.clear();TM[:]=[Matrix()];n,jn,pg=e[0],e[2],e[4]
    if jn=='tempat':
        import siapkan;siapkan.intip(n,(-3.5,-22.4,4.95,-.55,3,2400,1010),f'{H}/contoh/{n}.jpg',17);return
    if jn=='cahaya':getattr(cahaya3d,pg.split('(')[0])();rumah(0,6,lebar=12,depan=(('pintu',0),('jendela',3.5,1 if 'malam' in n else 2)));semak_hijau(-3.5,3);tanah(-20,20,-20,20)
    elif jn=='gerak':
        q=ast.literal_eval(pg);o=gerak3d.Masak((0,0,1),lambda t:(.6,1,1.6)) if q[0]=='masak' else gerak3d.Unggas(*q);o.langkah(.3);cahaya3d.siang_kampung();TM[:]=[Matrix()];tanah(-20,20,-20,20);bpy.context.view_layer.update()
    else:
        cahaya3d.siang_kampung();eval(pg,{**vars(benda3d)})
    ob=[o for o in bpy.data.objects if o.type=='MESH' and not(jn in('gerak','cahaya') and o.name.startswith('tanah'))];P=[o.matrix_world@Vector(c) for o in ob for c in o.bound_box];nv=sum(len(o.data.polygons) for o in ob)
    if not nv:raise ValueError('kosong')
    lo=Vector([min(p[i] for p in P) for i in range(3)]);hi=Vector([max(p[i] for p in P) for i in range(3)]);c=(lo+hi)/2;r=max((hi-lo).length,.6)
    if n!='tanah' and jn not in('gerak','cahaya','langit') and lo.z<1.5:tanah(-90,90,-90,90,jenis=None,warna='#d9cfbf')
    for g in list(G):
        if G[g] and not g.startswith('gerak'):gabung(g)
    d=bpy.data.cameras.new('k');k=bpy.data.objects.new('k',d);s.collection.objects.link(k);a=Vector((-.42,-1,.38)).normalized();k.location=c+a*r*2.1;k.rotation_euler=(-a).to_track_quat('-Z','Y').to_euler();d.angle=.55;s.camera=k;s.render.resolution_x=s.render.resolution_y=320;s.render.resolution_percentage=100;s.cycles.samples=12;s.cycles.use_denoising=True;s.cycles.max_bounces=2;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=86;s.render.filepath=f'{H}/contoh/{n}.jpg';bpy.ops.render.render(write_still=True)
os.makedirs(H+'/contoh',exist_ok=True);K=[]
for e in E_:
    if mau and e[0] not in mau or len(e)<5:continue
    try:potret(e);K.append(e[0])
    except Exception as x:gagal(e[0],repr(x)[:200])
if lem and K:
    k=7;b=-(-len(K)//k);w=Image.new('RGB',(k*210,b*236),(233,226,212));d=ImageDraw.Draw(w);f=ImageFont.truetype(alat3d.HURUF,18) if os.path.exists(alat3d.HURUF) else None
    for i,n in enumerate(K):q=Image.open(f'{H}/contoh/{n}.jpg').convert('RGB');q.thumbnail((204,204));w.paste(q,(i%k*210+105-q.width//2,i//k*236+4));d.text((i%k*210+105,i//k*236+222),n,font=f,fill=(58,42,32),anchor='mm')
    w.save(lem,quality=88)
print(f'{len(K)} bagian 3D diperiksa.',f'{len(salah)} masalah' if salah else 'BERES');sys.exit(1 if salah else 0)
