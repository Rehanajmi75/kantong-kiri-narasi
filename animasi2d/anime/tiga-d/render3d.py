"""python render3d.py <vid> info | python render3d.py <vid> <keluar> [persen] [spp] [frame,... | a-b]
Merender video berlatar 3D dari rakit/v<vid>.py (TIGAD, KAM, ORANG, GERAK) dan lapisan tokoh dari lapis3d.js. Tokoh 2D berdiri sebagai papan di dalam set, ikut terhalang benda di depannya."""
import sys,os,json,math,time,importlib;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../rakit'];K_=os.environ.get('KERJA','/tmp/kerja');v=sys.argv[1];C=importlib.import_module('v'+v);O=f'{K_}/v{v}';J=json.load(open(O+'/video.json'));M=J['mulai'];KV=[700,960,350,900]
if sys.argv[2]=='info':json.dump(dict(kam=C.KAM,dur=[b-a for a,b in zip(M,M[1:])],kanvas=KV,rim=getattr(C,'RIM',None)),open(O+'/tigad.json','w'));assert len(C.KAM)==len(M)-1==len(C.ORANG),('jumlah KAM, ORANG, ADEGAN berbeda',len(C.KAM),len(C.ORANG),len(M)-1);sys.exit()
from alat3d import *;from kamera import kamera;import gerak3d
o=sys.argv[2];p=int(sys.argv[3]) if len(sys.argv)>3 else 100;spp=int(sys.argv[4]) if len(sys.argv)>4 else 12;a=sys.argv[5] if len(sys.argv)>5 else f"0-{round(J['T']*60)}";F=list(range(*map(int,a.split('-')))) if '-' in a else [int(x) for x in a.split(',')]
os.makedirs(o,exist_ok=True);bpy.ops.wm.open_mainfile(filepath=f'{H}/jadi/{C.TIGAD}/set.blend');MATS.clear();s=bpy.context.scene;s.render.resolution_percentage=p;s.cycles.samples=spp;s.cycles.use_denoising=False;s.cycles.use_adaptive_sampling=False;s.cycles.filter_width=1.3;s.render.use_persistent_data=True;s.cycles.seed=3;s.render.image_settings.file_format='PNG';s.render.image_settings.compression=5
I=json.loads(s['info']);CY=I['cahaya'];UR=max(1e-9,1)
def halus(u):u=min(1,max(0,u));return u*.35+.65*u*u*(3-2*u)
def papan(nama):
    w,h,cx,cy=[q/100 for q in KV];me=bpy.data.meshes.new(nama);me.from_pydata([(-cx,0,cy-h),(w-cx,0,cy-h),(w-cx,0,cy),(-cx,0,cy)],[],[(0,1,2,3)]);me.uv_layers.new();[setattr(me.uv_layers[0].data[i],'uv',u) for i,u in enumerate([(0,0),(1,0),(1,1),(0,1)])]
    m=bpy.data.materials.new(nama);m.use_nodes=True;N=m.node_tree;n=N.nodes;n.clear();L=N.links.new;t=n.new('ShaderNodeTexImage');t.extension='CLIP';e=n.new('ShaderNodeEmission');r=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');u=n.new('ShaderNodeOutputMaterial');L(t.outputs[1],x.inputs[0]);L(r.outputs[0],x.inputs[1]);L(e.outputs[0],x.inputs[2]);L(x.outputs[0],u.inputs[0]);me.materials.append(m);geo=n.new('ShaderNodeNewGeometry')
    def vm(op,a,b=None,sc=None):
        q=n.new('ShaderNodeVectorMath');q.operation=op;L(a,q.inputs[0]) if hasattr(a,'links') else setattr(q.inputs[0],'default_value',a)
        if b is not None:L(b,q.inputs[1]) if hasattr(b,'links') else setattr(q.inputs[1],'default_value',b)
        if sc is not None:L(sc,q.inputs['Scale'])
        return q
    def mt(op,a,b):
        q=n.new('ShaderNodeMath');q.operation=op
        for i,z in enumerate((a,b)):L(z,q.inputs[i]) if hasattr(z,'links') else setattr(q.inputs[i],'default_value',z)
        return q.outputs[0]
    S=vm('ADD',tuple(CY['sekitar']),(0,0,0)).outputs[0] # cahaya sekitar + tiap lampu menurut jarak; kaki sedikit lebih redup
    for l in I['lampu']:d=vm('DISTANCE',geo.outputs['Position'],tuple(l[:3])).outputs['Value'];k=mt('DIVIDE',l[7],mt('ADD',mt('POWER',mt('DIVIDE',d,l[6]),2),1));S=vm('ADD',S,vm('SCALE',tuple(l[3:6]),None,k).outputs[0]).outputs[0]
    sp=n.new('ShaderNodeSeparateXYZ');L(geo.outputs['Position'],sp.inputs[0]);z=n.new('ShaderNodeMapRange');L(sp.outputs[2],z.inputs[0]);z.inputs[2].default_value=3.2;z.inputs[3].default_value=.72 if CY['nama']=='malam' else .9;L(vm('MULTIPLY',t.outputs[0],vm('SCALE',S,None,z.outputs[0]).outputs[0]).outputs[0],e.inputs[0]);q=bpy.data.objects.new(nama,me);s.collection.objects.link(q);return q,t
def bayangan():
    me=bpy.data.meshes.new('byg');me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]);m=bpy.data.materials.get('byg') or bpy.data.materials.new('byg')
    if 'ok' not in m:
        m.use_nodes=True;N=m.node_tree;n=N.nodes;n.clear();L=N.links.new;c=n.new('ShaderNodeTexCoord');l=n.new('ShaderNodeVectorMath');l.operation='LENGTH';L(c.outputs['Object'],l.inputs[0]);r=n.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHERSTEP';L(l.outputs['Value'],r.inputs[0]);r.inputs[1].default_value=.25;r.inputs[2].default_value=1;r.inputs[3].default_value=.62;r.inputs[4].default_value=0;t=n.new('ShaderNodeBsdfTransparent');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*[x*.35 for x in CY['bayang']],1);x=n.new('ShaderNodeMixShader');u=n.new('ShaderNodeOutputMaterial');L(r.outputs[0],x.inputs[0]);L(t.outputs[0],x.inputs[1]);L(e.outputs[0],x.inputs[2]);L(x.outputs[0],u.inputs[0]);m['ok']=1
    me.materials.append(m);q=bpy.data.objects.new('byg',me);s.collection.objects.link(q);return q
JM=max(len(q) for q in C.ORANG);PP=[(*papan(f'orang{i}'),bayangan(),bayangan()) for i in range(JM)];TN=tuple(CY['sekitar']);GR={}
def gerak(n,pos,kx):
    A=set()
    for i,q in enumerate(C.GERAK[n]):
        k=json.dumps(q)
        if k not in GR:
            if q[0]=='masak':
                oi=q[1] if len(q)>1 else None;g=gerak3d.Masak(I['jangkar']['wajan'],(lambda t:GR[k].tangan_(t)) if oi else None,lempar=bool(oi));g.siapa=oi;GR[k]=g
            else:GR[k]=gerak3d.Unggas(*q,tint=tuple(x*1.15 for x in TN))
        A.add(k)
    return A
def semua(g):
    for q in g.__dict__.values():
        if isinstance(q,tuple):yield from(x for x in q if isinstance(x,bpy.types.Object))
        elif isinstance(q,list):
            for z in q:yield from(x for x in z[0] if x)
D=bpy.data.objects.get('daun');
if D:me=D.data;nv=len(me.vertices);V0=np.empty(nv*3,np.float32);me.vertices.foreach_get('co',V0);V0=V0.reshape(-1,3);gy=np.zeros(nv,np.float32);fs=np.zeros(nv,np.float32);me.attributes['goy'].data.foreach_get('value',gy);me.attributes['fas'].data.foreach_get('value',fs)
for f in F:
    t0=time.time();t=f/60;n=max(i for i in range(len(M)-1) if t>=M[i]-1e-9);tl=t-M[n];a,b=C.KAM[n];u=halus(tl/(M[n+1]-M[n]));k=[x+(y-x)*u for x,y in zip(a,b)];kamera(s,*k);OR=list(C.ORANG[n].items())
    for i,(q,tx,b1,b2) in enumerate(PP):
        for z in(q,b1,b2):z.hide_render=i>=len(OR)
        if i<len(OR):
            nm,(x,y)=OR[i];q.location=(x,y,0);q.rotation_euler=(0,0,math.atan2(k[0]-x,-(k[1]-y)));im=tx.image;tx.image=bpy.data.images.load(f'{O}/gp3/{f:05d}_{nm}.png')
            if im:bpy.data.images.remove(im)
            b1.location=(x,y-.05,.02);b1.scale=(1.05,.55,1);ax,ay=CY['arah'];b2.location=(x+ax*1.3,y+ay*1.3,.015);b2.rotation_euler=(0,0,math.atan2(ay,ax));b2.scale=(2.1,.75,1)
    AK=gerak(n,OR,k)
    for kk,g in GR.items():
        for z in semua(g):z.hide_render=kk not in AK
    for kk in AK:
        g=GR[kk]
        if getattr(g,'siapa',None):
            x,y=C.ORANG[n][g.siapa];Mx=Matrix.Translation((x,y,0))@Matrix.Rotation(math.atan2(k[0]-x,-(k[1]-y)),4,'Z');g.tangan_=lambda t,Mx=Mx:Mx@Vector(gerak3d.genggam(t))
        g.langkah(tl)
    if D:V=V0.copy();d=gy*(np.sin(t*1.5+fs)+.45*np.sin(t*2.7+fs*1.7));V[:,2]+=d;V[:,0]+=d*.55;me.vertices.foreach_set('co',V.ravel());me.update()
    s.render.filepath=f'{o}/{f:05d}.png';bpy.ops.render.render(write_still=True);print('FRAME',f,'%.1f'%(time.time()-t0),flush=True)
