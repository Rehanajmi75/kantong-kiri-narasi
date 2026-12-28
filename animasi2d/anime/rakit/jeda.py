"""python jeda.py <mp3> <cek.json> <keluar-tanpa-akhiran> "detik+lama" ...   tambah jeda hening (untuk waktu melucu) di celah antar kata terdekat, waktu kata ikut geser"""
import json,subprocess,sys
import numpy as np
m,c,o=sys.argv[1:4];SR=44100;J=json.load(open(c));K=J['kata']
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',m,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
r=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same'));P=[]
for q in sys.argv[4:]:
    t,d=map(float,q.split('+'));a=int((t-.3)*SR);p=(a+int(np.argmin(r[a:int((t+.12)*SR)])))/SR;P.append((p,d));print(f'{t:.2f} -> potong di {p:.2f} (tenang {20*np.log10(r[int(p*SR)]+1e-9):.0f} dB) +{d}')
P.sort();O=[];s=0;f=int(.012*SR);u=np.linspace(0,1,f)
for p,d in P+[(len(x)/SR,0)]:
    y=x[s:int(p*SR)].copy()
    if s:y[:f]*=u
    if d:y[-f:]*=u[::-1]
    O+=[y,np.zeros(int(d*SR),np.float32)];s=int(p*SR)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',o+'.mp3'],input=np.concatenate(O).astype(np.float32).tobytes(),check=True)
g=lambda t:round(t+sum(d for p,d in P if p<=t+.02),3)
for k in K:k['mulai'],k['selesai']=g(k['mulai']),round(g(k['selesai']-.06)+.06,3)
json.dump(J,open(o+'.cek.json','w'),ensure_ascii=False,indent=1)
