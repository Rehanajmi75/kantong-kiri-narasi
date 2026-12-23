# Suara Short gerobak gorengan 2.5D: narasi + efek + musik, semua dari kode. T sama dengan panjang render.
import subprocess,numpy as np,json,re
from scipy.signal import butter,sosfilt
SR=48000;T=69.6;N=int(SR*T);D=0.2
rng=np.random.default_rng(14)
WT=json.load(open('waktu_gorengan.json'))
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
roofT=WD(3,'atap')+.55;mati=WD(2,'mati');night0=S(16)+.1;lampT=WD(17,'lampu')
# ambience: birds by day, street murmur, crickets at night
day=np.clip((night0-t)/.6,0,1);night=1-day;lit=np.clip((t-lampT)/.3,0,1)
sfx+=bp(noise(T),180,900)*.016*day
for a in np.arange(.4,night0-.5,2.7):
    for k in range(3):q=tt(.07);f=3000+rng.uniform(-300,500);add(sfx,a+k*.1+rng.uniform(0,.4),np.sin(2*np.pi*(f*q+3500*q*q))*np.sin(np.pi*q/.07)**2,.016)
cr=np.sin(2*np.pi*4300*t)*(0.5+0.5*np.sign(np.sin(2*np.pi*14*t)))*(0.5+0.5*np.sin(2*np.pi*.7*t))
sfx+=cr*.010*night
# frying sizzle: crackle bed that follows the flame
fl=1-np.clip((t-(mati-.1))/.25,0,1)*(1-np.clip((t-(roofT+.4))/.4,0,1))
crack=bp(noise(T),2500,9000)*.05*(1+3*(rng.random(N)>.9985))
sfx+=crack*fl*(.7+.3*np.sin(2*np.pi*.3*t))
# rain, thunder, flame out, buyer runs
rainK=ramp(S(2)+.2,roofT+.4,.5,.6)
sfx+=bp(noise(T),800,7000)*.07*rainK
add(sfx,WD(2,'hujan')-.1,bp(noise(1.6),30,160)*np.exp(-tt(1.6)*2)*np.minimum(tt(1.6)/.2,1),.5)
add(sfx,mati,bp(noise(.4),200,1400)*np.exp(-tt(.4)*9),.35)
for k in range(6):add(sfx,WD(2,'pembeli')+k*.14,bp(noise(.06),150,900)*np.exp(-tt(.06)*60),.25)
# roof drop + wheels roll in + push
add(sfx,roofT-.35,whoosh(.4,400,3000),.25);add(sfx,roofT,thud(60,.6),.75);add(sfx,roofT+.18,thud(90,.3),.25)
rd=WD(3,'roda')
for k in range(10):add(sfx,rd-.5+k*.06,bp(noise(.03),800,3000)*np.exp(-tt(.03)*80),.12)
add(sfx,rd+.1,clink(1600,.3),.3)
pk=ramp(S(4)+.1,E(4)+.55,.2,.2);sfx+=bp(noise(T),60,300)*.10*pk+np.sin(2*np.pi*(900+80*np.sin(2*np.pi*3*t))*t)*.012*pk
# name stamps
for i in (4,7,10,13):
    a=WD(i,'namanya')+.25;add(sfx,a,thud(110,.25),.35)
    for k,f in enumerate((783.99,1046.5,1318.5)):add(sfx,a+.05+k*.06,pluck(f,.8,4),.08)
# motorbike pass + dust, flies buzz
a=S(5)-.1;q=tt(1.6);dop=110+60*np.tanh((q-.75)*-4)
add(sfx,a,np.sin(2*np.pi*np.cumsum(dop)/SR)*np.exp(-((q-.75)/.45)**2)*.6+bp(noise(1.6),100,800)*np.exp(-((q-.75)/.4)**2)*.4,.5)
fz=ramp(S(5)+.2,WD(6,'kotak')+1.6,.3,.3);sfx+=np.sin(2*np.pi*(210+15*np.sin(2*np.pi*7*t))*t)*.025*fz
kt=WD(6,'kotak');add(sfx,kt+.35,clink(2600,.7),.32);add(sfx,kt+.32,thud(300,.15),.25)
for k in range(5):add(sfx,kt+.45+k*.18,pluck(1500+k*120,.3,8),.03)
# lift, drips, limp, rack click
a8=S(8);d8=E(8)-a8
add(sfx,a8+.15*d8,bp(noise(.3),2000,8000)*np.exp(-tt(.3)*6),.25)
for k in range(14):add(sfx,a8+.17*d8+k*.15,drop(rng.uniform(700,1200)),.10)
add(sfx,a8+.62*d8+.2,np.sin(2*np.pi*np.cumsum(np.linspace(500,180,int(.7*SR)))/SR)*np.exp(-tt(.7)*3),.18)
rk=WD(9,'rak');add(sfx,rk+.1,clink(3000,.4),.3)
for k in range(16):add(sfx,rk+1.4+k*.24,drop(rng.uniform(800,1300)),.08)
# afternoon queue murmur, clock ticks, double fry burst + sparkle
qm=ramp(S(11),S(16)+.3,.6,.4);sfx+=bp(noise(T),250,1100)*.035*qm*(0.7+0.3*np.sin(2*np.pi*.9*t))
for k in range(int((S(12)+.4-S(11))/.12)):add(sfx,S(11)+.2+k*.12,bp(noise(.02),2000,6000)*np.exp(-tt(.02)*120),.08)
df=WD(12,'digoreng')-.1;add(sfx,df,bp(noise(.9),1800,9000)*np.exp(-tt(.9)*3)*np.minimum(tt(.9)/.02,1),.35)
for k,f in enumerate((1318.5,1567.98,2093)):add(sfx,df+.5+k*.07,pluck(f,.7,5),.07)
# dark oil, smoke hiss, bitter boing, strainer pour, fresh oil
sm=ramp(WD(14,'hitam')-.2,WD(15,'disaring')+.6,.5,.4);sfx+=bp(noise(T),3000,10000)*.03*sm
ph=WD(14,'pahit');q=tt(.8);add(sfx,ph-.05,np.sin(2*np.pi*np.cumsum(220+120*np.sin(2*np.pi*9*q)*np.exp(-q*3)-q*100)/SR)*np.exp(-q*3),.25)
po=ramp(S(15)+.3,WD(15,'diganti')-.1,.2,.2);sfx+=bp(noise(T),300,1600)*.08*po*(0.6+0.4*np.sin(2*np.pi*11*t))
fr=ramp(WD(15,'diganti')-.2,E(15)+.4,.2,.3);sfx+=bp(noise(T),500,2500)*.05*fr
# night drop, lamp click + hum + chime, crowd returns
add(sfx,WD(16,'hilang'),thud(45,1.4),.6);add(sfx,WD(16,'hilang'),whoosh(.6,80,600),.3)
add(sfx,lampT-.05,bp(noise(.03),1500,6000)*np.exp(-tt(.03)*100),.5)
for k,f in enumerate((523.25,659.26,783.99,1046.5)):add(sfx,lampT+.05+k*.08,pluck(f,1.0,3),.08)
sfx+=np.sin(2*np.pi*100*t)*.006*lit*night
sfx+=bp(noise(T),250,1100)*.03*ramp(WD(17,'kelihatan'),T,.8,.4)
# finale: fanfare on Selamat, A/B, end chord
for k,f in enumerate((523.25,659.26,783.99,1046.5)):add(sfx,S(18)+k*.09,pluck(f,1.2,3),.09)
add(sfx,WD(19,'bakwan')-.05,pluck(659.26,.6,5),.08);add(sfx,WD(19,'tahu')-.05,pluck(783.99,.6,5),.08)
add(sfx,E(21)-.2,sum(pluck(f,1.4,2.5) for f in (261.63,392,523.25,659.26)),.09)
# music: light pluck, 104 bpm, softer at night
B=60/104;ch=[(261.63,329.63,392),(220,261.63,329.63),(174.61,220,261.63),(196,246.94,293.66)]
pat=[0,1,2,1,0,2,1,2]
for b in range(int(T/(B/2))):
    c=ch[(b//8)%4];a=b*B/2
    if a<T-1.0:
        g=1.0 if a<night0 else .55
        add(mus,a,pluck(c[pat[b%8]]*2,.5,7),.09*g)
        if b%4==0:add(mus,a,pluck(c[0]/2,.8,4),.2*g)
        if b%2==1 and a<night0:add(mus,a,bp(noise(.04),5000,12000)*np.exp(-tt(.04)*90),.04)
duck=1-.6*np.interp(t,np.arange(len(o))/fps,np.minimum(o*1.6,1))
vo=voice*2.0
mix=vo+sfx*.85+mus*duck*.6
mix*=np.clip((T-t)/.35,0,1)
Rr=np.roll(sfx,int(.011*SR))*.25;stt=np.stack([mix+Rr*.6,mix-Rr*.6],1)
stt=np.tanh(stt*.95)
import wave
w=wave.open('mix_raw.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((stt*32000).clip(-32767,32767).astype(np.int16).tobytes());w.close()
