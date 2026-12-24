from hook import *
import json
O='/tmp/v/h/o-%s.png'
def simpan(n,im,a,b,**k): im.save('/tmp/v/h/b-%s.png'%n); teks(im,a,b,**k).save(O%n)
def T(p,**k): return potong(A+p+'.png',**k)
B=lambda p:Image.open(A+p+'.png').convert('RGB')
# parkir: papan neon tak terbaca dihapus
r=B('parkir-anime90-bg/06-malam'); n=np.array(r); hs=cv2.cvtColor(n,cv2.COLOR_RGB2HSV); mk=((hs[...,0]>62)&(hs[...,0]<115)&(hs[...,1]>28)).astype('uint8'); z=np.zeros_like(mk); z[415:582,185:600]=1
mk=cv2.dilate(mk*z,np.ones((13,13),'uint8'))*255; f=cv2.inpaint(n,mk,5,cv2.INPAINT_TELEA); f2=cv2.GaussianBlur(f,(0,0),9); w=cv2.GaussianBlur(mk.astype('float32')/255,(0,0),3)[...,None]; r=Image.fromarray((f*(1-w)+f2*w).astype('uint8'))
simpan('s24-parkir',tempel(muat(r),T('parkir-anime90-tokoh/t3-hitung'),1900,560,455),['TUKANG PARKIR'],['100 MOTOR','DAPAT BERAPA?'])
g=Image.open(A+'gunting-anime90-tokoh/t2-kaget.png').convert('RGB'); ImageDraw.Draw(g).ellipse((518,70,556,108),fill=g.getpixel((512,112))); g.save('/tmp/v/art/kaget.png')
simpan('s27-gunting',tempel(muat(B('gunting-anime90-bg/01-rumah')),potong('/tmp/v/art/kaget.png',tol=9),1500,560,470),['UANG 1950'],['DIGUNTING DUA','MASIH LAKU?'])
simpan('s28-cucisepatu',tempel(muat(B('sepatu-anime90-bg/01-kios')),T('sepatu-anime90-tokoh/t3-hitung'),1900,540,455),['CUCI SEPATU'],['30 RIBU SEPASANG','UNTUNG BERAPA?'])
simpan('s29-guru',tempel(muat(B('guru-anime90-bg/01-kelas')),T('guru-anime90-tokoh/t2-amplop'),1900,540,455),['GAJI HONORER'],['1 DARI 5 GURU','CUMA 500 RIBU?'])
simpan('s11-bakso',muat(B('bakso-anime90-bg/01-meja'),1.0),['JUALAN BAKSO'],['MODAL 200 RIBU','OMZET 27 JUTA?'])
simpan('s23-pisang',tempel(muat(B('pisang-anime90-bg/01-gerobak')),T('pisang-anime90-tokoh/t2-saji'),1750,540,455),['PISANG KEJU'],['700 PORSI SEHARI','KOK BISA?'])
simpan('s06-penjaga-warung',muat(Image.open('/tmp/v/g/w0.png'),1.55,.62,.62),['JAGA WARUNG'],['12 JAM SEHARI','GAJI BERAPA?'])
simpan('s32-kopikeliling',muat(Image.open('/tmp/v/h/kopi.png'),1.12,.9,.55),['KOPI KELILING'],['MODAL 3 JUTA','UNTUNG BERAPA?'])
simpan('s09-paralon',muat(Image.open('/tmp/v/g/6-paralon.png')),['TANAM SAYUR'],['1 PARALON ISI 10','CARANYA?'])
simpan('s25-kipas',muat(isi(Image.open('/tmp/v/h/k4.0.png').convert('RGB'),[(50,140,410,230)])),['KIPAS ANGIN'],['DEBU SETEBAL INI','KAPAN DICUCI?'])
m=isi(Image.open('/tmp/v/h/mag.png').convert('RGB'),[(45,150,410,250)])
simpan('s26-maggot',muat(m,1.25,.5,.2),['MAGGOT'],['10 KG SAMPAH','HABIS SEHARI?'])
