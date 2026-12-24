import sys,cv2,numpy as np
d,n=sys.argv[1],int(sys.argv[2]);T=[]
f=lambda i:cv2.resize(cv2.imread(f'{d}/{i:04d}.png'),(540,960),interpolation=cv2.INTER_AREA).astype(np.float32)
a,b=f(0),f(1);R=[];J=[]
for i in range(2,n):
    c=f(i);h=np.abs(b-(a+c)/2);R.append(h.mean());J.append(np.percentile(np.abs(c-b),99));T.append((h>40).mean());a,b=b,c
R=np.array(R);print('kedip rata2',R.mean().round(2),'maks',R.max().round(2),'di',R.argmax()+1,'| lompatan p99 maks',max(J),'| piksel kedip kuat maks %',round(max(T)*100,3))
