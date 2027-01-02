"""python siapkan.py <tempat> [spp] [skala] [grup,...]   bangun tempat, panggang cahaya sekali, simpan set siap render di jadi/<tempat>/ (tekstur .jpg + set.blend). spp 56 skala .75 = mutu akhir, 12 dan .4 = coba.
python siapkan.py <tempat> intip x y z tx ty F hz keluar.png [persen]   pratinjau langsung tanpa panggang"""
import sys,os,json,time;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import cv2;from alat3d import *;import tempat3d;from kamera import kamera
def bangun(nama):
    global SET
    reset();SET=getattr(tempat3d,nama)();L=[tuple(x) for x in LAMPU]
    for k in list(G):
        if k!='awan':gabung(k)
    if 'awan' in G:lebur('awan',.6,5)
    s=bpy.context.scene;s['info']=json.dumps(dict(cahaya=SET['cahaya'],lampu=L,jangkar=SET['jangkar']));return s
def isi(T,m,n=6):
    m=m.astype(np.float32);A=T*m[...,None];W=m.copy();k=3
    for _ in range(n):a=cv2.blur(A,(k,k));w=cv2.blur(W,(k,k));b=W<1e-3;q=b&(w>1e-4);T[q]=(a/np.maximum(w,1e-6)[...,None])[q];A=np.where(b[...,None],a,A);W=np.where(b,w,W);A=np.where(q[...,None],T,A);W=np.where(q,1,W);k=min(k+4,31)
    return T
def kartun(L,n=7,kuat=.62,terang=1.0):
    l=np.maximum(L@np.float32([.30,.52,.18]),1e-4);p=(l*terang)**(1/2.2);x=p*n;f=x-np.floor(x);f=np.clip((f-.30)/.40,0,1);q=(np.floor(x)+f*f*(3-2*f))/n;h=p*(1-kuat)+q*kuat;h=np.where(h>.92,.92+(h-.92)*.45,h);return L*((np.maximum(h,0)**2.2)/l)[...,None]
TG={'awan':1.0,'rumah':1.12,'daun':1.25,'tanah':1.05,'jauh':1.05,'wajan':1.25};UK={'rumah':4096,'tanah':4096,'jauh':2048,'depan':2048,'daun':3072,'awan':1024,'wajan':2048};SP={'awan':.5,'daun':.5,'jauh':.5}
def sisakan(ob,KAM,daun):
    me=ob.data;n=len(me.polygons);c=np.empty(n*3,np.float32);me.polygons.foreach_get('center',c);c=c.reshape(-1,3);q=np.empty(n*3,np.float32);me.polygons.foreach_get('normal',q);q=q.reshape(-1,3);lihat=np.zeros(n,bool)
    for k in KAM:d=c-np.float32(k);lihat|=(d[:,1]>.5)&(((d*q).sum(1)<.02*np.linalg.norm(d,axis=1))|daun)
    lain=ob.copy();lain.data=me.copy()
    for o,buang in((ob,~lihat),(lain,lihat)):bm=bmesh.new();bm.from_mesh(o.data);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[f for f in bm.faces if buang[f.index]],context='FACES');bm.to_mesh(o.data);bm.free()
    bpy.context.scene.collection.objects.link(lain);return lain
def tekstur(z,g,cy,f):
    C=z['cahaya'];A=z['warna'];mc=C[...,3]>.5;ma=A[...,3]>.5;sg=1.2 if g in('tanah','jauh') else 2.0;M1=cv2.GaussianBlur(mc.astype(np.float32),(0,0),sg)[...,None];C=np.where(mc[...,None],cv2.GaussianBlur(C[...,:3]*mc[...,None],(0,0),sg)/np.maximum(M1,1e-4),0).astype(np.float32);C=isi(C,mc);A=isi(A[...,:3].copy(),ma)
    l=np.log(np.maximum(C,0)+.01).astype(np.float32);l=cv2.bilateralFilter(l,11,.4,4);l=cv2.bilateralFilter(l,7,.2,3);C=np.maximum(cv2.resize(np.exp(l)-.01,A.shape[1::-1],interpolation=cv2.INTER_CUBIC),np.float32(cy['daun'] if g=='daun' else cy['lantai_awan'] if g=='awan' else cy['dasar']))
    T_=np.clip(A*kartun(C,terang=TG.get(g,1.12),**({'kuat':.35,'n':9} if g=='awan' else {})),0,4);e=np.where(T_<=.0031308,T_*12.92,1.055*np.maximum(T_,1e-6)**(1/2.4)-.055);cv2.imwrite(f,(np.clip(e,0,1)[::-1,:,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
def langit(f,jenis):
    Ht,W=1680,2400;yy,xx=np.mgrid[0:Ht,0:W].astype(np.float32);v=yy/Ht;K={'malam':[(0,'#1d2a66'),(.35,'#34479a'),(.62,'#5a64b8'),(.82,'#8b7cc4'),(1,'#c493b8')],'siang':[(0,'#4aa3dc'),(.45,'#84c8ec'),(.75,'#c2e5f2'),(1,'#f6efdc')]}[jenis];I=np.zeros((Ht,W,3),np.float32)
    for c in range(3):I[...,c]=np.interp(v,[k[0] for k in K],[int(k[1][1+2*c:3+2*c],16)/255 for k in K])
    r=np.random.RandomState(3);ns=sum(cv2.resize(r.rand(int(6*2**i)+2,int(3*2**i)+2).astype(np.float32),(W,Ht),interpolation=cv2.INTER_CUBIC)*.5**i for i in range(4));ns-=ns.mean();I*=1+ns[...,None]*(.10 if jenis=='malam' else .05)
    if jenis=='malam':
        mx,my=(150-45)*8,(190-113)*8;dd=np.hypot(xx-mx,yy-my);I+=np.float32([.62,.60,.50])*(np.exp(-(dd/95)**1.3)*.55+np.exp(-dd/300)*.22)[...,None];b=np.zeros((Ht,W),np.float32)
        for i in range(430):x,y=r.rand()*W,r.rand()**1.3*Ht*.72;cv2.circle(b,(int(x*16),int(y*16)),int(r.uniform(.8,2.1)*16),float(r.uniform(.45,1)),-1,cv2.LINE_AA,4)
        I+=(b*(dd>90))[...,None]*np.float32([1,.97,.85])*.8;md=np.clip((52-dd)*1.2,0,1)[...,None];M_=np.float32([1,.96,.80])*(1-.05*np.clip(ns*3,-1,1))[...,None]
        for a,b,c in((-16,-10,11),(14,12,15),(-6,22,7),(22,-16,7)):M_*=(1-.10*np.clip((c-np.hypot(xx-mx-a,yy-my-b))*.8,0,1))[...,None]
        I=I*(1-md)+M_*md
    cv2.imwrite(f,np.clip(I[...,::-1]*255,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94])
def bgambar(nama,f):
    m=bpy.data.materials.new(nama);m.use_nodes=True;N=m.node_tree;n=N.nodes;n.clear();t=n.new('ShaderNodeTexImage');t.name='GB';t.image=bpy.data.images.load(f);t.extension='EXTEND';e=n.new('ShaderNodeEmission');e.name='E';u=n.new('ShaderNodeOutputMaterial');N.links.new(t.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],u.inputs[0]);return m
def papan_langit(f):
    me=bpy.data.meshes.new('langit');me.from_pydata([(-150,280,-20),(150,280,-20),(150,280,190),(-150,280,190)],[],[(0,1,2,3)]);me.uv_layers.new();[setattr(me.uv_layers[0].data[i],'uv',u) for i,u in enumerate([(0,0),(1,0),(1,1),(0,1)])];q=bpy.data.objects.new('langit',me);me.materials.append(bgambar('T_langit',f));bpy.context.scene.collection.objects.link(q);q.visible_diffuse=q.visible_shadow=False
def siapkan(nama,spp=56,sk=.75,pil=None):
    o=f'{H}/jadi/{nama}';tmp=os.environ.get('KERJA','/tmp/kerja')+f'/panggang-{nama}';os.makedirs(o,exist_ok=True);os.makedirs(tmp,exist_ok=True);s=bangun(nama);cy=SET['cahaya'];grup=[g for g in G if g not in('nyala',)];KAM=SET['kam'];lain=[]
    for g in grup:
        a=time.time();ob=G[g][0]
        if g in('tanah','jauh'):ob.data.uv_layers.new(name='L');[setattr(ob.data.uv_layers[0].data[i],'uv',u) for i,u in enumerate([(0,0),(1,0),(1,1),(0,1)])]
        else:lain.append(sisakan(ob,KAM,g=='daun'));bukauv(ob)
        if pil and g not in pil:continue
        uk=int({**UK,**SET['uk']}.get(g,2048)*sk);z=panggang(ob,uk,max(4,int(spp*SP.get(g,1))),f'{tmp}/{g}.npz');tekstur(z,g,cy,f'{o}/{g}.jpg');print('PANGGANG',g,uk,'%.0f detik'%(time.time()-a),flush=True)
    for q in list(bpy.data.objects):
        if q.type=='LIGHT' or q in lain:bpy.data.objects.remove(q)
    for g in grup:
        q=G[g][0];q.data.materials.clear();m=bgambar('T_'+g,f'{o}/{g}.jpg');q.data.materials.append(m);q.data.polygons.foreach_set('material_index',np.zeros(len(q.data.polygons),np.int32))
        if g in('rumah','daun','jauh','awan'):
            N=m.node_tree;n=N.nodes;c=n.new('ShaderNodeCameraData');r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=38;r.inputs[2].default_value=150;r.inputs[4].default_value=.34;N.links.new(c.outputs['View Distance'],r.inputs[0]);x=n.new('ShaderNodeMix');x.data_type='RGBA';N.links.new(r.outputs[0],x.inputs[0]);N.links.new(n['GB'].outputs[0],x.inputs[6]);x.inputs[7].default_value=(*lin(cy['kabut']),1);N.links.new(x.outputs[2],n['E'].inputs[0])
    langit(f'{o}/langit.jpg',cy['langit']);papan_langit(f'{o}/langit.jpg');s.world.node_tree.nodes['Background'].inputs[1].default_value=0;s.cycles.max_bounces=0;s.cycles.transparent_max_bounces=40
    for m in list(bpy.data.materials):
        if m.users==0:bpy.data.materials.remove(m)
    for i in list(bpy.data.images):
        if i.users==0:bpy.data.images.remove(i)
    bpy.ops.wm.save_as_mainfile(filepath=f'{o}/set.blend',compress=True)
    for i in bpy.data.images:i.filepath='//'+os.path.basename(i.filepath)
    bpy.ops.wm.save_as_mainfile(filepath=f'{o}/set.blend',compress=True);print('SET',nama,'siap')
def intip(nama,a,f,p=50):
    s=bangun(nama);langit('/tmp/langit-intip.jpg',SET['cahaya']['langit']);papan_langit('/tmp/langit-intip.jpg');kamera(s,*a);s.render.resolution_percentage=p;s.cycles.samples=16;s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.render.filepath=f;s.render.image_settings.file_format='JPEG' if f.endswith('jpg') else 'PNG';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    A=sys.argv[1:]
    if len(A)>1 and A[1]=='intip':intip(A[0],[float(x) for x in A[2:9]],A[9],int(A[10]) if len(A)>10 else 50)
    else:siapkan(A[0],int(A[1]) if len(A)>1 else 56,float(A[2]) if len(A)>2 else .75,A[3].split(',') if len(A)>3 else None)
