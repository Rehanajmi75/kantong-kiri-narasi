"""Naskah short 33 -> waktu kata, adegan, teks (penuh.json)."""
import json,difflib,re,subprocess
R='/home/claude/kantong-kiri-narasi/';D=.2
nas=open(R+'naskah/short-33-pentol.txt').read().split();den=json.load(open(R+'audio/short-33-pentol.cek.json'))['kata']
b=lambda k:re.sub(r'[^a-z0-9]','',k.lower());A=[b(x) for x in nas];B=[b(x['kata']).replace('kap','cup') for x in den];t=[None]*len(A)
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if i1==i2 or j1==j2:continue
    m,s=den[j1]['mulai'],den[j2-1]['selesai']
    for n in range(i1,i2):
        if i2-i1==j2-j1:x=den[j1+n-i1];t[n]=[x['mulai'],x['selesai']]
        else:p=(s-m)/(i2-i1);t[n]=[m+p*(n-i1),m+p*(n-i1+1)]
print('hilang',[nas[i] for i in range(len(A)) if t[i] is None])
# awal kata dari Whisper sering jatuh di tengah jeda, jadi digeser ke ujung jeda yang sebenarnya
dm=[(float(x[1])-float(x[2]),float(x[1])) for x in re.finditer(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',R+'audio/short-33-pentol.mp3','-af','silencedetect=n=-38dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr)]
for x in t:
    for p,q in dm:
        if p-.12<=x[0]<q<x[1]:x[0]=q
        if x[0]<p<x[1]<=q+.05:x[1]=p
K=[(w,round(x[0]+D,3),round(x[1]+D,3)) for w,x in zip(nas,t)]
for i,k in enumerate(K):print(i,*k,end=' | ')
json.dump(K,open('kata33.json','w'))
S=[0]+[round(K[i][1]-.1,3) for i in(13,26,31,38,47,60,82,90,99,105,122)]+[round(K[-1][2]+.75,2)];w=lambda i,s:round(K[i][1]-S[s],3)
W=[{},dict(setengah=w(21,1),tujuh=w(24,1)),dict(lima=w(29,2)),{},{},{},dict(lratus=w(66,6),belum=w(74,6),bahan=w(76,6),saus=w(77,6),cup=w(78,6),sewa=w(80,6)),dict(proyeksi2=w(87,7),bukan=w(88,7)),dict(angka9=w(93,8)-.45,sepi=w(95,8),ramai=w(98,8)),{},dict(timA=w(106,10),atau=w(114,10),timB=w(115,10),bikin=w(117,10),nol=w(121,10)),dict(follow=w(125,11))]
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
c(38,39,'Kalau benar');c(40,41,'uang masuknya');c(42,46,'*1,5 juta','per hari');c(47,49,'Tapi menurut','*pemiliknya');c(50,52,'setelah dua bulan');c(53,56,'ada mitra yang laku');c(57,59,'minimal','*seratus cup')
c(60,63,'*Kalau','itu per hari');c(64,65,'uang masuknya');c(66,68,'*500 ribu');c(69,71,'*sepertiga','dari proyeksi');c(72,75,'Belum','*dipotong');c(76,76,'*bahan');c(77,77,'*saus');c(78,78,'*cup');c(79,81,'dan','*sewa tempat')
c(82,82,'*Pelajarannya');c(83,86,'angka di brosur');c(87,87,'itu','*proyeksi');c(88,89,'*bukan','janji');c(90,92,'Coba hitung pakai');c(93,95,'angka','*paling sepi');c(96,98,'bukan paling ramai')
c(99,102,'Kalau masih masuk akal');c(103,104,'*baru jalan');c(105,107,'Kamu','*tim A');c(108,109,'beli waralaba');c(110,113,'yang sudah ada','*mereknya');c(114,116,'atau','*tim B');c(117,119,'bikin merek sendiri');c(120,121,'dari','*nol?')
c(122,124,'Jawab di','*komen');c(125,127,'Follow','*Kantong Kiri');c(128,131,'buat hitungan','*usaha lainnya')
for x in tk:
    if x['w'][0][0]=='Pelajarannya':x['a']=S[7]+.1
tk[0]['a']=-1;tk[-1]['b']=S[-1]-.4
json.dump(dict(T=S[-1],mulai=S,W=W,cam=cam,teks=tk),open('penuh.json','w'),indent=1)
