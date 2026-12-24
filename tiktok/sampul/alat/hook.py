import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont
FONT="/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; K=(255,214,64); P=(255,255,255); G=(28,18,12)
A='/tmp/v/art/gambar/'; W,H=1080,1920
def muat(p,zoom=1,cx=.5,cy=.5):
    im=(p if isinstance(p,Image.Image) else Image.open(p)).convert('RGB')
    s=max(W/im.width,H/im.height)*zoom; im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-W)*cx); y=int((im.height-H)*cy); return im.crop((x,y,x+W,y+H))
def potong(p,tol=26,lubang=True):
    im=np.array(Image.open(p).convert('RGB')).astype(np.int16); h,w=im.shape[:2]
    b=np.concatenate([im[:12].reshape(-1,3),im[:h//2,:12].reshape(-1,3),im[:h//2,-12:].reshape(-1,3)]); bg=np.median(b,0)
    dekat=np.abs(im-bg).max(2)<tol
    n,lab=cv2.connectedComponents(dekat.astype('uint8'),connectivity=4)
    tepi=set(np.unique(np.concatenate([lab[0],lab[:,0],lab[:,-1],lab[-1]])))-{0}
    luar=np.isin(lab,list(tepi))
    if lubang:  # celah latar di antara kaki
        n0,_,st0,ce=cv2.connectedComponentsWithStats(dekat.astype('uint8'),connectivity=4)
        for i in range(1,n0):
            if st0[i,4]>50 and ce[i][1]>h*.6 and i not in tepi: luar|=lab==i
    m=(~luar).astype('uint8')
    n,l2,st,_=cv2.connectedComponentsWithStats(m); m=(l2==1+int(np.argmax(st[1:,4]))).astype('uint8')
    m=cv2.erode(m,np.ones((3,3),'uint8'))
    a=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1))
    o=Image.fromarray(im.astype('uint8')).convert('RGBA'); o.putalpha(a); return o.crop(o.getbbox())
def tempel(bg,ob,tinggi,cx,atas,bayang=True):
    s=tinggi/ob.height; o=ob.resize((round(ob.width*s),round(tinggi)),Image.LANCZOS); x=int(cx-o.width/2); y=int(atas)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); L.paste(o,(x,y),o); b=bg.convert('RGBA')
    if bayang:
        al=L.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5)); S=Image.new('RGBA',(W,H),(10,10,25,255)); S.putalpha(al); b=Image.alpha_composite(b,S)
    return Image.alpha_composite(b,L).convert('RGB')
def ukur(t,maks,lebar):
    u=maks; d=ImageDraw.Draw(Image.new('L',(1,1)))
    while d.textlength(t,font=ImageFont.truetype(FONT,u))>lebar: u-=2
    return ImageFont.truetype(FONT,u)
def teks(img,atas,bawah,y0=292,yb=1604,lebar=960,maks=196):
    """atas: baris topik (putih) mulai y0; bawah: baris fakta putih, baris tanya kuning, berakhir di yb"""
    B=[]; y=y0
    def tinggi(f): b=f.getbbox('H'); return b[1],b[3]-b[1]
    for t in atas:
        f=ukur(t,maks,lebar); o,h=tinggi(f); B.append((t,f,y-o,P)); y+=h+44
    y=yb
    for i,t in enumerate(reversed(bawah)):
        f=ukur(t,maks,lebar); o,h=tinggi(f); y-=h; B.append((t,f,y-o,K if i==0 else P)); y-=44
    img=img.convert('RGBA'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for t,f,y,c in B:
        x=(W-d.textlength(t,font=f))/2; d.text((x+8,y+14),t,font=f,fill=(0,0,0,190),stroke_width=24,stroke_fill=(0,0,0,190))
    img=Image.alpha_composite(img,L.filter(ImageFilter.GaussianBlur(14))); d=ImageDraw.Draw(img)
    for t,f,y,c in B:
        x=(W-d.textlength(t,font=f))/2; d.text((x,y),t,font=f,fill=c,stroke_width=18,stroke_fill=G)
    return img.convert('RGB')
def isi(im,kotak,r=9):
    a=np.array(im)[:,:,::-1].copy(); m=np.zeros(a.shape[:2],'uint8')
    for x0,y0,x1,y1 in kotak: m[y0:y1,x0:x1]=255
    return Image.fromarray(cv2.inpaint(a,m,r,cv2.INPAINT_TELEA)[:,:,::-1])
