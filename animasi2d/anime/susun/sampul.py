import os,sys;os.environ['ASLI']='1'
from susun import *
A=Adegan('T')
for l in A.L:
    if l['jenis']=='grup':l['bayang']=[];l['uap']=[-900,-900]
A.cam=(10,.05,float(sys.argv[1]));A.daun=[];o=A(2.0,cv2.imread('sampul-grup.png',-1));
g=o[1360:1740].astype(np.float32);P_=min(range(130,200),key=lambda p:np.abs(g[p:]-g[:-p]).mean());y0=1735;print('ulang',P_)
q=o.astype(np.float32).copy()
for y in range(y0,1920):
    u=min(1,(y-y0)/20);q[y]=q[y]*(1-u)+q[y-P_]*u
o=np.clip(q,0,255).astype(np.uint8);cv2.imwrite('sampul-latar.png',o)
from PIL import Image,ImageDraw,ImageFilter,ImageFont
F='/home/claude/kantong-kiri-narasi/tools3d/fonts/InterDisplay-Black.otf';P=(255,255,255);K=(255,214,64)
def judul(bg,B,keluar): # B: (teks, warna, y, ukuran huruf)
    im=Image.open(bg).convert('RGBA');W=im.width;b=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(b);f=lambda u:ImageFont.truetype(F,u)
    for s,w,y,u in B:d.text((W/2+10,y+14),s,font=f(u),anchor='mt',fill=(0,0,0,170),stroke_width=22,stroke_fill=(0,0,0,170))
    im=Image.alpha_composite(im,b.filter(ImageFilter.GaussianBlur(14)));d=ImageDraw.Draw(im)
    for s,w,y,u in B:d.text((W/2,y),s,font=f(u),anchor='mt',fill=w,stroke_width=16,stroke_fill=(28,18,12))
    im.convert('RGB').save(keluar,quality=93)
judul('sampul-latar.png',[('PENTOL',P,262,215),('300 CUP',P,1350,184),('UNTUNG?',K,1511,184)],'sampul3.jpg')
