"""python waktu.py <vid>   naskah + transkrip -> video.json (waktu kata, adegan, teks). Pengaturan di v<vid>.py"""
import json,difflib,re,subprocess,sys,os,importlib
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);R=os.path.join(H,'../../../');K_=os.environ.get('KERJA','/tmp/kerja');v=sys.argv[1];C=importlib.import_module('v'+v);D=.2;O=f'{K_}/v{v}';os.makedirs(O,exist_ok=True)
AU=os.environ.get('AUDIO',R+'audio');nas=open(R+f'naskah/{C.NAMA}.txt').read().split();den=json.load(open(f'{AU}/{C.NAMA}.cek.json'))['kata']
if hasattr(C,'TANPA_TEKS'):nas=[x.strip('"') for x in nas] # tanda kutip ada di balon ucapan
b=lambda k:re.sub(r'[^a-z0-9]','',k.lower());A=[b(x) for x in nas];B=[b(x['kata']) for x in den];t=[None]*len(A)
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if i1==i2 or j1==j2:continue
    m,s=den[j1]['mulai'],den[j2-1]['selesai']
    if op!='equal':print('beda:',nas[i1:i2],'|',[x['kata'] for x in den[j1:j2]])
    for n in range(i1,i2):
        if i2-i1==j2-j1:x=den[j1+n-i1];t[n]=[x['mulai'],x['selesai']]
        else:p=(s-m)/(i2-i1);t[n]=[m+p*(n-i1),m+p*(n-i1+1)]
i=0
while i<len(t): # kata yang tidak terdengar Whisper dibagi rata di celahnya
    if t[i] is None:
        j=i
        while j<len(t) and t[j] is None:j+=1
        a0=t[i-1][1]+.04 if i else 0;b0=t[j][0]-.04 if j<len(t) else a0+.3*(j-i);p=max(.05,(b0-a0)/(j-i));print('hilang',nas[i:j],round(a0,2),round(b0,2))
        for n in range(i,j):t[n]=[a0+p*(n-i),a0+p*(n-i+1)]
        i=j
    i+=1
dm=[(float(x[1])-float(x[2]),float(x[1])) for x in re.finditer(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',f'{AU}/{C.NAMA}.mp3','-af','silencedetect=n=-38dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr)]
for x in t:
    for p,q in dm:
        if p-.12<=x[0]<q<x[1]:x[0]=q
        if x[0]<p<x[1]<=q+.05:x[1]=p
K=[[w,round(x[0]+D,3),round(x[1]+D,3)] for w,x in zip(nas,t)]
def cari(f,dari=0):
    q=[b(x) for x in f.split()]
    for i in range(dari,len(A)-len(q)+1):
        if A[i:i+len(q)]==q:return i
    raise SystemExit(f'frasa tidak ada: {f}')
S=[0];i=0
for f,*_ in C.ADEGAN[1:]:i=cari(f,i);S.append(round(K[i][1]-.1,3));i+=1
S.append(round(K[-1][2]+.75,2));cam=[a[1:] for a in C.ADEGAN]
# teks: kelompok 1-4 kata, putus di tanda baca; GANTI = frasa -> tulisan angka; KUNCI = kata kuning
GN=sorted(((tuple(b(x) for x in k.split()),u) for k,u in {**C.GANTI,'Kantong Kiri':'Kantong Kiri','tim A':'tim A','tim B':'tim B'}.items()),key=lambda q:-len(q[0]));T=[];i=0
while i<len(A):
    for g,u in GN:
        if tuple(A[i:i+len(g)])==g:ak=nas[i+len(g)-1][-1];T.append([u+(ak if ak in '?!' else ''),i,i+len(g)-1,1,ak in '.,?!']);i+=len(g);break
    else:w=nas[i];T.append([w.rstrip('.,'),i,i,int(b(w) in C.KUNCI),w[-1] in '.,?!']);i+=1
KL=[];kini=[]
for q in T:
    if kini and (sum(len(x[0])+1 for x in kini)+len(q[0])>17 or len(kini)>=4):KL.append(kini);kini=[]
    kini.append(q)
    if q[4]:KL.append(kini);kini=[]
if kini:KL.append(kini)
G=[]
for q in KL: # kata yatim pendek digabung ke kelompok sebelumnya kalau masih muat
    if G and len(q)==1 and len(q[0][0])<5 and not q[0][3] and not G[-1][-1][4] and sum(len(x[0])+1 for x in G[-1])+len(q[0][0])<22:G[-1]+=q
    else:G.append(q)
tk=[]
for q in G:
    a=K[q[0][1]][1]-.04;j=q[-1][2];e=K[j][2];e=K[j+1][1]-.04 if j+1<len(K) and K[j+1][1]-e<.3 else e+.12;w=[]
    for x in q:
        if w and w[-1][1]==x[3]:w[-1][0]+=' '+x[0]
        else:w.append([x[0],x[3]])
    tk.append(dict(a=round(a,3),b=round(e,3),w=w))
for f in getattr(C,'TANPA_TEKS',[]): # kutipan yang sudah tertulis di balon ucapan tidak ditulis dua kali. Frasa berurutan sesuai naskah
    i=cari(f,getattr(C,'_dari',0));C._dari=i+1;a,z=K[i][1]-.05,K[i+len(f.split())-1][2]+.05;tk=[q for q in tk if not(a-.02<=q['a']+.04<z)]
tk[0]['a']=-1;tk[-1]['b']=tk[-1]['b'] if hasattr(C,'_dari') else S[-1]-.4;json.dump(dict(T=S[-1],mulai=S,kata=K,cam=cam,teks=tk),open(O+'/video.json','w'),indent=0)
if getattr(C,'PK',0): # bukaan mulut dari volume suara, 60 per detik
    import array;q=array.array('f',subprocess.run(['ffmpeg','-v','error','-i',f'{AU}/{C.NAMA}.mp3','-ac','1','-ar','12000','-f','f32le','-'],capture_output=True).stdout);r=[sum(x*x for x in q[i:i+200])**.5 for i in range(0,len(q),200)];mx=sorted(r)[int(len(r)*.95)];e=[0.0]*int(D*60)+[min(1,(x/mx)**1.2) for x in r];e=[round((e[max(0,i-1)]+2*e[i]+e[min(len(e)-1,i+1)])/4,3) for i in range(len(e))];json.dump(e+[0]*240,open(O+'/env.json','w'))
print('T',S[-1],'adegan',[round(y-x,1) for x,y in zip(S,S[1:])]);print(' / '.join(' '.join(('*' if s else '')+z for z,s in q['w']) for q in tk))
