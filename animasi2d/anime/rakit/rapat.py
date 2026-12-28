"""python rapat.py <mp3> <cek.json> <keluar-tanpa-akhiran> [maks jeda] [tempo]   pendekkan jeda panjang narasi, geser waktu kata ikut. tempo 1.05 = 5% lebih cepat, nada tetap (video pendek slot 12.00)"""
import json,re,subprocess,sys
m,c,o=sys.argv[1:4];J=float(sys.argv[4]) if len(sys.argv)>4 else .32;V=float(sys.argv[5]) if len(sys.argv)>5 else 1
e=subprocess.run(['ffmpeg','-hide_banner','-i',m,'-af','silencedetect=n=-38dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',m],capture_output=True,text=True).stdout)
S=[(float(b)-float(d),float(b)) for b,d in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',e)];P=[]
for a,b in S:
    if b-a>J and a>.2 and b<D-.1:h=b-a-J;q=(a+b)/2;P.append((q-h/2,q+h/2))
U=[];p=0
for a,b in P:U.append((p,a));p=b
U.append((p,D))
f=';'.join(f'[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,areverse,afade=t=in:d=0.008,areverse[a{i}]' for i,(a,b) in enumerate(U))+';'+''.join(f'[a{i}]' for i in range(len(U)))+f'concat=n={len(U)}:v=0:a=1,atempo={V}[o]'
subprocess.run(['ffmpeg','-y','-v','error','-i',m,'-filter_complex',f,'-map','[o]','-b:a','192k',o+'.mp3'],check=True)
g=lambda t:(t-sum(max(0,min(t,b)-a) for a,b in P))/V
K=json.load(open(c));
for k in K['kata']:k['mulai'],k['selesai']=round(g(k['mulai']),3),round(g(k['selesai']),3)
json.dump(K,open(o+'.cek.json','w'),ensure_ascii=False,indent=1);print('durasi',round(D,2),'->',round((D-sum(b-a for a,b in P))/V,2),len(P),'jeda')
