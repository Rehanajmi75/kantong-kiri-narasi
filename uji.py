from faster_whisper import WhisperModel
import wave,numpy as np
W=wave.open('potong35.wav');A=np.frombuffer(W.readframes(W.getnframes()),np.int16).astype(np.float32)/32768
for m in ['large-v3','medium','large-v2']:
    M=WhisperModel(m,device='cpu',compute_type='int8')
    for f in ['potong35.wav']:
        for b,t,p in [(5,0,None),(1,0,None),(5,0,'jarak lima puluh sampai seratus senti')]:
            s,_=M.transcribe(A,language='id',beam_size=b,temperature=t,initial_prompt=p,word_timestamps=True)
            print(m,b,bool(p),[ (w.word,round(w.start,2),round(w.end,2),round(w.probability,2)) for x in s for w in x.words],flush=True)
