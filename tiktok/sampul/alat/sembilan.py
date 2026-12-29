"""Sampul sembilan video lama TikTok 21.00, 1 sampai 10 Januari 2027. python sembilan.py <visual> <frame> <keluar>
<visual> = folder anime90-*/ (akun-1, berkas channel kantong-kiri/visual; sebagian juga di cabang gambar-sementara)
<frame>  = frame dari video aslinya: l03.png (Short 13, detik 26,5), g07.png (Short 31, detik 36,5), k.png (Short 21, detik 1,5)
Tanpa cv2, jadi jalan di mesin mana pun yang punya numpy dan pillow."""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
V,F,O=sys.argv[1:4];os.makedirs(O,exist_ok=True)
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../tools3d/fonts/InterDisplay-Black.otf')
KN=(255,214,64);P=(255,255,255);G=(28,18,12);W,H=1080,1920
def muat(p,zoom=1,cx=.5,cy=.5):
    im=(p if isinstance(p,Image.Image) else Image.open(p)).convert('RGB');s=max(W/im.width,H/im.height)*zoom;im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-W)*cx);y=int((im.height-H)*cy);return im.crop((x,y,x+W,y+H))
def tempel(bg,ob,tinggi,cx,atas,bayang=.5):
    s=tinggi/ob.height;o=ob.resize((round(ob.width*s),round(tinggi)),Image.LANCZOS);x=int(cx-o.width/2);L=Image.new('RGBA',(W,H),(0,0,0,0));L.paste(o,(x,int(atas)),o);b=bg.convert('RGBA')
    S=Image.new('RGBA',(W,H),(10,10,25,255));S.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*bayang)));return Image.alpha_composite(Image.alpha_composite(b,S),L).convert('RGB')
def ukur(t,maks,lebar=960):
    u=maks
    while ImageFont.truetype(FONT,u).getlength(t)>lebar:u-=2
    return ImageFont.truetype(FONT,u)
def teks(img,atas,bawah,y0=292,yb=1604,maks=196):
    B=[];y=y0;h_=lambda f:(f.getbbox('H')[1],f.getbbox('H')[3]-f.getbbox('H')[1])
    for t in atas:f=ukur(t,maks);o,h=h_(f);B.append((t,f,y-o,P));y+=h+44
    y=yb
    for i,t in enumerate(reversed(bawah)):f=ukur(t,maks);o,h=h_(f);y-=h;B.append((t,f,y-o,KN if i==0 else P));y-=44
    img=img.convert('RGBA');L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
    for t,f,y,c in B:d.text(((W-f.getlength(t))/2+8,y+14),t,font=f,fill=(0,0,0,190),stroke_width=24,stroke_fill=(0,0,0,190))
    img=Image.alpha_composite(img,L.filter(ImageFilter.GaussianBlur(14)));d=ImageDraw.Draw(img)
    for t,f,y,c in B:d.text(((W-f.getlength(t))/2,y),t,font=f,fill=c,stroke_width=18,stroke_fill=G)
    for t,f,y,c in B:d.text(((W-f.getlength(t))/2,y),t,font=f,fill=c)
    return img.convert('RGB')
def isi(im,kotak,tekstur=0):
    """tutup label lama: sambung warna dari keempat tepi, lalu tambahkan butir halus dari area sejauh `tekstur` piksel di bawahnya"""
    a=np.array(im).astype(float);hal=np.array(im.filter(ImageFilter.GaussianBlur(12))).astype(float)
    for x0,y0,x1,y1 in kotak:
        u=np.linspace(0,1,y1-y0)[:,None,None];v=np.linspace(0,1,x1-x0)[None,:,None];t,b,l,r=hal[y0-1,x0:x1][None],hal[y1,x0:x1][None],hal[y0:y1,max(x0-1,0)][:,None],hal[y0:y1,min(x1,W-1)][:,None]
        w1=1/(np.minimum(u,1-u)+.02);w2=1/(np.minimum(v,1-v)*3+.02);n=(t*(1-u)+b*u)*w1+(l*(1-v)+r*v)*w2;n/=(w1+w2)
        if tekstur:n+=(a-hal)[y0+tekstur:y1+tekstur,x0:x1]
        a[y0:y1,x0:x1]=n
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))
T=lambda p:Image.open(f'{V}/{p}.png').convert('RGBA');B=lambda p:Image.open(f'{V}/{p}.png').convert('RGB')
def kartu(w,h,isi_,r=0,warna='#fff6e0',tepi='#2a1a14'):
    s=2;L=Image.new('RGBA',((w+40)*s,(h+40)*s),(0,0,0,0));d=ImageDraw.Draw(L);d.rounded_rectangle((20*s,20*s,(w+20)*s,(h+20)*s),22*s,fill=warna,outline=tepi,width=8*s)
    for t,y,u,c,coret in isi_:
        f=ImageFont.truetype(FONT,u*s);x=(w+40)*s/2;d.text((x,(y+20)*s),t,font=f,fill=c,anchor='mm')
        if coret:q=f.getlength(t)/2+14*s;d.line((x-q,(y+20+8)*s,x+q,(y+20-8)*s),fill='#d0342c',width=11*s)
    return L.resize((w+40,h+40),Image.LANCZOS).rotate(r,Image.BICUBIC,expand=True)
def simpan(n,im,a,b,**k):im.save(f'{O}/bersih-{n}.png');teks(im,a,b,**k).save(f'{O}/{n}.jpg',quality=93)
if __name__=='__main__':
    simpan('s17-laundry',tempel(muat(B('anime90-laundry/02-dalam')),T('anime90-laundry/potong/t3-keranjang'),1690,560,440),['LAUNDRY KILOAN'],['MODAL DI BAWAH 4 JUTA','ISINYA APA?'])
    l=isi(isi(Image.open(F+'/l03.png').convert('RGB'),[(18,108,446,266),(140,288,942,455)]),[(210,1355,860,1525)],180)
    simpan('s13-lele',muat(l,1.22,.42,.42),['LELE ITU KANIBAL'],['YANG KECIL DIMAKAN','CEGAHNYA GIMANA?'])
    k=tempel(muat(B('anime90-kurir/04-jalan')),kartu(560,330,[('1 DOLAR',60,58,'#2a1a14',0),('Rp2.300',150,72,'#7a6a5a',1),('Rp16.000',250,100,'#d0342c',0)],4),380,740,470,.55)
    simpan('s05-krismon',tempel(k,T('anime90-koin/potong/t3-kaget'),1500,430,590),['KRISMON 1998'],['DOLAR JADI 16.000','HARGA NAIK BERAPA?'])
    simpan('s16-kopi',tempel(muat(B('anime90-kopi/01-kedai')),T('anime90-kopi/potong/t1-es-kopi'),1980,560,445),['KOPI SUSU'],['25 RIBU SEHARI','SETAHUN BERAPA?'])
    simpan('s19-gorengan',tempel(muat(B('anime90-gorengan/01-gerobak')),T('anime90-gorengan/potong/t3-hitung'),1560,650,470),['1 GEROBAK GORENGAN'],['OMZET 2 JUTA SEHARI','LAKU BERAPA BIJI?'])
    simpan('s20-ojol',tempel(muat(B('anime90-ojol/01-pangkalan')),T('anime90-ojol/potong/t1-helm'),1760,560,445),['OJOL SEHARIAN'],['7 DARI 10 DRIVER','DI BAWAH 100 RIBU?'])
    a=Image.open(F+'/k.png').convert('RGB');r=196;cx,cy=681,1066;c=a.crop((cx-r,cy-r,cx+r,cy+r)).resize((1176,1176),Image.LANCZOS).convert('RGBA');m=Image.new('L',(1176,1176),0);ImageDraw.Draw(m).ellipse((8,8,1168,1168),fill=255);c.putalpha(m.filter(ImageFilter.GaussianBlur(1.5)))
    im=tempel(muat(B('anime90-koin/01-laci')),T('anime90-koin/potong/t2-mikir'),1640,330,520);im=tempel(im,c,470,760,560,.6);im=tempel(im,kartu(430,130,[('Rp100 JUTA',66,64,'#d0342c',0)],-5),200,770,1010,.5)
    simpan('s21-koin',im,['KOIN SERIBU SAWIT'],['DIJUAL 100 JUTA','NILAI ASLINYA?'])
    g=isi(Image.open(F+'/g07.png').convert('RGB'),[(30,210,1050,335)])
    q=np.array(g);h0=np.array(g.filter(ImageFilter.GaussianBlur(3))).astype(float) # tulisan di papan gerobak ditutup kayu biru, supaya tidak beradu dengan tulisan sampul
    for x in range(0,872):
        k=int(.058*x);y0,y1=1478-k,1650-k;pj=[1424-k+(i%46 if (i//46)%2==0 else 45-i%46) for i in range(y1-y0)];q[y0:y1,x]=np.clip(q[pj,x]*(1-np.linspace(0,.06,y1-y0))[:,None],0,255)
    g=Image.fromarray(q)
    simpan('s31-gerobak-gorengan',muat(g,1.0),['GEROBAK GORENGAN'],['DIGORENG 2 KALI','BUAT APA?'],y0=250)
    simpan('s22-kurir',tempel(muat(B('anime90-kurir/01-pagar')),T('anime90-kurir/potong/t1-paket'),1800,560,445),['KURIR PAKET'],['1 PAKET 2 RIBU','SEHARI DAPAT BERAPA?'])
