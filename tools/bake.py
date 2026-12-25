import sys,os,json,time,gzip,struct;sys.path.insert(0,'/root/w/train/tools')
import bpy,numpy as np
from build import *
Q=float(os.environ.get('Q','1'));ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
OUT=os.environ.get('OUTD','/root/w/train/out/');MATS=json.load(open(OUT+'mats.json'));NOB=os.environ.get('NOBAKE')
LMS=dict(hall=3072,mail=1536,clock=1024,shed=2048,tower=1024,round=2048,end=512)
LMF=dict(LMS);LQ=float(os.environ.get('LQ','1'));LMS={k:int(v*LQ) for k,v in LMS.items()};SMP=max(4,int(64*Q))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SMP;sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=4;sc.cycles.use_adaptive_sampling=False;sc.cycles.sample_clamp_indirect=10;sc.render.threads_mode='AUTO'
build_all()
bm={}
def mat(n):
    if n not in bm:
        m=bpy.data.materials.new(n);m.use_nodes=True;b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0];a=MATS.get(n,{'alb':(.5,.5,.5)})['alb'];mt=MATS.get(n,{}).get('m',0)
        b.inputs['Base Color'].default_value=(*[min(.85,x*(.8 if mt else 1)) for x in a],1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0
        t=m.node_tree.nodes.new('ShaderNodeTexImage');m.node_tree.nodes.active=t;bm[n]=m
    return bm[n]
def mk(name,parts,off=(0,0,0),lit=True):
    V=[];F=[];U=[];MI=[];ms=list(parts)
    for i,m in enumerate(ms):
        p=parts[m];b=len(V);V+=[(v[0]+off[0],-(v[2]+off[2]),v[1]+off[1]) for v in p.v];F+=[tuple(b+j for j in f) for f in p.f];MI+=[i]*len(p.f)
        for u in p.uv:U+=u
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F)
    uv=me.uv_layers.new(name='UV0');uv.data.foreach_set('uv',np.array(U,np.float32).ravel())
    for m in ms: me.materials.append(mat(m))
    me.polygons.foreach_set('material_index',MI);me.shade_smooth();me.set_sharp_from_angle(angle=math.radians(50));me.update()
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o)
    md=o.modifiers.new('w','WEIGHTED_NORMAL');md.keep_sharp=True;dg=bpy.context.evaluated_depsgraph_get();m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=m2
    return o
objs={};gl={}
zones=['hall','mail','clock','shed','tower','round','end']
for z in zones:
    for k in('lm','vx'):
        P={m:p for (zz,kk,m),p in W.g.items() if zz==z and kk==k}
        if P: objs[z,k]=mk(f'{z}_{k}',P)
    P={m:p for (zz,kk,m),p in W.g.items() if zz==z and kk=='gl'}
    if P: gl[z]=mk(f'{z}_gl',P);gl[z].hide_render=True
print('mesh',len(objs));t0=time.time()
def sel(o):
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True);bpy.context.view_layer.objects.active=o
CACHE='/root/w/train/out/uv/';os.makedirs(CACHE,exist_ok=True)
for (z,k),o in objs.items():
    if k=='lm':
        me=o.data;l=me.uv_layers.new(name='LM');me.uv_layers.active=l;S=LMS[z]
        import hashlib
        co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);h=hashlib.md5(co.tobytes()).hexdigest()[:12];fn=CACHE+z+h+'.npy'
        if os.path.exists(fn): l.data.foreach_set('uv',np.load(fn).ravel())
        else:
            sel(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=0,area_weight=0);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=3/LMF[z],margin_method='FRACTION',rotate=True,shape_method='CONCAVE');bpy.ops.object.mode_set(mode='OBJECT')
            u=np.zeros(len(me.loops)*2,np.float32);me.uv_layers['LM'].data.foreach_get('uv',u);np.save(fn,u)
        u=np.zeros(len(me.loops)*2,np.float32);me.uv_layers['LM'].data.foreach_get('uv',u);u=u.reshape(-1,2)
        lt=np.zeros(len(me.polygons),int);tot=0;auv=0
        for p in me.polygons:
            tot+=p.area;q=u[p.loop_start:p.loop_start+p.loop_total];auv+=abs(np.dot(q[:,0],np.roll(q[:,1],1))-np.dot(q[:,1],np.roll(q[:,0],1)))/2
        print(z,'area',round(tot),'uv fill',round(auv,2),'texel/m',round(LMF[z]*math.sqrt(auv/tot),1),round(time.time()-t0));sys.stdout.flush()
# 빛 격자(움직이는 물건용)
GRID=dict(hall=((-22.5,22.5,4.5),(1.2,24.8,3.93),(.5,1.7,4,6.3,10)),mail=((-53,-25.7,3.9),(1.1,24.9,3.4),(.5,1.7,4.5)),clock=((-8.2,8.2,2.73),(27.2,39.2,2.4),(5.5,6.7,9)),shed=((-49,49,4.9),(-40,-1.6,3.2),(.3,1.6,4,7.6)),tower=((-48.3,-36.2,2.42),(-32.2,-22.8,2.35),(5.8,6.9)),round=((-14.5,30.5,3.75),(-90,-45,3.75),(.5,1.7,4.5)),end=((-20,20,4),(397.4,403,2.8),(.5,1.7,3)))
pr={}
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
for z,(gx,gz,ys) in GRID.items():
    xs=np.linspace(gx[0],gx[1],round((gx[1]-gx[0])/gx[2])+1);zs=np.linspace(gz[0],gz[1],round((gz[1]-gz[0])/gz[2])+1);p=Part()
    for y in ys:
        for zz in zs:
            for x in xs:
                b=len(p.v)
                for d in D:
                    c=Vector((x,y,zz))+Vector(d)*.03;a=Vector(d).orthogonal().normalized();e=Vector(d).cross(a);p.v+=[tuple(c+a*.01),tuple(c-a*.005+e*.0087),tuple(c-a*.005-e*.0087)]
                for i in range(6): p.f.append((b+i*3,b+i*3+1,b+i*3+2));p.uv.append([(0,0)]*3)
    pr[z]=(mk('probe_'+z,{'stone':p}),[len(xs),len(ys),len(zs)],[float(xs[0]),float(zs[0]),float(xs[-1]),float(zs[-1])],list(ys))
# 조명
def L(l):
    d=l['p'];p=(d[0],-d[2],d[1])
    if l['typ']=='sun':
        x=bpy.data.lights.new('sun','SUN');x.energy=l['power'];x.angle=l['size'];v=Vector(l['dir']);v=Vector((v.x,-v.z,v.y));o=bpy.data.objects.new('sun',x);o.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
    else:
        x=bpy.data.lights.new('l','SPOT' if l['typ']=='spot' else 'POINT');x.energy=l['power'];x.shadow_soft_size=l['size']
        if l['typ']=='spot': x.spot_size=l.get('ang',2.6);x.spot_blend=.5
        o=bpy.data.objects.new('l',x);o.location=p
    x.color=l['color'];sc.collection.objects.link(o);return o
Ls=[(l,L(l)) for l in W.lights]
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.35,.5,1,1)
def setp(p):
    for l,o in Ls:
        if l['typ']=='sun': o.hide_render=(p=='hlamp');o.data.energy=2.2 if p=='moon' else 1.3
        elif p=='moon': o.hide_render=l['pas']!='moon'
        elif p=='hlamp': o.hide_render=l['zone']!='hall' or l['pas']=='moon'
        else: o.hide_render=l['pas']=='moon'
    bg.inputs[1].default_value={'moon':.10,'hlamp':0,'rest':.06}[p]
def den(img):
    import pyoidn
    H,Wd,_=img.shape;a=np.ascontiguousarray(img.astype(np.float32));d=pyoidn.Device();d.commit()
    f=pyoidn.Filter(d,'RTLightmap');out=np.zeros_like(a)
    return a
def bake(o,typ='DIFFUSE',img=None):
    sel(o);b=sc.render.bake;b.margin=4;b.margin_type='EXTEND';b.use_selected_to_active=False
    kw=dict(type=typ)
    if typ=='DIFFUSE': kw['pass_filter']={'DIRECT','INDIRECT'}
    if img is not None:
        for s in o.data.materials:
            n=s.node_tree.nodes.active;n.image=img
        b.target='IMAGE_TEXTURES'
    else: b.target='VERTEX_COLORS'
    bpy.ops.object.bake(**kw)
R_={}
def vbake(o,name,typ='DIFFUSE'):
    a=o.data.color_attributes.new(name,'FLOAT_COLOR','CORNER');o.data.color_attributes.active_color=a
    if not NOB: bake(o,typ)
    c=np.zeros(len(o.data.loops)*4,np.float32);o.data.color_attributes[name].data.foreach_get('color',c);c=c.reshape(-1,4)[:,:3].copy()
    if NOB:c[:]=.25
    o.data.color_attributes.remove(o.data.color_attributes[name]);return c
def do(p,zs):
    setp(p)
    for z in zs:
        if ONLY and z not in ONLY: continue
        t=time.time()
        if (z,'lm') in objs:
            S=LMS[z];img=bpy.data.images.new(z+p,S,S,float_buffer=True,alpha=False);img.colorspace_settings.name='Non-Color'
            objs[z,'lm'].data.uv_layers.active=objs[z,'lm'].data.uv_layers['LM']
            if not NOB: bake(objs[z,'lm'],img=img)
            a=np.zeros(S*S*4,np.float32);img.pixels.foreach_get(a);np.save(f'{OUT}raw_{z}_{p}.npy',a.reshape(S,S,4)[::-1,:,:3]);bpy.data.images.remove(img)
        if (z,'vx') in objs: sc.cycles.samples=SMP*2;np.save(f'{OUT}vx_{z}_{p}.npy',vbake(objs[z,'vx'],'c'))
        sc.cycles.samples=SMP*3;np.save(f'{OUT}pr_{z}_{p}.npy',vbake(pr[z][0],'c').reshape(-1,3,3).mean(1).reshape(-1,6,3));sc.cycles.samples=SMP
        print('baked',z,p,round(time.time()-t),'s');sys.stdout.flush()
if os.environ.get('BAKE','1')=='1':
    do('moon',['hall']);do('hlamp',['hall']);do('rest',[z for z in zones if z!='hall'])
# ── 움직이는 물건: 가림(AO)만
dynO={};
for i,(n,d) in enumerate(W.dyn.items()): dynO[n]=mk('d_'+n,d['parts'])
hid=[o for o in sc.objects if o.type=='MESH']
if os.environ.get('DYNAO','1')=='1':
    for o in hid:o.hide_render=True
    sc.cycles.samples=48;w.light_settings.distance=1.2;ao={}
    for n,o in dynO.items(): o.hide_render=False;ao[n]=vbake(o,'a','AO')[:,0];o.hide_render=True
    np.savez(OUT+'dynao.npz',**ao)
ao=np.load(OUT+'dynao.npz') if os.path.exists(OUT+'dynao.npz') else {}
# ── 내보내기
bl=bytearray();idx=[]
def put(a):
    while len(bl)%4: bl.append(0)
    o=len(bl);bl.extend(a.tobytes());return o
def export(o,info,col=None,lm=False):
    me=o.data;me.calc_loop_triangles();nl=len(me.loops);co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[:,[0,2,1]]*np.array([1,1,-1],np.float32)
    vi=np.zeros(nl,np.int32);me.loops.foreach_get('vertex_index',vi);no=np.zeros(nl*3,np.float32);me.corner_normals.foreach_get('vector',no);no=no.reshape(-1,3)[:,[0,2,1]]*np.array([1,1,-1],np.float32)
    uv=np.zeros(nl*2,np.float32);me.uv_layers['UV0'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
    if lm: u2=np.zeros(nl*2,np.float32);me.uv_layers['LM'].data.foreach_get('uv',u2);u2=u2.reshape(-1,2)
    nt=len(me.loop_triangles);tr=np.zeros(nt*3,np.int32);me.loop_triangles.foreach_get('loops',tr);tr=tr.reshape(-1,3);mi=np.zeros(nt,np.int32);me.loop_triangles.foreach_get('material_index',mi)
    for k,m in enumerate(me.materials):
        t=tr[mi==k]
        if not len(t): continue
        s=MATS.get(m.name,{}).get('s',1);l=np.unique(t);P=co[vi[l]];N=no[l];U=uv[l]/s;U=U-np.floor(U.min(0))
        lo,hi=P.min(0),P.max(0);ps=np.maximum(hi-lo,1e-4);p16=np.round((P-lo)/ps*65535).astype(np.uint16);us=np.maximum(U.max(0),1e-4);u16=np.round(U/us*65535).astype(np.uint16);n8=np.round(N*127).astype(np.int8)
        cols=[p16,u16,n8.view(np.uint8)]
        if lm: q=np.round(np.clip(u2[l],0,1)*65535).astype(np.uint16);cols.append(q)
        if col is not None: cs=[np.round(np.sqrt(np.clip(c[l]/6 if c.ndim==2 else np.repeat(c[l][:,None]**2,3,1),0,1))*255).astype(np.uint8) for c in col];cols+=cs
        key=np.concatenate([c.reshape(len(l),-1).astype(np.int32) for c in cols],1);_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1)
        rm=np.zeros(nl,np.int64);rm[l]=inv;T=rm[t];ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]);T=T[ok]
        # 캐시 친화 순서
        order=np.full(len(ix),-1,np.int64);f=T.ravel();uq,first=np.unique(f,return_index=True);so=uq[np.argsort(first)];order[so]=np.arange(len(so));T=order[T];ix=ix[so]
        pad=lambda a,v=0:np.concatenate([a,np.full((len(a),1),v,a.dtype)],1)
        e=dict(info,m=m.name,n=len(ix),ni=int(T.size),lo=[round(float(x),5) for x in lo],ps=[round(float(x),5) for x in ps],us=[round(float(x),5) for x in us],p=put(pad(p16[ix])),u=put(u16[ix]),nr=put(pad(n8[ix])))
        if lm:e['l']=put(q[ix])
        if col is not None:e['c']=[put(pad(c[ix],255)) for c in cs]
        T=T.astype(np.uint32 if len(ix)>65535 else np.uint16);e['iw']=T.itemsize;e['i']=put(T.ravel());idx.append(e)
ld=lambda f:np.load(OUT+f) if os.path.exists(OUT+f) else None
nt=0
for (z,k),o in objs.items():
    if k=='lm': export(o,dict(z=z,k='lm'),lm=True)
    else:
        ps=['moon','hlamp'] if z=='hall' else ['rest'];c=[ld(f'vx_{z}_{p}.npy') for p in ps];nl=len(o.data.loops);c=[x if x is not None and len(x)==nl else np.full((nl,3),.2,np.float32) for x in c];export(o,dict(z=z,k='vx'),c)
for z,o in gl.items(): export(o,dict(z=z,k='gl'))
for n,o in dynO.items():
    a=ao[n] if n in ao and len(ao[n])==len(o.data.loops) else np.ones(len(o.data.loops),np.float32);export(o,dict(z=W.dyn[n]['zone'],k='dy',d=n),[a])
probes={}
for z,(o,dim,rng,ys) in pr.items():
    e=dict(dim=dim,r=rng,ys=ys,d=[])
    for p in(['moon','hlamp'] if z=='hall' else ['rest']):
        a=ld(f'pr_{z}_{p}.npy');n=dim[0]*dim[1]*dim[2];a=a.copy() if a is not None and len(a)==n else np.full((n,6,3),.15,np.float32)
        # 벽 속 점(깜깜)은 이웃으로 채움
        g=a.reshape(dim[1],dim[2],dim[0],6,3);lum=g.mean((3,4));th=max(1e-4,np.median(lum)*.03);bad=lum<th
        for _ in range(6):
            if not bad.any():break
            s=np.zeros_like(g);c=np.zeros(bad.shape)
            for ax in range(3):
                for sh in(1,-1):
                    gg=np.roll(g,sh,ax);bb=np.roll(bad,sh,ax).copy();sl=[slice(None)]*3;sl[ax]=0 if sh==1 else -1;bb[tuple(sl)]=True;s+=gg*(~bb)[...,None,None];c+=~bb
            f=bad&(c>0);g[f]=s[f]/c[f][...,None,None];bad=bad&~f
        e['d'].append(put(np.round(np.sqrt(np.clip(g.reshape(-1,3)/6,0,1))*255).astype(np.uint8)))
    probes[z]=e
hd=json.dumps(dict(ch=idx,pr=probes,dyn={n:[round(float(x),4) for x in d['org']] for n,d in W.dyn.items()},dz={n:d['zone'] for n,d in W.dyn.items()},an=W.anch,col=W.col,ax=[round(x,4) for x in AX],ar=AR,rc=RC),separators=(',',':')).encode()
raw=struct.pack('<I',len(hd))+hd;raw+=b' '*((4-len(raw)%4)%4);open(OUT+'world.bin','wb').write(gzip.compress(raw+bytes(bl),9))
print('tris',sum(e['ni'] for e in idx)//3,'verts',sum(e['n'] for e in idx),'chunks',len(idx),'gz MB',round(os.path.getsize(OUT+'world.bin')/1e6,2),'t',round(time.time()-t0))
