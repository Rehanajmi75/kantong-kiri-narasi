"""python sampul.py [vid,...]  tulisan hook di atas gambar bersih dari sampul.sh -> $KERJA/smp/sampul-<vid>.jpg"""
import os,sys,io
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
K=os.environ.get('KERJA','/tmp/kerja');W_=K+'/node_modules/@fontsource/inter/files/inter-latin-900-normal.woff2';f=TTFont(W_ if os.path.exists(W_) else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../tools3d/fonts/InterDisplay-Black.otf'));f.flavor=None;f.save(K+'/inter900.ttf')
P,Q=(255,255,255),(255,214,64)
# gambar, geser ke atas, y atas, y bawah, atas, bawah
S={'34':('34/00072.png',0,272,1450,['TUKANG JAHIT'],['DAPAT 50 RIBU SEHARI','SEBULAN BERAPA?']),
'35':('35/00060.jpg',40,272,1410,['HALAMAN BECEK'],['GALI LUBANG 1 METER','DIISI APA?']),
'36':('36/00144.png',-70,272,1400,['UANG 100 RIBU'],['DARI PLASTIK','KENAPA DIGANTI?']),
'37':('37/00114.png',35,272,1480,['INDOMIE'],['LAHIR TAHUN 1972','SIAPA PEMBUATNYA?']),
'38':('38/00048.png',130,272,1465,['KALENG KHONG GUAN'],['IBU + 2 ANAK','AYAHNYA MANA?']),
'39':('39/00180.jpg',150,272,1465,['TERNAK LELE'],['60 EKOR DI 1 EMBER','KOK BISA?']),
'40':('40/00018.png',0,272,1440,['JUALAN JAGUNG'],['1 TON HABIS SEHARI','UNTUNG BERAPA?']),
'41':('41/01356.jpg',-75,240,1265,['PIPA WC'],['SENGAJA DIBENGKOKIN','BUAT APA?']),
'42':('42/00642.jpg',0,250,1500,['RUMAH PANGGUNG'],['TIANG NGGAK DITANAM','KENAPA?']),
'43':('43/01356.jpg',0,250,1500,['HELM BEKAS JATUH'],['LUARNYA MULUS','KOK DIGANTI?']),
'44':('44/00690.jpg',0,225,1420,['ATM PERTAMA'],['BELUM PAKAI KARTU','TERUS PAKAI APA?']),
'45':('45/03216.jpg',0,250,1540,['KARET KULKAS'],['DALAMNYA ADA MAGNET','BUAT APA?']),
'56':('56/00996.png',0,250,1470,['UANG DARI KAIN'],['1 LEMBAR = 1 TELUR','KOK BISA?']),
'57':('57/00072.png',62,250,1505,['KONTER PULSA'],['UNTUNG 1.000 PER TRANSAKSI','KOK BISA 8 PEGAWAI?'])}
def baris(d,t,y,w,mx):
    s=mx
    while ImageFont.truetype(K+'/inter900.ttf',s).getlength(t)>970:s-=2
    F=ImageFont.truetype(K+'/inter900.ttf',s);d.append((t,F,y,w,s));return y+int(s*1.02)
for v in(sys.argv[1].split(',') if len(sys.argv)>1 else S):
    g,up,ya,yb,A,B=S[v];im=Image.open(f'{K}/smp/{g}').convert('RGB')
    if up<0:o=Image.new('RGB',im.size);o.paste(im.crop((0,0,1080,-up)).transpose(Image.FLIP_TOP_BOTTOM),(0,0));o.paste(im,(0,-up));im=o
    if up>0:o=Image.new('RGB',im.size);o.paste(im.crop((0,up,1080,1920)),(0,0));o.paste(im.crop((0,1919-up,1080,1919)).transpose(Image.FLIP_TOP_BOTTOM),(0,1920-up));im=o
    L=[];y=ya
    for t in A:y=baris(L,t,y,P,150)
    y=yb
    for i,t in enumerate(B):y=baris(L,t,y,Q if i==len(B)-1 else P,130)
    sh=Image.new('L',im.size,0);d=ImageDraw.Draw(sh)
    for t,F,y,w,s in L:d.text((546,y+12),t,font=F,fill=170,anchor='mt',stroke_width=int(s*.14))
    im.paste((20,12,10),(0,0),sh.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(im)
    for t,F,y,w,s in L:d.text((540,y),t,font=F,fill=w,anchor='mt',stroke_width=int(s*.13),stroke_fill=(26,18,14))
    for t,F,y,w,s in L:d.text((540,y),t,font=F,fill=w,anchor='mt')
    im.save(f'{K}/smp/sampul-{v}.jpg',quality=93)
