import cv2,numpy as np
def kuwahara(im,r=5,q=8.0,N=8):
    """Generalized Kuwahara: tiap piksel ikut sektor paling rata, jadi tampak seperti sapuan guas. im float32 HxWxC 0..1"""
    y,x=np.mgrid[-r:r+1,-r:r+1].astype(np.float32);d=np.hypot(x,y);a=np.arctan2(y,x);num=0;den=0
    g=np.exp(-d**2/(2*(r*.55)**2))*(d<=r)
    for i in range(N):
        t=i*2*np.pi/N;dd=np.abs((a-t+np.pi)%(2*np.pi)-np.pi);w=g*np.clip(1.25-dd/(np.pi/N*1.5),0,1);w[r,r]=g[r,r]*.4;w/=w.sum();w=w.astype(np.float32)
        m=cv2.filter2D(im,-1,w,borderType=cv2.BORDER_REPLICATE);s=cv2.filter2D(im*im,-1,w,borderType=cv2.BORDER_REPLICATE)-m*m
        v=np.sqrt(np.clip(s,0,None)).sum(2,keepdims=True)*255/ im.shape[2]*1.5
        k=1/(1+v**q*1e-3+0) ;num=num+m*k;den=den+k
    return num/np.maximum(den,1e-20)
