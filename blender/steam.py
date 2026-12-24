# Steam locomotives, tenders, driving wheels (original designs). Dimensions follow the same formulas as the running gear in the game.
from lib import *
def move(o,x=0,y=0,z=0):o.data.transform(Matrix.Translation((x,y,z)));return o
def frange(a,b,s):
    r=[]
    while a<b-1e-6:r.append(a);a+=s
    return r
def dims(n,RD):
    YA=.9+RD;AX=[3.25+RD+i*(2*RD+.22) for i in range(n)];m=2 if n==4 else 1;LR=2.9+(.2 if RD>.85 else 0);zx0=AX[m]+LR;cz=zx0+.33+.85;fz=cz+1.7
    return dict(YA=YA,YC=YA+.13,AX=AX,cz=cz,fz=fz,sbz=fz-1.7,BY=YA+RD+.65,RB=YA+RD+.07,BR=.86+(RD-.75)*.5)
def arc(r,y,cz,a0,a1,n,x0=0):return [(x0+r*math.cos(math.radians(a0+(a1-a0)*i/n)),y,cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def bolts(r,y,cz,n,br=.018,m='p2',axis='Y',a0=0):return [cyl(br,.03,'Y',r*math.cos(a0+2*math.pi*i/n),y,cz+r*math.sin(a0+2*math.pi*i/n),m,6,.004) for i in range(n)]
def pwheel(r,n,cw):
    """spoked wheel, crank towards +Y, flange towards -X"""
    L=[lathe([(r-.10,-.06),(r-.01,-.06),(r,-.045),(r+.004,.02),(r+.0,.03),(r-.10,.065),(r-.10,-.06)],48 if r>.6 else 32,'X',0,0,0,'steel',None,False),lathe([(r+.0,-.058),(r+.032,-.06),(r+.034,-.078),(r+.02,-.09),(r-.08,-.09),(r-.08,-.05),(r+.0,-.058)],48 if r>.6 else 32,'X',0,0,0,'steel',None,False),
       lathe([(r-.17,-.05),(r-.09,-.055),(r-.09,.055),(r-.17,.045),(r-.17,-.05)],40 if r>.6 else 28,'X',0,0,0,'p1',None,False),lathe([(0,-.09),(.15,-.09),(.17,-.07),(.17,.07),(.14,.1),(0,.1)],22,'X',0,0,0,'p1')]
    for i in range(n):
        a=2*math.pi*(i+.5)/n;P=[]
        for q,w,t in((.13,.055,.042),(r*.5,.042,.034),(r-.12,.05,.036)):
            c=Vector((0,math.cos(a)*q,math.sin(a)*q));s=Vector((0,-math.sin(a),math.cos(a)));P.append([c+Vector((t*math.cos(b),0,0))+s*w*math.sin(b) for b in[2*math.pi*k/6 for k in range(6)]])
        v=[p for R in P for p in R];L.append(obj('s',v,[(j*6+k,j*6+(k+1)%6,(j+1)*6+(k+1)%6,(j+1)*6+k) for j in range(2) for k in range(6)],'p1'))
    if cw:
        ra=r-.13;P=[(-math.cos(math.radians(q))*ra,math.sin(math.radians(q))*ra) for q in range(-48,49,6)];P+=[(-ra*.62-.03*math.cos(q/8*math.pi),ra*.74*(1-q/4)) for q in range(1,8)];o=prism(P,'X',-.05,.055,'p1');L.append(o)
        L.append(prism([(-.15,-.17),(.33,-.13),(.45,-.06),(.45,.06),(.33,.13),(-.15,.17)],'X',.02,.105,'p1'));L.append(cyl(.07,.16,'X',.16,.33,0,'steel',16))
    return [('w',join(L))]
def dome(r,h,y,cz,br,m,top,n=30):
    """turned dome with a flared skirt sitting on the barrel"""
    P=[(r+.12,-.12),(r+.10,-.05),(r+.035,.03),(r,.12),(r-.005,h-r*.75)]+[(r*math.cos(a),h-r*.75+r*.9*math.sin(a)) for a in[math.pi/2*i/8 for i in range(1,9)]]
    return lathe(P,n,'Z',0,y,cz+br,[m,top],[0]*4+[1]*8)
def drop(L,i):
    for o in L[i:]:bpy.data.objects.remove(o)
    del L[i:]
def banded(o,Z,m='p3'):
    o=slices(o,zs=[z for q in Z for z in q]);paint(o,lambda c,n,k:m if k=='p1' and abs(n.z)<.75 and any(a<c.z<b for a,b in Z) else None);return o
def sm(t):t=max(0,min(1,t));return t*t*(3-2*t)
CH=1.68
def streamline(D,ex,d):
    """the three-wheeler streamliner: slim cowl over the boiler growing into a full-width bullet prow, machinery left open amidships"""
    cz,fz,sbz,RB=D['cz'],D['fz'],D['sbz'],D['RB'];zf=RB-.02;yn=sbz-.3;ye=fz+.42;U=section(1.22,CH,CH*.5,under=.02,lean=.03,ex=2.2,n=14);B=((.10,.155),(.50,.53));S=[]
    for i in range(len(U)):
        a,q=U[i],U[(i+1)%len(U)];S.append(a)
        for z in sorted([k*CH for w in B for k in w],reverse=q[1]<a[1]):
            if min(a[1],q[1])+1e-4<z<max(a[1],q[1])-1e-4:t=(z-a[1])/(q[1]-a[1]);S.append((a[0]+(q[0]-a[0])*t,z))
    def W(y):
        w=1.22+.25*sm((y-(sbz-1.7))/1.5);t=max(0,(y-yn)/(ye-yn));return w*math.sqrt(max(0,1-min(1,t)**3))
    def T(y):t=min(1,max(0,(y-yn)/(ye-yn)));return CH*max(0,1-t**2.3)**.62
    N=len(S);ys=[3.36]+frange(3.9,yn,.45)+[yn]+[yn+(ye-yn)*(1-(1-i/20)**1.7) for i in range(1,20)]+[ye-.004]
    v=[(x/1.22*W(y),y,RB+z/CH*max(T(y),.01)) for y in ys for x,z in S];f=[];fm=[]
    for j in range(len(ys)-1):
        for i in range(N):h=(S[i][1]+S[(i+1)%N][1])/2/CH;f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i));fm.append(1 if any(a<=h<=b for a,b in B) else 0)
    f+=[tuple(range(N)),tuple((len(ys)-1)*N+i for i in range(N))];fm+=[0,0];b=clean(obj('c',v,f,['p1','p3'],fm))
    # front skirt wrapped round the prow
    y0=cz+.98;half=[y0+(ye-y0)*(1-(1-i/22)**1.8) for i in range(23)];path=[(-W(y),y) for y in half]+[(W(y),y) for y in half[-2::-1]];Z=[1.12,1.3,1.75,2.2,2.6,RB+.03];M=len(path)
    v=[(x*(1-.03*(k==0)),y+(.22*(RB-z) if i in(0,M-1) else .1*(RB-z) if i in(1,M-2) else 0),z) for k,z in enumerate(Z) for i,(x,y) in enumerate(path)];f=[(k*M+i,k*M+i+1,(k+1)*M+i+1,(k+1)*M+i) for k in range(len(Z)-1) for i in range(M-1)]
    o=obj('sk',v,f,['p1','p2'],[1 if k==0 else 0 for k in range(len(Z)-1) for i in range(M-1)]);mod(o,'SOLIDIFY',thickness=.035,offset=-1);sk=apply(o)
    def wrap(z,off,r,n0=0,m='p3'):return tube([(x*1.0+(off if x>0 else -off if x<0 else 0),y+(off if abs(x)<.9 else 0),z) for x,y in path[n0:M-n0]],r,m,6)
    ex+=[wrap(RB+.02,.004,.03),wrap(1.31,.004,.02)]+[wrap(1.62+.17*k,.004,.016,7+2*k) for k in range(4)]
    d.append(sk)
    # lamps: one big in the prow, two low; coupler pocket and buffers
    def surf(z):
        lo,hi=yn,ye
        for _ in range(40):
            m=(lo+hi)/2
            if RB+T(m)>z:lo=m
            else:hi=m
        return lo
    zl=RB+CH*.40;yl=surf(zl);ex.append(lathe([(.27,-.55),(.29,.05),(.27,.09),(.235,.09),(.22,.03),(.12,-.03),(0,-.05)],34,'Y',0,yl,zl,['p3','p3','steel','steel','lamp','lamp'],[0,0,0,0,1,1],False) if False else lathe([(.27,-.55),(.29,.05),(.27,.09),(.235,.09),(.22,.03),(.12,-.03),(0,-.05)],34,'Y',0,yl+.13,zl,['p3','steel','lamp'],[0,0,1,1,2,2],False))
    for s in(-1,1):
        yb=fz+.31;ex.append(lathe([(.12,-.4),(.135,.05),(.12,.08),(.1,.08),(.09,.03),(0,.0)],22,'Y',s*.66,yb,2.42,['p3','steel','lamp'],[0,0,1,1,2],False))
        d.append(lathe([(0,-.1),(.2,-.1),(.2,.05),(.15,.07),(.12,.3),(.085,.31),(.085,.42),(.24,.44),(.265,.47),(.24,.5),(0,.525)],24,'Y',s*.9,fz+.06,1.58,['p2','steel'],[0]*5+[1]*6))
    ex+=[box(.62,.3,.5,0,ye-.1,1.5,'black',.06,3),tube([(0,ye,1.55),(0,ye+.18,1.55),(0,ye+.26,1.47),(0,ye+.2,1.39)],.04,'steel',8)]
    ex+=[prism([(-1.2,0),(1.2,0),(.95,.26),(-.95,.26)],'Y',ye-.62,ye-.55,'black',0,0,.99)]
    # chimney cowl, whistle, side louvres, access hatches, handrail
    yc=sbz+.72;zc=RB+T(yc);o=lathe([(.34,-.25),(.33,.02),(.30,.12),(.25,.14),(.21,.10),(.2,-.1),(0,-.12)],30,'Z',0,0,0,'p2');o.data.transform(Matrix.Diagonal((1,1.7,1,1)));d.append(move(o,0,yc,zc))
    for s in(-1,1):
        for k in range(6):ex.append(box(.03,1.25,.022,s*1.212,4.9,RB+.98-.075*k,'black',.006,1))
        for y in(6.6,7.9,9.2):
            if y<sbz-1.8:ex.append(ring('X',.95,.42,.08,.012,s*1.205,s*1.226,'p2',0,y,RB+.55))
        ex.append(box(.42,cz+1.05-3.3,.05,s*1.30,(cz+1.05+3.3)/2,RB,'black',.012,1));ex.append(box(.045,cz+1.05-3.3,.2,s*1.49,(cz+1.05+3.3)/2,RB-.07,'p1',.018,2));ex.append(box(.05,cz+1.05-3.3,.035,s*1.497,(cz+1.05+3.3)/2,RB+.0,'p3',.008,1))
        X=s*1.27;ex.append(tube([(X,3.7,RB+1.02),(X,sbz-1.9,RB+1.02)],.018,'steel',7));ex+=[tube([(X,y,RB+1.02),(s*1.19,y,RB+1.0)],.012,'steel',5) for y in frange(3.9,sbz-1.9,1.2)]
    # cab blended with the same curves
    A=section(1.46,2.42,1.55,under=.02,lean=.05,ex=2.5,n=12);I=[(x*.955,max(.03,z*.972)) for x,z in A]
    c=ring_loft([[(x*q,y,zf+(z if q==1 else z*(.5+.5*q))) for x,z in A] for y,q in((.3,1),(.42,1),(1.4,1),(2.4,1),(3.34,1),(3.40,.975))],'p1');c=boolean(c,ring_loft([[(x,y,zf+z) for x,z in I] for y in(-.2,1.2,2.2,3.3)],'cream'));cut=[]
    for s in(-1,1):cut+=[prism(rrect(1.05,.72,.16,5),'X',s*1.0,s*1.8,'black',0,2.5,zf+1.6),prism(rrect(.92,1.75,.2,5),'X',s*1.0,s*1.8,'black',0,.86,zf+1.2),prism(rrect(.52,.50,.12,6),'Y',3.0,3.8,'black',s*.98,0,zf+1.74)]
    c=boolean(c,join(cut));B2=[(RB+q*CH,RB+w*CH) for q,w in B];ex.append(banded(c,B2))
    for s in(-1,1):
        ex+=[ring('X',1.11,.78,.19,.04,s*1.40,s*1.452,'p3',0,2.5,zf+1.6),box(.012,.5,.7,s*1.40,2.74,zf+1.6,'glass',0),ring('Y',.56,.54,.14,.028,3.385,3.41,'p3',s*.98,0,zf+1.74),box(.5,.012,.48,s*.98,3.35,zf+1.74,'glass',0)]
        for y in(.36,1.38):ex.append(tube([(s*1.45,y,zf+.3),(s*1.51,y,zf+.35),(s*1.51,y,zf+1.75),(s*1.43,y,zf+1.8)],.018,'steel',6))
        for k in range(3):ex.append(box(.36,.42,.035,s*1.22,.86,zf-.35-.36*k,'metal',.008,1))
        for q in(-.2,.2):ex.append(box(.035,.03,1.15,s*1.35,.86+q,zf-.6,'black',.006,1))
    ex+=[box(2.7,2.95,.08,0,1.85,zf+.02,'black',.01,1),box(.8,1.0,.07,0,1.9,zf+2.44,'p2',.03,2)]
    return b
def steam(name,n,RD,lead,defl=False,stream=False,lamp=.21):
    D=dims(n,RD);YA,YC,AX,cz,fz,sbz,BY,RB,BR=[D[k] for k in('YA','YC','AX','cz','fz','sbz','BY','RB','BR')];ex=[];d=[];y0=3.3
    # frames, stretchers, ash pan
    for s in(-1,1):
        P=[(.6,YA-.32),(AX[0]-RD-.2,YA-.32),(AX[0]-RD,YA-.05),(AX[-1]+RD+.1,YA-.05),(AX[-1]+RD+.4,YA-.3),(fz-.2,YA-.2),(fz-.05,1.5),(fz-.05,YA+.45),(cz-.6,YA+.62),(.6,YA+.42)];ex.append(prism(P,'X',s*.52-.03,s*.52+.03,'black'))
    ex+=[box(1.0,.3,.5,0,y,YA+.15,'black',.03) for y in frange(2.4,fz-1,1.7)];ex.append(prism([(-.75,.9),(.75,.9),(.55,0),(-.55,0)],'Y',2.2,3.5,'black',0,0,1.25))
    nx=len(ex)
    # running board with rounded valance
    for s in(-1,1):
        ex.append(box(.62,fz-3.5,.05,s*1.19,(fz+3.3)/2,RB,'black',.012,1));o=box(.045,fz-3.4,.25,s*1.49,(fz+3.3)/2,RB-.1,'p1',.018,2);ex.append(o);ex.append(box(.05,fz-3.4,.028,s*1.497,(fz+3.3)/2,RB-.045,'p3',.006,1))
        for y in frange(3.9,fz-.4,1.05):ex.append(prism([(0,0),(.42,0),(0,-.3)],'Y',y-.015,y+.015,'black',s*1.05 if s>0 else -1.05,0,RB-.02) if s>0 else prism([(0,0),(-.42,0),(0,-.3)],'Y',y-.015,y+.015,'black',-1.05,0,RB-.02))
        for k in range(2):ex.append(box(.34,.36,.035,s*1.28,fz-.85,RB-.42-.36*k,'metal',.008,1))
        ex.append(box(.03,.34,1.0,s*1.12,fz-.85,RB-.45,'black',.006,1))
    # buffer beam, buffers, hook, brake hose, pilot of round bars
    ex.append(box(2.9,.2,.52,0,fz,1.58,'yellow',.03))
    for s in(-1,1):
        d.append(lathe([(0,0),(.2,0),(.2,.05),(.15,.07),(.12,.3),(.085,.31),(.085,.42),(.24,.44),(.265,.47),(.24,.5),(0,.525)],24,'Y',s*.9,fz+.08,1.58,['yellow','steel'],[0]*4+[1]*6));ex+=bolts(.165,fz+.115,1.58,6,.016,'metal') if False else [cyl(.016,.03,'Y',s*.9+.165*math.cos(a*math.pi/3),fz+.14,1.58+.165*math.sin(a*math.pi/3),'metal',6,.004) for a in range(6)]
    ex+=[tube([(0,fz+.1,1.58),(0,fz+.32,1.58),(0,fz+.4,1.5),(0,fz+.34,1.42)],.04,'metal',8),tube([(.42,fz+.08,1.7),(.42,fz+.24,1.68),(.42,fz+.27,1.4),(.4,fz+.2,1.2)],.032,'black',8)]
    pb=[]
    for i in range(11):x=-1.25+i*.25;pb.append(tube([(x*.62,fz+.62-abs(x)*.22,1.02),(x,fz+.02,1.42)],.026,'metal',6))
    pb+=[box(1.75,.1,.08,0,fz+.5,1.0,'black',.02,1)];d.append(join(pb))
    if stream:drop(ex,nx);drop(d,0)
    # boiler barrel (slightly tapered), firebox, lagging bands, washout plugs
    if not stream:
        prof=[(BR+.06,3.05),(BR+.06,4.75),(BR+.045,4.85),(BR,5.05),(BR-.03,sbz)];b=lathe(prof,48,'Y',0,0,BY,'p1');b=slices(b,ys=frange(3.4,sbz,.5))
        for y in[3.5,4.7]+frange(5.6,sbz-.1,1.35):
            r=(BR+.06 if y<4.8 else BR)+.006;ex.append(lathe([(r,-.03),(r+.012,-.03),(r+.012,.03),(r,.03)],48,'Y',0,y,BY,'p3',None,False))
        for s in(-1,1):
            for y in(3.8,4.2,4.55):ex.append(cyl(.035,.03,'X',s*(BR+.055)*math.cos(.5),y,BY+(BR+.055)*math.sin(.5),'steel',8))
        fb=prism([(-BR*.93,.0),(BR*.93,0),(.8,-1.05),(-.8,-1.05)],'Y',3.05,4.8,'p1',0,0,BY-.12);ex.append(fb)
    # smokebox with rivet rows and a dished door on strap hinges
    sr=BR+.045;sb=lathe([(sr,0),(sr,1.5),(sr-.03,1.56),(sr-.12,1.575)],48,'Y',0,sbz-.02,BY,'p2');sad=prism([(-sr*.8,-.45),(sr*.8,-.45),(.62,-1.25),(-.62,-1.25)],'Y',sbz+.15,sbz+1.35,'p2',0,0,BY)
    for y in(.05,1.46):ex+=[cyl(.014,.02,'X',0,0,0,'p2',5,.003) for _ in range(0)]+[lathe([(0,0),(.016,0),(.012,.012),(0,.015)],5,'Z',0,0,0,'p2') for _ in range(0)]
    ns=len(ex)
    for y in(.06,1.44):
        for i in range(26):
            a=math.radians(-30+240*i/25);o=box(.03,.03,.02,0,0,0,'p2',0);o.data.transform(Matrix.Translation((math.cos(a)*sr,sbz+y,BY+math.sin(a)*sr))@Matrix.Rotation(-(a-math.pi/2),4,'Y'));ex.append(o)
    dr=sr*.80;yd=sbz+1.55;ex.append(lathe([(sr-.1,0),(dr+.03,.012),(dr+.03,.0),(dr+.02,.045),(dr*.96,.075),(dr*.6,.135),(dr*.25,.165),(0,.17)],44,'Y',0,yd,BY,'p2'))
    ex.append(tube([(dr*1.0*math.cos(a*math.pi/20),yd+.05,BY+dr*1.0*math.sin(a*math.pi/20)) for a in range(40)],.014,'steel',5,True))
    for z in(-.27,.27):
        w=math.sqrt(dr*dr-z*z);ex.append(tube([(-w-.06,yd+.05,BY+z),(-w*.7,yd+.115,BY+z),(-w*.2,yd+.175,BY+z),(w*.35,yd+.172,BY+z)],.022,'steel',6));ex.append(cyl(.04,.16,'Z',-w-.05,yd+.06,BY+z,'steel',10))
    ex+=[cyl(.05,.09,'Y',0,yd+.2,BY,'steel',12),tube([(0,yd+.22,BY),(.12,yd+.23,BY-.2)],.016,'steel',6),tube([(0,yd+.25,BY),(-.05,yd+.26,BY-.24)],.016,'steel',6)]
    P=[(-.62,yd+.09,BY+dr*.72)]+[(x,yd+.13,BY+dr*.72+.06*(1-(x/.6)**2)) for x in(-.5,-.25,0,.25,.5)]+[(.62,yd+.09,BY+dr*.72)];ex.append(tube(P,.017,'steel',6))
    if stream:drop(ex,ns)
    # cylinders, valve chests, slide bars bracket, drain cocks, outside steam pipes
    for s in(-1,1):
        ex.append(lathe([(.33,-.74),(.41,-.72),(.42,-.66),(.4,-.64),(.4,.64),(.42,.66),(.41,.72),(.33,.76),(.12,.79),(0,.8)],28,'Y',s*1.15,cz,YC,'p2'));ex.append(lathe([(.1,-.82),(.2,-.8),(.23,-.7),(.23,.7),(.2,.8),(.09,.83),(0,.84)],22,'Y',s*1.12,cz,YC+.62,'p2'));ex.append(box(.42,1.15,.5,s*1.1,cz,YC+.32,'p2',.05))
        ex+=[cyl(.02,.03,'Y',s*1.15+.35*math.cos(a*math.pi/5),cz+.77,YC+.35*math.sin(a*math.pi/5),'steel',6,.004) for a in range(10)];ex.append(lathe([(0,0),(.16,0),(.14,.04),(0,.06)],18,'Y',s*1.15,cz+.79,YC,'steel'))
        for y in(-.5,.5):ex.append(tube([(s*1.15,cz+y,YC-.4),(s*1.15,cz+y,YC-.52),(s*1.15,cz+.9,YC-.6)],.018,'metal',6))
        if not stream:ex.append(tube([(s*(sr*.72),cz-.0,BY+.35),(s*(sr*1.0+.1),cz-.0,BY-.05),(s*1.2,cz-.0,YC+1.0),(s*1.12,cz-.0,YC+.75)],.13,'p2',14))
        # reach rod, injector pipes, sand pipes, handrail with knobs
        ex.append(box(.03,AX[1]+1.6-2.6,.06,s*1.0,(AX[1]+1.6+2.6)/2,RB+.28,'steel',.008,1))
        if not stream:
            ex.append(tube([(s*.95,3.4,RB+.1),(s*1.0,4.6,RB+.14),(s*(BR+.02),6.2,RB+.2),(s*(BR+.06),6.6,BY-.1),(s*(BR+.0),6.75,BY+.12)],.032,'p3',7))
            hr=BR+.13;a=math.radians(28);X=s*hr*math.cos(a);Z=BY+hr*math.sin(a);ex.append(tube([(X,3.5,Z),(X,sbz+1.2,Z)],.02,'steel',7))
            for y in frange(3.9,sbz+1.2,1.15):ex.append(tube([(X,y,Z),(s*(BR-.05)*math.cos(a),y,BY+(BR-.05)*math.sin(a))],.014,'steel',5));ex.append(lathe([(0,-.032),(.03,-.015),(.03,.015),(0,.032)],8,'Y',X,y,Z,'steel'))
            for y in AX[:2]:ex.append(tube([(s*.42,3.3+(sbz-3.3)*.32,BY+BR+.1),(s*(BR+.03),3.3+(sbz-3.3)*.32,BY+.1),(s*(BR-.0),(y+RD),RB+.05),(s*.74,y+RD*.95,YA-RD*.55)],.02,'metal',5))
    if not stream:
        # air pump and lubricator on the left, turbo generator, whistle, safety valves
        ex+=[lathe([(0,-.45),(.13,-.44),(.14,-.38),(.14,-.1),(.08,-.08),(.08,.08),(.15,.1),(.15,.42),(.13,.45),(0,.46)],18,'Z',-1.18,sbz-.7,RB+.5,'black'),box(.26,.2,.3,1.22,cz-1.2,RB+.18,'black',.03),lathe([(0,0),(.12,.02),(.14,.12),(.14,.34),(.1,.42),(0,.44)],16,'Y',.35,y0+.9,BY+BR+.12,'black')]
        for x in(-.16,.16):ex.append(lathe([(0,0),(.09,0),(.09,.05),(.06,.07),(.06,.26),(.085,.28),(.085,.34),(.05,.37),(0,.37)],14,'Z',x,3.75,BY+BR+.03,'p3'))
        ex.append(lathe([(0,0),(.018,0),(.018,.16),(.05,.18),(.05,.36),(.02,.4),(0,.41)],12,'Z',-.38,3.5,BY+BR-.04,'p3'))
        bl=sbz-3.3;d+=[dome(.4,.72,3.3+bl*.62,BY,BR-.06,'p1','p3'),dome(.33,.55,3.3+bl*.32,BY,BR-.03,'p1','p1')]
        d.append(lathe([(.47,-.14),(.44,-.03),(.34,.1),(.29,.3),(.28,.62),(.31,.72),(.4,.78),(.42,.84),(.4,.9),(.3,.92),(.24,.9),(.23,.3),(0,.28)],30,'Z',0,sbz+.72,BY+sr-.03,'p2'))
    # headlamp on a bracket
    zl=BY+sr+(.22 if not stream else .0);L=[lathe([(0,-.3),(lamp*.55,-.28),(lamp,-.12),(lamp+.02,.08),(lamp+.045,.1),(lamp+.045,.14),(lamp,.15),(lamp-.02,.11),(lamp*.5,.05),(0,.03)],26,'Y',0,sbz+1.3,zl,['p2','steel','lamp'],[0,0,0,1,1,1,1,2,2]),box(.2,.3,.12,0,sbz+1.25,zl-lamp-.06,'p2',.02,1),cyl(.04,.1,'Z',0,sbz+1.2,zl+lamp+.04,'p2',10)]
    if not stream:d.append(join(L))
    for s in((-1,1) if not stream else ()):d.append(join([lathe([(0,-.16),(.1,-.15),(.11,-.02),(.13,0),(.13,.03),(.1,.04),(.08,.01),(0,.0)],16,'Y',s*.72,fz+.06,2.02,['black','lamp'],[0]*5+[1]*2),box(.03,.03,.16,s*.72,fz+.0,2.2,'black',.006,1)]))
    # smoke deflectors: curved plates on stays
    if defl:
        for s in(-1,1):
            v=[]
            for y in(sbz-.75,sbz+1.6):
                for i in range(9):t=i/8;v.append((s*(1.44-.3*max(0,t-.45)**1.5),y+(.42*t*t if y<sbz else -.22*t*t),RB+.05+1.5*t))
            f=[(i,i+1,9+i+1,9+i) for i in range(8)];o=obj('d',v,f,'p1');mod(o,'SOLIDIFY',thickness=.03,offset=0);apply(o);h=[o]
            for y in(sbz-.2,sbz+1.1):h.append(tube([(s*1.38,y,BY+.45),(s*(sr-.02)*.85,y,BY+.5)],.022,'steel',6))
            E=[tuple(o.data.vertices[i].co) for i in list(range(9))+list(range(17,8,-1))];h.append(tube(E,.02,'p3',5,True))
            h.append(tube([(s*1.47,sbz+1.35,RB+.4),(s*1.52,sbz+1.35,RB+.42),(s*1.5,sbz+1.33,RB+1.12),(s*1.44,sbz+1.33,RB+1.14)],.015,'steel',6));d.append(join(h))
    nx,nd=len(ex),len(d)
    # cab: a hollow shell with cut windows, gutter, ribbed roof with ventilator, steps and handrails
    zf=RB-.02;outer=box(2.78,2.95,2.32,0,1.9,zf+1.16,'p1',.05,2);outer=boolean(outer,box(2.66,2.9,2.4,0,1.80,zf+1.2,'cream',0));cut=[]
    for s in(-1,1):cut+=[prism(rrect(1.0,.8,.09,4),'X',s*1.0,s*1.8,'black',0,2.55,zf+1.66),prism(rrect(.95,1.75,.12,4),'X',s*1.0,s*1.8,'black',0,.78,zf+1.45),prism(rrect(.52,.66,.24,6),'Y',3.0,3.8,'black',s*.98,0,zf+1.72)]
    outer=boolean(outer,join(cut));back=[]
    ex.append(outer)
    for s in(-1,1):
        ex+=[ring('X',1.06,.86,.12,.05,s*1.385,s*1.41,'p3',0,2.55,zf+1.66),box(.012,.48,.78,s*1.36,2.78,zf+1.66,'glass',0),ring('Y',.56,.7,.26,.03,3.37,3.395,'p3',s*.98,0,zf+1.72),box(.5,.012,.62,s*.98,3.33,zf+1.72,'glass',0),box(.06,1.05,.045,s*1.42,2.55,zf+1.22,'p1',.012,1)]
        ex+=[box(.02,2.9,.03,s*1.395,1.9,zf+.32,'p3',.005,1),box(.02,2.9,.03,s*1.395,1.9,zf+2.2,'p3',.005,1)]
        for y in(.27,1.3):ex.append(tube([(s*1.4,y,zf+.35),(s*1.46,y,zf+.4),(s*1.46,y,zf+1.7),(s*1.4,y,zf+1.75)],.018,'steel',6))
        for k in range(3):ex.append(box(.36,.42,.035,s*1.22,.78,zf-.35-.36*k,'metal',.008,1))
        for q in(-.2,.2):ex.append(box(.035,.03,1.15,s*1.35,.78+q,zf-.6,'black',.006,1))
    ex+=[box(2.7,2.9,.08,0,1.85,zf+.02,'black',.01,1)]
    R=3.1;h0=zf+2.26;P=[];
    for i in range(15):a=math.radians(-29+58*i/14);P.append((R*math.sin(a),h0+R*math.cos(a)-R*math.cos(math.radians(29))))
    ex.append(obj('cl',[(x*.93,y,z-.05) for y in(.14,1.7,3.32) for x,z in P],[(j*15+i,j*15+15+i,j*15+16+i,j*15+i+1) for j in(0,1) for i in range(14)],'cream'));ex.append(prism([(x*.9,z-.02) for x,z in P]+[(1.36,zf+2.2),(-1.36,zf+2.2)],'Y',3.30,3.325,'cream'))
    v=[(x,y,z) for y in(.1,3.75) for x,z in P];o=obj('r',v,[(i,i+1,15+i+1,15+i) for i in range(14)],'p2');mod(o,'SOLIDIFY',thickness=.05,offset=1);apply(o);rf=[o]
    for y in(.18,1.0,1.9,2.8,3.66):rf.append(tube([(x,y,z+.045) for x,z in P],.02,'p2',5))
    rf+=[box(.75,.95,.1,0,1.9,h0+R*(1-math.cos(math.radians(29)))+.09,'p2',.03)];d.append(join(rf))
    for y in(.44,3.36):ex.append(prism([(x*.9,z-.01) for x,z in P]+[(1.36,zf+2.2),(-1.36,zf+2.2)][::1],'Y',y-.02,y+.02,'p1') if y>2 else box(2.7,.05,.12,0,y,zf+2.27,'p1',.01,1))
    if stream:
        drop(ex,nx);drop(d,nd);b=streamline(D,ex,d)
    P=[('b',b),('x',join([e for e in ex if e]))]
    if not stream:P.append(('b',join([sb,sad])))
    else:bpy.data.objects.remove(sb);bpy.data.objects.remove(sad)
    if stream:[bpy.data.objects.remove(o) for o in L]
    export(name,P+[('d',o) for o in d])
def ring(axis,w,h,r,t,d0,d1,m,x=0,y=0,z=0,n=5):
    A=rrect(w,h,r,n);B=rrect(w-2*t,h-2*t,max(r-t,.01),n);N=len(A);v=[]
    for d in(d0,d1):
        for P in(A,B):
            for a,b in P:v.append((d+x,a+y,b+z) if axis=='X' else (a+x,d+y,b+z))
    f=[]
    for i in range(N):j=(i+1)%N;f+=[(i,j,N+j,N+i),(2*N+i,2*N+j,3*N+j,3*N+i),(i,j,2*N+j,2*N+i),(N+i,N+j,3*N+j,3*N+i)]
    return obj('f',v,f,m)
def tender_s(name,L):
    RB=2.87;z0=1.72;H=RB-.02+2.15-z0;A=section(1.46,H,H*.68,under=.05,lean=.04,ex=2.5,n=12);ys=[.32,.42]+frange(1.0,L-.7,.55)+[L-.5,L-.4];b=ring_loft([[(x*(.97 if y in(.32,L-.4) else 1),y,z0+z) for x,z in A] for y in ys],'p1')
    b=boolean(b,box(2.25,L*.62,2.2,0,L*.5,z0+H+.35,'black',0));b=banded(b,[(RB+q*CH,RB+w*CH) for q,w in((.10,.155),(.50,.53))]);ex=[box(2.1,L-.4,.2,0,L/2,1.62,'black',.03),box(2.6,.16,.45,0,L-.1,1.58,'black',.03),box(2.6,.16,.45,0,.12,1.58,'black',.03)]
    for s in(-1,1):
        ex.append(box(.05,L-.8,.04,s*1.43,L/2,z0+.05,'p3',.01,1));ex.append(prism([(.35,-.32),(L-.35,-.32),(L-.35,.24),(.35,.24)],'X',s*1.0-.03,s*1.0+.03,'black',0,0,1.5))
        for y in(.5,L-.55):ex.append(tube([(s*1.44,y,2.0),(s*1.51,y,2.05),(s*1.51,y,3.7),(s*1.44,y,3.75)],.018,'steel',6))
        ex.append(lathe([(0,0),(.2,0),(.2,-.05),(.14,-.07),(.12,-.3),(.24,-.33),(.26,-.36),(0,-.4)],22,'Y',s*.9,.02,1.58,['black','steel'],[0,0,0,0,1,1,1]))
        for q in(-.2,.2):ex.append(tube([(s*.8+q,.3,1.9),(s*.8+q,.26,4.0),(s*.8+q,.5,4.6)],.016,'steel',5))
        for k in range(6):ex.append(tube([(s*.8-.2,.27,2.1+k*.36),(s*.8+.2,.27,2.1+k*.36)],.013,'steel',5))
    export(name,[('b',b),('x',join(ex)),('d',coal(L,1.08,L*.2,L*.6,z0+H-.62))],25)
def coal(L,w,y0,ln,z0):
    import random;random.seed(7);cl=[];nx,ny=7,int(ln*3.2);v=[]
    for j in range(ny+1):
        for i in range(nx+1):e=min(i,nx-i,j,ny-j);v.append((-w+2*w*i/nx,y0+ln*j/ny,z0+min(e,2)*.24+(random.random()-.5)*.14))
    cl.append(obj('coal',v,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],'black'))
    for k in range(int(L*20)):
        x,y=random.uniform(-w*.88,w*.88),random.uniform(y0+.2,y0+ln-.2);bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=random.uniform(.07,.17))
        for q in bm.verts:q.co*=random.uniform(.7,1.15)
        me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free();me.materials.append(mat('black'));o=bpy.data.objects.new('k',me);bpy.context.scene.collection.objects.link(o);cl.append(move(o,x,y,z0+.05+min((w-abs(x))*.6,.48)))
    return join(cl)
def tender(name,L):
    if name=='tn_stream':return tender_s(name,L)
    b=box(2.8,L-.8,1.95,0,L/2,2.68,'p1',.09,3);b=boolean(b,box(2.6,L*.66,1.2,0,L*.56,3.5,'black',0));b=slices(b,ys=frange(.9,L-.4,.6));ex=[]
    fl=[]
    for s in(-1,1):
        v=[(s*(1.38+.12*t*t),y,3.62+.3*t) for y in(.5,L-.5) for t in(0,.35,.7,1)];o=obj('f',v,[(i,i+1,5+i,4+i) for i in range(3)],'p1');mod(o,'SOLIDIFY',thickness=.03,offset=0);ex.append(apply(o));ex.append(tube([(s*1.5,.5,3.92),(s*1.5,L-.5,3.92)],.018,'p3',6))
        w,h=L-1.3,1.45;ex.append(ring('X',w,h,.18,.035,s*1.395,s*1.41,'p3',0,L/2,2.66));
        for y in(.32,L-.32):ex.append(tube([(s*1.36,y,1.9),(s*1.42,y,1.95),(s*1.42,y,3.4),(s*1.36,y,3.45)],.018,'steel',6))
        for y in frange(1.0,L-.6,.8):
            for z in(1.82,3.52):ex.append(cyl(.014,.02,'X',s*1.405,y,z,'p1',5,.003))
        o=prism([(.35,-.32),(L-.35,-.32),(L-.35,.24),(.35,.24)],'X',s*1.0-.03,s*1.0+.03,'black',0,0,1.5);ex.append(o)
        for k in range(2):ex.append(box(.34,.36,.035,s*1.28,L-.45,1.35-.33*k,'metal',.008,1))
    ex+=[box(2.1,L-.4,.2,0,L/2,1.62,'black',.03),box(2.75,.2,.5,0,.12,1.58,'yellow',.03),box(2.75,.16,.45,0,L-.1,1.58,'black',.03),cyl(.3,.12,'Z',.0,.75,3.72,'p1',22),cyl(.05,.08,'Z',0,.75,3.82,'steel',8)]
    for s in(-1,1):ex.append(lathe([(0,0),(.2,0),(.2,-.05),(.14,-.07),(.12,-.3),(.24,-.33),(.26,-.36),(0,-.4)],22,'Y',s*.9,.02,1.58,['yellow','steel'],[0,0,0,0,1,1,1]))
    for s in(-1,1):
        for q in(-.2,.2):ex.append(tube([(s*.9+q,.4,1.9),(s*.9+q,.36,3.95),(s*.9+q,.7,4.0)],.016,'steel',5))
        for k in range(5):ex.append(tube([(s*.9-.2,.385,2.1+k*.36),(s*.9+.2,.385,2.1+k*.36)],.013,'steel',5))
    import random;random.seed(7);cl=[]
    N=(7,int(L*2.2));v=[];f=[]
    for j in range(N[1]+1):
        for i in range(N[0]+1):x=-1.28+2.56*i/N[0];y=L*.235+L*.65*j/N[1];edge=min(i,N[0]-i,j,N[1]-j);v.append((x,y,3.35+min(edge,2)*.27+(random.random()-.5)*.16))
    f=[(j*(N[0]+1)+i,j*(N[0]+1)+i+1,(j+1)*(N[0]+1)+i+1,(j+1)*(N[0]+1)+i) for j in range(N[1]) for i in range(N[0])];cl.append(obj('coal',v,f,'black'))
    for k in range(int(L*22)):
        x,y=random.uniform(-1.15,1.15),random.uniform(L*.26,L*.86);r=random.uniform(.07,.17);z=3.42+min((1.28-abs(x))*.6,.55);v=[];bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=r)
        for q in bm.verts:q.co*=random.uniform(.7,1.15)
        me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free();me.materials.append(mat('black'));o=bpy.data.objects.new('k',me);bpy.context.scene.collection.objects.link(o);cl.append(move(o,x,y,z))
    export(name,[('b',b),('x',join(ex)),('d',join(cl))],25)
def all_steam():
    steam('st_steam',3,.75,1);steam('st_crimson',3,.85,2);steam('st_stream',3,.95,2,stream=True);steam('st_green',3,.9,2,defl=True);steam('st_giant',4,.85,2,defl=True,lamp=.3)
def all_rest():
    for n,l in(('steam',7.6),('crimson',8.4),('stream',9.2),('green',8.8),('giant',12.5)):tender('tn_'+n,l)
    export('drv',pwheel(.85,16,True));export('sml',pwheel(.48,10,False))
