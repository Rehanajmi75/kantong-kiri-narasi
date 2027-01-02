"""python3 tiktok/cek-batch.py <repo> <folder draft> <nama post>=<folder short>/<mp4>,<sampul> ...
Cocokkan video (sha R2), sampul, dan caption TikTok dengan berkas yang dilihat Raihan.
Berkas yang pernah dikirim di chat mendapat kotak metadata tambahan, jadi kotak itu dikupas dulu sebelum sha-nya dibandingkan."""
import sys,struct,hashlib,glob
from PIL import Image,ImageChops
def geser(b,i,j,d):
    while i<j:
        n=struct.unpack('>I',b[i:i+4])[0]; t=bytes(b[i+4:i+8])
        if t in(b'moov',b'trak',b'mdia',b'minf',b'stbl'): geser(b,i+8,i+n,d)
        elif t in(b'stco',b'co64'):
            f,w=('>I',4) if t==b'stco' else ('>Q',8)
            for k in range(struct.unpack('>I',b[i+12:i+16])[0]):
                o=i+16+k*w; b[o:o+w]=struct.pack(f,struct.unpack(f,b[o:o+w])[0]-d)
        i+=n
def sha_asli(p):
    b=bytearray(open(p,'rb').read())
    if b[36:40]!=b'uuid': return hashlib.sha256(b).hexdigest()
    n=struct.unpack('>I',b[32:36])[0]; c=b[:32]+b[32+n:]; geser(c,32,32+struct.unpack('>I',c[32:36])[0],n)
    return hashlib.sha256(c).hexdigest()
R,D=sys.argv[1:3]
for a in sys.argv[3:]:
    n,x=a.split('='); d,f=x.split('/'); v,g=f.split(',')
    s=open(f'{R}/tiktok/post/{n}.md',encoding='utf-8').read(); u=(glob.glob(f'{D}/{d}/*upload.md')+[''])[0]; u=open(u,encoding='utf-8').read() if u else ''
    p,q=[Image.open(z).convert('RGB') for z in (f'{R}/tiktok/sampul/{n}.jpg',f'{D}/{d}/{g}')]
    print(n,'video','SAMA' if any(f'r2 {h}\n' in s for h in (sha_asli(f"{D}/{d}/{v}"),hashlib.sha256(open(f"{D}/{d}/{v}",'rb').read()).hexdigest())) else 'BEDA','| sampul','SAMA' if p.size==q.size and not ImageChops.difference(p,q).getbbox() else 'BEDA',
          '| caption','tanpa berkas upload.md' if 'Caption TikTok:\n' not in u else 'SAMA' if s.split('Caption:\n',1)[1].strip()==u.split('Caption TikTok:\n',1)[1].strip()[:len(s.split('Caption:\n',1)[1].strip())] else 'BEDA')
