# Suara sampel kopi keliling 2.5D: narasi + efek + musik, semua dari kode. T sama dengan panjang render.
import subprocess,numpy as np,json,re
from scipy.signal import butter,sosfilt
SR=48000;T=json.load(open('waktu_kopi.json'))[-1]['b']+1.3;N=int(SR*T);D=0.2
rng=np.random.default_rng(14)
WT=json.load(open('waktu_kopi.json'))
S=lambda i:WT[i]['a'];E=lambda i:WT[i]['b']
def WD(i,w,k=0):
    n=0
    for x in WT[i]['w']:
        if re.sub(r'[^a-z]','',x[0].lower()).startswith(w):
            if n==k:return x[1]
            n+=1
    return WT[i]['a']
def bp(x,lo,hi):
    if lo and hi:s=butter(2,[lo,hi],'band',fs=SR,output='sos')
    elif hi:s=butter(2,hi,'low',fs=SR,output='sos')
    else:s=butter(2,lo,'high',fs=SR,output='sos')
    return sosfilt(s,x)
v=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.mp3 -ac 1 -ar 48000 -f f32le -".split(),capture_output=True).stdout,np.float32)
voice=np.zeros(N);i=int(D*SR);n=min(len(v),N-i);voice[i:i+n]=v[:n]
fps=60;hop=SR//fps
env=np.array([np.sqrt((voice[k*hop:(k+2)*hop]**2).mean()+1e-12) for k in range(int(T*fps))])
env=np.clip(env/0.17,0,1)**0.7
o=np.zeros_like(env);s=0
for k,e in enumerate(env):
    s+=(e-s)*(0.6 if e>s else 0.42);o[k]=s
json.dump([round(float(x),3) for x in o],open('env.json','w'))
sfx=np.zeros(N);mus=np.zeros(N)
t=np.arange(N)/SR
def add(b,at,x,g=1):
    i=int(at*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def tt(d):return np.arange(int(d*SR))/SR
def noise(d):return rng.standard_normal(int(d*SR))
def pluck(f,d=0.9,b=5):
    q=tt(d);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(b+3*h))/h**1.4 for h in (1,2,3,4))*np.minimum(q/.003,1)
def whoosh(d,lo=300,hi=2500):
    q=tt(d);return bp(noise(d),lo,hi)*np.sin(np.pi*q/d)**2
def thud(f=70,d=.5):
    q=tt(d);return np.sin(2*np.pi*(f*q+20*np.exp(-q*12)))*np.exp(-q*7)*np.minimum(q/.004,1)
def clink(f=2400,d=.6):
    q=tt(d);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(6+4*h)) for h in (1,2.76,5.4))*.4
def drop(f=900,d=.12):
    q=tt(d);return np.sin(2*np.pi*(f*q-f*2.5*q*q))*np.sin(np.pi*q/d)**1.5
def ramp(a,b,fa=.2,fb=.3):return np.clip((t-a)/fa,0,1)*np.clip((b-t)/fb,0,1)

kel=WD(0,'keliling');mal=WD(0,'malam');ram=mal+.2;uang=ram+1.0;juta=None
night=np.clip((t-mal+.3)/.8,0,1);day=1-night
# ambience: siang burung + jalan, malam jangkrik + obrolan
sfx+=bp(noise(T),180,900)*.016*day
for a in np.arange(.4,max(.5,mal-.5),2.3):
    for k in range(3):q=tt(.07);f=3000+rng.uniform(-300,500);add(sfx,a+k*.1+rng.uniform(0,.4),np.sin(2*np.pi*f*q*(1+q*3))*np.sin(np.pi*q/.07),.03)
for a in np.arange(mal,T,0.45):q=tt(.06);add(sfx,a+rng.uniform(0,.2),np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*35*q)>0)*np.sin(np.pi*q/.06),.02*1)
sfx+=bp(noise(T),250,1100)*.025*np.clip((t-ram)/.6,0,1)
# bel sepeda waktu datang dan saat berangkat lagi
for at in (0.25,0.55,kel+.05):add(sfx,at,clink(3200,.5),.35);add(sfx,at,clink(4100,.4),.2)
# rantai berputar saat mengayuh
ride=np.where((t<WD(0,'renteng')-.35)|((t>kel)&(t<ram-.4))|((t>ram-.4)&(t<ram+.6)),1.,0.)
sfx+=bp(noise(T),2500,7000)*.02*ride*(0.6+0.4*np.sin(2*np.pi*6*t))
# pop label
for w in ('renteng','termos','es'):add(sfx,WD(0,w)-.02,pluck(880,.3,9),.12);add(sfx,WD(0,w),whoosh(.25,800,4000),.12)
add(sfx,WD(0,'termos')+.2,bp(noise(.9),2000,8000)*np.exp(-tt(.9)*3),.05)
for k in range(4):add(sfx,WD(0,'es')+.1+k*.09,clink(5200+k*300,.25),.08)
# waktu berjalan: whoosh panjang, jam berdetak
add(sfx,kel,whoosh(max(.6,mal-kel),200,1800),.25)
for a in np.arange(kel,mal,0.25):add(sfx,a,bp(noise(.02),2000,6000)*np.exp(-tt(.02)*120),.15)
add(sfx,mal+.1,bp(noise(.03),1500,6000)*np.exp(-tt(.03)*100),.4)
# tuang air panas, lalu uang masuk
add(sfx,uang-.6,bp(noise(.8),300,1600)*np.sin(np.pi*tt(.8)/.8),.18)
add(sfx,uang+.05,clink(2600,.35),.12)
for k,f in enumerate((523.25,659.26,783.99,1046.5)):add(sfx,uang+.1+k*.08,pluck(f,1.0,3),.08)
# musik ringan
B=60/104;ch=[(261.63,329.63,392),(220,261.63,329.63),(174.61,220,261.63),(196,246.94,293.66)];pat=[0,1,2,1,0,2,1,2]
for b in range(int(T/(B/2))):
    c=ch[(b//8)%4];a=b*B/2
    if a<T-.6:
        g=1.0 if a<mal else .6
        add(mus,a,pluck(c[pat[b%8]]*2,.5,7),.09*g)
        if b%4==0:add(mus,a,pluck(c[0]/2,.8,4),.2*g)
duck=1-.6*np.interp(t,np.arange(len(o))/fps,np.minimum(o*1.6,1))
mix=voice*2.0+sfx*.85+mus*duck*.6
mix*=np.clip((T-t)/.35,0,1)
Rr=np.roll(sfx,int(.011*SR))*.25;stt=np.stack([mix+Rr*.6,mix-Rr*.6],1);stt=np.tanh(stt*.95)
import wave
w=wave.open('mix_raw.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((stt*32000).clip(-32767,32767).astype(np.int16).tobytes());w.close()
