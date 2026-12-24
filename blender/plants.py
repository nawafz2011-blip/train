# Renders foliage cards (with transparency) for the game: grass, dry grass and shrubs from Poly Haven scans (CC0), and an original date-palm frond.
# usage: python3 plants.py <folder with the glTF downloads> <out folder> [cell...]
import bpy,sys,math,random,os
from mathutils import Matrix,Vector
SRC,OUT=(sys.argv[1:3]+['','.'])[:2];only=sys.argv[3:]
def reset(w,h,sx,cx,cz,up=False):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=40;s.cycles.use_denoising=False;s.cycles.transparent_max_bounces=24;s.cycles.max_bounces=6
    s.render.film_transparent=True;s.render.resolution_x=w;s.render.resolution_y=h;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard'
    W=bpy.data.worlds.new('w');s.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);W.node_tree.nodes['Background'].inputs[1].default_value=.95
    L=bpy.data.lights.new('s','SUN');L.energy=1.7;L.angle=.6;o=bpy.data.objects.new('s',L);o.rotation_euler=(.55,.25,.4);s.collection.objects.link(o)
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=sx;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o
    if up:o.location=(cx,cz,9)
    else:o.rotation_euler=(math.radians(84),0,0);o.location=(cx,-9,cz+9*math.tan(math.radians(6)))
def load(n):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{SRC}/{n}/{n}.gltf');T=f'{SRC}/{n}/textures'
    for m in bpy.data.materials:
        if m.node_tree:
            b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if b:b.inputs['Specular IOR Level'].default_value=.15
            # leaf cut-outs are separate files next to the glTF textures
            al=[q for q in os.listdir(T) if 'lpha' in q];pre=[q for q in al if q.split('_')[0] in('twigs','leaves')];al=[q for q in pre if q.split('_')[0] in m.name] if pre else al if not m.name.endswith('twigs') else []
            if b and al and m.name.startswith(n):
                t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(f'{T}/{al[0]}'));t.image.colorspace_settings.name='Non-Color'
                for l in list(b.inputs['Alpha'].links):m.node_tree.links.remove(l)
                m.node_tree.links.new(t.outputs['Color'],b.inputs['Alpha'])
    r={}
    for o in set(bpy.data.objects)-a:
        if o.type=='MESH':r[o.name]=o.data
        o.hide_render=True
    return r
def put(me,x,y,z,k,rz,tilt=0):
    o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tilt,4,'X')@Matrix.Scale(k,4);return o
def shoot(n):bpy.context.scene.render.filepath=f'{OUT}/{n}.png';bpy.ops.render.render(write_still=True);print(n,flush=True)
def clump(n,parts,seed,N,spread,k0,k1,size=1.0):
    random.seed(seed);reset(512,512,size,0,size/2-.02);P=[]
    for src,keys in parts:
        M=load(src);P+=[M[q] for q in M if any(w in q for w in keys)]
    for i in range(N):
        r=spread*math.sqrt(random.random());a=random.random()*6.28;put(random.choice(P),r*math.cos(a),r*math.sin(a),0,random.uniform(k0,k1)*(1-.45*r/spread),random.random()*6.28,random.uniform(-.18,.18))
    shoot(n)
def shrub(n,src,key,size,rz=0):
    reset(512,512,size,0,size/2-.02);M=load(src);me=next(M[q] for q in M if q.startswith(key));c=sum((v.co for v in me.vertices),Vector())/len(me.vertices);z=min(v.co.z for v in me.vertices);o=put(me,0,0,0,1,rz);o.matrix_world=Matrix.Rotation(rz,4,'Z')@Matrix.Translation((-c.x,-c.y,-z));shoot(n)
def frond():
    """date-palm leaf from above, stem along +x: stiff narrow leaflets in several ranks, spines near the base"""
    random.seed(5);Lh=4.0;reset(1024,256,Lh,Lh/2,0,True);v=[];f=[];mi=[]
    def leaf(x,s,l,a,w,z):
        d=Vector((math.cos(a),s*math.sin(a),0));p=Vector((-d.y,d.x,0));b=Vector((x,s*.012,z));n=len(v);dr=random.uniform(-.10,.04)
        for t,q in((0,.35),(.25,1),(.62,.85),(1,.04)):
            c=b+d*l*t+Vector((l*.10*t*t,0,dr*t+.05*t*(1-t)));v.extend([tuple(c+p*w*q+Vector((0,0,.012*q))),tuple(c),tuple(c-p*w*q+Vector((0,0,.012*q)))])
        for k in range(3):
            for j in(0,1):f.append((n+k*3+j,n+k*3+j+1,n+k*3+j+4,n+k*3+j+3));mi.append(random.randrange(3) if j==0 else mi[-1])
    x=.50
    while x<3.93:
        t=(x-.5)/3.45;l=.47*min(1,.30+t*3.2)*(1-.55*max(0,(t-.55)/.45)**1.6);a=math.radians(56-30*t)
        for s in(-1,1):leaf(x+random.uniform(-.012,.012),s,l*random.uniform(.86,1.06),a+random.uniform(-.13,.13),.0135,random.uniform(-.01,.05))
        x+=.040
    for s in(-1,1):
        for i in range(9):leaf(.12+.045*i,s,.05+.016*i,1.0,.006,0)
    leaf(3.93,1,.09,.05,.012,0);M=[]
    def mat(c,r=.55):
        m=bpy.data.materials.new('m');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=.3;return m
    me=bpy.data.meshes.new('f');me.from_pydata(v,[],f)
    for c in((.115,.175,.065),(.15,.21,.085),(.095,.15,.06)):me.materials.append(mat(c))
    me.polygons.foreach_set('material_index',mi);put(me,0,0,0,1,0)
    n=[];q=[]
    for i in range(21):
        t=i/20;w=.034*(1-t)**1.2+.005
        n+=[(Lh*.99*t,-w,0),(Lh*.99*t,0,.02+w*.6),(Lh*.99*t,w,0)]
    for i in range(20):q+=[(i*3+j,i*3+j+3,i*3+j+4,i*3+j+1) for j in(0,1)]
    s=bpy.data.meshes.new('s');s.from_pydata(n,[],q);s.materials.append(mat((.24,.25,.10)));o=put(s,0,0,.05,1,0);shoot('frond')
def leaf():
    """a round spray of leafy twigs, used all over the broad-leaved crowns"""
    random.seed(2);reset(512,512,2.3,0,0,True);M=load('searsia_lucida');P=[M[q] for q in M if any(q.startswith('searsia_lucida_'+w) for w in 'gf')]
    for i in range(15):
        a=i*2.4;me=random.choice(P);r=.02+.30*math.sqrt(i/15);o=put(me,0,0,0,1,0);o.matrix_world=Matrix.Translation((r*math.cos(a),r*math.sin(a),-.03*i))@Matrix.Rotation(a-math.pi/2,4,'Z')@Matrix.Rotation(math.radians(-68),4,'X')@Matrix.Rotation(random.random()*6,4,'Z')@Matrix.Scale(random.uniform(.9,1.15),4)
    shoot('leaf')
def whole(n,src,key,rz,w,h,size,up=False):
    reset(w,h,size,0,0 if up else size*h/w/2-.05 if w>=h else size/2-.05,up);bpy.context.scene.cycles.samples=24;M=load(src);me=next(M[q] for q in M if q.startswith(key))
    if up:bpy.context.scene.camera.location.z=20
    put(me,0,0,0,1,rz);shoot(n)
F='fir_sapling_medium'
J={'fa':lambda:whole('fa',F,F+'_a',0,512,1024,10.4),'fb':lambda:whole('fb',F,F+'_a',math.pi/2,512,1024,10.4),'fc':lambda:whole('fc',F,F+'_b',.6,512,1024,9.2),'ft':lambda:whole('ft',F,F+'_a',0,512,512,5.5,True),'bt':lambda:whole('bt','tree_small_02','tree_small_02',.5,512,512,4.9),'leaf':leaf,'g1':lambda:clump('g1',[('grass_medium_02',['_d','_e','_c']),('grass_medium_01',['tall'])],3,34,.33,1.0,1.9),
 'g2':lambda:clump('g2',[('grass_medium_01',['tall','mid']),('grass_medium_02',['_e'])],8,46,.40,.9,1.8),
 'g3':lambda:clump('g3',[('grass_medium_02',['_e','_d'])],12,15,.16,1.4,2.2),
 's1':lambda:shrub('s1','wild_rooibos_bush','wild_rooibos_bush_a',.92),'s2':lambda:shrub('s2','shrub_02','shrub_02_b',1.6),'s3':lambda:shrub('s3','searsia_lucida','searsia_lucida_c',1.9),'s4':lambda:shrub('s4','wild_rooibos_bush','wild_rooibos_bush_b',.66),
 'frond':frond}
if __name__=='__main__':
    for k in J:
        if not only or k in only:J[k]()
