# Stations, people, rooftop gear, signals (original designs)
from lib import *
from steam import ring,frange,move
def station_house():
    """70 x 16 m station hall: arched windows, plinth, cornice, glazed entrance, clock, shallow roof. Long side along Y, platform side = -X"""
    W,D,H=14,60,7.2;b=box(W,D,H,0,0,H/2,'p1',.05,1);cut=[];ex=[]
    ys=[-25+i*5 for i in range(11)]
    for s in(-1,1):
        for y in ys:
            if abs(y)<6:continue
            w,h=2.2,4.2;P=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(math.radians(a)),h-w/2+w/2*math.sin(math.radians(a))) for a in range(0,181,15)];cut.append(prism(P,'X',s*(W/2-.35),s*(W/2+1),'glass',0,y,1.1))
            O=[(p[0]*1.16,p[1]*1.035) for p in P];N=len(P);v=[];
            for d in(s*(W/2-.04),s*(W/2+.09)):
                for Q in(O,P):v+=[(d,a+y,z+1.1) for a,z in Q]
            f=[]
            for i in range(1,N):j=(i+1)%N;f+=[(i,j,N+j,N+i),(2*N+i,2*N+j,3*N+j,3*N+i),(i,j,2*N+j,2*N+i),(N+i,N+j,3*N+j,3*N+i)]
            ex.append(obj('a',v,f,'p2'));ex.append(box(.24,w+.5,.14,s*(W/2+.06),y,1.02,'p2',.02,1))
            for d in(-.55,0,.55):ex.append(box(.08,.07,3.6,s*(W/2-.3),y+d,2.95,'dark',.01,1))
            for z in(2.4,3.7):ex.append(box(.08,2.15,.07,s*(W/2-.3),y,z,'dark',.01,1))
        cut.append(prism(rrect(9,5.0,.1,2),'X',s*(W/2-.9),s*(W/2+1),'glass',0,0,2.55))
        for d in frange(-4.5,4.6,1.5):ex.append(box(.16,.12,5,s*(W/2-.78),d,2.55,'dark',.02,1))
        ex+=[box(.16,9,.12,s*(W/2-.78),0,3.0,'dark',.02,1),box(2.4,11,.22,s*(W/2+.9),0,5.35,'dark',.04,2)]
        for d in(-5.0,5.0):ex.append(cyl(.13,5.3,'Z',s*(W/2+1.8),d,2.65,'metal',14))
        ex+=[box(.12,D+.3,.75,s*(W/2+.03),0,.37,'grey',.03,1),box(.35,D+.5,.3,s*(W/2+.1),0,H-.35,'p2',.05,2)]
        for y in frange(-30,30.1,5):
            if abs(y)>5.5:ex.append(box(.2,.55,H-1.1,s*(W/2+.05),y+(-.0),H/2-.05,'p2',.03,1))
    b=boolean(b,join(cut));tw=box(4.2,4.2,5.4,-3.4,0,9.2,'p1',.05,1);ex+=[tw,box(4.7,4.7,.35,-3.4,0,11.95,'p2',.06,2)]
    ex.append(prism([(-2.3,0),(2.3,0),(0,1.9)],'Y',-2.3,2.3,'roof',-3.4,0,12.1));
    ex.append(lathe([(0,0),(1.15,0),(1.2,.05),(1.15,.1),(1.05,.05),(0,.05)][::1],36,'X',-3.4-2.1-.1,0,9.9,['dark','dark','lamp'],[0,0,0,0,2]))
    for a in range(12):q=a*math.pi/6;ex.append(box(.03,.06,.2,-5.62,.88*math.sin(q),9.9+.88*math.cos(q),'dark',0,1,('X',-q)))
    ex+=[box(.03,.07,.62,-5.63,.16,10.15,'dark',0,1,('X',-.55)),box(.03,.05,.85,-5.63,-.3,10.15,'dark',0,1,('X',.75))]
    rf=prism([(-W/2-.7,0),(W/2+.7,0),(W/2+.6,.25),(0,2.3),(-W/2-.6,.25)],'Y',-D/2-.6,D/2+.6,'roof',0,0,H-.02);ex.append(rf)
    for y in frange(-29,30,1.6):
        for s in(-1,1):ex.append(tube([(s*(W/2+.55),y,H+.27),(0,y,H+2.32)],.045,'roof',4))
    return [('b',join([b]+ex))]
def canopy():
    """14 m bay of the platform roof: Y-shaped steel column, tapered arms, purlins, skylight strip, gutter, lamps. Origin on the platform at the column"""
    L=[box(.34,.34,.35,0,0,.17,'grey',.03,1),box(.24,.035,3.4,0,-.1,1.7,'p1',0),box(.24,.035,3.4,0,.1,1.7,'p1',0),box(.03,.18,3.4,0,0,1.7,'p1',0)]
    for s,w in((-1,3.6),(1,3.2)):
        L.append(prism([(0,3.15),(0,3.6),(s*w,4.32),(s*w,4.18),(s*.5,3.45),(s*.06,2.75),(0,2.6)],'Y',-.06,.06,'p1'))
        for q in(.12,.5,.88):L.append(box(.1,14,.14,s*w*q,0,3.72+.6*q,'p1',.01,1))
        v=[(s*.45,-7,3.88),(s*(w+.15),-7,4.46),(s*(w+.15),7,4.46),(s*.45,7,3.88)];o=obj('r',v,[(0,1,2,3)],'roof');mod(o,'SOLIDIFY',thickness=.06,offset=0);L.append(apply(o))
        for y in frange(-6.6,7,1.1):L.append(tube([(s*.45,y,3.93),(s*(w+.15),y,4.51)],.02,'roof',4))
        L.append(box(.1,14,.24,s*(w+.16),0,4.42,'p1',.03,1));L.append(box(.16,1.5,.06,s*w*.55,-3.5,3.98,'dark',.015,1));L.append(box(.12,1.42,.02,s*w*.55,-3.5,3.945,'lamp',0));L.append(box(.16,1.5,.06,s*w*.55,3.5,3.98,'dark',.015,1));L.append(box(.12,1.42,.02,s*w*.55,3.5,3.945,'lamp',0))
    v=[(-.45,-7,3.9),(.45,-7,3.9),(.45,7,3.9),(-.45,7,3.9)];o=obj('g',v,[(0,1,2,3)],'glass');mod(o,'SOLIDIFY',thickness=.03,offset=0);L.append(apply(o));return [('b',join(L))]
def bench():
    L=[]
    for y in(-.8,.8):L+=[prism([(-.25,0),(-.18,0),(-.13,.42),(.2,.42),(.16,0),(.23,0),(.28,.44),(.42,.86),(.36,.88),(.22,.47),(-.2,.47)],'Y',y-.03,y+.03,'dark')]
    for i in range(4):L.append(box(.095,2.0,.035,-.15+i*.115,0,.485,'p1',.012,2))
    for i in range(3):L.append(box(.03,2.0,.09,.285+i*.04,0,.58+i*.115,'p1',.012,2))
    return [('b',join(L))]
def bin_():return [('b',join([lathe([(0,0),(.2,0),(.24,.05),(.26,.75),(.28,.78),(.28,.84),(.2,.88),(.2,.8),(0,.8)],18,'Z',0,0,0,'dark'),tube([(.27*math.cos(a*math.pi/12),.27*math.sin(a*math.pi/12),.62) for a in range(24)],.014,'metal',5,True)]))]
def person(pose=0,robe=False,bag=False,child=False):
    """standing traveller: lofted limbs and torso, about a thousand triangles"""
    def limb(P,m,n=9):
        v=[];f=[]
        for i,(c,rx,ry) in enumerate(P):v+=[(c[0]+rx*math.cos(2*math.pi*k/n),c[1]+ry*math.sin(2*math.pi*k/n),c[2]) for k in range(n)]
        f=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(len(P)-1) for k in range(n)]+[tuple(range(n)),tuple((len(P)-1)*n+k for k in range(n))];return obj('l',v,f,m)
    L=[];st=.07 if pose else .02
    if robe:
        L.append(limb([((0,0,.05),.25,.2),((0,0,.3),.235,.185),((0,0,.75),.205,.155),((0,0,1.0),.195,.135),((0,0,1.25),.21,.13),((0,0,1.42),.2,.115),((0,0,1.5),.1,.085)],'p1',16))
        for s in(-1,1):L.append(box(.1,.26,.07,s*.1,.04,.035,'dark',.03,2))
    else:
        for s in(-1,1):
            L.append(limb([((s*.095,s*st,.06),.052,.058),((s*.095,s*st*.8,.28),.062,.07),((s*.095,.012+s*st*.4,.5),.062,.066),((s*.095,0,.75),.082,.088),((s*.085,0,.93),.092,.1)],'p2'));L.append(box(.095,.27,.085,s*.095,.045+s*st,.043,'dark',.03,2))
        L.append(limb([((0,0,.88),.17,.115),((0,0,1.02),.158,.105),((0,.0,1.2),.182,.118),((0,0,1.36),.2,.112),((0,0,1.45),.165,.09),((0,0,1.5),.07,.065)],'p1',14))
    for s in(-1,1):
        bend=.16 if(pose and s>0) else .03;L.append(limb([((s*.255,bend+.05,.84),.036,.04),((s*.262,bend*.6,1.02),.044,.05),((s*.25,0,1.2),.05,.056),((s*.215,0,1.38),.06,.065),((s*.18,0,1.45),.04,.05)],'p1',8));L.append(limb([((s*.255,bend+.065,.74),.022,.03),((s*.255,bend+.06,.79),.036,.045),((s*.255,bend+.05,.85),.03,.034)],'p3',7))
    L.append(limb([((0,0,1.47),.052,.055),((0,.01,1.55),.05,.054),((0,.02,1.585),.062,.075),((0,.018,1.66),.078,.095),((0,.008,1.73),.082,.1),((0,-.002,1.79),.066,.082),((0,-.005,1.825),.03,.04)],'p3',14))
    if robe:L.append(limb([((0,-.045,1.36),.15,.08),((0,-.04,1.5),.125,.085),((0,-.03,1.62),.1,.1),((0,-.018,1.72),.096,.11),((0,-.008,1.8),.082,.1),((0,-.005,1.85),.035,.05)],'white' if False else 'p2',14));L.append(tube([(.092*math.cos(a*math.pi/9),-.005+.108*math.sin(a*math.pi/9),1.775) for a in range(18)],.012,'dark',5,True))
    else:L.append(limb([((0,-.05,1.62),.07,.06),((0,-.028,1.7),.086,.09),((0,-.012,1.77),.084,.1),((0,-.006,1.83),.06,.075),((0,-.005,1.85),.02,.03)],'dark',14))
    if bag:L+=[box(.3,.2,.46,.42,.0,.33,'p2' if robe else 'grey',.05,3),box(.02,.02,.42,.36,-.06,.74,'metal',.004,1),box(.02,.02,.42,.48,-.06,.74,'metal',.004,1),box(.15,.03,.03,.42,-.06,.95,'dark',.01,1)]
    o=join(L)
    if child:o.data.transform(Matrix.Scale(.66,4))
    return [('b',o)]
def lamp():return [('b',join([lathe([(0,0),(.14,0),(.14,.06),(.09,.1),(.075,.5),(.05,.55),(.04,4.4),(0,4.42)],12,'Z',0,0,0,'dark'),tube([(0,0,4.3),(-.12,0,4.62),(-.5,0,4.78),(-1.1,0,4.8)],.035,'dark',7),box(.75,.24,.09,-1.25,0,4.8,'dark',.03,2),box(.6,.18,.02,-1.25,0,4.752,'lamp',0)]))]
def roofgear():
    """set of plant for flat city roofs, unit 10 x 10 m"""
    L=[box(3.2,3.6,2.6,-2.4,1.5,1.3,'p1',.05,1),box(3.5,3.9,.18,-2.4,1.5,2.66,'grey',.03,1),box(.06,.95,2.0,-.78,1.5,1.0,'dark',.01,1)]
    for x,y in((2,2.6),(2,.6),(3.7,2.6)):L+=[box(1.2,1.5,1.0,x,y,.62,'grey',.05,2),cyl(.45,.05,'Z',x,y,1.14,'dark',18)]
    L+=[lathe([(0,0),(1.0,0),(1.0,1.7),(.96,1.76),(0,2.1)],22,'Z',2.6,-2.6,.7,'metal')]+[cyl(.05,.8,'Z',2.6+.8*q,-2.6+.8*w,.35,'dark',6) for q in(-1,1) for w in(-1,1)]
    L+=[tube([(-1,-3.5,.3),(-4,-3.5,.3),(-4,-1.5,.3),(-4,-1.5,1.2)],.16,'grey',8),tube([(-3.4,2.4,2.7),(-3.4,2.4,6.2)],.035,'metal',5),tube([(-3.8,2.4,5.6),(-3.0,2.4,5.6)],.02,'metal',4),tube([(-3.7,2.4,5.0),(-3.1,2.4,5.0)],.02,'metal',4)];return [('b',join(L))]
def signal():
    L=[lathe([(0,0),(.22,0),(.22,.3),(.09,.34),(.085,5.9),(0,5.95)],14,'Z',0,0,0,'metal'),box(.62,.1,1.7,0,.02,5.4,'black',.1,4),box(.8,.03,1.9,0,.08,5.4,'black',.12,4)]
    for z in(5.93,5.4,4.87):L.append(lathe([(.17,.0),(.185,-.02),(.185,-.3),(.17,-.3),(.165,-.02)],18,'Y',0,-.03,z,'black'))
    for z in frange(.8,4.6,.4):L.append(tube([(-.2,.16,z),(.2,.16,z)],.013,'metal',5))
    for s in(-1,1):L.append(tube([(s*.2,.16,.4),(s*.2,.16,4.7),(s*.2,.1,4.8)],.018,'metal',5))
    L+=[box(.75,.55,.04,0,.35,4.3,'metal',.01,1),box(.45,.35,.9,.55,0,.45,'grey',.04,2)];return [('b',join(L))]
def scenery():
    export('house',station_house(),30);export('canopy',canopy(),30);export('bench',bench());export('bin',bin_())
    export('manA',person(0,True));export('manB',person(1,False,True));export('manC',person(0,False));export('womB',person(1,True,True));export('kid',person(1,False,False,True))
    export('lampp',lamp());export('roofg',roofgear(),30);export('sig',signal())
