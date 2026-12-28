"""python suara.py <vid> <keluar.wav>   narasi + lingkungan + efek terkunci kata + musik, semua efek dari kode. SFX di v<vid>.py: (adegan, 'frasa'|detik, jenis[, lama])"""
import subprocess,numpy as np,wave,json,re,sys,os,importlib
from scipy.signal import butter,sosfilt
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);v=sys.argv[1];C=importlib.import_module('v'+v);K_=os.environ.get('KERJA','/tmp/kerja');AU=os.environ.get('AUDIO',os.path.join(H,'../../../audio'))
J=json.load(open(f'{K_}/v{v}/video.json'));K=J['kata'];M=J['mulai'];NA=len(M)-1;SR=48000;T=J['T'];N=int(SR*T);rng=np.random.default_rng(int(v));t=np.arange(N)/SR
b=lambda k:re.sub(r'[^a-z0-9]','',k.lower());A=[b(k[0]) for k in K]
def w(n,f):
    if not isinstance(f,str):return M[n]+f
    q=[b(x) for x in f.split()]
    for i in range(len(A)):
        if K[i][1]>=M[n]-.06 and A[i:i+len(q)]==q:return K[i][1]
    raise SystemExit(f'SFX: {f}')
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
vo=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{AU}/{C.NAMA}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
voice=np.zeros(N);i=int(.2*SR);n=min(len(vo),N-i);voice[i:i+n]=vo[:n];voice*=.09/max(1e-6,np.sqrt(np.mean(voice[np.abs(voice)>.02]**2)))
e=np.sqrt(np.convolve(voice**2,np.ones(2400)/2400,'same'));e=np.clip(e/.08,0,1);sfx=np.zeros(N);mus=np.zeros(N);tt=lambda d:np.arange(int(d*SR))/SR;noise=lambda d:rng.standard_normal(int(d*SR))
def add(q,at,x,g=1):
    i=int(at*SR);n=min(len(x),N-i)
    if n>0 and i>=0:q[i:i+n]+=x[:n]*g
def pluck(f,d=.9,k=5):q=tt(d);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(k+3*h))/h**1.4 for h in(1,2,3,4))*np.minimum(q/.003,1)
def whoosh(d,lo=300,hi=2500):q=tt(d);return bp(noise(d),lo,hi)*np.sin(np.pi*q/d)**2
def thud(f=70,d=.5):q=tt(d);return np.sin(2*np.pi*(f*q+20*np.exp(-q*12)))*np.exp(-q*7)*np.minimum(q/.004,1)
def kertas(d=.3):q=tt(d);return bp(noise(d),1500,7500)*np.exp(-q*9)
def popf(f=520,d=.13):q=tt(d);return np.sin(2*np.pi*(f*q+f*2.2*q*q))*np.sin(np.pi*q/d)**1.3
def koin(f=2300,d=.5):q=tt(d);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(8+5*h)) for h in(1,1.5,2.76))*.35
ramp=lambda a,c,fa=.25,fb=.25:np.clip((t-a)/fa,0,1)*np.clip((c-t)/fb,0,1)
L=[c[0].rstrip('-') if c else 'halaman' for c in J['cam']];lat=lambda *x:sum((ramp(M[k] if k else -1,M[k+1]) for k in range(NA) if L[k] in x),np.zeros(N))
sg,sr,kt,ml,pb,dl=lat('pasar','kampung'),lat('pasarsore'),lat('kota99'),lat('malam'),lat('pabrik'),lat('halaman','dapur72','ruangtamu','bank99','kantor84','studio72')
sfx+=bp(noise(T),200,900)*.013*(sg+kt+sr*.6+dl*.35+ml*.6)+bp(noise(T),60,380)*(.5+.5*np.sin(2*np.pi*.23*t))*.03*(sg*.7+kt)+bp(noise(T),500,1500)*(.5+.5*np.sin(2*np.pi*2.3*t)*np.sin(2*np.pi*.7*t))*.014*sg
sfx+=np.sin(2*np.pi*4300*t)*(.5+.5*np.sign(np.sin(2*np.pi*14*t)))*(.5+.5*np.sin(2*np.pi*.7*t))*.006*(sr+ml*1.4)+bp(noise(T),50,240)*(.6+.4*np.sign(np.sin(2*np.pi*3.1*t)))*.05*pb
for a in np.arange(.5,T-1,1.9):
    if np.interp(a,t[::4800],(sg+kt*.6+dl*.6)[::4800])>.45:
        for k in range(3):q=tt(.07);f=3000+rng.uniform(-300,500);add(sfx,a+k*.1+rng.uniform(0,.3),np.sin(2*np.pi*(f*q+3500*q*q))*np.sin(np.pi*q/.07)**2,.014)
for c in M[1:-1]:add(sfx,c-.2,whoosh(.4,300,2600),.15)
add(sfx,.02,whoosh(.45,300,1800),.1);add(sfx,.06,popf(),.12)
def naik(a,F=(523.25,659.26,783.99,1046.5)):
    for k,f in enumerate(F):add(sfx,a+k*.08,pluck(f,1,4),.075)
def main(a,j,d=None):
    if j=='pop':add(sfx,a,popf(rng.uniform(440,600)),.17)
    elif j=='koin':
        for k,f in enumerate((1046.5,1568)):add(sfx,a+k*.09,koin(f*1.6,.6),.15)
    elif j=='hujankoin':
        for k in range(int((d or 2)/.1)):add(sfx,a+k*.1+rng.uniform(0,.05),koin(rng.uniform(1900,3400),.4),.05)
    elif j=='kertas':add(sfx,a,kertas(.35),.13)
    elif j=='naik':naik(a)
    elif j=='turun':
        for k,f in enumerate((392,349.23,293.66)):add(sfx,a+k*.16,pluck(f,.9,4),.09)
    elif j=='geser':add(sfx,a-.1,whoosh(.5,300,2600),.24)
    elif j=='thud':add(sfx,a,thud(62,.5),.6);add(sfx,a,bp(noise(.06),300,2500)*np.exp(-tt(.06)*60),.3)
    elif j=='gigit':
        for k in(0,.09):add(sfx,a+k,bp(noise(.07),900,4200)*np.exp(-tt(.07)*40),.3)
    elif j=='tik':
        for k in range(int((d or 1)/.13)):add(sfx,a+k*.13,bp(noise(.025),1500,6000)*np.exp(-tt(.025)*120),.2)
    elif j=='mesinjahit':
        r=ramp(a,a+(d or 2),.1,.2);sfx[:]+=bp(noise(T),700,3600)*np.clip(np.sin(2*np.pi*11*t),0,1)**3*.07*r+bp(noise(T),90,300)*.05*r
    elif j=='ritsleting':x=tt(d or .9);add(sfx,a,bp(noise(d or .9),1200,6500)*(.5+.5*np.sign(np.sin(2*np.pi*(40*x+30*x*x))))*np.sin(np.pi*x/(d or .9))**.5,.16)
    elif j=='desis':add(sfx,a,bp(noise(d or 1.5),2500,9000)*np.sin(np.pi*tt(d or 1.5)/(d or 1.5))**.6,.07)
    elif j=='didih':
        for k in range(int((d or 2)/.06)):add(sfx,a+k*.06,popf(rng.uniform(180,420),.05),.05)
    elif j=='hujan':sfx[:]+=bp(noise(T),900,8000)*.05*ramp(a,a+(d or 3),.3,.3)
    elif j=='kembangapi':
        x=tt(.6);add(sfx,a-.55,np.sin(2*np.pi*(500*x+900*x*x))*np.sin(np.pi*x/.6)*.6,.05);add(sfx,a,thud(48,.9),.5);add(sfx,a,bp(noise(1.2),700,6000)*np.exp(-tt(1.2)*4),.1)
    elif j=='kuas':add(sfx,a,bp(noise(d or .6),900,3800)*(.5+.5*np.sin(2*np.pi*5.1*tt(d or .6))),.09)
    elif j=='bel':add(sfx,a,koin(1500,.9),.2)
    elif j=='error':
        for k in(0,.18):q=tt(.14);add(sfx,a+k,np.sign(np.sin(2*np.pi*190*q))*np.sin(np.pi*q/.14),.06)
    elif j=='kaleng':add(sfx,a,sum(np.sin(2*np.pi*f*tt(.5))*np.exp(-tt(.5)*9) for f in(620,1430,2210)),.08);add(sfx,a,kertas(.1),.12)
    elif j=='hap':q=tt(.16);add(sfx,a,np.sin(2*np.pi*(520*q-1300*q*q))*np.sin(np.pi*q/.16)**.6,.3);add(sfx,a+.13,thud(80,.4),.6);add(sfx,a+.2,popf(210,.16),.3)
    elif j=='ciprat':
        q=tt(.6);add(sfx,a,bp(noise(.6),500,6500)*np.exp(-q*7)*np.minimum(q/.01,1),.2)
        for k in range(5):add(sfx,a+.06+k*.06+rng.uniform(0,.03),popf(rng.uniform(500,1100),.06),.07)
    elif j=='sendawa':x=tt(d or 1.0);D_=d or 1.0;f=95+18*np.sin(2*np.pi*3.1*x)-22*x;p=np.cumsum(f)/SR;g=np.sign(np.sin(2*np.pi*p))*.5+np.sin(2*np.pi*p)*.5;add(sfx,a,bp(g*(.6+.4*np.sin(2*np.pi*27*x)),90,1300)*np.minimum(x/.04,1)*np.clip((D_-x)/.25,0,1),.42)
    elif j=='motor':x=tt(d or 1.5);D_=d or 1.5;p=np.cumsum(70+25*np.sin(np.pi*x/D_))/SR;add(sfx,a,bp(np.sign(np.sin(2*np.pi*p))+.5*noise(D_),70,900)*np.sin(np.pi*np.clip(x/D_,0,1))**.5,.06)
    elif j=='sorak':x=tt(d or 1.2);D_=d or 1.2;add(sfx,a,(bp(noise(D_),500,1300)+.7*bp(noise(D_),1500,2900))*(.75+.25*np.sin(2*np.pi*6.3*x))*np.sin(np.pi*x/D_)**.5,.1)
    else:raise SystemExit('jenis '+j)
for q in C.SFX:main(w(q[0],q[1])-.03,q[2],q[3] if len(q)>3 else None)
if 'follow' in A:naik(w(NA-1,'Follow')) # cuplikan contoh tidak punya kata itu
add(sfx,T-.9,sum(pluck(f,.9,3) for f in(261.63,392,523.25,659.26)),.07)
B=60/C.TEMPO;ch=[(261.63,329.63,392),(220,261.63,329.63),(174.61,220,261.63),(196,246.94,293.66)];sd=[(220,261.63,329.63),(174.61,220,261.63)];pat=[0,1,2,1,0,2,1,2]
for k in range(int(T/(B/2))):
    a=k*B/2
    if a>=T-.8:break
    n=max(i for i in range(NA) if a>=M[i]);se=n in C.MURUNG;c=(sd if se else ch)[(k//8)%(2 if se else 4)]
    if not se or k%2==0:add(mus,a,pluck(c[pat[k%8]]*(1 if se else 2),.8 if se else .5,4 if se else 7),.10 if se else .085)
    if k%4==0:add(mus,a,pluck(c[0]/2,.8,4),.17)
    if k%2==1 and not se:add(mus,a,bp(noise(.04),5000,12000)*np.exp(-tt(.04)*90),.03)
mix=voice*2+sfx*1.15+mus*(1-.55*e)*.95;mix*=np.clip((T-t)/.4,0,1);R=np.roll(sfx,int(.011*SR))*.25;st=np.tanh(np.stack([mix+R*.6,mix-R*.6],1)*.95)
f=wave.open(sys.argv[2],'wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((st*32000).clip(-32767,32767).astype(np.int16).tobytes());f.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('suara',round(r(voice*2),1),'efek',round(r(sfx*1.15),1),'musik',round(r(mus*.95),1))
