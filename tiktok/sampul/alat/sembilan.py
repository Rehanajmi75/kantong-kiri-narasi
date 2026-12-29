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
def krismon():
    # gambar ulang gaya videonya sendiri (Short 5): kota malam datar, lantai bergaris, grafik merah, uang US$1. Digambar 2x lalu dikecilkan
    z=2;im=Image.new('RGB',(W*z,H*z));a=np.zeros((H*z,W*z,3));u=np.linspace(0,1,H*z)[:,None,None];a[:]=np.array([14,26,66])*(1-u)+np.array([30,54,118])*u
    yy,xx=np.mgrid[0:H*z,0:W*z];g=np.exp(-(((xx/z-800)/520)**2+((yy/z-760)/420)**2))[...,None];a=a+g*np.array([96,22,40]);im=Image.fromarray(np.clip(a,0,255).astype('uint8'));d=ImageDraw.Draw(im,'RGBA');r=np.random.RandomState(5);Z=1215
    kot=lambda x0,y0,x1,y1,c,**k:d.rectangle((x0*z,y0*z,x1*z,y1*z),fill=c,**k)
    for lap,(c,ti,lb) in enumerate([((44,72,150),(420,690),(110,150)),((30,50,112),(250,430),(90,140)),((20,34,82),(120,270),(80,130))]):
        x=-30
        while x<W:
            w=r.randint(*lb);h=r.randint(*ti);kot(x,Z-h,x+w-8,Z,c)
            for wy in range(int(Z-h+22),Z-20,38):
                for wx in range(int(x+14),int(x+w-26),28):
                    if r.rand()<.42:kot(wx,wy,wx+11,wy+17,(255,214,110,150 if lap else 110))
            x+=w
    d.rectangle((0,Z*z,W*z,H*z),fill=(22,40,96))
    for i in range(-14,15):d.line(((540+i*62)*z,Z*z,(540+i*330)*z,H*z),fill=(120,156,236,90),width=3*z//2)
    for i in range(1,14):y=Z+(i/13)**2.1*(H-Z);d.line((0,y*z,W*z,y*z),fill=(120,156,236,90),width=3*z//2)
    for y in range(560,1201,128):d.line((70*z,y*z,1010*z,y*z),fill=(170,196,255,70),width=2*z)
    q=[(70,1196),(230,1180),(360,1150),(480,1062),(600,960),(700,840),(810,720),(930,600)]
    d.polygon([(x*z,y*z) for x,y in q]+[(930*z,1210*z),(70*z,1210*z)],fill=(226,52,52,70))
    for dy,c,w in((16,(110,16,26),30),(0,(236,60,56),30)):
        P_=[(x*z,(y+dy)*z) for x,y in q];d.line(P_,fill=c,width=w*z,joint='curve')
        for x,y in P_:d.ellipse((x-w*z/2,y-w*z/2,x+w*z/2,y+w*z/2),fill=c)
    x,y=930*z,600*z;d.ellipse((x-34*z,y-34*z,x+34*z,y+34*z),fill=(255,204,40),outline=(120,70,8),width=6*z);x,y=70*z,1196*z;d.ellipse((x-24*z,y-24*z,x+24*z,y+24*z),fill=(255,204,40),outline=(120,70,8),width=5*z)
    im=im.resize((W,H),Image.LANCZOS)
    def label(t,uk,f,b,r=0,w=0,h=0,uang=0):
        F_=ImageFont.truetype(FONT,uk*2);w=w or int(F_.getlength(t)/2+56);h=h or int(uk*1.55);L=Image.new('RGBA',((w+60)*2,(h+70)*2),(0,0,0,0));e=ImageDraw.Draw(L)
        for k in range(16,-1,-1):e.rounded_rectangle((60,60+k*2,60+w*2,60+(h+k)*2),36,fill=b if k else f)
        if uang:e.rounded_rectangle((60+26,60+26,60+w*2-26,60+h*2-26),20,outline=b,width=8)
        e.text((60+w,60+h),t,font=F_,fill='white',anchor='mm',stroke_width=8 if uang else 0,stroke_fill=b);return L.resize((w+60,h+70),Image.LANCZOS).rotate(r,Image.BICUBIC,expand=True)
    def taruh(im,L,cx,cy):return tempel(im,L,L.height,cx,cy-L.height/2,.55)
    im=taruh(im,label('US$1',112,(38,150,88),(20,92,54),8,430,232,1),300,640);im=taruh(im,label('Rp16.000',88,(226,48,48),(132,20,28)),812,1062)
    return taruh(im,label('Rp2.300',58,(66,96,178),(30,46,104)),190,1040)
def simpan(n,im,a,b,**k):im.save(f'{O}/bersih-{n}.png');teks(im,a,b,**k).save(f'{O}/{n}.jpg',quality=93)
if __name__=='__main__':
    simpan('s17-laundry',tempel(muat(B('anime90-laundry/02-dalam')),T('anime90-laundry/potong/t3-keranjang'),1690,560,440),['LAUNDRY KILOAN'],['MODAL DI BAWAH 4 JUTA','ISINYA APA?'])
    l=isi(isi(Image.open(F+'/l03.png').convert('RGB'),[(18,108,446,266),(140,288,942,455)]),[(210,1355,860,1525)],180)
    simpan('s13-lele',muat(l,1.22,.42,.42),['LELE ITU KANIBAL'],['YANG KECIL DIMAKAN','CEGAHNYA GIMANA?'])
    simpan('s05-krismon',krismon(),['KRISMON 1998'],['DOLAR JADI 16.000','HARGA NAIK BERAPA?'])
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
