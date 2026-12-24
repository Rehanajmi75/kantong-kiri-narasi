"""Ganti satu bagian narasi short 33 (kalimat seratus cup) dengan suara baru, lalu geser waktu kata. Jalankan sekali saja."""
import json,subprocess,numpy as np
R='/home/claude/kantong-kiri-narasi/';A=R+'audio/short-33-pentol';P=R+'animasi2d/anime/susun/suara/perbaikan-seratus-cup.mp3';S=44100
au=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32)
v=au(A+'.mp3');p=au(P);k=lambda x,a,b=None:x[int(a*S):None if b is None else int(b*S)]
o=np.concatenate([k(v,0,17.55),k(p,.10,5.5),k(p,5.75,11.5),k(v,26.30)])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(S),'-ac','1','-i','-','-b:a','160k',A+'.mp3'],input=o.astype(np.float32).tobytes(),check=True)
J=json.load(open(A+'.cek.json'));K=J['kata'];h=lambda w,a,b:dict(kata=w,mulai=round(a,2),selesai=round(b,2))
q=[('Tapi',.2,.38),('menurut',.38,.78),('pemiliknya,',.78,1.42),('setelah',1.56,2.3),('dua',2.3,2.48),('bulan',2.48,2.98),('ada',2.98,3.18),('mitra',3.18,3.64),('yang',3.64,3.74),('laku',3.74,4.08),('minimal',4.08,4.4),('seratus',4.4,4.94),('cup.',4.94,5.4)]
q=[h(w,a+17.45,b+17.45) for w,a,b in q]+[h(w,a+17.2,b+17.2) for w,a,b in[('Kalau',6.1,6.3),('itu',6.3,6.46),('per',6.46,6.64),('hari,',6.64,7.02),('uang',7.3,7.8),('masuknya',7.8,8.28),('lima',8.28,8.56),('ratus',8.56,8.9),('ribu,',8.9,9.42),('sepertiga',9.6,10.38),('dari',10.38,10.6),('proyeksi.',10.6,11.35)]]
J['kata']=[x for x in K if x['mulai']<17.55]+q+[{**x,'mulai':round(x['mulai']+2.4,3),'selesai':round(x['selesai']+2.4,3)} for x in K if x['mulai']>=26.35]
json.dump(J,open(A+'.cek.json','w'),indent=1,ensure_ascii=False);print(len(o)/S,[x['kata'] for x in J['kata']][44:78])
