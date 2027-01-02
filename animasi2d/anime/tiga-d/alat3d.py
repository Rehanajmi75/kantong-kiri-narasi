"""Alat bersama set 3D kartun: bentuk, bahan, panggang cahaya (bake) ke tekstur, garis tepi. 1 satuan Blender = 100 satuan gambar tokoh (x kanan, y menjauh, z naik)."""
import bpy,bmesh,math,os,random
import numpy as np
from mathutils import Matrix,Vector,noise as mn
G={};GARIS={};MATS={};HURUF=os.environ.get('KERJA','/tmp/kerja')+'/baloo.ttf'
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.view_settings.view_transform='Standard';s.render.threads_mode='AUTO';return s
class di:
    """with di(x,y,putar,z): semua bentuk di dalamnya ikut pindah dan berputar (derajat)."""
    def __init__(s,x=0,y=0,putar=0,z=0,besar=1):s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(putar),4,'Z')@Matrix.Scale(besar,4)
    def __enter__(s):TM.append(TM[-1]@s.m);return TM[-1]
    def __exit__(s,*a):TM.pop()
LAMPU=[]  # lampu yang juga menerangi tokoh 2D: (x,y,z, r,g,b, jangkau, kuat)
def lampu(j,c,e,warna,r=.25,arah=None,tokoh=None):
    """j: SUN POINT AREA. Posisi lokal. tokoh=(jangkau,kuat) supaya orang 2D di dekatnya ikut terkena warnanya."""
    d=bpy.data.lights.new(j,j);d.color=lin(warna);d.energy=e
    if j=='SUN':d.angle=r
    elif j=='AREA':d.size=r
    else:d.shadow_soft_size=r
    o=bpy.data.objects.new(j,d);bpy.context.scene.collection.objects.link(o);o.location=TM[-1]@Vector(c)
    if arah:o.rotation_euler=(TM[-1].to_3x3()@Vector(arah)).to_track_quat('-Z','Y').to_euler()
    if tokoh:LAMPU.append([*o.location,*lin(warna),*tokoh])
    return o
def latar_cahaya(warna,kuat):
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=[q for q in w.node_tree.nodes if q.type=='BACKGROUND'][0];b.inputs[0].default_value=(*lin(warna),1);b.inputs[1].default_value=kuat
# ---------- bahan: warna dasar + noda besar + sapuan kuas + tepi terang; keluarannya bisa dibelokkan ke Diffuse (panggang cahaya) atau Emission (panggang warna)
def bahan(grp,warna,noda=.16,kuas=.10,tepi=.35,jenis=None,skala=1.0):
    k=(grp,warna,noda,kuas,tepi,jenis,skala)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new(f'{grp}_{warna}_{jenis}');m.use_nodes=True;N=m.node_tree;n=N.nodes;n.clear();L=N.links.new
    def nd(t,**kw):
        q=n.new(t)
        for a,b in kw.items():setattr(q,a,b)
        return q
    geo=nd('ShaderNodeNewGeometry');c=lin(warna);pos=geo.outputs['Position']
    def mixc(f,a,b,mode='MIX'):
        q=nd('ShaderNodeMix',data_type='RGBA',blend_type=mode);q.inputs[0].default_value=f if isinstance(f,float) else 0
        if not isinstance(f,float):L(f,q.inputs[0])
        for s,v in((q.inputs[6],a),(q.inputs[7],b)):
            if hasattr(v,'default_value') or hasattr(v,'links'):L(v,s)
            else:s.default_value=(*v,1)
        return q.outputs[2]
    def ramp(f,a,b):
        q=nd('ShaderNodeMapRange');L(f,q.inputs[0]);q.inputs[1].default_value=a;q.inputs[2].default_value=b;return q.outputs[0]
    def skl(sx,sy,sz):
        q=nd('ShaderNodeMapping');L(pos,q.inputs[0]);q.inputs['Scale'].default_value=(sx,sy,sz);return q.outputs[0]
    gelap=[c[0]*.62,c[1]*.60,min(1,c[2]*.78+.01)];terang=[min(1,x*1.28+.02) for x in c]
    out=c
    if jenis=='lantai':   # batu jalan kartun: petak tak beraturan, celah gelap berumput
        v=nd('ShaderNodeTexVoronoi',feature='F1');v.inputs['Scale'].default_value=.60;v.inputs['Randomness'].default_value=.85;L(skl(1,.8,1),v.inputs['Vector']);e=nd('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');e.inputs['Scale'].default_value=.60;e.inputs['Randomness'].default_value=.85
        w=nd('ShaderNodeTexNoise');w.inputs['Scale'].default_value=1.6;L(pos,w.inputs['Vector']);ad=nd('ShaderNodeVectorMath',operation='MULTIPLY_ADD');L(w.outputs['Color'],ad.inputs[0]);ad.inputs[1].default_value=(.32,.32,0);L(skl(1,.8,1),ad.inputs[2]);L(ad.outputs[0],v.inputs['Vector']);L(ad.outputs[0],e.inputs['Vector'])
        sp=nd('ShaderNodeSeparateColor');L(v.outputs['Color'],sp.inputs[0]);q=nd('ShaderNodeMapRange');L(sp.outputs[0],q.inputs[0]);q.inputs[3].default_value=.12;q.inputs[4].default_value=.88
        out=mixc(q.outputs[0],gelap,terang);f=ramp(e.outputs[0],.016,.034);out=mixc(f,[c[0]*.28,c[1]*.34,c[2]*.34],out);g2=ramp(e.outputs[0],.045,.075);hi=mixc(.35,out,terang);out=mixc(g2,hi,out)
    a=nd('ShaderNodeTexNoise');a.inputs['Scale'].default_value=.55*skala;a.inputs['Detail'].default_value=3;L(pos,a.inputs['Vector']);f=ramp(a.outputs[0],.42,.60);k1=nd('ShaderNodeMath',operation='MULTIPLY');L(f,k1.inputs[0]);k1.inputs[1].default_value=noda*2.2;out=mixc(k1.outputs[0],out,gelap)
    b=nd('ShaderNodeTexNoise');b.inputs['Scale'].default_value=2.2*skala;b.inputs['Detail'].default_value=4;b.inputs['Distortion'].default_value=.6;L(skl(1,1,.25) if jenis!='lantai' else skl(.35,1.6,1),b.inputs['Vector']);f=ramp(b.outputs[0],.52,.66);k2=nd('ShaderNodeMath',operation='MULTIPLY');L(f,k2.inputs[0]);k2.inputs[1].default_value=kuas*3;out=mixc(k2.outputs[0],out,terang)
    if jenis=='kayu':
        w=nd('ShaderNodeTexNoise');w.inputs['Scale'].default_value=3;w.inputs['Detail'].default_value=3;L(skl(.35,3,3),w.inputs['Vector']);f=ramp(w.outputs[0],.5,.62);k3=nd('ShaderNodeMath',operation='MULTIPLY');L(f,k3.inputs[0]);k3.inputs[1].default_value=.45;out=mixc(k3.outputs[0],out,gelap)
    if tepi:
        f=ramp(geo.outputs['Pointiness'],.515,.60);k4=nd('ShaderNodeMath',operation='MULTIPLY');L(f,k4.inputs[0]);k4.inputs[1].default_value=tepi;out=mixc(k4.outputs[0],out,terang)
    d=nd('ShaderNodeBsdfDiffuse',name='DIF');e=nd('ShaderNodeEmission',name='EMI');o=nd('ShaderNodeOutputMaterial',name='OUT')
    for s in(d.inputs['Color'],e.inputs['Color']):
        if isinstance(out,list):s.default_value=(*out,1)
        else:L(out,s)
    L(d.outputs[0],o.inputs[0]);t=nd('ShaderNodeTexImage',name='TGT');MATS[k]=m;return m
def nyala(nama,warna,kuat=1.0):
    k=('nyala',nama)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new(nama);m.use_nodes=True;n=m.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin(warna),1);e.inputs[1].default_value=kuat;o=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],o.inputs[0]);MATS[k]=m;return m
# ---------- bentuk
TM=[Matrix()]
def obj(nama,me,grp,mat,garis=0,halus=False,M=None):
    o=bpy.data.objects.new(nama,me);bpy.context.scene.collection.objects.link(o);o.matrix_world=TM[-1]@(M or Matrix());me.transform(o.matrix_world);o.matrix_world=Matrix()
    if o.data.materials:o.data.materials[0]=mat
    else:o.data.materials.append(mat)
    if halus:
        for p in me.polygons:p.use_smooth=True
    G.setdefault(grp,[]).append(o);o['garis']=garis;return o
def bm2(nama,bm,*a,**k):
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces) if k.pop('recalc',True) else None
    me=bpy.data.meshes.new(nama);bm.to_mesh(me);bm.free();return obj(nama,me,*a,**k)
def kotak(grp,mat,c,s,bev=.06,garis=0,M=None,rot=None,seg=2,sub=0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=s,verts=bm.verts)
    b=min(bev,min(s)*.45)
    if b>.004:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=b,segments=seg,profile=.6,affect='EDGES')
    m=Matrix.Translation(c)
    if rot:m=m@Matrix.Rotation(rot[1],4,rot[0])
    return bm2('kotak',bm,grp,mat,garis,True if seg>1 and b>.004 else False,(M or Matrix())@m)
def putar(grp,mat,prof,c=(0,0,0),seg=40,garis=0,M=None,tutup=False):
    bm=bmesh.new();R=[]
    for r,z in prof:R.append([bm.verts.new((r*math.cos(i/seg*math.tau),r*math.sin(i/seg*math.tau),z)) for i in range(seg)] if r>1e-4 else [bm.verts.new((0,0,z))])
    for a,b in zip(R,R[1:]):
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1:bm.faces.new((a[0],b[j],b[i]))
            elif len(b)==1:bm.faces.new((a[i],a[j],b[0]))
            else:bm.faces.new((a[i],a[j],b[j],b[i]))
    return bm2('putar',bm,grp,mat,garis,True,Matrix.Translation(c)@(M or Matrix()))
def tabung(grp,mat,P,r,seg=10,garis=0,M=None):
    P=[Vector(p) for p in P];bm=bmesh.new();R=[];n=len(P);rr=r if callable(r) else(lambda u:r);up=Vector((.13,.97,.21))
    for i,p in enumerate(P):
        d=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();a=d.cross(up).normalized();b=d.cross(a);k=rr(i/max(1,n-1));R.append([bm.verts.new(p+(a*math.cos(t/seg*math.tau)+b*math.sin(t/seg*math.tau))*k) for t in range(seg)])
    for a,b in zip(R,R[1:]):
        for i in range(seg):bm.faces.new((a[i],a[(i+1)%seg],b[(i+1)%seg],b[i]))
    bm.faces.new(R[0][::-1]);bm.faces.new(R[-1]);return bm2('tabung',bm,grp,mat,garis,True,M)
def bola(grp,mat,c,s,sub=3,garis=0,gel=0,fr=1.2,M=None,sd=0):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:
        k=1+gel*mn.noise(v.co*fr*1.7+Vector((sd*7.1,sd*3.3,sd)))+(gel*.5*mn.noise(v.co*fr*4+Vector((sd,0,9))) if gel else 0);v.co=Vector((v.co.x*s[0]*k,v.co.y*s[1]*k,v.co.z*s[2]*k))
    return bm2('bola',bm,grp,mat,garis,True,(M or Matrix())@Matrix.Translation(c))
def teks(grp,mat,isi,c,tinggi,tebal=.05,garis=0,M=None,lebih=0):
    f=bpy.data.fonts.load(HURUF,check_existing=True);q=bpy.data.curves.new('t','FONT');q.body=isi;q.font=f;q.size=tinggi;q.align_x='CENTER';q.align_y='CENTER';q.extrude=tebal;q.offset=lebih;q.resolution_u=6;o=bpy.data.objects.new('t',q);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    return obj('teks',me,grp,mat,garis,False,(M or Matrix())@Matrix.Translation(c)@Matrix.Rotation(math.pi/2,4,'X'))
def jala(grp,mat,V,F,garis=0,halus=True,M=None,goy=None,fas=None):
    me=bpy.data.meshes.new('jala');me.from_pydata([tuple(v) for v in V],[],F);me.update();o=obj('jala',me,grp,mat,garis,halus,M)
    if goy is not None:
        a=me.attributes.new('goy','FLOAT','POINT');a.data.foreach_set('value',np.float32(goy));a=me.attributes.new('fas','FLOAT','POINT');a.data.foreach_set('value',np.full(len(V),fas or 0,np.float32))
    return o
def genteng(grp,mat,lebar,panjang,M,kolom=.62,baris=.78,garis=0):
    """Bidang atap genteng bergelombang. Lokal: x sepanjang atap, y naik lereng, z tegak lurus lereng."""
    nx=int(lebar/kolom*6);nb=max(2,round(panjang/baris));V=[];F=[];ys=[]
    for b in range(nb):
        for q in(0,.5,.985):ys.append((b+q,q,b))
    for y,q,b in ys:
        for i in range(nx+1):
            u=i/nx*lebar/kolom;w=abs(math.sin(math.pi*u));V.append(((i/nx-.5)*lebar,y/nb*panjang,.13*w**.8+.13*(1-q)+.02*mn.noise(Vector((int(u)*3.1,b*2.3,0)))*2))
    for j in range(len(ys)-1):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    return jala(grp,mat,V,F,garis,False,M)
# ---------- tanaman
def daunpisang(grp,mats,c,arah,L,lb,naik,rnd,sobek=.35,goyk=1):
    n=16;V=[];F=[];W=[];p=Vector((0,0,0));a=naik;P=[p.copy()]
    for i in range(n):a-=(naik+.95)/n*(.5+i/n);p=p+Vector((math.cos(a),0,math.sin(a)))*L/n;P.append(p.copy())
    for i,q in enumerate(P):
        u=i/n;w=lb*math.sin(math.pi*min(1,u*.93+.07))**.55*(1 if u<.97 else .25)
        for s in(-1,-.5,0,.5,1):V.append(q+Vector((0,s*w,(-abs(s)**1.5*.42*w)+(.05 if s==0 else 0)-(rnd.random()*.12*w if abs(s)==1 else 0))));W.append(u*u*goyk*L*.05)
    for i in range(n):
        for k in range(4):
            if k in(0,3) and rnd.random()<sobek and 2<i<n-1:
                e=5*i+(0 if k==0 else 4);m=5*i+(1 if k==0 else 3);F.append((e,m,m+5) if k else(e,m,m+5));continue
            b=5*i+k;F.append((b,b+1,b+6,b+5))
    M=Matrix.Translation(c)@Matrix.Rotation(arah,4,'Z');jala(grp,rnd.choice(mats),V,F,0,True,M,W,rnd.random()*6)
    tabung(grp,mats[-1],[M@(q+Vector((0,0,.03))) for q in P[:-1]],lambda u:.085*(1-u*.8),6)
def pisang(grp,c,h,rnd,mats,batang,n=8,L=5,lb=.85):
    c=Vector(c);tabung(grp,batang,[c,c+Vector((.1,0,h*.5)),c+Vector((.05,0,h))],lambda u:.5-.22*u,12)
    for i in range(n):daunpisang(grp,mats,c+Vector((.05,0,h-.15)),i/n*math.tau+rnd.uniform(-.25,.25),L*rnd.uniform(.8,1.1),lb*rnd.uniform(.85,1.1),rnd.uniform(.75,1.35),rnd)
def kelapa(grp,c,h,rnd,mats,batang,cond=.12,n=12,L=6.2):
    c=Vector(c);P=[c+Vector((cond*h*u*u,0,h*u)) for u in np.linspace(0,1,14)];tabung(grp,batang,P,lambda u:.42-.2*u+.03*math.sin(u*80),10);t=P[-1]
    for i in range(n):
        a=i/n*math.tau+rnd.uniform(-.2,.2);na=rnd.uniform(.2,1.15);V=[];F=[];W=[];p=Vector((0,0,0));q=na;Q=[p.copy()];m=18
        for k in range(m):q-=(na+1.15)/m*(.35+1.1*k/m);p=p+Vector((math.cos(q),0,math.sin(q)))*L/m;Q.append(p.copy())
        for k in range(1,m):
            u=k/m;l=1.9*math.sin(math.pi*min(1,u*.85+.13))**.7
            for s in(-1,1):
                b=len(V);d=(Q[k+1]-Q[k]).normalized();e=Q[k]+Vector((0,s*l*.72,-l*.62))+d*l*.45;V+=[Q[k]-d*.14,Q[k]+d*.14,(Q[k]+e)/2+d*.13+Vector((0,0,.14)),e];F.append((b,b+1,b+2,b+3));W+=[u*u*.3,u*u*.3,u*u*.34,u*u*.42]
        M=Matrix.Translation(t)@Matrix.Rotation(a,4,'Z');jala(grp,rnd.choice(mats),V,F,0,False,M,W,rnd.random()*6);tabung(grp,mats[0],[M@x for x in Q],lambda u:.09*(1-u*.85),5)
    for i in range(5):bola(grp,batang,t+Vector((math.cos(i*1.3)*.45,math.sin(i*1.3)*.45,-.35)),(.33,.33,.38),2)
def semak(grp,c,r,rnd,mats,n=7):
    for i in range(n):
        a=rnd.random()*math.tau;d=rnd.random()**.6*r*.75;s=r*rnd.uniform(.38,.62);bola(grp,rnd.choice(mats),(c[0]+math.cos(a)*d,c[1]+math.sin(a)*d*.7,c[2]+s*.7+rnd.random()*r*.5),(s,s,s*.9),3,0,.38,2.2,None,rnd.randint(1,99))
def rumput(grp,c,rnd,mats,n=9,h=.55):
    V=[];F=[];W=[]
    for i in range(n):
        a=rnd.random()*math.tau;l=h*rnd.uniform(.6,1.2);x,y=c[0]+rnd.uniform(-.25,.25),c[1]+rnd.uniform(-.15,.15);d=Vector((math.cos(a),math.sin(a)*.5,0));b=len(V);p=Vector((x,y,0));k=Vector((.06,0,0));V+=[p-k,p+k,p+d*l*.18+Vector((0,0,l*.6))+k*.7,p+d*l*.18+Vector((0,0,l*.6))-k*.7,p+d*l*.55+Vector((0,0,l))];F+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)];W+=[0,0,.03,.03,.08]
    jala(grp,rnd.choice(mats),V,F,0,False,None,W,rnd.random()*6)
# ---------- gabung, garis tepi, panggang
def lebur(grp,voxel,halus=12):
    """Satukan bentuk yang saling menembus jadi satu kulit mulus (awan)."""
    o,_=gabung(grp);a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=voxel;a.use_smooth_shade=True;b=o.modifiers.new('s','SMOOTH');b.iterations=halus;b.factor=.5;m=o.data.materials[0];me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me;me.materials.clear();me.materials.append(m);me.polygons.foreach_set('material_index',np.zeros(len(me.polygons),np.int32));print('lebur',len(me.polygons))
def gabung(grp):
    L=G[grp];vl=bpy.context.view_layer
    for o in bpy.context.selected_objects:o.select_set(False)
    # garis tepi: cangkang digembungkan menurut normal, hanya sisi belakangnya yang terlihat
    H=[]
    for o in L:
        g=o.get('garis',0)
        if g:
            bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
            bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.normal_update()
            for v in bm.verts:v.co+=v.normal*g
            me=bpy.data.meshes.new('grs');bm.to_mesh(me);bm.free();H.append(me)
    for o in L:o.select_set(True)
    vl.objects.active=L[0];bpy.ops.object.join() if len(L)>1 else None;o=vl.objects.active;o.name=grp
    h=None
    if H:
        bm=bmesh.new()
        for me in H:bm.from_mesh(me)
        me=bpy.data.meshes.new(grp+'_garis');bm.to_mesh(me);bm.free();h=bpy.data.objects.new(grp+'_garis',me);bpy.context.scene.collection.objects.link(h);me.materials.append(mgaris());h.visible_diffuse=h.visible_shadow=False
        for p in me.polygons:p.material_index=0
    G[grp]=[o];GARIS[grp]=h;return o,h
def mtoon(w,tint=(1,1,1)):
    """Bahan benda bergerak: dua nada menurut arah, tanpa panggang."""
    k=('mtoon',w,tuple(tint))
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new(w);m.use_nodes=True;N=m.node_tree;n=N.nodes;n.clear();L=N.links.new;g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=(.3,-.4,.85);r=n.new('ShaderNodeMapRange');L(d.outputs['Value'],r.inputs[0]);r.inputs[1].default_value=-.05;r.inputs[2].default_value=.12;x=n.new('ShaderNodeMix');x.data_type='RGBA';L(r.outputs[0],x.inputs[0]);c=[a*b for a,b in zip(lin(w),tint)];x.inputs[6].default_value=(c[0]*.5,c[1]*.42,c[2]*.5,1);x.inputs[7].default_value=(*c,1);e=n.new('ShaderNodeEmission');L(x.outputs[2],e.inputs[0]);u=n.new('ShaderNodeOutputMaterial');L(e.outputs[0],u.inputs[0]);MATS[k]=m;return m
def mgaris(w='#2a1626'):
    k=('garis',w)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('garis');m.use_nodes=True;N=m.node_tree;n=N.nodes;n.clear();L=N.links.new;g=n.new('ShaderNodeNewGeometry');t=n.new('ShaderNodeBsdfTransparent');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin(w),1);x=n.new('ShaderNodeMixShader');o=n.new('ShaderNodeOutputMaterial');L(g.outputs['Backfacing'],x.inputs[0]);L(t.outputs[0],x.inputs[1]);L(e.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0]);MATS[k]=m;return m
def bukauv(o,margin=.0025):
    vl=bpy.context.view_layer
    for q in bpy.context.selected_objects:q.select_set(False)
    o.select_set(True);vl.objects.active=o
    while o.data.uv_layers:o.data.uv_layers.remove(o.data.uv_layers[0])
    o.data.uv_layers.new(name='L');bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=margin,area_weight=0,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
def panggang(o,uk,spp,simpan):
    """Panggang cahaya (irradiansi) dan warna ke dua gambar float. Kembali: (cahaya, warna, topeng)"""
    s=bpy.context.scene;s.cycles.samples=spp;s.cycles.use_denoising=False;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=3
    for q in bpy.context.selected_objects:q.select_set(False)
    o.select_set(True);bpy.context.view_layer.objects.active=o;H={}
    for apa in('cahaya','warna'):
        U=uk//2 if apa=='cahaya' else uk;im=bpy.data.images.new(f'{o.name}_{apa}',U,U,alpha=True,float_buffer=True);im.generated_color=(0,0,0,0)
        for sl in o.data.materials:
            N=sl.node_tree
            if 'TGT' not in N.nodes:
                t=N.nodes.new('ShaderNodeTexImage');t.name='TGT'
            t=N.nodes['TGT'];t.image=im;N.nodes.active=t
            if 'OUT' in N.nodes:N.links.new(N.nodes['DIF' if apa=='cahaya' else 'EMI'].outputs[0],N.nodes['OUT'].inputs[0])
        if apa=='cahaya':s.render.bake.use_pass_color=False;bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=0,use_clear=True)
        else:s.cycles.samples=4;bpy.ops.object.bake(type='EMIT',margin=0,use_clear=True)
        a=np.empty(U*U*4,np.float32);im.pixels.foreach_get(a);H[apa]=a.reshape(U,U,4);bpy.data.images.remove(im)
        for sl in o.data.materials:
            if 'OUT' in sl.node_tree.nodes:sl.node_tree.links.new(sl.node_tree.nodes['DIF'].outputs[0],sl.node_tree.nodes['OUT'].inputs[0])
    np.savez(simpan,cahaya=H['cahaya'].astype(np.float16),warna=H['warna'].astype(np.float16));return H
