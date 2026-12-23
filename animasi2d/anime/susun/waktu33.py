"""Naskah short 33 -> waktu kata, adegan, teks (penuh.json)."""
import json,difflib,re
R='/home/claude/kantong-kiri-narasi/';D=.2
nas=open(R+'naskah/short-33-pentol.txt').read().split();den=json.load(open(R+'audio/short-33-pentol.cek.json'))['kata']
b=lambda k:re.sub(r'[^a-z0-9]','',k.lower());A=[b(x) for x in nas];B=[b(x['kata']) for x in den];t=[None]*len(A)
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if i1==i2 or j1==j2:continue
    m,s=den[j1]['mulai'],den[j2-1]['selesai']
    for n in range(i1,i2):
        if i2-i1==j2-j1:x=den[j1+n-i1];t[n]=[x['mulai'],x['selesai']]
        else:p=(s-m)/(i2-i1);t[n]=[m+p*(n-i1),m+p*(n-i1+1)]
print('hilang',[nas[i] for i in range(len(A)) if t[i] is None])
K=[(w,round(x[0]+D,3),round(x[1]+D,3)) for w,x in zip(nas,t)]
for i,k in enumerate(K):print(i,*k,end=' | ')
json.dump(K,open('kata33.json','w'))
S=[0,5.25,10.22,11.92,14.8,17.78,23.3,29.72,33.36,36.22,38.13,43.72,48.0];w=lambda i,s:round(K[i][1]-S[s],3)
W=[{},dict(setengah=w(21,1),tujuh=w(24,1)),dict(lima=w(29,2)),{},{},{},dict(lratus=w(63,6),belum=w(71,6),bahan=w(73,6),saus=w(74,6),cup=w(75,6),sewa=w(77,6)),dict(proyeksi2=w(84,7),bukan=w(85,7)),dict(angka9=w(90,8)-.45,sepi=w(92,8),ramai=w(95,8)),{},dict(timA=w(103,10),atau=w(111,10),timB=w(112,10),bikin=w(114,10),nol=w(118,10)),dict(follow=w(122,11))]
cam=[ # latar, geser, dekat, naik
 ['D',-26,30,0,.05,0,0],['T',24,-14,.06,.12,0,-10],['D',150,205,.26,.32,30,20],['T',-14,20,.0,.06,0,0],['D',-20,20,.03,0,0,-20],['S',-30,30,0,.05,0,0],['T',50,80,.05,.13,20,60],['T',60,135,.10,.24,-40,-20],['S',62,96,.10,.15,-30,-50],['D',-40,24,0,.04,0,0],['D',-30,40,.02,.05,0,0],['S',60,40,.02,.07,-20,-30]]
tk=[]
def c(i,j,*x):
    a=K[i][1]-.04;b=K[j][2]
    if j+1<len(K) and K[j+1][1]-b<.3:b=K[j+1][1]-.04
    else:b+=.12
    tk.append(dict(a=round(a,3),b=round(b,3),w=[[p.strip('*'),int('*' in p)] for p in x]))
c(0,3,'*Tiga ratus','cup sehari');c(4,5,'Itu angka');c(6,7,'yang','*dijanjikan');c(8,10,'ke calon mitra');c(11,12,'waralaba','*pentol')
c(13,15,'Detik pernah menulis');c(16,18,'tentang waralaba pentol');c(19,20,'dengan','*modal');c(21,22,'*tiga setengah');c(23,25,'sampai','*tujuh juta')
c(26,28,'Satu cup dijual');c(29,30,'*lima ribu');c(31,32,'Di brosur');c(33,33,'*proyeksinya');c(34,37,'*tiga ratus','cup sehari')
c(38,39,'Kalau benar');c(40,41,'uang masuknya');c(42,46,'*1,5 juta','per hari');c(47,48,'Tapi mitra');c(49,50,'yang diwawancarai');c(51,54,'setelah dua bulan');c(55,56,'rata-rata laku');c(57,60,'sekitar','*seratus cup')
c(61,62,'Uang masuknya');c(63,65,'*500 ribu');c(66,68,'*sepertiga','dari proyeksi');c(69,72,'Belum','*dipotong');c(73,73,'*bahan');c(74,74,'*saus');c(75,75,'*cup');c(76,78,'dan','*sewa tempat')
c(79,79,'*Pelajarannya');c(80,83,'angka di brosur');c(84,84,'itu','*proyeksi');c(85,86,'*bukan','janji');c(87,89,'Coba hitung pakai');c(90,92,'angka','*paling sepi');c(93,95,'bukan paling ramai')
c(96,99,'Kalau masih masuk akal');c(100,101,'*baru jalan');c(102,104,'Kamu','*tim A');c(105,106,'beli waralaba');c(107,110,'yang sudah ada','*mereknya');c(111,113,'atau','*tim B');c(114,116,'bikin merek sendiri');c(117,118,'dari','*nol?')
c(119,121,'Jawab di','*komen');c(122,124,'Follow','*Kantong Kiri');c(125,128,'buat hitungan','*usaha lainnya')
for x in tk:
    if x['w'][0][0]=='Pelajarannya':x['a']=30.0
tk[0]['a']=-1;tk[-1]['b']=47.6
json.dump(dict(T=S[-1],mulai=S,W=W,cam=cam,teks=tk),open('penuh.json','w'),indent=1)
