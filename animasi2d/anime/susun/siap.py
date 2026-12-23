from poles import *
import json
cv2.setNumThreads(4)
r={}
for n in ['langit','awan','gunung','tanah','sd','pagar','pohon','depan']:
    im=cv2.imread(f'mst/{n}.png',-1).astype(np.float32)/255;im[...,:3]*=im[...,3:];h,w=im.shape[:2]
    k=kuwahara(im,7 if n=='pohon' else 4);k=k*.85+im*.15;a=np.clip(k[...,3:],0,1);c=k[...,:3]/np.maximum(a,1e-3)
    sd=abs(hash(n))%99 if 0 else ord(n[0])+len(n)
    c=c*(1+derau(w,h,170,sd,4)[...,None]*.30)*(1+guratan(w,h,sd+1,6500)[...,None]*(.014 if n in('awan','langit') else .04));kb={'gunung':.30,'sd':.13,'pagar':.05,'awan':.04}.get(n,0);c=c*(1-kb)+np.float32([.93,.90,.80])*kb;c=np.clip(c,0,1)
    cv2.imwrite(f'A/{n}.png',(np.dstack([c,a])*255+.5).astype(np.uint8))
    if n in('pohon','depan','pagar'):
        hsv=cv2.cvtColor(c.astype(np.float32),cv2.COLOR_BGR2HSV);hijau=((hsv[...,0]>60)&(hsv[...,0]<175)&(hsv[...,1]>.25)).astype(np.float32);yy=np.linspace(0,1,h)[:,None]
        if n=='depan':g=np.clip(1.25-(yy-.78)/.22,0,1)*np.ones((1,w))
        else:g=cv2.GaussianBlur(hijau,(0,0),9)
        if n=='pohon':g=g*(yy<.5)*1.0
        cv2.imwrite(f'A/{n}-ayun.png',(np.clip(g,0,1)*255).astype(np.uint8))
json.dump({"durasi":8,"geser":30,"dekat":.035,"horizon":1010,"jangkar_y":.5,"S":1.5,
 "sinar":{"garis":[[330,120,.16],[560,70,.13],[700,150,.17],[930,60,.12]],"miring":-420,"bawah":1500},
 "lapisan":[{"file":"langit.png","jenis":"gambar","par":.05},{"file":"awan.png","jenis":"gambar","par":.10,"hanyut":5,"tepi":"kosong"},{"file":"gunung.png","jenis":"gambar","par":.18,"tepi":"kosong"},
 {"file":"tanah.png","jenis":"tanah","par":.30,"par2":1.25,"tepi":"kosong"},{"file":"sd.png","jenis":"gambar","par":.36,"tepi":"kosong"},{"file":"pagar.png","jenis":"gambar","par":.52,"goyang":"pagar-ayun.png","ayun":2.4,"tepi":"kosong"},
 {"file":"pohon.png","jenis":"gambar","par":.62,"goyang":"pohon-ayun.png","ayun":3.2,"tepi":"kosong"},
 {"file":"langit.png","jenis":"grup","par":1.0,"bayang":[[375,1612,325,34,.62],[930,1606,112,15,.62]],"uap":[232,1010]},
 {"file":"depan.png","jenis":"gambar","par":1.75,"goyang":"depan-ayun.png","ayun":9,"naik":150,"kabur":1.1,"tepi":"kosong"}]},open('A/adegan.json','w'),indent=1)
