import sys; sys.path.insert(0,'/tmp/w')
from hook import *
def buat(bg,zoom=1.08,cx=.5,cy=.5):
    b=muat(bg,zoom,cx,cy).convert('RGBA'); o=Image.open('/tmp/w/kp/kp.png').convert('RGBA')
    # bayangan di lantai + bayangan lembut
    S=Image.new('L',(W,H),0); d=ImageDraw.Draw(S); d.ellipse((230,1300,870,1420),fill=150); S=S.filter(ImageFilter.GaussianBlur(22))
    a=o.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.4)); S=ImageChops.lighter(S,a)
    k=Image.new('RGBA',(W,H),(15,12,25,255)); k.putalpha(S); return Image.alpha_composite(Image.alpha_composite(b,k),o).convert('RGB')
from PIL import ImageChops
if __name__=='__main__':
    L=[('koin-anime90-bg/05-teras',),('sepatu-anime90-bg/02-wastafel',1.14),('guru-anime90-bg/04-halaman',1.14),('kompos-anime90-bg/01-dapur',)]
    s=Image.new('RGB',(4*486,860),'white')
    for i,(p,*z) in enumerate(L):
        im=teks(buat(A+p+'.png',*z),['SISA DAPUR'],['DISIMPAN 3 BULAN','JADI APA?'],y0=276,yb=1646,maks=170); im.save(f'/tmp/w/kp/v{i}.png'); s.paste(im.resize((480,853),Image.LANCZOS),(i*486,0))
    s.save('/tmp/v/kf/d.jpg')
