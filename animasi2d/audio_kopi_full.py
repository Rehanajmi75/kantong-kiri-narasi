# Suara Short kopi keliling 2.5D (naskah penuh): narasi + efek + musik, semua dari kode. T sama dengan panjang render.
import subprocess,numpy as np,json,re
from scipy.signal import butter,sosfilt
SR=48000;T=json.load(open('waktu_kopi_full.json'))[-1]['b']+1.3;N=int(SR*T);D=0.2
rng=np.random.default_rng(14)
WT=json.load(open('waktu_kopi_full.json'))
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

NS=len(WT)
def SA(i):return 0 if i<=0 else WT[min(i,NS-1)]['a']-.12
def WK(i,w,fr=.5,k=0):
    i=min(i,NS-1);n=0
    for x in WT[i]['w']:
        if re.sub(r'[^a-z0-9]','',(x[3] if len(x)>3 else x[0]).lower()).startswith(w):
            if n==k:return x[1]
            n+=1
    return WT[i]['a']+(WT[i]['b']-WT[i]['a'])*fr
def coin(at,g=.1):
    for k,f in enumerate((1318.5,1975.5)):add(sfx,at+k*.06,clink(f,.4),g)
def pop(at,g=.12):add(sfx,at-.02,pluck(880,.3,9),g);add(sfx,at,whoosh(.25,800,4000),g)
# suasana jalan kota: lalu lintas jauh, klakson sesekali, burung
sfx+=bp(noise(T),120,700)*.02
for a in np.arange(3,T-2,7.3):add(sfx,a+rng.uniform(0,2),np.sin(2*np.pi*420*tt(.25))*np.sin(np.pi*tt(.25)/.25)**.5*np.sign(np.sin(2*np.pi*3*tt(.25))),.012)
for a in np.arange(.6,T-1,3.1):
    for k in range(2):q=tt(.07);f=3000+rng.uniform(-300,500);add(sfx,a+k*.1+rng.uniform(0,.4),np.sin(2*np.pi*f*q*(1+q*3))*np.sin(np.pi*q/.07),.02)
# pergantian adegan: whoosh pendek
for i in range(1,NS):add(sfx,SA(i)-.05,whoosh(.3,300,2500),.1)
# hook: bel sepeda dan angka
add(sfx,.15,clink(3200,.5),.3);add(sfx,.45,clink(4100,.4),.2);add(sfx,.08,thud(60,.6),.5)
# bersepeda (kalimat 2 dan 9): rantai
for i in (2,9):
    a=SA(i);b=SA(i+1);ride=((t>a)&(t<b)).astype(float)
    sfx+=bp(noise(T),2500,7000)*.02*ride*(0.6+0.4*np.sin(2*np.pi*6*t))
add(sfx,SA(2)+.1,clink(3200,.5),.25)
# label dan angka
for i,w,fr in ((1,'starling',.75),(2,'lima',.6),(3,'belum',.6),(5,'dua',.55),(6,'satu',.6),(7,'listrik',.85),(8,'turun',.5),(10,'lima',.7)):pop(WK(i,w,fr))
for w,fr in (('kopi',.2),('gelas',.35),('es',.5),('air',.62)):pop(WK(4,w,fr),.09)
add(sfx,WK(4,'tiga',.85),thud(90,.4),.35)
# uang: koin
for i,w,fr in ((2,'lima',.6),(5,'dua',.55),(6,'satu',.6)):
    for k in range(3):coin(WK(i,w,fr)+.1+k*.11,.07)
# ramai: obrolan, tuang air panas
sfx+=bp(noise(T),250,1100)*.022*((t>SA(6))&(t<SA(7)))
add(sfx,SA(6)+.6,bp(noise(.9),300,1600)*np.sin(np.pi*tt(.9)/.9),.16)
# saingan: dengung motor listrik lewat
a=SA(7);q=tt(2.4);add(sfx,a,np.sin(2*np.pi*(180+40*q)*q)*np.sin(np.pi*q/2.4)*.5+bp(rng.standard_normal(len(q)),400,2000)*np.sin(np.pi*q/2.4)*.3,.12)
add(sfx,a+.5,clink(3600,.4),.2)
# turun separuh: nada turun
q=tt(.7);add(sfx,WK(8,'separuh',.8),np.sin(2*np.pi*(520-300*q)*q)*np.exp(-q*3),.12)
# pagi ke malam: jam berdetak, jangkrik
tp=WK(9,'pagi',.75);tm=WK(9,'malam',.9)
for x in np.arange(tp,tm,0.25):add(sfx,x,bp(noise(.02),2000,6000)*np.exp(-tt(.02)*120),.12)
for x in np.arange(tm,SA(10),0.45):q=tt(.06);add(sfx,x+rng.uniform(0,.2),np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*35*q)>0)*np.sin(np.pi*q/.06),.02)
# 15 hari: hitungan, lalu tada
t15=WK(10,'lima',.7)
for k in range(15):add(sfx,t15-.2+1.6*k/15,bp(noise(.02),1500,6000)*np.exp(-tt(.02)*100),.18)
for k,f in enumerate((523.25,659.26,783.99,1046.5)):add(sfx,t15+1.4+k*.08,pluck(f,1.0,3),.09)
# A/B
add(sfx,WK(11,'a',.15),pluck(660,.4,6),.12);add(sfx,WK(11,'b',.55),pluck(880,.4,6),.12)
mal=T+1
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
