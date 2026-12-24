import subprocess,numpy as np
from faster_whisper import WhisperModel
def A(f,a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.int16).astype(np.float32)/32768
P=[('audio/short-37-indomie.mp3',52,65),('audio/short-37-indomie.mp3',5,9.5),('audio/short-39-lele-ember.mp3',54,62),('audio/short-39-lele-ember.mp3',57.5,62),('audio/short-38-kaleng-khong-guan.mp3',52,61)]
for m in ('large-v3','medium','large-v2'):
    M=WhisperModel(m,device='cpu',compute_type='int8')
    for p in P:
        s,_=M.transcribe(A(*p),language='id',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
        print(m,p,' '.join(f"{w.word.strip()}@{p[1]+w.start:.2f}" for x in s for w in x.words))
