# Small modelling kit on top of Blender (bpy). Axes while building: X across, Y along the train (0 = rear), Z up from the ground.
import bpy, bmesh, math, json, base64, struct, sys
import numpy as np
from mathutils import Vector, Matrix
MATS=['p1','p2','p3','glass','dark','black','metal','roof','lamp','tail','yellow','grey','steel','plate','fabric','leather','wood','cream','copper','brass','fire','red','green','blue','white','amber','screen']
def mat(n):
    m=bpy.data.materials.get(n)
    return m or bpy.data.materials.new(n)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for n in MATS: mat(n)
def obj(name,verts,faces,m='p1',fm=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in verts],[],faces)
    if isinstance(m,str): m=[m]
    for q in m: me.materials.append(mat(q))
    if fm is not None:
        for p,i in zip(me.polygons,fm): p.material_index=i
    me.validate();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return o
def mod(o,kind,**k):
    q=o.modifiers.new(kind,kind)
    for a,b in k.items(): setattr(q,a,b)
    return q
def apply(o):
    dg=bpy.context.evaluated_depsgraph_get();dg.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
    o.modifiers.clear();old=o.data;o.data=me;bpy.data.meshes.remove(old);return o
def box(sx,sy,sz,x,y,z,m='dark',bevel=.02,seg=2,rot=None):
    a,b,c=sx/2,sy/2,sz/2;v=[(i*a,j*b,k*c) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=obj('b',v,f,m)
    if bevel: mod(o,'BEVEL',width=min(bevel,.49*min(sx,sy,sz)),segments=seg,limit_method='NONE');apply(o)
    if rot: o.data.transform(Matrix.Rotation(rot[1],4,rot[0]))
    o.data.transform(Matrix.Translation((x,y,z)));return o
def lathe(profile,n,axis,x,y,z,m='metal',mats=None,cap=True):
    """profile: (r, along axis) list"""
    v=[];f=[];fm=[];P=len(profile)
    for r,h in profile:
        for i in range(n):
            a=2*math.pi*i/n;v.append((h,r*math.cos(a),r*math.sin(a)) if axis=='X' else (r*math.cos(a),h,r*math.sin(a)) if axis=='Y' else (r*math.cos(a),r*math.sin(a),h))
    for j in range(P-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i));fm.append(mats[j] if mats else 0)
    if cap and profile[0][0]>1e-4: f.append(tuple(range(n)));fm.append(0)
    if cap and profile[-1][0]>1e-4: f.append(tuple((P-1)*n+i for i in range(n)));fm.append(0)
    o=obj('l',v,f,m,fm);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    o.data.transform(Matrix.Translation((x,y,z)));return o
def cyl(r,h,axis,x,y,z,m='metal',n=20,bevel=.012):
    b=min(bevel,h*.3,r*.3);return lathe([(0,-h/2),(r-b,-h/2),(r,-h/2+b),(r,h/2-b),(r-b,h/2),(0,h/2)],n,axis,x,y,z,m)
def tube(pts,r,m='metal',n=8,closed=False):
    """round bar along a polyline"""
    P=[Vector(p) for p in pts];v=[];f=[];up=Vector((.31,.17,.93)).normalized()
    for i,p in enumerate(P):
        a=P[i-1] if i or closed else p;b=P[(i+1)%len(P)] if i<len(P)-1 or closed else p;t=(b-a).normalized();s=t.cross(up).normalized();w=t.cross(s)
        for k in range(n): q=2*math.pi*k/n;v.append(p+s*r*math.cos(q)+w*r*math.sin(q))
    L=len(P)
    for i in range(L if closed else L-1):
        for k in range(n): f.append((i*n+k,i*n+(k+1)%n,((i+1)%L)*n+(k+1)%n,((i+1)%L)*n+k))
    if not closed: f+= [tuple(range(n)),tuple((L-1)*n+k for k in range(n))]
    return obj('t',v,f,m)
def coil(r,wire,h,turns,x,y,z,m='steel',seg=8):
    N=int(turns*seg);return tube([(x+r*math.cos(2*math.pi*i/seg),y+r*math.sin(2*math.pi*i/seg),z-h/2+h*i/N) for i in range(N+1)],wire,m,4)
def rrect(w,h,r,n=4):
    r=min(r,w/2-1e-3,h/2-1e-3);P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): a=math.radians(a0+90*i/n);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return P
def prism(outline,axis,d0,d1,m='glass',x=0,y=0,z=0):
    """outline (u,v) extruded from d0 to d1. axis X: u=along(Y), v=up. axis Y: u=across(X), v=up. axis Z: u=X, v=Y"""
    n=len(outline);v=[]
    for d in(d0,d1):
        for a,b in outline: v.append((d+x,a+y,b+z) if axis=='X' else (a+x,d+y,b+z) if axis=='Y' else (a+x,b+y,d+z))
    f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    return obj('p',v,f,m)
def join(objs,name='j'):
    objs=[o for o in objs if o]
    with bpy.context.temp_override(active_object=objs[0],selected_editable_objects=objs,selected_objects=objs): bpy.ops.object.join()
    objs[0].name=name;return objs[0]
def boolean(o,cut,op='DIFFERENCE',solver='EXACT'):
    q=mod(o,'BOOLEAN',object=cut,operation=op,solver=solver)
    try:q.material_mode='TRANSFER'
    except Exception:pass
    if solver=='EXACT': q.use_self=True
    apply(o);bpy.data.objects.remove(cut);return o
def slices(o,ys=(),zs=()):
    bm=bmesh.new();bm.from_mesh(o.data)
    for a,ax in((ys,(0,1,0)),(zs,(0,0,1))):
        for q in a: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=tuple(q*c for c in ax),plane_no=ax,dist=1e-5)
    bm.to_mesh(o.data);bm.free();return o
def paint(o,fn):
    """fn(center,normal,current material)->material name or None"""
    me=o.data;names=[m.name for m in me.materials]
    for p in me.polygons:
        r=fn(p.center,p.normal,names[p.material_index])
        if r:
            if r not in names: me.materials.append(mat(r));names.append(r)
            p.material_index=names.index(r)
    return o
def clean(o,d=1e-4):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=d);bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=d);bm.to_mesh(o.data);bm.free();return o
def ring_loft(rings,m='p1',cap0=True,cap1=True):
    n=len(rings[0]);v=[p for r in rings for p in r];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(rings)-1) for i in range(n)]
    if cap0:f.append(tuple(range(n)))
    if cap1:f.append(tuple((len(rings)-1)*n+i for i in range(n)))
    return obj('loft',v,f,m)
def section(hw,h,sh,under=.22,lean=.05,n=11,ex=2.35):
    """closed cross-section (x,z) from the bottom centre, counter-clockwise; rounded roof as a superellipse above shoulder height sh"""
    R=[(0,0),(hw-under-.12,0),(hw-under*.45,.07),(hw-.05,.26),(hw-.012,.55),(hw,.95),(hw-lean*.35,sh*.62),(hw-lean,sh)]
    for i in range(1,n+1): a=math.pi/2*i/n;R.append(((hw-lean)*max(0,math.cos(a))**(2/ex),sh+(h-sh)*math.sin(a)**(2/ex)))
    return R+[(-x,z) for x,z in reversed(R[1:-1])]
def refine(o,L):
    '''split long edges so per-vertex shading has something to hold on to'''
    bm=bmesh.new();bm.from_mesh(o.data)
    for _ in range(5):
        e=[q for q in bm.edges if q.calc_length()>L]
        if not e:break
        bmesh.ops.subdivide_edges(bm,edges=e,cuts=1,use_grid_fill=True)
        bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
    bm.to_mesh(o.data);bm.free();return o
from mathutils.bvhtree import BVHTree
def _rays(n):
    g=(1+5**.5)/2;R=[]
    for i in range(n):u=(i+.5)/n;q=math.sqrt(u);a=2*math.pi*i/g;R.append((q*math.cos(a),q*math.sin(a),math.sqrt(1-u)))
    return R
def occlusion(parts,D,n=16):
    '''ambient occlusion caster over the whole model'''
    V=[];F=[]
    for _,o in parts:
        names=[m.name for m in o.data.materials];b=len(V);V+=[v.co.copy() for v in o.data.vertices];F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons if names[p.material_index]!='glass']
    T=BVHTree.FromPolygons(V,F);R=_rays(n)
    def f(p,nn):
        z=Vector(nn);l=z.length
        if l<.5:return 255
        z/=l;x=(Vector((1,0,0)) if abs(z.x)<.8 else Vector((0,1,0))).cross(z).normalized();y=z.cross(x);o=Vector(p)+z*.007;s=0
        for a,b,c in R:
            h=T.ray_cast(o,x*a+y*b+z*c,D)
            if h[0] is not None:s+=1-h[3]/D*.8
        return int(255*max(0,1-s/n))
    return f
# ------------- export: per model -> parts (body / detail / detachable), per material, quantised
MODELS={}
def export(name,parts,angle=34,ao=.7):
    occ=occlusion(parts,ao) if ao else None
    out=[];nd=0
    for kind,o in parts:
        if kind=='d':kind=f'd{nd}';nd+=1
        me=o.data;me.set_sharp_from_angle(angle=math.radians(angle));bm=bmesh.new();bm.from_mesh(me);bmesh.ops.triangulate(bm,faces=bm.faces,quad_method='BEAUTY',ngon_method='BEAUTY');bm.to_mesh(me);bm.free()
        for p in me.polygons:p.use_smooth=True
        cn=np.empty(len(me.loops)*3,np.float32);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3);vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi)
        co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);mi=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',mi)
        P=co[vi][:,[0,2,1]];N=cn[:,[0,2,1]]
        for k,mt in enumerate(me.materials):
            s=np.where(mi==k)[0]
            if not len(s):continue
            L=(s[:,None]*3+np.array([0,2,1])).ravel();p=np.round(P[L]*700).astype(np.int32);n=np.round(np.clip(N[L],-1,1)*127).astype(np.int8)
            key=np.concatenate([p,n.astype(np.int32)],1);u,idx=np.unique(key,axis=0,return_inverse=True);idx=idx.ravel()
            t=idx.reshape(-1,3);t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
            # order vertices by first use (better cache + compression)
            _,first=np.unique(t.ravel(),return_index=True);order=t.ravel()[np.sort(first)];rm=np.full(len(u),-1);rm[order]=np.arange(len(order));t=rm[t];u=u[order]
            P7=u[:,[0,2,1]]/700.;N7=u[:,[3,5,4]]/127.;A=np.array([occ(a,b) for a,b in zip(P7,N7)],np.uint8) if occ and mt.name not in('glass','lamp','tail','screen','fire') else np.full(len(u),255,np.uint8)
            out.append(dict(k=kind,m=mt.name,p=u[:,:3],n=u[:,3:6],i=t,a=A))
    MODELS[name]=out;v=sum(len(a['p']) for a in out);t=sum(len(a['i']) for a in out);print(f'{name}: {v} verts {t} tris {len(out)} meshes',flush=True)
    for _,o in parts: bpy.data.objects.remove(o)
def write(path):
    buf=bytearray();man={}
    for n,ps in MODELS.items():
        L=[]
        for a in ps:
            o=len(buf);buf+=a['p'].astype('<i2').tobytes() if a['p'].max()<32768 and a['p'].min()>-32768 else (_ for _ in ()).throw(ValueError(n))
            no=len(buf);buf+=a['n'].astype('i1').tobytes();ao=len(buf);buf+=a['a'].tobytes();buf+=b'\0'*(-len(buf)%2);io=len(buf);buf+=a['i'].astype('<u2').tobytes()
            assert len(a['p'])<65536;L.append([a['k'],a['m'],o,len(a['p']),no,io,a['i'].size,ao])
        man[n]=L
    open(path,'w').write('// generated by blender/build.py (original designs)\nexport const MAN='+json.dumps(man,separators=(',',':'))+';\nexport const B64="'+base64.b64encode(bytes(buf)).decode()+'";\n');print('bytes',len(buf),flush=True)
