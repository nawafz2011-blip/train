# Trees, palms, boulders and street-side building parts (original). Leaf cards are added in the game around the same branch tips.
from lib import *
from steam import ring,frange,move
import random
LOBES={'treeA':[(0,6.3,0),(1.5,5.0,.4),(-1.3,5.3,.9),(-.5,4.7,-1.5),(.9,5.6,-1.1),(.3,4.6,1.6),(-1.9,4.2,-.5)],'treeB':[(0,7.2,0),(.9,6.0,.5),(-.9,5.8,-.4),(.1,5.0,-1.1),(-.3,4.8,1.1),(1.2,4.4,-.5)]}
def limb(P,R,n):
    """tapered tube through P with radii R"""
    v=[];up=Vector((.31,.95,.05))
    for i,p in enumerate(P):
        a=Vector(P[max(0,i-1)]);b=Vector(P[min(len(P)-1,i+1)]);t=(b-a).normalized();x=t.cross(up).normalized();y=t.cross(x)
        for k in range(n):q=2*math.pi*k/n;v.append(tuple(Vector(p)+(x*math.cos(q)+y*math.sin(q))*R[i]*(1+.10*math.sin(k*2.6+i))))
    f=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(len(P)-1) for k in range(n)]+[tuple((len(P)-1)*n+k for k in range(n))];return obj('l',v,f,'p1')
def tree(name,h):
    random.seed(len(name)+h);T=[(0,0,-.3),(.02,.01,.15),(.05,-.03,.7),(-.04,.05,h*.55),(.05,.0,h)];L=[limb(T,[.50,.36,.25,.2,.16],9)]
    for x,y,z in LOBES[name]:
        t=(x,z,y);o=random.uniform(.55,1.0);b=Vector((.0,.02,h*o));e=Vector(t);m=(b+e)/2+Vector((x*.12,z*.12,-.12));L.append(limb([b,b.lerp(m,.5),m,e],[.12,.095,.075,.03],5))
        for k in range(2):s=m.lerp(e,.3+.3*k);L.append(limb([s,s+Vector((random.uniform(-.8,.8),random.uniform(-.8,.8),random.uniform(.3,.9)))],[.04,.015],4))
    export(name,[('b',join(L))],60,0)
def palm(name,H,bend):
    """date palm: trunk wrapped in cut leaf bases, set in the same spiral the leaves grow in"""
    random.seed(4);cx=lambda z:bend*(max(0,z)/H)**2
    P=[];R=[]
    for i in range(9):t=i/8;z=H*t-.3*(1-t);P.append((cx(z),0,z));R.append(.205+.10*max(0,1-t*7)-.02*t+.035*max(0,t*6-5))
    L=[limb(P,R,8)];n=int(H*15);v=[];f=[]
    for i in range(n):
        t=(i+.5)/n;z=.12+(H-.05)*t;a=i*2.39996;r=.185-.015*t;c,s=math.cos(a),math.sin(a);k=random.uniform(.85,1.2)*(1.25 if t>.86 else 1);w=.125*k;h=.23*k;out=.085*k*(1.9 if t>.9 else 1)
        o=Vector((cx(z),0,z));e=Vector((c,s,0));q=Vector((-s,c,0));u=Vector((0,0,1));b=len(v)
        v+=[tuple(o+e*r+q*w-u*h*.45),tuple(o+e*r-q*w-u*h*.45),tuple(o+e*(r+out)+q*w*.55+u*h*.5),tuple(o+e*(r+out)-q*w*.55+u*h*.5),tuple(o+e*(r-.02)+q*w*.7+u*h*.62),tuple(o+e*(r-.02)-q*w*.7+u*h*.62)]
        f+=[(b,b+2,b+3,b+1),(b+2,b+4,b+5,b+3),(b,b+4,b+2),(b+1,b+3,b+5)]
    L.append(obj('boots',v,f,'p1'));export(name,[('b',join(L))],35,.5)
def dates():
    """six hanging bunches: pale stalk, spray of strands, fruit"""
    random.seed(9);S=[];F=[]
    for i in range(6):
        a=i*1.047+random.uniform(-.2,.2);c,s=math.cos(a),math.sin(a);l=random.uniform(.55,.8);e=Vector((c*(.35+l*.6),s*(.35+l*.6),.02));S.append(limb([(c*.1,s*.1,.10),(c*.45,s*.45,.28),tuple(e)],[.028,.024,.016],4))
        for k in range(7):
            d=Vector((random.gauss(0,.085),random.gauss(0,.085),0));z=random.uniform(.28,.62);S.append(limb([tuple(e),tuple(e+d*.9+Vector((0,0,-z)))],[.006,.004],3))
            for j in range(4):
                p=e+d*(.35+.13*j)+Vector((random.gauss(0,.022),random.gauss(0,.022),-z*(.36+.15*j)));r=.043;v=[(p.x+r,p.y,p.z),(p.x,p.y+r,p.z),(p.x-r,p.y,p.z),(p.x,p.y-r,p.z),(p.x,p.y,p.z+r*1.4),(p.x,p.y,p.z-r*1.4)];F.append(obj('d',v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)],'p2'))
    export('dates',[('b',join(S+F))],80,0)
def boulder(name,seed):
    random.seed(seed);bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
    pl=[]
    for i in range(17):
        d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,.8))).normalized();pl.append((d,random.uniform(.60,.88)))
    for v in bm.verts:
        for d,q in pl:
            s=v.co.dot(d)-q
            if s>0:v.co-=d*s*.94
        v.co*=1+.035*math.sin(v.co.x*9+v.co.z*5)*math.cos(v.co.y*8)
    me=bpy.data.meshes.new('r');bm.to_mesh(me);bm.free();me.materials.append(mat('p1'));o=bpy.data.objects.new('r',me);bpy.context.scene.collection.objects.link(o);mod(o,'DECIMATE',ratio=.075);o=apply(o)
    export(name,[('b',o)],42,0)
def street():
    L=[box(3.0,1.25,.16,0,-.62,-.08,'p1',0),box(3.0,.05,.06,0,-1.2,1.0,'dark',0)]+[box(.05,1.2,.06,s*1.47,-.6,1.0,'dark',0) for s in(-1,1)]
    L+=[box(.025,.025,.95,-1.45+.29*i,-1.2,.5,'dark',0) for i in range(11)]+[box(.025,.025,.95,s*1.47,-.35-.4*k,.5,'dark',0) for s in(-1,1) for k in range(2)]
    export('balc',[('b',join(L))],30,0)
    P=[(0,0),(-1.5,-.62),(-1.5,-.92),(-1.44,-.92),(-1.44,-.66),(0,-.06)];a=prism([(p[0],p[1]) for p in P],'X',-2.9,2.9,'p1');L=[a]+[box(.42,.006,.001,0,0,0,'p2',0) for _ in range(0)]
    for i in range(7):L.append(prism([(-.001,.012),(-1.51,-.612),(-1.512,-.92),(-1.50,-.92),(-1.49,-.62),(0,-.0)],'X',-2.9+i*.83,-2.9+i*.83+.415,'p2'))
    export('awn',[('b',join(L))],30,0)
    export('acw',[('b',join([box(.85,.34,.6,0,-.24,0,'grey',.03,1),cyl(.22,.02,'Y',-.12,-.42,0,'black',12,0),box(.05,.3,.05,-.3,-.15,-.34,'dark',0),box(.05,.3,.05,.3,-.15,-.34,'dark',0)]))],30,0)
def flora():
    tree('treeA',3.3);tree('treeB',3.6);palm('palmT',8.4,.55);palm('palmS',4.6,.12);dates();boulder('rockA',5);boulder('rockB',11);street()
