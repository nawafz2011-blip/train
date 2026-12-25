# Things found at a level crossing: box truck (three pieces, so it can come apart), barrier post and arm (original designs)
from lib import *
import __main__ as B
def wheel(x,y,s,r=.48):
    return [lathe([(.0,-.0),(r*.62,.0),(r*.70,-.03),(r*.95,-.02),(r,.03),(r,.24),(r*.95,.28),(0,.28)],24,'X',x,y,r,['metal','black'],[0,0,1,1,1,1,1],False) if s<0 else lathe([(.0,.0),(r*.62,.0),(r*.70,.03),(r*.95,.02),(r,-.03),(r,-.24),(r*.95,-.28),(0,-.28)],24,'X',x,y,r,['metal','black'],[0,0,1,1,1,1,1],False)]+[cyl(.05,.05,'X',x+s*.02*(1 if s>0 else -1),y+.16*math.cos(a),r+.16*math.sin(a),'dark',6) for a in[i*math.pi/3 for i in range(6)]]
def truck():
    # cab: raked windscreen, wrap-round bumper, steps, mirrors, sun visor
    P=[(0,.62),(2.02,.62),(2.10,.75),(2.10,1.52),(1.98,1.66),(1.58,2.74),(1.42,2.86),(.08,2.86),(0,2.78)]
    c=prism(P,'X',-1.12,1.12,'p1');cut=[]
    cut.append(prism([(-.98,1.74),(.98,1.74),(.90,2.62),(-.90,2.62)],'Y',1.45,2.6,'glass'));
    c2=[]
    for s in(-1,1):
        c2.append(prism([(.42,1.72),(1.62,1.72),(1.30,2.56),(.42,2.56)][::s],'X',s*1.07,s*1.6,'glass'))
        c2.append(B.ringprism(1.22,1.98,.08,.02,'X',s*1.09,s*1.5,'black',0,1.0,1.72,4))
        c2.append(prism([(1.0,.30),(1.95,.30),(1.95,.95),(1.72,1.12),(1.22,1.12),(1.0,.95)],'X',s*.80,s*1.6,'black'))
    c=boolean(c,join(c2));ex=[c]
    # windscreen as an inlaid pane on the slope
    a=math.atan2(1.98-1.58,2.74-1.66);g=box(1.94,.03,1.02,0,0,0,'glass',.01,2);g.data.transform(Matrix.Rotation(a,4,'X'));g.location=(0,1.785,2.2);bpy.context.view_layer.update();g.data.transform(Matrix.Translation(g.location));g.location=(0,0,0);ex.append(g)
    ex+=[box(2.30,.24,.34,0,2.10,.60,'dark',.05,3),box(1.5,.05,.30,0,2.115,1.14,'black',.02,2)]+[box(1.4,.03,.03,0,2.145,1.04+.07*i,'metal',.005,1) for i in range(4)]
    ex+=[box(2.1,.30,.05,0,1.60,2.84,'dark',.02,2),box(.34,.05,.17,-.82,2.115,1.05,'lamp',.03,3),box(.34,.05,.17,.82,2.115,1.05,'lamp',.03,3),box(.62,.02,.13,0,2.235,.62,'white',.005,1)]
    for s in(-1,1):ex+=[box(.05,.05,.16,s*1.12,1.99,1.05,'yellow',.01,1),box(.09,.20,.42,s*1.36,1.62,2.18,'black',.03,3),tube([(s*1.10,1.52,2.5),(s*1.36,1.60,2.46),(s*1.36,1.60,1.9),(s*1.10,1.60,1.86)],.016,'black',6),box(.05,.16,.03,s*1.13,.60,1.62,'dark',.01,1),box(.24,.5,.05,s*1.02,.72,.42,'dark',.01,1)]
    export('truckCab',[('b',join(ex))])
    # cargo body: corner posts, corrugated sides, rear doors with lock bars
    L=5.6;W=1.2;b=[box(2*W,L,2.32,0,-L/2-.15,2.24,'p2',.02,2)];y0=-L-.15
    for s in(-1,1):
        for i in range(22):b.append(box(.035,.13,2.0,s*(W+.01),-.45-i*.24,2.24,'p2',.012,1))
        for z in(1.12,3.36):b.append(box(.06,L+.02,.12,s*W,-L/2-.15,z,'grey',.01,1))
        for y in(-.19,y0+.04):b.append(box(.10,.10,2.34,s*W,y,2.24,'grey',.015,1))
        b+=[cyl(.022,2.1,'Z',s*.34,y0-.05,2.24,'metal',8),cyl(.022,2.1,'Z',s*.86,y0-.05,2.24,'metal',8),box(.02,.02,2.24,s*.01,y0-.012,2.24,'black',0),box(.18,.03,.22,s*1.0,y0-.02,1.22,'tail',.01,1)]
    export('truckBox',[('b',join(b))])
    f=[box(.13,7.1,.22,s*.42,-2.05,.86,'dark',.015,1) for s in(-1,1)]+[box(.9,.10,.16,0,y,.86,'dark',.01,1) for y in(-5.3,-4.2,-2.9,-1.6,-.4)]
    for y in(1.47,-4.05):
        f.append(cyl(.07,2.0,'X',0,y,.48,'dark',10))
        for s in(-1,1):f+=wheel(s*1.13,y,s)+([wheel(s*.80,y,s)[0]] if y<0 else [])
    f+=[cyl(.27,1.15,'Y',.86,-1.6,.72,'metal',20,.03),box(.42,.8,.42,-.86,-1.5,.72,'grey',.04,2),box(2.3,.08,.12,0,-5.72,.62,'dark',.01,1),cyl(.05,1.6,'Y',-.35,-.2,.6,'metal',8)]
    for s in(-1,1):f+=[box(.55,.02,.5,s*.95,-4.72,.55,'black',.005,1),box(.03,2.0,.35,s*1.15,-2.55,.72,'grey',.01,1),box(.16,.03,.12,s*1.0,-5.77,.62,'tail',.01,1)]
    export('truckFr',[('b',join(f))])
def gate():
    b=[box(.62,.62,.18,0,0,.09,'grey',.02,2),box(.46,.5,1.05,0,0,.70,'grey',.03,2),box(.36,.02,.7,0,.26,.72,'dark',.01,1),cyl(.055,2.5,'Z',0,-.34,1.35,'metal',12)]
    b+=[box(.95,.06,.42,0,-.36,2.15,'black',.05,3)]+[box(1.15,.05,.17,0,-.36,2.85,'white',.02,2,('Y',q*.62)) for q in(-1,1)]
    for s in(-1,1):b.append(lathe([(.15,0),(.15,-.20),(.165,-.20),(.165,0)],18,'Y',s*.26,-.40,2.15,['black'],[0,0,0],False))
    export('gate',[('b',join(b))])
    L=5.6;n=8;a=[box(.09,L/n,.13,0,.35+L/n*(i+.5),0,'red' if i%2==0 else 'white',.004,1) for i in range(n)]+[box(.16,.7,.26,0,-.35,0,'dark',.03,2),cyl(.07,.34,'X',0,0,0,'metal',12)]
    export('garm',[('b',join(a))])
def all_road():
    truck();gate()
