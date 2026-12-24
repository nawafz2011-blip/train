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
def steam(name,n,RD,lead,defl=False,stream=False,lamp=.21):
    D=dims(n,RD);YA,YC,AX,cz,fz,sbz,BY,RB,BR=[D[k] for k in('YA','YC','AX','cz','fz','sbz','BY','RB','BR')];ex=[];d=[];y0=3.3
    # frames, stretchers, ash pan
    for s in(-1,1):
        P=[(.6,YA-.32),(AX[0]-RD-.2,YA-.32),(AX[0]-RD,YA-.05),(AX[-1]+RD+.1,YA-.05),(AX[-1]+RD+.4,YA-.3),(fz-.2,YA-.2),(fz-.05,1.5),(fz-.05,YA+.45),(cz-.6,YA+.62),(.6,YA+.42)];ex.append(prism(P,'X',s*.52-.03,s*.52+.03,'black'))
    ex+=[box(1.0,.3,.5,0,y,YA+.15,'black',.03) for y in frange(2.4,fz-1,1.7)];ex.append(prism([(-.75,.9),(.75,.9),(.55,0),(-.55,0)],'Y',2.2,3.5,'black',0,0,1.25))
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
    for y in(.06,1.44):
        for i in range(26):
            a=math.radians(-30+240*i/25);o=box(.03,.03,.02,0,0,0,'p2',0);o.data.transform(Matrix.Translation((math.cos(a)*sr,sbz+y,BY+math.sin(a)*sr))@Matrix.Rotation(-(a-math.pi/2),4,'Y'));ex.append(o)
    dr=sr*.80;yd=sbz+1.55;ex.append(lathe([(sr-.1,0),(dr+.03,.012),(dr+.03,.0),(dr+.02,.045),(dr*.96,.075),(dr*.6,.135),(dr*.25,.165),(0,.17)],44,'Y',0,yd,BY,'p2'))
    ex.append(tube([(dr*1.0*math.cos(a*math.pi/20),yd+.05,BY+dr*1.0*math.sin(a*math.pi/20)) for a in range(40)],.014,'steel',5,True))
    for z in(-.27,.27):
        w=math.sqrt(dr*dr-z*z);ex.append(tube([(-w-.06,yd+.05,BY+z),(-w*.7,yd+.115,BY+z),(-w*.2,yd+.175,BY+z),(w*.35,yd+.172,BY+z)],.022,'steel',6));ex.append(cyl(.04,.16,'Z',-w-.05,yd+.06,BY+z,'steel',10))
    ex+=[cyl(.05,.09,'Y',0,yd+.2,BY,'steel',12),tube([(0,yd+.22,BY),(.12,yd+.23,BY-.2)],.016,'steel',6),tube([(0,yd+.25,BY),(-.05,yd+.26,BY-.24)],.016,'steel',6)]
    P=[(-.62,yd+.09,BY+dr*.72)]+[(x,yd+.13,BY+dr*.72+.06*(1-(x/.6)**2)) for x in(-.5,-.25,0,.25,.5)]+[(.62,yd+.09,BY+dr*.72)];ex.append(tube(P,.017,'steel',6))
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
    for s in(-1,1):d.append(join([lathe([(0,-.16),(.1,-.15),(.11,-.02),(.13,0),(.13,.03),(.1,.04),(.08,.01),(0,.0)],16,'Y',s*.72,fz+.06,2.02,['black','lamp'],[0]*5+[1]*2),box(.03,.03,.16,s*.72,fz+.0,2.2,'black',.006,1)]))
    # smoke deflectors: curved plates on stays
    if defl:
        for s in(-1,1):
            v=[]
            for y in(sbz-.75,sbz+1.6):
                for i in range(9):t=i/8;v.append((s*(1.44-.3*max(0,t-.45)**1.5),y+(.25*t if y<sbz else -.12*t),RB+.05+1.85*t))
            f=[(i,i+1,9+i+1,9+i) for i in range(8)];o=obj('d',v,f,'p1');mod(o,'SOLIDIFY',thickness=.03,offset=0);apply(o);h=[o]
            for y in(sbz-.2,sbz+1.1):h.append(tube([(s*1.38,y,BY+.45),(s*(sr-.02)*.85,y,BY+.5)],.022,'steel',6))
            h.append(tube([(s*1.47,sbz+1.35,RB+.4),(s*1.52,sbz+1.35,RB+.42),(s*1.5,sbz+1.33,RB+1.35),(s*1.44,sbz+1.33,RB+1.37)],.015,'steel',6));d.append(join(h))
    # cab: a hollow shell with cut windows, gutter, ribbed roof with ventilator, steps and handrails
    zf=RB-.02;outer=box(2.78,2.95,2.32,0,1.9,zf+1.16,'p1',.05,2);outer=boolean(outer,box(2.66,2.9,2.4,0,1.80,zf+1.2,'black',0));cut=[]
    for s in(-1,1):cut+=[prism(rrect(1.0,.8,.09,4),'X',s*1.0,s*1.8,'black',0,2.55,zf+1.66),prism(rrect(.95,1.75,.12,4),'X',s*1.0,s*1.8,'black',0,.78,zf+1.45),prism(rrect(.52,.66,.24,6),'Y',3.0,3.8,'black',s*.98,0,zf+1.72)]
    outer=boolean(outer,join(cut));back=[]
    ex.append(outer)
    for s in(-1,1):
        ex+=[ring('X',1.06,.86,.12,.05,s*1.385,s*1.41,'p3',0,2.55,zf+1.66),box(.012,.48,.78,s*1.36,2.78,zf+1.66,'glass',0),ring('Y',.56,.7,.26,.03,3.37,3.395,'p3',s*.98,0,zf+1.72),box(.5,.012,.62,s*.98,3.33,zf+1.72,'glass',0),box(.06,1.05,.045,s*1.42,2.55,zf+1.22,'p1',.012,1)]
        ex+=[box(.02,2.9,.03,s*1.395,1.9,zf+.32,'p3',.005,1),box(.02,2.9,.03,s*1.395,1.9,zf+2.2,'p3',.005,1)]
        for y in(.27,1.3):ex.append(tube([(s*1.4,y,zf+.35),(s*1.46,y,zf+.4),(s*1.46,y,zf+1.7),(s*1.4,y,zf+1.75)],.018,'steel',6))
        for k in range(3):ex.append(box(.36,.42,.035,s*1.22,.78,zf-.35-.36*k,'metal',.008,1))
        for q in(-.2,.2):ex.append(box(.035,.03,1.15,s*1.35,.78+q,zf-.6,'black',.006,1))
    ex+=[box(2.7,2.9,.08,0,1.85,zf+.02,'black',.01,1),lathe([(0,0),(.88,0),(.9,-.05),(.88,-.08),(0,-.1)],30,'Y',0,3.28,BY-.1,'black')]
    for x,z in((-.35,.45),(.0,.55),(.35,.45)):ex.append(lathe([(0,0),(.11,0),(.11,-.05),(.09,-.055),(0,-.05)],16,'Y',x,3.18,BY+z,['p3','lamp'],[0,0,0,1]))
    R=3.1;h0=zf+2.26;P=[];
    for i in range(15):a=math.radians(-29+58*i/14);P.append((R*math.sin(a),h0+R*math.cos(a)-R*math.cos(math.radians(29))))
    v=[(x,y,z) for y in(.1,3.75) for x,z in P];o=obj('r',v,[(i,i+1,15+i+1,15+i) for i in range(14)],'p2');mod(o,'SOLIDIFY',thickness=.05,offset=1);apply(o);rf=[o]
    for y in(.18,1.0,1.9,2.8,3.66):rf.append(tube([(x,y,z+.045) for x,z in P],.02,'p2',5))
    rf+=[box(.75,.95,.1,0,1.9,h0+R*(1-math.cos(math.radians(29)))+.09,'p2',.03)];d.append(join(rf))
    for y in(.44,3.36):ex.append(prism([(x*.9,z-.01) for x,z in P]+[(1.36,zf+2.2),(-1.36,zf+2.2)][::1],'Y',y-.02,y+.02,'p1') if y>2 else box(2.7,.05,.12,0,y,zf+2.27,'p1',.01,1))
    if stream:
        # smooth casing: elliptical body flowing into a round nose
        H=BY+1.28-RB;ys=[3.3,4.2]+frange(5,sbz-.2,.6)+[sbz];S=section(1.43,H,H*.60,under=.03,lean=.04,ex=2.15);rows=[]
        S2=[];
        for i in range(len(S)):
            a,b=S[i],S[(i+1)%len(S)];S2.append(a)
            for q in sorted([c*H for c in(.17,.2,.5,.54)],reverse=b[1]<a[1]):
                if min(a[1],b[1])+1e-4<q<max(a[1],b[1])-1e-4:t=(q-a[1])/(b[1]-a[1]);S2.append((a[0]+(b[0]-a[0])*t,q))
        N=len(S2);rows=[1 if H*.17<=(S2[i][1]+S2[(i+1)%N][1])/2<=H*.2 or H*.5<=(S2[i][1]+S2[(i+1)%N][1])/2<=H*.54 else 0 for i in range(N)]
        Rg=[[(x,y,RB+z) for x,z in S2] for y in ys]
        for i in range(1,17):
            t=1-(1-i/16)**1.6;w=max(1e-3,1-t**2.2)**.5;Rg.append([(x*max(w,.01),sbz+1.95*t,RB+H*.42+(z-H*.42)*max(w**1.1,.01)) for x,z in S2])
        v=[p for r in Rg for p in r];f=[];fm=[]
        for j in range(len(Rg)-1):
            for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i));fm.append(rows[i])
        f.append(tuple(range(N)));fm.append(0);b=clean(obj('c',v,f,['p1','p3'],fm))
        ex.append(lathe([(0,0),(.3,.0),(.33,.05),(.3,.1),(.22,.06),(0,.02)],28,'Y',0,sbz+1.86,RB+H*.46,['steel','lamp'],[0,0,0,1,1]));d.append(lathe([(.3,-.1),(.34,0),(.32,.14),(.24,.15),(.22,0),(0,-.02)],26,'Z',0,sbz+.72,RB+H,'p2'))
        for s in(-1,1):
            for k in range(5):ex.append(box(.02,1.0,.03,s*1.43,4.6+0*k,RB+H*.62+.07*k,'black',.004,1))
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
def tender(name,L):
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
