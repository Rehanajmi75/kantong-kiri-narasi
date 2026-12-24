import subprocess,numpy as np
from faster_whisper import WhisperModel
def A(f,a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.int16).astype(np.float32)/32768
P=[('audio/short-41-wc-rumah.mp3',54.5,60.5),('audio/short-41-wc-rumah.mp3',56.8,58.72),('audio/short-41-wc-rumah.mp3',22,26),('audio/short-42-rumah-panggung.mp3',57.1,61),('audio/short-44-mesin-atm.mp3',24.8,29.2),('audio/short-44-mesin-atm.mp3',25.7,27.3),('audio/short-44-mesin-atm.mp3',62,68),('audio/short-45-kulkas.mp3',56.5,61.6),('audio/short-45-kulkas.mp3',58.5,60.9)]
for m in ('large-v3','medium','large-v2'):
    M=WhisperModel(m,device='cpu',compute_type='int8')
    for p in P:
        s,_=M.transcribe(A(*p),language='id',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
        print(m,p,' '.join(f"{w.word.strip()}@{p[1]+w.start:.2f}" for x in s for w in x.words))
