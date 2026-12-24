from hook import *
a=np.array(Image.open('/tmp/v/h/m2.4.png').convert('RGB')); b=np.array(Image.open('/tmp/v/h/m0.0.png').convert('RGB'))
ga,gb=[cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in(a,b)]
def selaras(mask):
    M=np.eye(2,3,dtype='float32')
    cc,M=cv2.findTransformECC(ga,gb,M,cv2.MOTION_AFFINE,(3,300,1e-7),mask,5); print(cc,M)
    return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
mk=np.zeros(ga.shape,'uint8'); mk[390:860,0:270]=255; mk[250:300,0:1080]=255; mk[480:760,860:1080]=255
w1=selaras(mk)
mc=np.zeros(ga.shape,'uint8'); mc[480:690,360:780]=255
try: w2=selaras(mc)
except Exception as e: print(e); w2=w1
out=a.copy()
# latar dinding dan lantai dari frame 0
for x0,y0,x1,y1 in [(0,120,400,250),(90,295,1000,392),(660,385,870,485),(150,1500,960,1630)]: out[y0:y1,x0:x1]=w1[y0:y1,x0:x1]
# topi dari frame 0 yang diselaraskan ke topi
hsv=cv2.cvtColor(w2,cv2.COLOR_RGB2HSV); topi=((hsv[...,0]>108)&(hsv[...,0]<135)&(hsv[...,1]>90)).astype('uint8')
topi[:,:300]=0; topi[:,800:]=0; topi[:270]=0; topi[490:]=0
topi=cv2.morphologyEx(topi,cv2.MORPH_CLOSE,np.ones((25,25),'uint8')); topi=cv2.dilate(topi,np.ones((5,5),'uint8'))
tk=np.zeros_like(topi); tk[295:392,90:1000]=1; tk[385:485,660:870]=1
m=(topi&tk)[...,None].astype(bool); out=np.where(m,w2,out)
Image.fromarray(out.astype('uint8')).save('/tmp/v/h/mag.png')
