"""Suara short 33 pentol: narasi + lingkungan + efek terkunci ke waktu kata + musik. Semua efek dari kode."""
import subprocess,numpy as np,wave,json
from scipy.signal import butter,sosfilt
J=json.load(open('penuh.json'));K=json.load(open('kata33.json'));M=J['mulai'];SR=48000;T=J['T'];N=int(SR*T);rng=np.random.default_rng(33);t=np.arange(N)/SR;w=lambda i:K[i][1]
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
v=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 48000 -f f32le -".split(),capture_output=True).stdout,np.float32)
voice=np.zeros(N);i=int(.2*SR);n=min(len(v),N-i);voice[i:i+n]=v[:n]
e=np.sqrt(np.convolve(voice**2,np.ones(2400)/2400,'same'));e=np.clip(e/.12,0,1)
sfx=np.zeros(N);mus=np.zeros(N);tt=lambda d:np.arange(int(d*SR))/SR;noise=lambda d:rng.standard_normal(int(d*SR))
def add(b,at,x,g=1):
    i=int(at*SR);n=min(len(x),N-i)
    if n>0 and i>=0:b[i:i+n]+=x[:n]*g
def pluck(f,d=.9,b=5):q=tt(d);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(b+3*h))/h**1.4 for h in(1,2,3,4))*np.minimum(q/.003,1)
def whoosh(d,lo=300,hi=2500):q=tt(d);return bp(noise(d),lo,hi)*np.sin(np.pi*q/d)**2
def thud(f=70,d=.5):q=tt(d);return np.sin(2*np.pi*(f*q+20*np.exp(-q*12)))*np.exp(-q*7)*np.minimum(q/.004,1)
def kertas(d=.3):q=tt(d);return bp(noise(d),1500,7500)*np.exp(-q*9)
def popf(f=520,d=.13):q=tt(d);return np.sin(2*np.pi*(f*q+f*2.2*q*q))*np.sin(np.pi*q/d)**1.3
def koin(f=2300,d=.5):q=tt(d);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(8+5*h)) for h in(1,1.5,2.76))*.35
ramp=lambda a,b,fa=.25,fb=.25:np.clip((t-a)/fa,0,1)*np.clip((b-t)/fb,0,1)
L=[c[0] for c in J['cam']];lat=lambda x:sum(ramp(M[k] if k else -1,M[k+1]) for k in range(12) if L[k]==x);D_,T_,S_=lat('D'),lat('T'),lat('S')
sfx+=bp(noise(T),200,900)*.013*(D_+T_*.7+S_*.6)
for a in np.arange(.5,T-1,1.9):
    if np.interp(a,t[::4800],(D_+T_)[::4800])>.5:
        for k in range(3):q=tt(.07);f=3000+rng.uniform(-300,500);add(sfx,a+k*.1+rng.uniform(0,.3),np.sin(2*np.pi*(f*q+3500*q*q))*np.sin(np.pi*q/.07)**2,.016)
kid=bp(noise(T),500,1500)*(.5+.5*np.sin(2*np.pi*2.3*t)*np.sin(2*np.pi*.7*t));sfx+=kid*(.014*D_+.03*ramp(M[4],M[5],.4,.3))
sfx+=bp(noise(T),60,380)*(.5+.5*np.sin(2*np.pi*7*t))*.03*D_
sfx+=np.sin(2*np.pi*4300*t)*(.5+.5*np.sign(np.sin(2*np.pi*14*t)))*(.5+.5*np.sin(2*np.pi*.7*t))*.006*S_
for c in M[1:-1]:add(sfx,c-.2,whoosh(.4,300,2600),.17)
add(sfx,.45,whoosh(.5,300,1800),.1);add(sfx,2.2,pluck(1318.5,.5,6),.05);add(sfx,2.28,pluck(1568,.6,6),.045)
add(sfx,M[1]+.15,kertas(),.12)
for a in(w(21),w(24)):
    for k in range(7):add(sfx,a+k*.065,thud(150+k*12,.12),.16);add(sfx,a+k*.065,kertas(.08),.05)
add(sfx,M[2]+.35,kertas(.25),.1)
for k,f in enumerate((1046.5,1568)):add(sfx,w(29)+k*.09,koin(f*1.6,.6),.16)
add(sfx,w(29),popf(),.18);add(sfx,M[3]+.1,kertas(.35),.11)
for k,f in enumerate((784,1046.5,1318.5)):add(sfx,w(34)+k*.08,pluck(f,.7,5),.06)
for k in range(26):add(sfx,M[4]+.35+k*.1+rng.uniform(0,.05),koin(rng.uniform(1900,3400),.4),.05)
for k,f in enumerate((523.25,659.26,783.99,1046.5,1318.5)):add(sfx,M[4]+.12+k*.07,pluck(f,1,4),.08)
x=tt(.7);add(sfx,M[5]-.05,np.sin(2*np.pi*np.cumsum(np.linspace(520,170,len(x)))/SR)*np.exp(-x*3.2),.15)
x=tt(1.1);add(sfx,M[5]+1,bp(noise(1.1),300,1100)*np.sin(np.pi*x/1.1)**2,.05)
for k,f in enumerate((440,349.23,293.66)):add(sfx,w(58)+k*.16,pluck(f,1.1,3.5),.08)
for k in range(15):add(sfx,M[6]+.08+k*.03,thud(140+k*10,.09),.12)
add(sfx,M[6]+.35,popf(460),.13)
for k in range(5):add(sfx,w(66)-.08+k*.09,thud(130,.12),.17)
add(sfx,w(66)+.1,popf(400),.14)
for a in(w(76),w(77),w(78),w(80)):add(sfx,a,whoosh(.45,700,4200),.2);add(sfx,a,popf(640),.16);x=tt(.3);add(sfx,a+.03,np.sin(2*np.pi*np.cumsum(np.linspace(620,240,len(x)))/SR)*np.exp(-x*7),.1)
add(sfx,M[7]+.1,kertas(.3),.1);add(sfx,w(87)-.16,whoosh(.2,400,2500),.12);add(sfx,w(87)+.12,thud(62,.5),.75);add(sfx,w(87)+.12,bp(noise(.06),300,2500)*np.exp(-tt(.06)*60),.4)
for k in range(7):add(sfx,M[8]+.12+k*.17,bp(noise(.025),1500,6000)*np.exp(-tt(.025)*120),.22)
add(sfx,w(93)-.45,popf(420),.13);add(sfx,w(95),popf(560),.15)
for k,f in enumerate((1046.5,1318.5)):add(sfx,w(95)+.15+k*.09,pluck(f,.8,4),.08)
for k in(0,1):add(sfx,w(98)+k*.1,bp(noise(.12),900,5000)*np.exp(-tt(.12)*22),.16)
rd=ramp(M[9],M[10]-.15,.1,.25);sfx+=bp(noise(T),60,320)*.09*rd+np.sin(2*np.pi*(820+90*np.sin(2*np.pi*3.4*t))*t)*.008*rd
add(sfx,w(103),pluck(783.99,.8,4),.08);add(sfx,w(104),pluck(1046.5,.9,4),.09)
add(sfx,w(106),popf(480),.16);add(sfx,w(106)+.05,pluck(659.26,.7,5),.08);add(sfx,w(114)-.05,whoosh(.55,250,2200),.26);add(sfx,w(115),popf(560),.16);add(sfx,w(115)+.05,pluck(783.99,.7,5),.08)
br=ramp(w(117)-.1,w(121)+.2,.1,.1);sfx+=bp(noise(T),900,3800)*.05*br*(.5+.5*np.sin(2*np.pi*5.1*t))
add(sfx,M[11]+.12,popf(500),.16)
for k,f in enumerate((523.25,659.26,783.99,1046.5)):add(sfx,w(125)+k*.08,pluck(f,1.1,3),.08)
add(sfx,T-.9,sum(pluck(f,.9,3) for f in(261.63,392,523.25,659.26)),.07)
B=60/100;ch=[(261.63,329.63,392),(220,261.63,329.63),(174.61,220,261.63),(196,246.94,293.66)];sd=[(220,261.63,329.63),(174.61,220,261.63)];pat=[0,1,2,1,0,2,1,2]
for b in range(int(T/(B/2))):
    a=b*B/2;se=M[5]<=a<M[7];c=(sd if se else ch)[(b//8)%(2 if se else 4)]
    if a<T-.8 and(not se or b%2==0):add(mus,a,pluck(c[pat[b%8]]*(1 if se else 2),.8 if se else .5,4 if se else 7),.10 if se else .085)
    if a<T-.8 and b%4==0:add(mus,a,pluck(c[0]/2,.8,4),.17)
    if a<T-.8 and b%2==1 and not se:add(mus,a,bp(noise(.04),5000,12000)*np.exp(-tt(.04)*90),.03)
mix=voice*2+sfx*1.2+mus*(1-.55*e)*.95;mix*=np.clip((T-t)/.4,0,1);R=np.roll(sfx,int(.011*SR))*.25;st=np.tanh(np.stack([mix+R*.6,mix-R*.6],1)*.95)
f=wave.open('penuh.wav','wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((st*32000).clip(-32767,32767).astype(np.int16).tobytes());f.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('suara',round(r(voice*2),1),'efek',round(r(sfx*.9),1),'musik',round(r(mus*.65),1))
