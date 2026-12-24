from dasar import *
simpan('s03-gaji-bokek',isi(tempel(muat(B('kopi-anime90-bg/02-kantor')),T('kopi-anime90-tokoh/t5-kaget'),1750,540,440),[(545,915,640,1048)],6),['GAJI NAIK 1 JUTA'],['TETAP BOKEK','KENAPA?'])
simpan('s10-sayur-cepat',tempel(muat(B('kompos-anime90-bg/03-halaman')),T('koin-anime90-tokoh/t2-mikir'),1800,540,445),['SAYUR DI RUMAH'],['PANEN 30 HARI','YANG MANA?'])
simpan('s08-sanering',tempel(muat(B('gunting-anime90-bg/03-pasar')),T('gunting-anime90-tokoh/t5-mikir',tol=9),1800,540,445),['UANG 1959'],['1.000 JADI 100','KOK BISA?'])
k=np.array(Image.open('/tmp/v/h/kp6.5.png').convert('RGB'))
k=k.copy(); k[262:415,190:900]=np.array(Image.open('/tmp/v/h/kp4.0.png').convert('RGB'))[262:415,190:900]; bgr=k[:,:,::-1].copy(); m=np.zeros(k.shape[:2],'uint8'); m[1470:1560,85:1000]=255; m[135:245,40:415]=255
k2=cv2.inpaint(bgr,m,9,cv2.INPAINT_TELEA); hl=cv2.GaussianBlur(k2,(0,0),12); w=cv2.GaussianBlur(m.astype('float32')/255,(0,0),5)[...,None]
k=(k2*(1-w)+hl*w).astype('uint8')[:,:,::-1]; geser=150
at=k[geser:1600]; bw=np.array(Image.fromarray(k[1600:]).resize((1080,320+geser),Image.LANCZOS)); k=Image.fromarray(np.vstack([at,bw])); assert k.size==(1080,1920)
simpan('s15b-kompos-3d',k,['SISA DAPUR'],['DISIMPAN 3 BULAN','JADI APA?'],y0=268,yb=1632,maks=170)
g=np.array(Image.open(A+'warmindo-anime90-tokoh/t2-saji.png').convert('RGB')); r=g[260:360,290:440]; mk=np.zeros(g.shape[:2],'uint8'); mk[260:360,290:440]=((r.min(2)>200)*255).astype('uint8'); mk=cv2.dilate(mk,np.ones((7,7),'uint8'))
Image.fromarray(cv2.inpaint(g,mk,5,cv2.INPAINT_TELEA)).save('/tmp/v/art/saji.png')
simpan('s18-warmindo',tempel(muat(B('warmindo-anime90-bg/01-warung')),potong('/tmp/v/art/saji.png'),1700,540,445),['WARMINDO'],['OMZET 12 JUTA','UNTUNG BERAPA?'])
g=np.array(Image.open(A+'uang46-anime90-tokoh/t1-pegang.png').convert('RGB')).astype('float32'); r=g[430:600,600:815]
pol=np.zeros(r.shape[:2],'uint8'); cv2.fillPoly(pol,[np.array([[8,152],[110,8],[212,24],[130,105],[52,165]])],1)
sat=r.max(2)-r.min(2); kulit=(r[...,0]-r[...,2]>55); t=((pol==1)&~kulit)[...,None]
L=r.mean(2,keepdims=True); merah=np.concatenate([np.clip(L*1.12+25,0,255),L*.42,L*.40],2)
g[430:600,600:815]=np.where(t,merah,r); Image.fromarray(g.astype('uint8')).save('/tmp/v/art/merah.png')
simpan('s14-uang',tempel(muat(B('uang46-anime90-bg/01-kota')),potong('/tmp/v/art/merah.png',tol=9),1650,540,450),['UANG MERAH 1946'],['DITUDUH MATA-MATA','KENAPA?'])
N=['s03-gaji-bokek','s10-sayur-cepat','s08-sanering','s15b-kompos-3d','s18-warmindo','s14-uang']
s=Image.new('RGB',(6*366,650),'white')
for i,n in enumerate(N): s.paste(Image.open(O%n).resize((360,640),Image.LANCZOS),(i*366,4))
s.save('/tmp/v/h/L.jpg',quality=90)
