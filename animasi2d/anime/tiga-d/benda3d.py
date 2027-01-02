"""Pustaka bagian 3D. Tiap fungsi = satu baris di ../pustaka/daftar.txt (gaya 3d). Cari: node ../pustaka/cari.js "gerobak, rumah" --3d
Aturan: depan benda menghadap -y (ke kamera), asal di tengah bawah, ukuran 1 = 100 satuan gambar tokoh (orang dewasa sekitar 7,4). x kanan, y menjauh, z naik.
Semua menerima x, y, putar (derajat). g = grup tekstur; satu grup satu gambar tekstur, jadi benda kecil yang berdekatan berbagi grup."""
from alat3d import *
B=bahan;T=Matrix.Translation;Rz=lambda a:Matrix.Rotation(math.radians(a),4,'Z');Rx=lambda a:Matrix.Rotation(math.radians(a),4,'X');acak=lambda x,y,n=0:random.Random(round(x*97+y*31+n,2))
# ================= GEROBAK =================
def gerobak(x=0,y=0,putar=0,tulisan='NASI GORENG',harga='Rp15.000',bawah='SEPIRING',warna='#3f86b8',atap='#cf4630',terpal=('#eab244','#fbf3e6'),isi='nasgor',g='gerobak',malam=1):
    """Gerobak dorong beratap terpal. isi='nasgor' memasang kompor, wajan, telur, botol; isi=None kosong, tinggal menaruh benda di z 4,01. Kembali: letak lampu dan wajan."""
    ga=.038;out={}
    biru=B(g,warna);merah=B(g,atap);krem=B(g,'#fff1d6',.06,.04);kayu=B(g,'#a8693f',.14,.1,.35,'kayu');kayuT=B(g,'#e2ae72',.12,.1,.35,'kayu');kuning=B(g,terpal[0]);putih=B(g,terpal[1],.08,.05);karet=B(g,'#3a343e',.1,.08,.5);besi=B(g,'#69757f');hitam=B(g,'#3a3f48',.1,.1,.5);tua=B(g,'#4a1410',0,0,0)
    with di(x,y,putar) as W:
        kotak(g,biru,(0,0,2.34),(6.1,2.3,2.84),.14,ga)
        for q in(-3.0,3.0):kotak(g,kayu,(q,-1.12,2.34),(.16,.14,2.9),.04,ga*.8)
        kotak(g,kayu,(0,-1.14,1.0),(6.0,.12,.2),.04,ga*.8)
        if harga:kotak(g,krem,(0,-1.2,2.2),(5.3,.1,1.5),.05,ga);kotak(g,kayu,(0,-1.17,2.2),(5.52,.1,1.72),.06,ga);teks(g,B(g,'#cf4630'),harga,(0,-1.27,2.48 if bawah else 2.2),.92,.03)
        if harga and bawah:teks(g,B(g,'#7a5546'),bawah,(0,-1.27,1.77),.44,.02)
        kotak(g,kayuT,(0,0,3.86),(6.75,2.75,.3),.09,ga)
        for q in(-2.95,2.95):
            for w in(-1.12,1.12):kotak(g,kayu,(q,w,6.1),(.17,.17,4.4),.04,ga)
        for w in(-1.12,1.12):kotak(g,kayu,(0,w,7.72),(6.0,.13,.13),.03,ga*.7)
        kotak(g,merah,(0,-1.42,8.62),(6.7,.2,1.0),.09,ga);u=min(.94,.94*11/max(1,len(tulisan)));teks(g,tua,tulisan,(0,-1.545,8.60),u,.03,0,None,.045);teks(g,krem,tulisan,(0,-1.60,8.60),u,.05)
        for z in(9.05,8.19):kotak(g,kuning,(0,-1.50,z),(6.3,.1,.07),.02)
        _terpal(g,[kuning,putih],3.4,8.45);rumbai(g,[kuning,putih],(-3.35,-1.53,8.14),(3.35,-1.53,8.14),11,(0,-1,0),ga*.8);rumbai(g,[kuning,putih],(-3.38,1.45,8.24),(-3.38,-1.5,8.14),5,(-1,0,0),ga*.8);rumbai(g,[kuning,putih],(3.38,-1.5,8.14),(3.38,1.45,8.24),5,(1,0,0),ga*.8)
        for q in(-2.06,2.06):
            for w in(-1.12,1.12):roda(g,q,w,.7,ga)
            tabung(g,besi,[(q,-1.1,.7),(q,1.1,.7)],.06)
        for w in(-.85,.85):tabung(g,kayu,[(3.0,w,3.3),(3.9,w,3.45),(4.3,w,3.5)],.085,10,ga*.8)
        tabung(g,kayu,[(4.25,-.95,3.5),(4.25,.95,3.5)],.085,10,ga*.8)
        out['lampu']=lampu_gantung(2.15,-.15,7.7,1.25,g=g,nyl=malam)
        if isi=='nasgor':
            kx,ky=-1.95,-.25;kompor(kx,ky,z=4.0,g=g);out['wajan']=wajan_nasgor(kx,ky,z=4.36);rak_telur(1.55,-.55,z=4.01,g=g);botol_saus(.02,-.95,z=4.01,g=g);botol_saus(.38,-.78,z=4.01,warna='#5a3a24',h=1.05,g=g);tumpuk_piring(-.35,.55,z=4.01,g=g);stoples(2.75,.55,z=4.01,g=g)
            if malam:lampu('POINT',(kx,ky-.8,4.16),34,'#ff8a3a',.25,tokoh=(1.5,.30))
        out['alas']=list(W@Vector((0,0,4.01)))
    return out
def _terpal(g,M,W_,z0):
    n=10
    for i in range(12):
        x=-W_+i*W_*2/12;dx=W_*2/12;V=[];F=[]
        for k in range(n+1):
            u=k/n;y=-1.36+u*2.9;z=z0+.62*math.sin(math.pi*(u*.86+.07));V+=[(x,y,z),(x+dx,y,z),(x,y,z-.07),(x+dx,y,z-.07)]
        for k in range(n):b=4*k;F+=[(b,b+1,b+5,b+4),(b+2,b+6,b+7,b+3)]
        jala(g,M[i%2^1],V,F,0,True)
def rumbai(g,M,p0,p1,n,luar,ga=.03):
    """Tepi terpal melengkung dari p0 ke p1, n lidah, warna bergantian."""
    p0,p1=Vector(p0),Vector(p1);d=(p1-p0)/n;o_=Vector(luar)
    for i in range(n):
        a=p0+d*i;V=[];F=[];q=9
        for k in range(q+1):
            u=k/q;h=.34+.30*math.sin(math.pi*u)**.7;c=a+d*u
            for z,o in((0,0),(-h*.5,.05),(-h,.16)):V.append(c+Vector((0,0,z))+o_*o)
        for k in range(q):
            for z in(0,1):b=3*k+z;F.append((b,b+3,b+4,b+1))
        V2=[v+o_*-.05 for v in V];m=len(V);F+=[tuple(x+m for x in f[::-1]) for f in F]
        for k in range(q):b=3*k+2;F.append((b,b+3,b+3+m,b+m));b=3*k;F.append((b,b+m,b+3+m,b+3))
        for b in(0,1,3*q,3*q+1):F.append((b,b+1,b+1+m,b+m))
        jala(g,M[i%2^1],V+V2,F,ga,True)
def roda(g,x,y,r=.7,ga=.03):
    karet=B(g,'#3a343e',.1,.08,.5);kayuT=B(g,'#e2ae72',.12,.1,.35,'kayu');besi=B(g,'#69757f');M=T((x,y,r))@Rx(90)@Matrix.Scale(r/.7,4)
    putar_(g,karet,[(.46,-.13),(.64,-.15),(.70,-.08),(.70,.08),(.64,.15),(.46,.13),(.46,-.13)],44,ga,M);putar_(g,kayuT,[(.38,-.07),(.48,-.07),(.48,.07),(.38,.07),(.38,-.07)],36,0,M);putar_(g,besi,[(0,-.17),(.12,-.16),(.13,.16),(0,.17)],18,.02,M)
    for k in range(8):kotak(g,kayuT,(0,0,0),(.42,.075,.07),.02,M=M@Matrix.Rotation(k/8*math.tau,4,'Z')@T((.24,0,0)))
lingkar=putar
def putar_(g,m,prof,seg=28,ga=0,M=None):return lingkar(g,m,prof,(0,0,0),seg,ga,M)
# ================= BENDA =================
def lampu_gantung(x=0,y=0,z=7.7,panjang=1.25,g='gerobak',nyl=1):
    """Lampu berkap hijau, z = tempat menggantung."""
    h=z-panjang;hitam=B(g,'#3a3f48',.1,.1,.5)
    with di(x,y,0,h) as W:
        tabung(g,hitam,[(0,0,panjang),(0,0,.45)],.03,6);putar_(g,hitam,[(0,.47),(.1,.45),(.13,.27),(.13,.19)],20,.02);putar_(g,B(g,'#4f9a84'),[(.13,.34),(.2,.32),(.62,.06),(.64,.03),(.6,.04),(.18,.28),(.12,.3)],32,.03)
        putar_('nyala',nyala('bohlam','#fff0b8',1.25) if nyl else nyala('bohlam0','#cfd6d2',.8),[(.1,.23),(.14,.13),(.25,-.05),(.25,-.18),(.16,-.31),(0,-.35)],24)
        if nyl:lampu('POINT',(0,0,0),560,'#ffbe72',.45,tokoh=(2.6,.62))
        return list(W@Vector((0,0,0)))
def kompor(x=0,y=0,putar=0,z=0,g='gerobak'):
    with di(x,y,putar,z):
        h=B(g,'#3a3f48',.1,.1,.5);kotak(g,B(g,'#69757f'),(0,0,.07),(2.0,1.7,.2),.08,.038);putar_(g,h,[(.42,.14),(.62,.14),(.66,.28),(.5,.30),(.42,.24)],30,.027)
        for a in range(4):kotak(g,h,(.52*math.cos(a*math.pi/2+.78),.52*math.sin(a*math.pi/2+.78),.30),(.12,.12,.28),.03)
def wajan_nasgor(x=0,y=0,putar=0,z=0,g='wajan'):
    """Wajan berisi nasi goreng. Gerakan mengaduk, api, dan butiran: gerak3d.Masak."""
    rnd=acak(x,y,5)
    with di(x,y,putar,z) as W:
        hit=B(g,'#454c56',.05,.04,.4);putar_(g,hit,[(0,.0),(.35,.03),(.72,.2),(1.0,.5),(1.08,.68),(1.12,.70),(1.04,.66),(.95,.5),(.68,.27),(.33,.12),(0,.1)],52,.038)
        for q in(-1,1):tabung(g,hit,[(q*1.07,-.22,.62),(q*1.32,-.2,.72),(q*1.32,.2,.72),(q*1.07,.22,.62)],.055,8,.02)
        ns=[B(g,c,.05,.05,.1) for c in('#e39a3e','#f2c05a','#d9862f','#f7d98a')];sy=[B(g,c,.05,.05,.1) for c in('#6fae4e','#d8452f','#fff6df','#6fae4e')];bola(g,ns[0],(0,0,.42),(.92,.92,.36),4,0,.12,2)
        for i in range(430):
            a=rnd.random()*math.tau;r=rnd.random()**.5*.86;zz=.42+.36*math.sqrt(max(0,1-(r/.92)**2))+.015;k=1 if i%8 else 1.5;bola(g,rnd.choice(ns if i%8 else sy),(0,0,0),(.075*k,.034*k,.034*k),1,M=T((r*math.cos(a),r*math.sin(a),zz))@Rz(rnd.random()*180))
        return list(W@Vector((0,0,.6)))
def rak_telur(x=0,y=0,putar=0,z=0,n=5,g='gerobak'):
    with di(x,y,putar,z):
        kotak(g,B(g,'#c9a06a',.1,.1),(0,0,.12),(n*.365+.08,1.1,.24),.06,.038);t=B(g,'#ecc79a',.08,.05,.1)
        for i in range(n):
            for k in range(2):bola(g,t,((i-(n-1)/2)*.365,-.3+k*.5,.35),(.165,.165,.215),3,.022)
def botol_saus(x=0,y=0,putar=0,z=0,warna='#cf4630',h=.95,g='gerobak'):
    with di(x,y,putar,z):putar_(g,B(g,warna),[(0,0),(.17,0),(.19,.04),(.19,h*.62),(.15,h*.72),(.075,h*.80),(.07,h*.93),(0,h*.93)],24,.03);putar_(g,B(g,'#fbf3e6',.08,.05),[(.095,h*.90),(.1,h*1.0),(.04,h*1.14),(0,h*1.15)],16,.02)
def tumpuk_piring(x=0,y=0,putar=0,z=0,n=7,g='gerobak'):
    with di(x,y,putar,z):
        for i in range(n):lingkar(g,B(g,'#fbf3e6',.08,.05),[(0,0),(.25,.0),(.46,.07),(.47,.09),(.24,.03),(0,.03)],(.01*i,0,.01+i*.06),28,.018)
def stoples(x=0,y=0,putar=0,z=0,tutup='#cf4630',g='gerobak'):
    with di(x,y,putar,z):putar_(g,B(g,'#d7e6ea',.05,.05),[(0,0),(.36,0),(.4,.05),(.4,.62),(0,.62)],28,.027);putar_(g,B(g,tutup),[(.42,.6),(.42,.76),(.36,.82),(0,.84)],28,.027)
def bangku_plastik(x=0,y=0,putar=0,warna='#d8452f',g='depan'):
    m=B(g,warna)
    with di(x,y,putar):
        kotak(g,m,(0,0,1.9),(1.15,1.15,.16),.07,.026)
        for a in(-1,1):
            for b in(-1,1):tabung(g,m,[(a*.44,b*.44,1.85),(a*.56,b*.56,0)],.085,8,.022)
            kotak(g,m,(0,a*.5,1.0),(.95,.07,.14),.02);kotak(g,m,(a*.5,0,1.0),(.07,.95,.14),.02)
def tabung_gas(x=0,y=0,putar=0,warna='#6fb04a',g='depan'):
    m=B(g,warna)
    with di(x,y,putar):putar_(g,m,[(0,.1),(.45,.1),(.56,.2),(.64,.4),(.68,.65),(.65,.9),(.55,1.1),(.36,1.26),(.14,1.32),(.12,1.5),(0,1.5)],40,.03);putar_(g,m,[(.42,1.2),(.46,1.2),(.46,1.72),(.42,1.72),(.42,1.2)],28,.02);putar_(g,m,[(.5,0),(.55,0),(.55,.2),(.5,.2),(.5,0)],28)
def meja_kayu(x=0,y=0,putar=0,lebar=5,dalam=2,tinggi=3.2,warna='#c98a55',g='depan'):
    """Meja kayu. Benda di atasnya: z=tinggi+0,01."""
    m=B(g,warna,.14,.1,.35,'kayu');t=B(g,'#8a5a3a',.14,.1,.35,'kayu')
    with di(x,y,putar):
        kotak(g,m,(0,0,tinggi-.12),(lebar,dalam,.24),.07,.034);kotak(g,t,(0,-dalam*.4,tinggi-.42),(lebar*.9,.1,.34),.04,.026)
        for a in(-1,1):
            for b in(-1,1):kotak(g,t,(a*(lebar/2-.3),b*(dalam/2-.25),(tinggi-.24)/2),(.24,.24,tinggi-.24),.05,.03)
            kotak(g,t,(a*(lebar/2-.3),0,.7),(.14,dalam-.5,.16),.04)
def karung_beras(x=0,y=0,putar=0,z=0,tulisan='BERAS',tinggi=1.7,g='depan'):
    k=tinggi/1.7;m=B(g,'#ecdcb8',.14,.12,.2);V=[];F=[];n=28;b=12
    with di(x,y,putar,z,k):
        for j in range(b+1):
            u=j/b;r=(.80+.14*math.sin(math.pi*min(1,u*1.15)))*(1 if u<.8 else 1-(u-.8)*1.9)*(.86+.14*min(1,u*6))
            for i in range(n):a=i/n*math.tau;q=1+.035*math.sin(a*5+j*.7)+.05*(u>.8)*math.sin(a*9);V.append((r*q*math.cos(a),r*.66*q*math.sin(a),u*1.5))
        for j in range(b):
            for i in range(n):a=j*n+i;c=j*n+(i+1)%n;F.append((a,c,c+n,a+n))
        F.append(tuple(range(n))[::-1]);jala(g,m,V,F,.034,True);bola(g,B(g,'#fff8ea',.05,.1,0),(0,0,1.42),(.55,.36,.26),3,.02,.06,4)
        teks(g,B(g,'#b8452f'),tulisan,(0,-.66,.78),.40,.05);rnd=acak(x,y)
        for i in range(60):a=rnd.random()*math.tau;r=rnd.random()**.5;bola(g,B(g,'#fffaf0',.02,.1,0),(.5*r*math.cos(a),.32*r*math.sin(a),1.44+.24*math.sqrt(max(0,1-r*r))),(.045,.02,.02),1,M=None)
def botol_minyak(x=0,y=0,putar=0,z=0,tinggi=1.7,g='depan'):
    k=tinggi/1.7
    with di(x,y,putar,z,k):putar_(g,B(g,'#f0b93a',.06,.16,.2),[(0,0),(.36,0),(.42,.06),(.42,.95),(.36,1.12),(.17,1.32),(.15,1.44),(0,1.44)],30,.034);putar_(g,B(g,'#d8452f'),[(.18,1.42),(.19,1.62),(.15,1.68),(0,1.68)],20,.026);putar_(g,B(g,'#fff1d6',.06,.04),[(.435,.32),(.435,.82)],30);teks(g,B(g,'#b8452f'),'MINYAK',(0,-.45,.57),.17,.03)
def cobek_bumbu(x=0,y=0,putar=0,z=0,g='depan'):
    """Cobek dengan cabai, bawang merah, bawang putih."""
    b=B(g,'#6f6872',.16,.14,.4);rnd=acak(x,y)
    with di(x,y,putar,z):
        putar_(g,b,[(0,0),(.5,0),(.62,.1),(.86,.42),(.9,.5),(.8,.5),(.55,.24),(0,.2)],36,.034)
        for i in range(5):a=i*1.26;bola(g,B(g,'#9a3f5f',.1,.16),(.34*math.cos(a),.3*math.sin(a),.42),(.17,.17,.2),2,.022)
        for i in range(3):bola(g,B(g,'#f4ead8',.08,.1),(-.1+.22*i,-.1+.12*i,.62),(.16,.16,.18),2,.022)
        for i in range(5):a=rnd.uniform(-.8,.8);tabung(g,B(g,'#d8342a' if i%3 else '#6fae4e'),[(-.45+.2*i,-.25,.5),(-.35+.2*i+a*.2,-.35,.66),(-.25+.2*i+a*.5,-.48,.72)],lambda u:.075*(1-u*.75),8,.018)
def jemuran(x=0,y=0,putar=0,lebar=8.8,tinggi=7.6,n=5,g='rumah'):
    """Tali jemuran dengan baju. Terbentang sepanjang x."""
    with di(x,y,putar):
        kabel((-lebar/2,0,tinggi),(lebar/2,0,tinggi+.2),.5,g)
        for i in range(n):
            c,w,h=[('#d9644a',1.1,1.5),('#f0e2c8',.9,1.3),('#4f86b0',1.2,1.6),('#e8b04a',.8,1.2),('#7fae8a',1.1,1.4)][i%5];q=(i-(n-1)/2)*1.5;V=[];F=[]
            for a in range(7):
                for b in range(5):V.append((q+(a/6-.5)*w,.09*math.sin(a*1.7+b*.6),tinggi-.32-b/4*h))
            for a in range(6):
                for b in range(4):k=a*5+b;F.append((k,k+5,k+6,k+1))
            jala(g,B(g,c),V,F)
def kabel(a,b,turun=1,g='rumah'):a,b=Vector(a),Vector(b);tabung(g,B(g,'#2c2638',0,0,0),[a.lerp(b,u)-Vector((0,0,turun*4*u*(1-u))) for u in np.linspace(0,1,26)],.032,5)
def tiang_listrik(x=0,y=0,putar=0,tinggi=16.2,g='rumah'):
    """Kabelnya dipasang terpisah: kabel(dari,ke,turun). Ujung kabel di z tinggi-0,8, x -1,5 -0,75 0,75 1,5."""
    tg=B(g,'#8d8796',.16,.12);ky=B(g,'#7b4a33',.14,.12,.4,'kayu')
    with di(x,y,putar):
        putar_(g,tg,[(.34,0),(.22,tinggi),(0,tinggi+.1)],16,.03);kotak(g,ky,(0,-.1,tinggi-1.2),(3.4,.2,.22),.04,.02);kotak(g,ky,(0,-.1,tinggi-2.3),(2.5,.2,.2),.04,.02)
        for q in(-1.5,-.75,.75,1.5):lingkar(g,B(g,'#f0e2c8',.1,.08),[(0,0),(.1,0),(.13,.1),(.07,.18),(.11,.28),(0,.34)],(q,-.1,tinggi-1.1),12)
def lampu_jalan(x=0,y=0,putar=0,tinggi=12,nyl=1,g='rumah'):
    tg=B(g,'#8d8796',.16,.12)
    with di(x,y,putar):
        putar_(g,tg,[(.3,0),(.2,tinggi+2.9),(0,tinggi+3)],14);tabung(g,tg,[(0,-.2,tinggi-.5),(-.8,-1,tinggi+.3),(-1.8,-1.6,tinggi+.2)],.09,8);lingkar(g,B(g,'#3f8077'),[(0,.3),(.2,.26),(.75,-.1),(.7,-.12),(0,.1)],(-1.9,-1.7,tinggi),20)
        bola('nyala',nyala('lampu','#ffe2a0',1.15) if nyl else nyala('bohlam0','#cfd6d2',.8),(-1.9,-1.7,tinggi-.15),(.38,.38,.28),3)
        if nyl:lampu('POINT',(-1.9,-1.7,tinggi-.7),2600,'#ffbf70',.5)
def lampu_teras(x=0,y=0,z=7.9,nyl=1,g='rumah',kuat=420):
    with di(x,y):
        lingkar(g,B(g,'#7b4a33',.14,.12,.4,'kayu'),[(0,.3),(.3,.2),(.36,0),(0,.1)],(0,0,z),16);bola('nyala',nyala('lampu','#ffe2a0',1.15) if nyl else nyala('bohlam0','#cfd6d2',.8),(0,0,z-.08),(.22,.22,.2),2)
        if nyl:lampu('POINT',(0,-.3,z-.4),kuat,'#ffc078',.6,tokoh=(5.5,.45))
# ================= BANGUNAN =================
def _jendela(g,M,x,z,w=2.3,h=2.9,nyl=1):
    lis,ky,kyh=B(g,'#f0e2c8',.1,.08),B(g,'#7b4a33',.14,.12,.4,'kayu'),B(g,'#3f8077',.12,.12,.4,'kayu');kotak(g,lis,(x,-.04,z),(w+.42,.26,h+.42),.06,.02,M);kotak(g,ky,(x,-.1,z),(w+.12,.26,h+.12),.05,0,M)
    p=bpy.data.meshes.new('kaca');p.from_pydata([(x-w/2+.06,-.245,z-h/2+.06),(x+w/2-.06,-.245,z-h/2+.06),(x+w/2-.06,-.245,z+h/2-.06),(x-w/2+.06,-.245,z+h/2-.06)],[],[(0,1,2,3)]);obj('kaca',p,'nyala',[nyala('kaca0','#3a4470',.9),nyala('kaca1','#ffcf6e',1.0),nyala('kaca2','#9cc4cf',.85)][nyl],M=M)
    for k in range(1,4):kotak(g,ky,(x-w/2+k*w/4,-.27,z),(.09,.07,h),.02,0,M)
    kotak(g,ky,(x,-.27,z+.35),(w,.07,.09),.02,0,M);kotak(g,lis,(x,-.3,z-h/2-.26),(w+.7,.6,.16),.04,0,M);kotak(g,kyh,(x,-.42,z+h/2+.42),(w+.9,.9,.13),.04,0,M)
def _pintu(g,M,x,w=2.3,h=5.9):
    lis,c=B(g,'#f0e2c8',.1,.08),B(g,'#3f8077',.12,.12,.4,'kayu');kotak(g,lis,(x,-.04,h/2+.3),(w+.5,.24,h+.3),.06,.02,M);kotak(g,c,(x,-.14,h/2+.25),(w,.2,h),.05,0,M)
    for z in(1.6,4.3):
        for q in(-1,1):kotak(g,c,(x+q*w*.235,-.25,z),(w*.36,.1,2.1),.05,0,M)
    bola(g,B(g,'#f0c65a'),(x+w*.38,-.34,3.0),(.1,.1,.1),2,M=M)
def rumah(x=0,y=0,putar=0,lebar=20,dalam=12,tinggi=9.2,puncak=6,warna='#a9cdb4',bawah='#4f8f86',genting='#b4593f',depan=(('pintu',0),('jendela',4,1)),kiri=(),kanan=(),g='rumah'):
    """Rumah kampung beratap genteng. Asal di tengah dinding depan. depan/kiri/kanan: ('pintu',x) atau ('jendela',x,nyala) dengan x dihitung dari tengah dinding itu; nyala 0 gelap, 1 terang, 2 siang."""
    m,mb,lis,ky=B(g,warna,.14,.10,.3),B(g,bawah,.14,.10,.3),B(g,'#f0e2c8',.1,.08),B(g,'#7b4a33',.14,.12,.4,'kayu');gt=B(g,genting,.22,.14,.5);L=lebar;D=dalam;h=tinggi;zr=h+puncak;ov=.9
    with di(x,y,putar):
        kotak(g,m,(0,D/2,h/2),(L,D,h),.1);kotak(g,mb,(0,D/2,1.15),(L+.14,D+.14,2.3),.08);kotak(g,lis,(0,D/2,2.36),(L+.22,D+.22,.14),.03)
        for q in(-L/2+.05,L/2-.05):me=bpy.data.meshes.new('gvl');me.from_pydata([(q,0,h-.1),(q,D,h-.1),(q,D/2,zr-.1)],[],[(0,1,2) if q>0 else (2,1,0)]);obj('gvl',me,g,m)
        LL=L+2*ov;an=math.atan2(puncak,D/2);p=(D/2+ov)/math.cos(an)
        for q in(0,1):genteng(g,gt,LL,p,T((0,D/2,zr))@Rz(180*q)@Matrix.Rotation(an,4,'X')@T((0,-p,0)))
        tabung(g,gt,[(-LL/2+k*(LL/24),D/2,zr+.16+.05*(k%2)) for k in range(25)],lambda u:.3,10);kotak(g,ky,(0,-ov+.05,h-puncak*ov/(D/2)-.02),(LL,.14,.34),.04)
        for M,isi in((Matrix(),depan),(T((-L/2,D/2,0))@Rz(-90),kiri),(T((L/2,D/2,0))@Rz(90),kanan)):
            for q in isi:_pintu(g,M,q[1]) if q[0]=='pintu' else _jendela(g,M,q[1],5.1,*( (2.3,2.9) if M==Matrix() else (2.0,2.6)),nyl=q[2] if len(q)>2 else 1)
def teras(x=0,y=0,putar=0,lebar=20,dalam=2.1,g='rumah'):
    with di(x,y,putar):kotak(g,B(g,'#9a93ac',.16,.12),(0,0,.17),(lebar,dalam,.34),.06)
def pagar_tembok(x=0,y=0,putar=0,panjang=11,tinggi=3,g='rumah'):
    with di(x,y,putar):kotak(g,B(g,'#c9b79a',.2,.14),(0,0,tinggi/2),(panjang,.5,tinggi),.1);kotak(g,B(g,'#f0e2c8',.1,.08),(0,0,tinggi+.05),(panjang+.2,.7,.2),.05)
def tanah(x0=-20,x1=20,y0=-17,y1=17,warna='#918b9f',jenis='lantai',g='tanah'):
    """Lantai satu bidang. jenis 'lantai' = batu jalan; None = tanah atau aspal polos."""
    me=bpy.data.meshes.new('t');me.from_pydata([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[],[(0,1,2,3)]);return obj(g,me,g,B(g,warna,.16,.12,0,jenis))
# ================= TANAMAN =================
def _hijau(g,k):return [B(g,c,.2,.16,0) for c in {'pisang':('#5f9e4a','#7cb450','#4a8a4a','#8fbf58'),'kelapa':('#4f8f52','#6aa653','#3f7d52'),'semak':('#4f8f4c','#5fa252','#3f7c4c'),'rumput':('#5f9a4c','#7cae50','#4a8450')}[k]]
def pohon_pisang(x=0,y=0,putar=0,tinggi=5,n=9,daun=5,g='daun'):pisang(g,(x,y,0),tinggi,acak(x,y),_hijau(g,'pisang'),B(g,'#9a8a5a',.25,.2),n,daun,daun*.175)
def pohon_kelapa(x=0,y=0,putar=0,tinggi=27,condong=.1,n=12,g='daun'):kelapa(g,(x,y,0),tinggi,acak(x,y),_hijau(g,'kelapa'),B(g,'#8a6a58',.25,.2),condong,n,6.2*tinggi/27)
def semak_hijau(x=0,y=0,putar=0,besar=1.5,z=0,n=9,g='daun'):semak(g,(x,y,z),besar,acak(x,y),_hijau(g,'semak'),n)
def rumput_liar(daerah=(-3,3,-2,2),n=20,hindari=(),seed=7,g='daun'):
    """daerah (x0,x1,y0,y1); hindari [(x0,x1,y0,y1),...]"""
    r=random.Random(seed);x0,x1,y0,y1=daerah
    for i in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if not any(a<x<b and c<y<d for a,b,c,d in hindari):rumput(g,(x,y),r,_hijau(g,'rumput'),r.randint(6,12),r.uniform(.35,.7))
def pot(x=0,y=0,putar=0,z=0,besar=.5,semak_=0,warna='#b8653f',g='daun'):
    r=besar;rnd=acak(x,y)
    putar_(g,B(g,warna,.16,.12,.4),[(0,0),(r*.68,0),(r*.95,r*1.3),(r*1.08,r*1.3),(r*1.08,r*1.55),(r*.9,r*1.55),(r*.85,r*1.35),(0,r*1.35)],22,.02,T((x,y,z)))
    if semak_:semak(g,(x,y,z+r*1.35),r*1.5,rnd,_hijau(g,'semak'),8)
    else:
        for i in range(8):daunpisang(g,_hijau(g,'pisang'),(x,y,z+r*1.35),i/8*math.tau+rnd.random()*.4,r*rnd.uniform(2.6,3.6),r*.42,rnd.uniform(.7,1.4),rnd,0,.6)
def awan(daftar=((9,150,62,9.5,16),),g='awan',warna='#b9bfe6'):
    """daftar (x,y,z,besar,jumlah gumpal). Dilebur jadi satu kulit waktu set dibangun."""
    r=random.Random(7);m=B(g,warna,.10,.06,0)
    for cx,cy,cz,S_,n in daftar:
        for i in range(n):u=i/(n-1)-.5;q=S_*(.62+.5*math.cos(u*2.6))*r.uniform(.55,.85);bola(g,m,(cx+u*S_*4.2,cy+r.uniform(-4,4),cz+q*.45+r.uniform(0,S_*.7)*math.cos(u*2.8)),(q,q*.9,q*.85),3,0,.10,1.2,None,i)
