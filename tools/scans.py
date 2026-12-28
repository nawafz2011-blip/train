# decimates Poly Haven scans (CC0) into one small pack for the computer version
import bpy,sys,json,numpy as np,os
from PIL import Image
out=sys.argv[1];os.makedirs(out,exist_ok=True)
# name, asset, node filter, tris hi, tris lo, texture size
L=[('b2','namaqualand_boulder_02',3200,420),('b3','namaqualand_boulder_03',3200,420),('b4','namaqualand_boulder_04',3200,420),('b5','namaqualand_boulder_05',2600,320),('b6','namaqualand_boulder_06',2600,320),
('s','namaqualand_stones_01',150,26),('r','namaqualand_rocks_01',420,60),('g','namaqualand_boulders_01',900,120),
('trunk','dead_quiver_trunk',1500,260),('branch','dry_branches_medium_01',1500,300),('barrel','Barrel_01',99999,300),('barrelb','barrel_03',99999,300),('tyre','old_tyre',900,160),('rim','rusted_wheel_rim_01',1100,160),('barrier','concrete_road_barrier_02',2400,160)]
P=[];blob=b'';M={}
def put(a):
    global blob
    while len(blob)%4:blob+=b'\0'
    o=len(blob);blob+=a.tobytes();return o
for n,a,hi,lo in L:
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'phm/{a}/{a}.gltf')
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];obs.sort(key=lambda o:o.name);mt=obs[0].data.materials[0];tex={}
    for nd in mt.node_tree.nodes:
        if nd.type=='TEX_IMAGE' and nd.image:
            f=bpy.path.abspath(nd.image.filepath);k='n' if '_nor' in f else 'd' if '_diff' in f or '_col' in f else None
            if k:tex[k]=f
    for k,f in tex.items():
        im=Image.open(f).convert('RGB');im.save(f'{out}/{n}{"_n" if k=="n" else ""}.webp',quality=84 if k=='d' else 82,method=6)
    if n[0]=='b' and len(n)==2:
        h=obs[0];l=h.copy();l.data=h.data.copy();bpy.context.scene.collection.objects.link(l)
        for q in bpy.context.selected_objects:q.select_set(False)
        bpy.context.view_layer.objects.active=l;l.select_set(True);w=l.modifiers.new('w','WELD');w.merge_threshold=1e-5;m=l.modifiers.new('d','DECIMATE');m.ratio=hi/sum(len(p.vertices)-2 for p in l.data.polygons);m.use_collapse_triangulate=True
        bpy.ops.object.modifier_apply(modifier='w');bpy.ops.object.modifier_apply(modifier='d');bpy.ops.object.shade_smooth()
        bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.customdata_custom_splitnormals_clear() if l.data.has_custom_normals else None;bpy.ops.uv.smart_project(angle_limit=1.25,island_margin=.012);bpy.ops.object.mode_set(mode='OBJECT')
        nm=bpy.data.materials.new('bk');nm.use_nodes=True;l.data.materials.clear();l.data.materials.append(nm);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=1;sc.cycles.device='CPU';sc.render.bake.use_selected_to_active=True;sc.render.bake.cage_extrusion=.05;sc.render.bake.max_ray_distance=.14;sc.render.bake.margin=12
        h.select_set(True);l.select_set(True);bpy.context.view_layer.objects.active=l
        for kd,fn,cs in(('DIFFUSE','','sRGB'),('NORMAL','_n','Non-Color')):
            im=bpy.data.images.new('b'+kd,1024,1024);im.colorspace_settings.name=cs;t=nm.node_tree.nodes.new('ShaderNodeTexImage');t.image=im;nm.node_tree.nodes.active=t
            if kd=='DIFFUSE':bpy.ops.object.bake(type=kd,pass_filter={'COLOR'})
            else:bpy.ops.object.bake(type=kd)
            a=np.empty(1024*1024*4,'f4');im.pixels.foreach_get(a);a=a.reshape(1024,1024,4)[::-1,:,:3];Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(f'{out}/{n}{fn}.webp',quality=86,method=6)
        # texture runs top to bottom in the game, so v is flipped with the rest of the glTF data
        uvl=l.data.uv_layers[0].data;b=np.empty(len(uvl)*2,'f4');uvl.foreach_get('uv',b);b[1::2]=1-b[1::2];uvl.foreach_set('uv',b);obs=[l];gltfuv=0
    else:gltfuv=1
    M[n]=[]
    for oi,o in enumerate(obs):
        rec={}
        for tag,T in(('hi',hi),('lo',lo)):
            c=o.copy();c.data=o.data.copy();bpy.context.scene.collection.objects.link(c);bpy.context.view_layer.objects.active=c
            for q in bpy.context.selected_objects:q.select_set(False)
            c.select_set(True);nt=sum(len(p.vertices)-2 for p in c.data.polygons)
            w=c.modifiers.new('w','WELD');w.merge_threshold=1e-5;m=c.modifiers.new('d','DECIMATE');m.ratio=min(1,T/nt);m.use_collapse_triangulate=True
            dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(c.evaluated_get(dg));me.transform(c.matrix_world);me.calc_loop_triangles()
            nl=len(me.loops);co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);vi=np.empty(nl,'i4');me.loops.foreach_get('vertex_index',vi);no=np.empty(nl*3,'f4');me.corner_normals.foreach_get('vector',no);no=no.reshape(-1,3);uv=np.empty(nl*2,'f4');me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
            if gltfuv:uv=np.c_[uv[:,0],1-uv[:,1]]
            tr=np.empty(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('loops',tr)
            p=co[vi];p=np.c_[p[:,0],p[:,2],-p[:,1]];q=np.c_[no[:,0],no[:,2],-no[:,1]];
            A=np.c_[np.round(p,5),np.round(q,2),np.round(uv,5)];_,ix,inv=np.unique(A,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
            p,q,uv=p[ix],q[ix],uv[ix];I=inv[tr]
            if tag=='hi':cx=(p.max(0)+p.min(0))/2;cx[1]=p[:,1].min();ex=float(np.abs(p-cx).max())
            p=p-cx
            # an exact deviation check would need the scan; the size is what matters
            rec[tag]=[len(p),len(I),put((np.clip(p/ex,-1.02,1.02)*32000).astype('<i2')),put((q*127).astype('i1')),put((np.clip(uv-np.floor(uv.min(0)),0,1)*65535).astype('<u2')),put(I.astype('<u2'))]
        rec['ex']=round(ex,4);M[n].append(rec);print(n,o.name,'tris',nt,'->',rec['hi'][1]//3,rec['lo'][1]//3,'size',(np.ptp(p,0)).round(2),flush=True)
open(f'{out}/scans.bin','wb').write(blob);json.dump(M,open(f'{out}/scans.json','w'),separators=(',',':'));print(len(blob))
