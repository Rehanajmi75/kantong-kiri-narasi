"""Langkah 3-5: gerakkan lapisan dengan kecepatan berbeda, tambah gerak lingkungan, kamera, cahaya.
python susun.py <folder adegan> <folder grup> <keluar> fps mulai selesai [langkah]"""
from poles import *
import json,os
def warp(im,M,mode=cv2.BORDER_REPLICATE):return cv2.warpAffine(im,np.float32(M),(W,H),flags=cv2.INTER_LINEAR,borderMode=mode)
def halusk(x):x=np.clip(x,0,1);return x*x*(3-2*x)
class Adegan:
    def __init__(s,d):
        s.c=json.load(open(d+'/adegan.json'));s.L=[]
        for l in s.c['lapisan']:
            im=cv2.imread(f"{d}/{l['file']}",-1).astype(np.float32)/255
            if im.shape[2]==3:im=np.dstack([im,np.ones(im.shape[:2],np.float32)])
            im[...,:3]*=im[...,3:];l['im']=im;l['wt']=cv2.imread(f"{d}/{l['goyang']}",0).astype(np.float32)/255 if l.get('goyang') else None;s.L.append(l)
        s.ch,s.cw=s.L[0]['im'].shape[:2];s.ox=(s.cw-W)/2;s.oy=(s.ch-H)*s.c.get('jangkar_y',.5);s.T=Tokoh(s.c.get('S',1.5))
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);s.xx,s.yy=xx,yy;s.f1=derau(W,H,120,31,2)*22;s.f2=derau(W,H,60,32,2)*22
        s.kertas=(derau(W,H,3.2,40,2,1.3)*.5+derau(W,H,9,41,2,1.5)*.4)[...,None]
        r=np.random.RandomState(9);s.debu=[(r.rand(),r.rand(),r.uniform(1.2,3.4),r.uniform(.3,1),r.uniform(0,6.3)) for _ in range(46)];s.daun=[(r.rand(),r.rand(),r.uniform(6,11),r.uniform(0,6.3),r.randint(3)) for _ in range(9)]
        s.sinar=None
    def kamera(s,t):
        if hasattr(s,'cam'):return s.cam
        D=s.c['durasi'];u=halusk(t/D);return (u*2-1)*s.c['geser'],s.c['dekat']*u,np.sin(t*.7)*3
    def __call__(s,t,g):
        cx,z,cy=s.kamera(t);out=None;hz=s.c['horizon'];grp=None
        for l in s.L:
            p=l['par'];im=l['im'];k=1+z*p
            if l['jenis']=='grup':
                if g is None:continue
                S=s.T.S;q=s.T(g,t,tuple(l.get('teduh',(.80,.74,.70))),tuple(l.get('terang',(.99,1.06,1.11))));M=[[k,0,W/2*(1-k)-cx*p],[0,k,hz*(1-k)-cy*p]]
                # bayangan sentuh di tanah
                for x,y,rx,ry,a in l['bayang']:
                    b=np.zeros((H//4,W//4),np.float32);cv2.ellipse(b,(int(x/4),int(y/4)),(int(rx/4),int(ry/4)),0,0,360,1,-1);b=cv2.resize(cv2.GaussianBlur(b,(0,0),2.2),(W,H));b=warp(b*(1+s.f1*.05),M,cv2.BORDER_CONSTANT)[...,None];out=out*(1-b*a*(1-np.float32([.58,.48,.47])))
                of=(q.shape[1]-W)/2;og=(q.shape[0]-H)/2;q=warp(q,[[k,0,M[0][2]-k*of],[0,k,M[1][2]-k*og]],cv2.BORDER_CONSTANT);out=q[...,:3]+out*(1-q[...,3:]);s.uap(out,t,l['uap'],M);continue
            dx=-cx*p-(l.get('hanyut',0)*(t-s.c['durasi']/2));X=s.ox-W/2*(1-1/k)*-1
            mx=(s.xx-W/2)/k+W/2+s.ox-dx;my=(s.yy-hz)/k+hz+s.oy+cy*p+l.get('naik',0)
            if l['jenis']=='tanah':  # geseran makin besar ke arah kamera
                v=np.clip((s.yy-hz)/(H-hz),0,1.2);pp=l['par']+(l['par2']-l['par'])*v;kk=1+z*pp;mx=(s.xx-W/2)/kk+W/2+s.ox+cx*pp;my=(s.yy-hz)/kk+hz+s.oy+cy*pp
            mx=mx.astype(np.float32);my=my.astype(np.float32)
            if l['wt'] is not None:
                a=l.get('ayun',3);w=cv2.remap(l['wt'],mx,my,cv2.INTER_LINEAR);ph=(s.xx*.011+s.yy*.004) if l.get('halus') else s.f1*1.6;f2=ph*.6 if l.get('halus') else s.f2*2;angin=.65+.35*np.sin(t*.9+s.xx*.004)
                mx=mx+w*a*angin*(np.sin(t*1.9+ph)+.5*np.sin(t*3.3+f2));my=my+w*a*.45*angin*np.sin(t*2.3+ph*1.3)
            if l.get('naik'):my=np.minimum(my,s.ch-3)
            q=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC if l.get('tajam',1) else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if l.get('tepi','ulang')=='ulang' else cv2.BORDER_CONSTANT)
            if l.get('kabur'):q=cv2.GaussianBlur(q,(0,0),l['kabur'])
            out=q[...,:3].copy() if out is None else q[...,:3]+out*(1-q[...,3:])
        return s.cahaya(out,t,cx)
    def uap(s,out,t,pos,M):
        x0,y0=pos;x0,y0=M[0][0]*x0+M[0][2],M[1][1]*y0+M[1][2];a=np.zeros((H//4,W//4),np.float32)
        for i in range(14):
            u=(t*.2+i/14)%1;x=x0+np.sin(u*5+i*1.7+t*.5)*34*(.25+u)+(i%3-1)*26;y=y0-u*300;r=26+u*70;v=.12*np.sin(np.pi*u)**1.2
            yy,xx=np.ogrid[0:H//4,0:W//4];a=a+v*np.exp(-(((xx*4-x)/r)**2+((yy*4-y)/(r*1.25))**2))
        a=cv2.resize(np.clip(a,0,.6),(W,H),interpolation=cv2.INTER_CUBIC);n=cv2.warpAffine(s.f2,np.float32([[1,0,0],[0,1,-(t*70)%60]]),(W,H),borderMode=cv2.BORDER_WRAP);a=np.clip(a*(1+n*.12),0,.7)[...,None];out[:]=out*(1-a)+np.float32([.90,.97,1.0])*a
    def cahaya(s,o,t,cx):
        c=s.c.get('sinar')
        if c:
            m=np.zeros((H//4,W//4),np.float32)
            for i,(x,lb,al) in enumerate(c['garis']):
                j=x+np.sin(t*.35+i)*10-cx*.5;pts=np.int32(np.array([[j,-20],[j+lb,-20],[j+lb+c['miring']+lb*.8,c['bawah']],[j+c['miring'],c['bawah']]])/4);q=np.zeros_like(m);cv2.fillPoly(q,[pts],1.0);m+=q*al*(.8+.2*np.sin(t*.8+i*2))
            m=cv2.GaussianBlur(m,(0,0),7);m*=np.linspace(1,0,H//4)[:,None]**.9;m=cv2.resize(m.astype(np.float32),(W,H))[...,None];w=np.float32([.62,.90,1.0])*m;o=1-(1-np.clip(o,0,1))*(1-w)
        over=np.zeros((H,W,4),np.float32)
        for x,y,r,v,f in s.debu:
            X=(x*W+t*9*v+np.sin(t*.6+f)*18-cx*1.1)%W;Y=(y*H*.8+240-t*7*v+np.cos(t*.5+f)*10)%H;a=(.35+.3*np.sin(t*1.4+f))*v
            cv2.circle(over,(int(X*8),int(Y*8)),int(r*8),(.75*a,.95*a,1*a,a),-1,cv2.LINE_AA,3)
        o=o*(1-over[...,3:]*.8)+over[...,:3]*.8;over[:]=0;K=[(.30,.72,.62),(.28,.80,.88),(.34,.62,.90)]
        for x,y,r,f,k in s.daun:
            u=(y+t*.062)%1;X=((x+u*.12)*W*1.1+np.sin(u*11+f)*44-cx*1.25);Y=u*H*1.05-30;an=np.sin(t*1.5+f)*1.1+f;fl=.35+.65*abs(np.sin(t*1.2+f));th=np.linspace(0,2*np.pi,18)
            px=np.cos(th)*r;py=np.sin(th)*r*.5*fl*(1-.35*np.cos(th));P_=np.stack([X+px*np.cos(an)-py*np.sin(an),Y+px*np.sin(an)+py*np.cos(an)],1);cv2.fillPoly(over,[np.int32(P_*8)],(*[q*.92 for q in K[k]],1.0),cv2.LINE_AA,3)
        o=o*(1-over[...,3:])+over[...,:3]
        o=np.clip(o,0,1);o=o*(1+s.kertas*.10);o=o+(o*o*(3-2*o)-o)*.18  # serat kertas diam, kontras lembut
        return (np.clip(o,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    d,gd,out,fps,a,b=sys.argv[1:7];st=int(sys.argv[7]) if len(sys.argv)>7 else 1;A=Adegan(d);os.makedirs(out,exist_ok=True)
    for i in range(int(a),int(b),st):
        g=cv2.imread(f'{gd}/{i:04d}.png',-1);cv2.imwrite(f'{out}/{i:04d}.png',A(i/float(fps),g),[cv2.IMWRITE_PNG_COMPRESSION,1])
