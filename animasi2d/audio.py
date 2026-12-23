import subprocess,numpy as np,json
from scipy.signal import butter,sosfilt
SR=48000;T=14.2;N=int(SR*T);D=0.2
rng=np.random.default_rng(4)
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
def add(b,t,x,g=1):
    i=int(t*SR);n=min(len(x),N-i);b[i:i+n]+=x[:n]*g
def tt(d):return np.arange(int(d*SR))/SR
def noise(d):return rng.standard_normal(int(d*SR))
def pluck(f,d=0.9,b=5):
    t=tt(d);return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(b+3*h))/h**1.4 for h in (1,2,3,4))*np.minimum(t/.003,1)
def splash(d=.8,b=1.):
    t=tt(d);x=bp(noise(d),500,6500)*np.exp(-t*6)*np.minimum(t/.012,1)*.5
    x+=bp(noise(d),90,420)*np.exp(-t*9)*1.4*b
    for _ in range(7):
        a=rng.uniform(.08,d-.15);q=bub(rng.uniform(500,1300));j=int(a*SR);x[j:j+len(q)]+=q[:len(x)-j]*.18
    return x
def bub(f,d=.09):
    t=tt(d);return np.sin(2*np.pi*(f*t+f*3.5*t*t))*np.sin(np.pi*t/d)**1.2
def whoosh(d,lo=300,hi=2500):
    t=tt(d);return bp(noise(d),lo,hi)*np.sin(np.pi*t/d)**2
# ambience: birds + breeze above water, rumble below
br=bp(noise(T),200,900)*.02
U0,U1=2.55,7.95
t=np.arange(N)/SR
under=np.clip((t-U0)/.12,0,1)*np.clip((U1-t)/.12,0,1)
sfx+=br*(1-under)
sfx+=bp(noise(T),40,170)*.16*under
for a in (.3,.95,1.5,8.35,9.9,10.9,12.2,13.3):
    for k in range(3):
        q=tt(.07);f=3100+rng.uniform(-300,500);add(sfx,a+k*.1,np.sin(2*np.pi*(f*q+3500*q*q))*np.sin(np.pi*q/.07)**2,.018)
for _ in range(26): add(sfx,rng.uniform(U0,U1-.2),bub(rng.uniform(260,900),rng.uniform(.05,.12)),.05)
add(sfx,.0,whoosh(.3),.10)
add(sfx,1.72,splash(.6,.4),.16);add(sfx,2.38,splash(1.,1.2),.42)
for k in range(9):add(sfx,2.6+k*.045,bub(300+k*70),.09)
# menace hit on "kanibal"
q=tt(1.4);add(sfx,4.62,np.sin(2*np.pi*(48*q+14*np.exp(-q*8)))*np.exp(-q*3)*np.minimum(q/.01,1),.5)
add(sfx,4.1,whoosh(.6,80,500),.35)
# chomp, gulp, burp
q=tt(.13);add(sfx,7.28,bp(noise(.13),150,1900)*np.exp(-q*35),.8);add(sfx,7.28,np.sin(2*np.pi*(170*q-420*q*q))*np.exp(-q*20),.6)
q=tt(.24);add(sfx,7.46,np.sin(2*np.pi*(240*q-380*q*q))*np.sin(np.pi*q/.24),.34)
add(sfx,7.72,bub(210,.16),.3);add(sfx,7.62,whoosh(.55,200,1800),.3)
add(sfx,7.93,splash(.7,.6),.25)
# calendar
for k in range(10):
    a=8.55+k*.115;d=.07;q=tt(d);add(sfx,a,bp(noise(d),1500,7000)*np.exp(-q*45),.17)
for f in (1046.5,1318.5):add(sfx,9.78,pluck(f,.9,4),.075)
add(sfx,10.45,whoosh(.5,400,4500),.32)
# sorting
for a in (11.1,11.72):add(sfx,a,whoosh(.35,500,3000),.13)
add(sfx,12.02,splash(.8,1.4),.4);add(sfx,12.62,splash(.55,.3),.26)
for k,f in enumerate((783.99,1046.5,1318.5)):add(sfx,13.05+k*.07,pluck(f,1.,4),.09)
# music: light pluck, 112 bpm
B=60/112;ch=[(261.63,329.63,392),(196*1,246.94,392),(220,261.63,329.63),(174.61,261.63,349.23)]
pat=[0,1,2,1,0,2,1,2]
for b in range(int(T/(B/2))):
    c=ch[(b//8)%4];a=b*B/2
    if a<T-1.0:
        add(mus,a,pluck(c[pat[b%8]]*2,.5,7),.10)
        if b%4==0:add(mus,a,pluck(c[0]/2,.8,4),.22)
        if b%2==1:add(mus,a,bp(noise(.04),5000,12000)*np.exp(-tt(.04)*90),.05)
add(mus,13.05,sum(pluck(f,1.1,3) for f in (261.63,392,523.25,659.26)),.09)
mu=bp(mus,None,420)*1.3
mus=mus*(1-under)+mu*under
# tension ostinato in the chase
for k in range(12):
    a=5.45+k*.15
    if a<7.2:add(mus,a,pluck(110 if k%2==0 else 116.5,.25,9),.22)
duck=1-.55*np.interp(t,np.arange(len(o))/fps,np.minimum(o*1.6,1))
vo=voice*2.0
wet=bp(vo,None,3800)*.35  # keep speech clear, only slight tint
mix=vo+sfx*.85+mus*duck*.62
mix*=np.clip((T-t)/.35,0,1)
R=np.roll(sfx,int(.011*SR))*.25;st=np.stack([mix+R*.6,mix-R*.6],1)
st=np.tanh(st*.95)
import wave
w=wave.open('mix_raw.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32000).clip(-32767,32767).astype(np.int16).tobytes());w.close()
