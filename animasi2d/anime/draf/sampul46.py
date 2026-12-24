"""Kata sampul di atas gambar kunci Short 46 sampai 57. python sampul46.py <gambar-dir> <keluar-dir> [nomor...]   (cara gambar tulisan sama dengan rakit/sampul.py)"""
import os,sys,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
K=os.environ.get('KERJA','/tmp/kerja');D=os.path.dirname(os.path.abspath(__file__));T=K+'/inter900.ttf'
if not os.path.exists(T):f=TTFont(K+'/node_modules/@fontsource/inter/files/inter-latin-900-normal.woff2');f.flavor=None;f.save(T)
SAM=dict(zip([str(n) for n in range(46,58)],re.findall(r'^sam="(.+?)"',open(D+'/paket46.py').read(),re.M)))
# geser gambar ke atas (+) atau ke bawah (-), y tulisan atas, y tulisan bawah
A={n:(0,278,1430) for n in SAM}
A.update({'47':(60,278,1455),'48':(60,278,1460),'49':(0,278,1440),'50':(-90,278,1450),'55':(70,278,1480),'57':(75,278,1470)})
def geser(im,u):
    if not u:return im
    o=Image.new('RGB',im.size)
    if u<0:o.paste(im.crop((0,0,1080,-u)).transpose(Image.FLIP_TOP_BOTTOM),(0,0));o.paste(im,(0,-u))
    else:o.paste(im.crop((0,u,1080,1920)),(0,0));o.paste(im.crop((0,1919-u,1080,1919)).transpose(Image.FLIP_TOP_BOTTOM),(0,1920-u))
    return o
def baris(d,t,y,w,mx):
    s=mx
    while ImageFont.truetype(T,s).getlength(t)>960:s-=2
    d.append((t,ImageFont.truetype(T,s),y,w,s));return y+int(s*1.04)
if __name__=='__main__':
    g,o=sys.argv[1:3];os.makedirs(o,exist_ok=True)
    for n in sys.argv[3:] or SAM:
        u,ya,yb=A[n];im=geser(Image.open(f'{g}/{n}.png').convert('RGB'),u);a,b,c=SAM[n].split(' / ');L=[];baris(L,a,ya,(255,255,255),150);baris(L,c,baris(L,b,yb,(255,255,255),130),(255,214,64),130)
        sh=Image.new('L',im.size,0);d=ImageDraw.Draw(sh)
        for t,F,y,w,s in L:d.text((546,y+12),t,font=F,fill=170,anchor='mt',stroke_width=int(s*.14))
        im.paste((20,12,10),(0,0),sh.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(im)
        for t,F,y,w,s in L:d.text((540,y),t,font=F,fill=w,anchor='mt',stroke_width=int(s*.13),stroke_fill=(26,18,14))
        for t,F,y,w,s in L:d.text((540,y),t,font=F,fill=w,anchor='mt')
        assert L[-1][2]+L[-1][4]<1690,n;im.save(f'{o}/{n}.jpg',quality=93)
