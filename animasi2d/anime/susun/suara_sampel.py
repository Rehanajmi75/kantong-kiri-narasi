"""Suara sampel pentol: tiga potongan narasi, suara lingkungan, efek, musik ringan. Semua efek dari kode."""
import subprocess,numpy as np,wave
from scipy.signal import butter,sosfilt
SR=48000;T=14.6;N=int(SR*T);rng=np.random.default_rng(33);t=np.arange(N)/SR
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
v=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 48000 -f f32le -".split(),capture_output=True).stdout,np.float32)
voice=np.zeros(N)
for a,b,at in((0,5.02,.2),(11.70,14.62,5.45),(17.62,23.12,8.62)):
    x=v[int(a*SR):int(b*SR)].copy();f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(at*SR);voice[i:i+len(x)]+=x[:N-i]
e=np.sqrt(np.convolve(voice**2,np.ones(2400)/2400,'same'));e=np.clip(e/.12,0,1)
sfx=np.zeros(N);mus=np.zeros(N);tt=lambda d:np.arange(int(d*SR))/SR;noise=lambda d:rng.standard_normal(int(d*SR))
def add(b,at,x,g=1):
    i=int(at*SR);n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def pluck(f,d=.9,b=5):q=tt(d);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(b+3*h))/h**1.4 for h in(1,2,3,4))*np.minimum(q/.003,1)
def whoosh(d,lo=300,hi=2500):q=tt(d);return bp(noise(d),lo,hi)*np.sin(np.pi*q/d)**2
ramp=lambda a,b,fa=.25,fb=.25:np.clip((t-a)/fa,0,1)*np.clip((b-t)/fb,0,1)
s1=ramp(-1,5.3);s2=ramp(5.3,8.45);s3=ramp(8.45,T+1)
sfx+=bp(noise(T),200,900)*.014*(s1+s2*.7+s3*.6)
for a in np.arange(.5,8,1.9):
    for k in range(3):q=tt(.07);f=3000+rng.uniform(-300,500);add(sfx,a+k*.1+rng.uniform(0,.3),np.sin(2*np.pi*(f*q+3500*q*q))*np.sin(np.pi*q/.07)**2,.018)
kid=bp(noise(T),500,1500)*(.5+.5*np.sin(2*np.pi*2.3*t)*np.sin(2*np.pi*.7*t));sfx+=kid*.016*s1  # riuh sekolah jauh
sfx+=bp(noise(T),60,380)*(.5+.5*np.sin(2*np.pi*7*t))*.035*s1;  # dandang mendidih
sfx+=np.sin(2*np.pi*4300*t)*(.5+.5*np.sign(np.sin(2*np.pi*14*t)))*(.5+.5*np.sin(2*np.pi*.7*t))*.007*s3  # jangkrik
add(sfx,.45,whoosh(.5,300,1800),.12);add(sfx,2.2,pluck(1318.5,.5,6),.06);add(sfx,2.28,pluck(1568,.6,6),.05)
for c in(5.3,8.45):add(sfx,c-.22,whoosh(.45,300,2600),.22)
q=tt(.35);add(sfx,5.4,bp(noise(.35),1500,7000)*np.exp(-q*9),.12)  # kertas brosur
for k,f in enumerate((784,1046.5,1318.5)):add(sfx,6.95+k*.08,pluck(f,.7,5),.07)
q=tt(1.1);add(sfx,9.5,bp(noise(1.1),300,1100)*np.sin(np.pi*q/1.1)**2,.05)  # helaan napas
for k,f in enumerate((523.25,440,349.23)):add(sfx,12.35+k*.17,pluck(f,1.1,3.5),.09)
B=60/100;ch=[(261.63,329.63,392),(220,261.63,329.63),(174.61,220,261.63),(196,246.94,293.66)];sd=[(220,261.63,329.63),(174.61,220,261.63)];pat=[0,1,2,1,0,2,1,2]
for b in range(int(T/(B/2))):
    a=b*B/2;se=a>8.4;c=(sd if se else ch)[(b//8)%(2 if se else 4)]
    if a<T-.8 and(not se or b%2==0):add(mus,a,pluck(c[pat[b%8]]*(1 if se else 2),.8 if se else .5,4 if se else 7),.10 if se else .085)
    if a<T-.8 and b%4==0:add(mus,a,pluck(c[0]/2,.8,4),.17)
mix=voice*2+sfx*.9+mus*(1-.6*e)*.65;mix*=np.clip((T-t)/.4,0,1);R=np.roll(sfx,int(.011*SR))*.25;st=np.tanh(np.stack([mix+R*.6,mix-R*.6],1)*.95)
w=wave.open('sampel.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32000).clip(-32767,32767).astype(np.int16).tobytes());w.close()
