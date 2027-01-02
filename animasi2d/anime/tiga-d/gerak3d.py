"""Benda yang bergerak di dalam set (tidak dipanggang, memakai mtoon). Kelas: buat sekali, lalu langkah(t) tiap frame. tint = warna cahaya sekitar."""
from alat3d import *
def _pasang(o,M):
    for q in o:
        if q:q.matrix_world=M
_n=[0]
def _grup(f):
    _n[0]+=1;k=f'gerak{_n[0]}';TM.append(Matrix());f(k);TM.pop();return gabung(k)
class Masak:
    """Sutil, butiran nasi yang terlempar, dan api untuk gerobak nasgor. wajan = jangkar['wajan']. tangan(t) -> titik genggaman penjual."""
    def __init__(s,wajan,tangan=None,tint=(1,1,1),lempar=1):
        s.w=Vector(wajan);s.tg=tangan;ky,bs=mtoon('#c98a4a'),mtoon('#8f99a3')
        def sutil(k):tabung(k,ky,[(0,0,-.55),(0,0,.55)],.07,8,.03);tabung(k,bs,[(0,0,.5),(0,0,1.0)],.045,8,.03);kotak(k,bs,(0,0,1.18),(.42,.06,.46),.05,.03)
        s.s=_grup(sutil) if tangan else None;r=random.Random(5);s.b=[]
        for i in range(16 if lempar else 0):c=r.choice(['#f2b347','#f7d98a','#e39a3e','#fff0c8','#7fbf55','#e0523a']);s.b.append((_grup(lambda k:bola(k,mtoon(c),(0,0,0),(.10,.055,.055),2,.02)),r.random(),r.uniform(-.5,.5),r.uniform(-.35,.35),r.uniform(.75,1.5),r.uniform(-3,3)))
        s.a=[]
        for i in range(7):
            a=i/7*math.tau+.4;P=[(0,0),(.13,.04),(.17,.14),(.12,.30),(.05,.46),(0,.56)]
            def api(k):putar(k,nyala('api1','#f59a2e',1.0),P,(0,0,0),14,.022);putar(k,nyala('api2','#ffe27a',1.05),[(x*.62,z*.72) for x,z in P],(0,-.10,.0),12)
            s.a.append((_grup(api),.44*math.cos(a),.44*math.sin(a),i))
    def langkah(s,t):
        for o,x,y,i in s.a:h=1+.22*math.sin(t*11+i*1.9)+.1*math.sin(t*17+i);_pasang(o,Matrix.Translation((s.w.x+x,s.w.y+y-.05,s.w.z-.80))@Matrix.Rotation(.12*math.sin(t*8+i),4,'Y')@Matrix.Diagonal((1,1,h,1)))
        if s.s:
            p=Vector(s.tg(t));u=s.w+Vector((.30*math.sin(t*4.2)-.5,.25*math.cos(t*4.2),.02));d=u-p;_pasang(s.s,Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1,1,d.length/1.3,1)))
        for o,ph,x,y,tg,v in s.b:u=(t/1.496+ph*.35)%1;w=min(u/.62,1);_pasang(o,Matrix.Translation(s.w+Vector((x*(.5+.7*w),y,.08+4*tg*w*(1-w))))@Matrix.Rotation(v*t*3,4,'Y')@Matrix.Rotation(v*2,4,'Z')@Matrix.Scale(1 if w<1 else .001,4))
class Unggas:
    """jenis 'ayam' atau 'bebek'. Mematuk pelan; arah derajat, 0 = menghadap kamera, 90 = ke kanan."""
    def __init__(s,jenis,x,y,arah=90,besar=1,tint=(1,1,1),fase=0):
        s.x,s.y,s.a,s.k,s.f=x,y,math.radians(arah),besar,fase;mt=lambda w:mtoon(w,tint);ga=.03;ay=jenis=='ayam'
        bd,sy,pr,jg=(mt('#c9743a'),mt('#8f4a26'),mt('#f0b03a'),mt('#d8342a')) if ay else(mt('#fbf4e2'),mt('#e2d6bd'),mt('#f29a30'),None);ht,pt=mt('#1a1216'),mt('#ffffff')
        def badan(k): # menghadap -y
            bola(k,bd,(0,.1,1.0),(.52,.78,.55),4,ga);[bola(k,sy,(q*.47,.18,1.05),(.12,.5,.34),3,ga*.8) for q in(-1,1)]
            if ay:
                for i in range(5):tabung(k,mt(['#3f5a4a','#2f4438','#8f4a26'][i%3]),[(.07*(i-2),.7,1.2),(.1*(i-2),1.0,1.6+.05*i),(.12*(i-2),1.25-.08*i,1.75+.08*i)],lambda u:.13*(1-u*.6),8,ga*.8)
            else:putar(k,bd,[(.3,0),(.22,.3),(.04,.5),(0,.5)],(0,.72,1.15),14,ga,Matrix.Rotation(-1.0,4,'X'))
            for q in(-1,1):tabung(k,pr,[(q*.2,.1,.6),(q*.2,.06,.06)],.055,7,ga*.6);[tabung(k,pr,[(q*.2,.06,.06),(q*.2+w*.13,-.2,.04)],.045,6,ga*.6) for w in(-1,0,1)]
        def kepala(k): # asal di pangkal leher
            n=.55 if ay else .8;tabung(k,bd,[(0,.1,-.15),(0,-.05,n*.5),(0,-.12,n)],lambda u:.30-.10*u,14,ga);bola(k,bd,(0,-.16,n+.08),(.25,.27,.24),3,ga)
            if ay:putar(k,pr,[(.11,0),(.07,.12),(0,.26)],(0,-.40,n+.06),10,ga*.7,Matrix.Rotation(math.pi/2,4,'X'));[bola(k,jg,(0,-.24+.14*i,n+.34+.03*(i==1)),(.05,.1,.12),2,ga*.7) for i in range(3)];bola(k,jg,(0,-.38,n-.10),(.06,.06,.12),2,ga*.7)
            else:bola(k,pr,(0,-.46,n+.0),(.17,.24,.06),3,ga*.8)
            for q in(-1,1):bola(k,pt,(q*.19,-.28,n+.14),(.06,.06,.075),2);bola(k,ht,(q*.215,-.315,n+.14),(.04,.04,.055),2)
        s.b=_grup(badan);s.h=_grup(kepala);s.ay=ay
    def langkah(s,t):
        u=(t*.42+s.f)%1;c=max(0,math.sin(u*math.tau*1.0))**2;c=c*(.75+.25*math.sin(t*13)) if u<.5 else 0;M=Matrix.Translation((s.x,s.y,0))@Matrix.Rotation(s.a+.08*math.sin(t*1.3+s.f*6),4,'Z')@Matrix.Scale(s.k,4);_pasang(s.b,M@Matrix.Translation((0,0,.02*math.sin(t*3+s.f*9))));_pasang(s.h,M@Matrix.Translation((0,-.5,1.28))@Matrix.Rotation(1.75*c,4,'X'))
def genggam(t):
    """Titik genggaman penjual pada papan tokohnya (lokal), pasangan aduk3 di tokoh3d.js, besar tokoh 1,16."""
    a=(-150+15*math.sin(t*4.2),-472+9*math.cos(t*4.2));return((a[0]*1.16-34)/100,.10,-(a[1]*1.16-28)/100)
