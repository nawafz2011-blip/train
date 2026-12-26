# Two small tank engines after real British prototypes, and short four-wheeled stock for them.
#  tk_e2     : six-coupled side tank engine, proportions of the LB&SCR E2 class of 1913 (4 ft 6 in wheels, 16 ft wheelbase, about 33 ft long)
#  tk_saddle : four-coupled saddle tank works engine with outside cylinders
from lib import *
from steam import frange,move,bolts,dome,ring,drop,coal
RAIL=.9
E2=dict(RD=.686,AX=[2.4,5.07,7.28],RB=2.3,BY=3.34,BR=.7,y0=.4,y1=9.35,cab=(1.55,3.4),sb=(7.05,8.35))
SD=dict(RD=.53,AX=[2.2,4.05],RB=2.1,BY=3.02,BR=.56,y0=.35,y1=6.85,cab=(.45,2.55),sb=(5.15,6.15))
def roof(d,y0,y1,z,m='p2',R=3.1,ang=28,x=1):
    P=[(x*R*math.sin(math.radians(-ang+2*ang*i/16)),z+R*math.cos(math.radians(-ang+2*ang*i/16))-R*math.cos(math.radians(ang))) for i in range(17)]
    o=obj('r',[(x,y,q) for y in(y0,y1) for x,q in P],[(i,i+1,18+i,17+i) for i in range(16)],m);mod(o,'SOLIDIFY',thickness=.05,offset=1);apply(o)
    L=[o]+[tube([(x,y,q+.045) for x,q in P],.02,m,5) for y in(y0+.05,(y0+y1)/2,y1-.05)];d.append(join(L));return P
def rail(ex,x,y0,z0,z1,out=.06,m='steel'):ex.append(tube([(x,y0,z0),(x+out,y0,z0+.05),(x+out,y0,z1-.05),(x,y0,z1)],.018,m,6))
def beam(ex,d,y,q,z=1.93,w=2.5):
    ex.append(box(w,.14,.46,0,y,z,'yellow',.025))
    for s in(-1,1):
        o=lathe([(0,0),(.19,0),(.19,.05),(.14,.07),(.115,.28),(.08,.29),(.08,.38),(.22,.4),(.24,.43),(.22,.46),(0,.48)],24,'Y',0,0,0,['yellow','steel'],[0]*4+[1]*6)
        if q<0:o.data.transform(Matrix.Rotation(math.pi,4,'Z'))
        d.append(move(o,s*.87,y+q*.06,z));ex+=[cyl(.016,.03,'Y',s*.87+.155*math.cos(a*math.pi/3),y+q*.09,z+.155*math.sin(a*math.pi/3),'metal',6,.004) for a in range(6)]
    ex+=[tube([(0,y+q*.06,z),(0,y+q*.26,z),(0,y+q*.34,z-.08),(0,y+q*.28,z-.16)],.036,'metal',8),tube([(.42,y+q*.06,z+.1),(.42,y+q*.2,z+.08),(.42,y+q*.23,z-.2),(.4,y+q*.16,z-.42)],.03,'black',8)]
def lamp(d,x,y,z,q=1):
    o=lathe([(0,-.13),(.09,-.12),(.1,.05),(.105,.07),(.085,.09),(.07,.07),(0,.06)],18,'Y',0,0,0,['black','lamp' if q>0 else 'tail'],[0]*5+[1])
    if q<0:o.data.transform(Matrix.Rotation(math.pi,4,'Z'))
    d.append(join([move(o,x,y,z),box(.03,.03,.2,x,y-q*.03,z-.15,'black',.005,1),cyl(.05,.07,'Z',x,y-q*.03,z+.13,'black',10)]))
def cabin(D,ex,d,back,open_=False):
    y0,y1=D['cab'];z=D['RB']-.02;L=y1-y0;W=2.6;m=(y0+y1)/2
    o=box(W,L,2.32,0,m,z+1.16,'p1',.045,2);o=boolean(o,box(W-.12,L-.12+(1 if open_ else 0),2.5,0,m-(.5 if open_ else 0),z+1.2,'cream',0));cut=[]
    dy=y0+(.62 if back else .52 if open_ else .75)
    for s in(-1,1):
        cut+=[prism([(-.33,.09),(.33,.09),(.33,1.12),(.38,1.19),(.66,1.19),(.74,1.24),(.77,1.34),(.77,1.88),(.72,2.0),(.6,2.05),(-.2,2.05),(-.29,2.0),(-.33,1.9)],'X',s*1.0,s*1.8,'black',0,dy,z),prism(rrect(.5,.64,.24,7),'Y',y1-.4,y1+.3,'black',s*.94,0,z+1.76),]+([] if open_ else [prism(rrect(.44,.5,.2,6),'Y',y0-.3,y0+.4,'black',s*.62,0,z+1.78)])
    o=boolean(o,join(cut));ex.append(o)
    for s in(-1,1):
        ex+=[ring('Y',.54,.68,.26,.03,y1,y1+.02,'p3',s*.94,0,z+1.76),box(.46,.012,.6,s*.94,y1-.05,z+1.76,'glass',0)]+([] if open_ else [ring('Y',.48,.54,.22,.03,y0-.02,y0,'p3',s*.62,0,z+1.78),box(.42,.012,.48,s*.62,y0+.05,z+1.78,'glass',0)])
        ex+=[ring('X',1.2,.92,.18,.03,s*(W/2),s*(W/2+.015),'p3',0,dy+.2,z+1.62)] if 0 else []
        for y in(dy-.38,dy+.38):rail(ex,s*(W/2),y,z+.2,z+1.1,s*.06)
        for k in range(2):ex.append(box(.34,.44,.035,s*1.14,dy,z-.38-.38*k,'metal',.008,1))
        for q in(-.2,.2):ex.append(box(.035,.03,.8,s*1.26,dy+q,z-.42,'black',.006,1))
        for zz in(.34,2.2):ex.append(box(.016,L-.12,.028,s*(W/2+.003),m,z+zz,'p3',.004,1)) if zz>1 else None
    ex=[e for e in ex if e];ex.append(box(W-.1,L,.07,0,m,z+.02,'black',.01,1))
    P=roof(d,y0-.2,y1+.22,z+2.26)
    for y in((y1-.03,) if open_ else (y0+.03,y1-.03)):ex.append(prism([(x*.88,q-.015) for x,q in P]+[(1.27,z+2.2),(-1.27,z+2.2)],'Y',y-.025,y+.025,'p1'))
    ex.append(obj('cl',[(x*.9,y,q-.05) for y in(y0+.05,y1-.05) for x,q in P],[(17+i,18+i,i+1,i) for i in range(16)],'cream'));return ex
def frames(D,ex):
    y0,y1,RB=D['y0'],D['y1'],D['RB'];AX=D['AX'];RD=D['RD'];YA=RAIL+RD
    for s in(-1,1):
        P=[(y0+.1,1.55),(AX[0]-RD-.1,1.55),(AX[0]-RD*.6,YA-.3),(AX[-1]+RD*.6,YA-.3),(AX[-1]+RD+.1,1.5),(y1-.05,1.5),(y1-.05,RB-.05),(y0+.1,RB-.05)];ex.append(prism(P,'X',s*.52-.03,s*.52+.03,'black'))
        ex+=[box(.68,y1-y0,.045,s*.95,(y0+y1)/2,RB,'black',.01,1),box(.04,y1-y0,.17,s*1.27,(y0+y1)/2,RB-.07,'p1',.012,2),box(.045,y1-y0,.022,s*1.276,(y0+y1)/2,RB-.03,'p3',.005,1)]
        for y in AX:ex+=[box(.12,.34,.36,s*.6,y,YA,'black',.02),tube([(s*.62,y-.42,YA+.36),(s*.62,y,YA+.28),(s*.62,y+.42,YA+.36)],.035,'metal',6)]
        for y in(y1-.55,):
            ex+=[box(.32,.36,.035,s*1.12,y,RB-.4,'metal',.008,1),box(.03,.3,.42,s*1.24,y,RB-.21,'black',.006,1)]
        # brake blocks and sand pipes
        for y in AX:ex.append(box(.1,.09,.4,s*.72,y-RD-.06,YA,'black',.02));
        ex.append(tube([(s*.7,AX[-1]+RD+.2,RB),(s*.72,AX[-1]+RD+.12,YA-.1),(s*.72,AX[-1]+RD*.75,RAIL+.12)],.022,'metal',6))
    ex+=[box(1.0,.25,.4,0,y,YA+.05,'black',.03) for y in AX];ex.append(box(1.3,y1-y0-.2,.05,0,(y0+y1)/2,RB-.03,'black',.01,1))
def boiler(D,ex,d,saddle):
    BR,BY,RB=D['BR'],D['BY'],D['RB'];c=D['cab'][1];a,e=D['sb'];B0=BR;BR=D.get('B1',BR);sr=BR+.05
    b=lathe([(B0,c-.03),(B0,D.get('fb',c)),(BR,a+.05)],48,'Y',0,0,BY,'p1');b=slices(b,ys=frange(c+.2,a,.45))
    if not saddle:
        for y in[c+.12]+frange(c+1.3,a-.2,1.15):f=D.get('fb',c);R_=B0+(BR-B0)*max(0,min(1,(y-f)/(a+.05-f)));ex.append(lathe([(R_+.002,-.028),(R_+.016,-.028),(R_+.016,.028),(R_+.002,.028)],48,'Y',0,y,BY,'p3',None,False))
    sb=lathe([(sr,a),(sr,e-.06),(sr-.03,e-.01),(sr-.1,e)],48,'Y',0,0,BY,'p2');sad=prism([(-sr*.86,-.35),(sr*.86,-.35),(.62,RB-BY),(-.62,RB-BY)],'Y',a+.06,e-.1,'p2',0,0,BY)
    for y in(a+.06,e-.12):
        for i in range(24):
            q=math.radians(-28+236*i/23);o=box(.026,.026,.02,0,0,0,'p2',0);o.data.transform(Matrix.Translation((math.cos(q)*sr,y,BY+math.sin(q)*sr))@Matrix.Rotation(-(q-math.pi/2),4,'Y'));ex.append(o)
    # dished door on strap hinges, handrail over it, dart and two handles
    dr=sr*.79;ex.append(lathe([(dr+.02,0),(dr+.02,.03),(dr*.96,.06),(dr*.6,.115),(dr*.25,.14),(0,.145)],44,'Y',0,e-.02,BY,'p2'))
    for z in(-.2,.2):
        w=math.sqrt(dr*dr-z*z);ex+=[tube([(-w-.05,e+.02,BY+z),(-w*.6,e+.085,BY+z),(0,e+.125,BY+z),(w*.3,e+.12,BY+z)],.018,'p2',6),cyl(.033,.13,'Z',-w-.04,e+.03,BY+z,'steel',10)]
    ex+=[cyl(.045,.08,'Y',0,e+.15,BY,'steel',12),tube([(0,e+.17,BY),(.1,e+.18,BY-.17)],.014,'steel',6),tube([(0,e+.2,BY),(-.05,e+.21,BY-.2)],.014,'steel',6)]
    ex.append(tube([(sr*1.06*math.cos(math.radians(q)),e-.02,BY+sr*1.06*math.sin(math.radians(q))) for q in range(28,153,8)],.016,'steel',6))
    # chimney with a rolled lip
    cy=a+.62;h=D.get('ch',.98 if not saddle else 1.02);d.append(lathe([(.44,-.12),(.41,-.03),(.31,.09),(.25,.24),(.225,.5),(.215,h-.2),(.225,h-.14),(.29,h-.09),(.305,h-.04),(.28,h),(.2,h),(.18,h-.1),(.18,.3),(0,.28)],30,'Z',0,cy,BY+sr-.03,'p2'));return b,join([sb,sad])
def cylinders(D,ex):
    YC=RAIL+D['RD']+.02;cz=D.get('cz',5.72);k=D.get('cr',1);YC+=0
    for s in(-1,1):
        ex+=[lathe([(.1,-.6),(.26,-.58),(.31,-.55),(.31,-.48),(.29,-.46),(.29,.46),(.31,.48),(.31,.55),(.26,.58),(.1,.62),(0,.63)],28,'Y',s*1.08,cz,YC,'p1'),box(.4,.92,.42,s*.98,cz,YC+.3,'p1',.04),box(.34,.7,.26,s*1.0,cz,YC+.55,'p1',.04)]
        ex+=[lathe([(.312,-.02),(.32,-.02),(.32,.02),(.312,.02)],28,'Y',s*1.08,cz+q,YC,'p3',None,False) for q in(-.3,.3)]
        ex+=[cyl(.017,.03,'Y',s*1.08+.25*math.cos(a*math.pi/4),cz+.6,YC+.25*math.sin(a*math.pi/4),'steel',6,.004) for a in range(8)]
        ex.append(box(.1,.06,.5,s*1.0,4.72,YC,'black',.015))
        for y in(-.38,.38):ex.append(tube([(s*1.08,cz+y,YC-.28),(s*1.08,cz+y,YC-.38),(s*1.08,cz+.75,YC-.44)],.015,'metal',6))
def safety(ex,y,z,m='p3'):
    ex.append(box(.34,.26,.06,0,y,z,m,.02))
    for x in(-.09,.09):ex.append(lathe([(0,0),(.07,0),(.07,.05),(.045,.07),(.045,.26),(.065,.28),(.065,.33),(.03,.36),(0,.36)],14,'Z',x,y,z,m))
    ex.append(box(.03,.7,.03,0,y-.25,z+.36,'steel',.006,1))
def whistle(ex,x,y,z):ex.append(lathe([(0,0),(.018,0),(.018,.14),(.048,.16),(.048,.32),(.02,.36),(0,.37)],12,'Z',x,y,z,'p3'))
def e2():
    D=E2;ex=[];d=[];RB,BY,BR=D['RB'],D['BY'],D['BR'];y0,y1=D['y0'],D['y1'];c0,c1=D['cab'];frames(D,ex);beam(ex,d,y1,1);beam(ex,d,y0,-1);ex=cabin(D,ex,d,True);b,sm=boiler(D,ex,d,False)
    # long side tanks carried forward to the smokebox, the front of the lower edge cut away as on the second batch
    T0,T1=c1-.03,7.55;H=1.16;tk=[]
    for s in(-1,1):
        o=prism([(T0,0),(6.15,0),(6.45,.42),(T1,.42),(T1,H),(T0,H)],'X',s*.66,s*1.29,'p1',0,0,RB+.02);mod(o,'BEVEL',width=.035,segments=3,limit_method='ANGLE');apply(o);o=slices(o,ys=frange(T0+.3,T1-.05,.5));tk.append(o)
        x=s*1.296
        for z in(.1,H-.1):ex.append(box(.012,(6.0 if z<.4 else T1-.1)-T0-.1,.024,x,((6.0 if z<.4 else T1-.1)+T0+.1)/2,RB+.02+z,'p3',.003,1))
        ex+=[box(.012,.024,H-.2,x,T0+.1,RB+.02+H/2,'p3',.003,1),box(.012,.024,H-.62,x,T1-.1,RB+.02+.42+(H-.42)/2,'p3',.003,1),tube([(x,6.0,RB+.12),(x,6.28,RB+.5),(x,T1-.1,RB+.52)],.012,'p3',5)]
        ex+=[cyl(.2,.07,'Z',s*.98,T1-.65,RB+H+.05,'p1',22),box(.05,.3,.03,s*.98,T1-.65,RB+H+.1,'steel',.008,1),tube([(s*1.2,T0+.2,RB+H+.09),(s*1.2,T1-.2,RB+H+.09)],.018,'steel',6)]
        ex+=[tube([(s*1.2,y,RB+H),(s*1.2,y,RB+H+.09)],.013,'steel',5) for y in frange(T0+.25,T1-.1,1.2)]
        for i in range(9):ex.append(cyl(.012,.015,'X',x-s*.004,T0+.04,RB+.12+i*.12,'p1',5,.003))
        # guard irons
        ex+=[box(.05,.06,.75,s*.72,y1-.12,1.35,'black',.012)]
        lamp(d,s*.72,y1-.12,RB+.34)
    # bunker with coal rails
    o=box(2.5,c0-y0-.12,1.36,0,(c0+y0)/2+.02,RB+.68,'p1',.05,3);o=boolean(o,box(2.26,c0-y0-.4,1.4,0,(c0+y0)/2,RB+1.0,'black',0));o=slices(o,zs=(RB+.35,RB+.8),ys=(.9,));tk.append(o);d.append(coal(3,1.05,y0+.22,c0-y0-.42,RB+.95))
    for z in(1.46,1.6):ex.append(tube([(-1.2,c0,RB+z),(-1.2,y0+.14,RB+z),(1.2,y0+.14,RB+z),(1.2,c0,RB+z)],.02,'black',6))
    for x,y in((-1.2,y0+.14),(1.2,y0+.14),(0,y0+.14),(-1.2,1.1),(1.2,1.1)):ex.append(tube([(x,y,RB+1.3),(x,y,RB+1.62)],.015,'black',5))
    ex+=[box(2.3,.012,.024,0,y0+.075,RB+z,'p3',.003,1) for z in(.14,1.2)];lamp(d,.8,y0+.02,RB+.5,-1);lamp(d,-.8,y0+.02,RB+.5,-1)
    # dome, safety valves, whistle, pump on the smokebox side, handrails, pipes
    d.append(dome(.33,.62,5.15,BY,BR-.05,'p1','p3'));safety(ex,3.85,BY+BR+.0);whistle(ex,-.35,3.6,BY+BR-.06)
    for s in(-1,1):
        X=s*(BR+.12)*math.cos(.62);Z=BY+(BR+.12)*math.sin(.62);ex.append(tube([(X,7.5,Z),(X,8.3,Z)],.018,'steel',6))
        ex.append(tube([(s*.66,4.0,RB+H+.1),(s*.6,4.6,BY+.55),(s*.62,6.2,BY+.5),(s*.7,6.5,BY+.2)],.026,'p3',7))
    ex+=[lathe([(0,-.42),(.12,-.41),(.13,-.36),(.13,-.08),(.07,-.06),(.07,.06),(.14,.08),(.14,.38),(.12,.41),(0,.42)],18,'Z',.98,7.85,RB+.45,'black')]
    export('tk_e2',[('b',b),('b',sm),('b',join(tk)),('x',join([e for e in ex if e]))]+[('d',o) for o in d])
def saddle():
    D=SD;ex=[];d=[];RB,BY,BR=D['RB'],D['BY'],D['BR'];y0,y1=D['y0'],D['y1'];c0,c1=D['cab'];frames(D,ex);beam(ex,d,y1,1);beam(ex,d,y0,-1);ex=cabin(D,ex,d,False);b,sm=boiler(D,ex,d,True);cylinders(D,ex)
    # the saddle: a flat-sided water tank with rounded shoulders bent over the boiler
    T0,T1=c1+.02,5.1;hw=.8;top=BY+.86;bot=BY-.3;R=.42
    S=[(-hw,bot)]+[(-hw+R-R*math.cos(a),top-.1-R+R*math.sin(a)) for a in[math.pi/2*i/8 for i in range(9)]]
    S+=[(x,top-.1+.1*(1-(x/(hw-R))**2)) for x in(-.2,0,.2)]+[(-x,z) for x,z in reversed(S[1:10])]+[(hw,bot),(hw-.14,bot)]+[((BR+.02)*math.cos(math.radians(q)),BY+(BR+.02)*math.sin(math.radians(q))) for q in range(-14,195,13)]+[(-hw+.14,bot)]
    o=prism(S,'Y',T0,T1,'p1');mod(o,'BEVEL',width=.03,segments=2,limit_method='ANGLE',angle_limit=1.0);apply(o);o=slices(o,ys=frange(T0+.3,T1-.1,.45))
    A=S[:22]
    for y in(T0+.12,T1-.12):ex.append(tube([(x*1.004,y,z+.003) for x,z in A if z>bot+.1],.012,'p3',5))
    for s in(-1,1):
        ex.append(tube([(s*hw*1.003,T0+.12,bot+.12),(s*hw*1.003,T1-.12,bot+.12)],.012,'p3',5));Z=BY+.12;ex.append(tube([(s*(hw+.07),T0+.1,Z),(s*(hw+.07),T1-.1,Z)],.018,'steel',7))
        for y in(T0+.3,(T0+T1)/2,T1-.3):ex+=[tube([(s*hw,y,Z),(s*(hw+.07),y,Z)],.013,'steel',5),lathe([(0,-.03),(.028,-.014),(.028,.014),(0,.03)],8,'Y',s*(hw+.07),y,Z,'steel')]
        ex+=[tube([(s*.5,T1-.3,bot+.02),(s*.62,T1-.35,bot-.2),(s*.62,3.4,RB+.12),(s*.7,2.7,RB+.1)],.028,'p3',7),box(.34,.42,.36,s*.98,4.75,RB+.2,'p1',.03),cyl(.07,.05,'Z',s*.98,4.75,RB+.4,'p3',12)]
        lamp(d,s*.7,y1-.12,RB+.34);lamp(d,s*.8,y0+.02,RB+.34,-1)
    ex+=[cyl(.21,.08,'Z',0,T1-.6,top+.03,'p1',22),box(.06,.34,.035,0,T1-.6,top+.09,'steel',.008,1),box(1.9,.1,.5,0,.52,RB+.27,'p1',.02)]
    d.append(dome(.26,.5,3.75,BY,top-BY-.03,'p1','p3'));safety(ex,2.85,top-.01);whistle(ex,-.4,2.75,top-.12)
    export('tk_saddle',[('b',b),('b',sm),('b',o),('x',join([e for e in ex if e]))]+[('d',q) for q in d])
def under(L,ax,ex,w=2.3):
    """four-wheel running gear: solebars, axleguards, leaf springs, buffers, hook, brake rigging"""
    for s in(-1,1):
        ex.append(box(.1,L-.2,.26,s*.98,L/2,1.98,'p3',.02))
        for y in ax:
            ex+=[prism([(y-.34,.02),(y+.34,.02),(y+.13,-.62),(y-.13,-.62)],'X',s*.93-.015,s*.93+.015,'black',0,0,1.9),box(.16,.24,.24,s*1.0,y,1.36,'black',.03),cyl(.085,.03,'X',s*1.09,y,1.36,'metal',14)]
            for k in range(4):ex.append(tube([(s*1.0,y-.5+k*.1,1.72-k*.035),(s*1.0,y,1.56-k*.03),(s*1.0,y+.5-k*.1,1.72-k*.035)],.02,'metal',4))
            ex+=[box(.1,.09,.34,s*.72,y+q*.55,1.36,'black',.02) for q in(-1,1)]
        ex.append(tube([(s*1.02,L*.5-.7,1.62),(s*1.05,L*.5+1.0,1.5)],.022,'metal',5))
    for y,q in((0,-1),(L,1)):
        ex.append(box(w,.12,.32,0,y-q*.08,1.95,'p3',.02));ex.append(tube([(0,y,1.93),(0,y+q*.14,1.93),(0,y+q*.2,1.84)],.033,'metal',7))
        for s in(-1,1):ex+=[cyl(.12,.1,'Y',s*.86,y+q*.02,1.93,'dark',16),cyl(.065,.3,'Y',s*.86,y+q*.18,1.93,'metal',12),cyl(.2,.05,'Y',s*.86,y+q*.33,1.93,'metal',20)]
def coach4():
    L=8.8;ex=[];cut=[];ax=(2.0,6.8);under(L,ax,ex);z=2.1;H=2.12;W=2.6;b=box(W,L-.1,H,0,L/2,z+H/2,'p1',.05,3);b=slices(b,zs=(z+.98,z+1.08,z+1.82),ys=sorted([.1,.3]+[.15+(L-.3)/5*(i+.5)+q for i in range(5) for q in(-.8,-.275,.275)]+[L-.3,L-.1]));paint(b,lambda c,n,k:'p2' if c.z>z+.98 and abs(n.z)<.8 else None);N=5;P=(L-.3)/N
    for s in(-1,1):
        for i in range(N):
            y=.15+P*(i+.5)
            for q in(-.55,0,.55):cut.append(prism(rrect(.4,.68,.08,4),'X',s*(W/2-.07),s*2,'glass',0,y+q,z+1.45));ex.append(ring('X',.46,.74,.1,.03,s*(W/2-.01),s*(W/2+.014),'p3',0,y+q,z+1.45))
            for q in(-.29,.29):ex.append(box(.016,.016,1.86,s*W/2,y+q,z+1.0,'dark',.003,1))
            ex+=[box(.05,.03,.12,s*(W/2+.02),y+.2,z+.92,'yellow',.008,1),box(.02,.035,.2,s*(W/2+.03),y+.36,z+.95,'yellow',.006,1)]
            for q in(-.55,.55):ex.append(ring('X',.42,.66,.06,.018,s*(W/2-.004),s*(W/2+.01),'p3',0,y+q,z+.5))
        for zz in(.1,.97,1.92):ex.append(box(.02,L-.14,.03,s*(W/2+.004),L/2,z+zz,'p3',.004,1))
        ex.append(box(.3,L-.5,.045,s*1.22,L/2,1.72,'wood',.01,1));ex+=[box(.03,.05,.36,s*1.12,y,1.86,'black',.005,1) for y in(.8,3.2,5.6,8.0)]
    b=boolean(b,join(cut));d=[];roof(d,0,L,z+H-.03,'roof',2.55,31.5)
    A=[(1.32*math.sin(math.radians(q))/math.sin(math.radians(31.5)),z+H-.06+2.55*(math.cos(math.radians(q))-math.cos(math.radians(31.5)))) for q in frange(-31.5,32,4.5)]
    for y in(.07,L-.07):ex.append(prism([(x*.97,q) for x,q in A],'Y',y-.03,y+.03,'p2'))
    for i in range(N):ex.append(lathe([(0,0),(.14,0),(.14,.05),(.09,.07),(.09,.16),(.15,.18),(.15,.21),(0,.24)],14,'Z',0,.15+P*(i+.5),z+H+.36,'roof'))
    for y,q in((0,-1),(L,1)):
        for k in range(4):ex.append(box(.3,.1,.03,.95,y+q*.02,z+.3+k*.42,'metal',.006,1))
        ex.append(tube([(-.5,y-q*.02,z+.1),(-.5,y+q*.05,z+.15),(-.5,y+q*.05,z+1.9)],.016,'metal',5))
    export('coach4',[('b',b),('x',join(ex)),('d',d[0])])
def wagon4():
    L=6.0;ex=[];ax=(1.5,4.5);under(L,ax,ex);z=2.1;H=1.12;W=2.5;n=5;h=H/n;bd=[]
    for s in(-1,1):
        for k in range(n):bd.append(box(.07,L-.1,h-.014,s*(W/2-.035),L/2,z+h*(k+.5),'p1',.008,1))
        for y in(.12,1.2,2.35,3.65,4.8,L-.12):ex.append(box(.03,.09,H+.08,s*(W/2+.012),y,z+H/2-.02,'metal',.006,1));ex.extend(cyl(.018,.02,'X',s*(W/2+.03),y,z+h*(k+.5),'metal',6,.004) for k in range(n))
        ex.append(tube([(s*(W/2+.03),2.4,z+.05),(s*(W/2+.03),3.6,z+H-.05)],.012,'p2',4))
    for y in(.085,L-.085):
        for k in range(n):bd.append(box(W-.12,.07,h-.014,0,y,z+h*(k+.5),'p1',.008,1))
        for x in(-.7,.7):ex.append(box(.12,.1,H,x,y+(-.07 if y<1 else .07),z+H/2,'p1',.015,1))
    ex.append(box(W-.1,L-.1,.08,0,L/2,z-.02,'p1',.01,1));b=slices(join(bd),ys=frange(.8,L-.3,.8))
    export('wagon4',[('b',b),('x',join(ex)),('d',coal(4,W/2-.09,.13,L-.26,z+H-.3))],25)
def van4():
    L=6.4;ex=[];ax=(1.6,4.8);under(L,ax,ex);z=2.1;H=2.0;W=2.5;b=box(W,L-.1,H,0,L/2,z+H/2,'p1',.03,2);b=slices(b,ys=frange(.7,L-.2,.7),zs=(z+.7,z+1.4));d=[];roof(d,0,L,z+H-.03,'p2',2.45,31.5)
    for s in(-1,1):
        for k in range(1,11):ex.append(box(.012,L-.14,.014,s*(W/2+.0),L/2,z+k*.182,'dark',.002,1))
        for y in(.1,1.2,2.3,4.1,5.2,L-.1):ex.append(box(.03,.09,H,s*(W/2+.012),y,z+H/2,'p1',.008,1))
        for q in(-1,1):ex.append(prism([(3.2+q*2.0,.1),(3.2+q*2.09,.1),(3.2+q*1.0,H-.1),(3.2+q*.91,H-.1)],'X',s*W/2,s*(W/2+.022),'p1',0,0,z))
        for y in(2.75,3.65):ex.append(box(.03,.82,1.84,s*(W/2+.02),y,z+.97,'p1',.012,1));ex+=[box(.03,.74,.05,s*(W/2+.04),y,z+zz,'metal',.008,1) for zz in(.4,1.5)]
        ex.append(tube([(s*(W/2+.05),3.2,z+.5),(s*(W/2+.05),3.2,z+1.4)],.02,'metal',6))
    A=[(1.27*math.sin(math.radians(q))/math.sin(math.radians(31.5)),z+H-.06+2.45*(math.cos(math.radians(q))-math.cos(math.radians(31.5)))) for q in frange(-31.5,32,4.5)]
    for y in(.07,L-.07):ex.append(prism([(x*.97,q) for x,q in A],'Y',y-.03,y+.03,'p1'))
    for y,q in((0,-1),(L,1)):
        for x in(-.75,.75):ex.append(box(.1,.08,H,x,y+q*.0,z+H/2,'p1',.015,1))
        ex.append(box(.5,.1,.24,0,y+q*.01,z+1.6,'dark',.02));ex.append(box(.11,.12,.2,.95,y+q*.04,z+.4,'tail' if q<0 else 'dark',.02))
    export('van4',[('b',b),('x',join(ex)),('d',d[0])])
# ---- more engines after real British classes, all from one builder
def splash(D,ex,tk):
    RB=D['RB']
    for y in D['AX']:
        R=D['RD']+.08;zc=RAIL+D['RD'];h=RB-zc
        if zc+R<RB+.06:continue
        a0=math.asin(h/R);A=[(y+R*math.cos(a0+(math.pi-2*a0)*i/20),zc+R*math.sin(a0+(math.pi-2*a0)*i/20)) for i in range(21)]
        for s in(-1,1):
            u,v=sorted((s*.56,s*.93));o=prism(A,'X',u,v,'p1');tk.append(o);ex.append(tube([(s*.935,p,q) for p,q in A],.014,'p3',5))
def loco(name,D):
    ex=[];d=[];tk=[];RB,BY,BR=D['RB'],D['BY'],D['BR'];y0,y1=D['y0'],D['y1'];c0,c1=D['cab'];ten=D.get('ten');frames(D,ex);beam(ex,d,y1,1)
    if ten:ex.append(box(2.4,.12,.4,0,y0+.05,1.95,'black',.02))
    else:beam(ex,d,y0,-1)
    ex=cabin(D,ex,d,not ten,bool(ten));b,sm=boiler(D,ex,d,False);splash(D,ex,tk);top=BY+BR
    B1=D.get('B1',BR);fb=D.get('fb',c1+1.7);at=lambda y:BR+(B1-BR)*max(0,min(1,(y-fb)/(D['sb'][0]-fb)))
    if D.get('bel'):
        w,hh=2*BR+.1,BY+BR+.05-RB;o=prism(rrect(w,hh,.2,6),'Y',c1-.03,fb,'p1',0,0,RB+hh/2);o=slices(o,ys=frange(c1+.3,fb,.5));mod(o,'BEVEL',width=.03,segments=2,limit_method='ANGLE',angle_limit=1.2);apply(o);tk.append(o)
        for y in(c1+.1,fb-.08):ex.append(tube([(p*1.004,y,RB+hh/2+q*1.004) for p,q in rrect(w,hh,.2,6)][:14],.012,'p3',5))
        top+=.05
        for s in(-1,1):ex+=[cyl(.03,.02,'X',s*(w/2+.005),y,BY+.45,'steel',8) for y in frange(c1+.35,fb-.1,.4)]
    if D.get('cz'):
        n=len(ex);cylinders(D,ex);k=D.get('cr',1)
        if k!=1:
            YC=RAIL+D['RD']+.02
            for o in ex[n:]:
                if 'black' in [m.name for m in o.data.materials]:o.data.transform(Matrix.Translation((0,D['cz']-1-4.72,0)));continue
                o.data.transform(Matrix.Translation((0,D['cz'],YC))@Matrix.Scale(k,4,(0,1,0))@Matrix.Scale(k,4,(0,0,1))@Matrix.Translation((0,-D['cz'],-YC)))
        else:
            for o in ex[n:]:
                if 'black' in [m.name for m in o.data.materials]:o.data.transform(Matrix.Translation((0,D['cz']-1-4.72,0)))
    if D.get('pan'):
        T0,T1=c1+.02,D['sb'][1]-.12
        for s in(-1,1):
            o=prism(rrect(.74,.94,.17,6),'Y',T0,T1,'p1',s*.82,0,BY+.03);o=slices(o,ys=frange(T0+.3,T1-.1,.45));mod(o,'BEVEL',width=.025,segments=2,limit_method='ANGLE',angle_limit=1.2);apply(o);tk.append(o);x=s*1.196
            for y in(T0+.1,T0+(T1-T0)*.36,T0+(T1-T0)*.7,T1-.1):ex.append(box(.012,.03,.62,x,y,BY+.03,'p1',.003,1));ex.extend(cyl(.012,.014,'X',x,y+.03,BY-.24+.09*i,'p1',5,.003) for i in range(7))
            ex+=[tube([(s*1.0,T0+.1,BY+.58),(s*1.0,T1-.1,BY+.58)],.017,'steel',6),cyl(.17,.06,'Z',s*.8,T1-1.4,BY+.52,'p1',20),box(.9,.05,.05,s*.72,T0+.8,BY-.42,'black',.01,1),tube([(s*.8,4.4,BY-.4),(s*.8,4.4,RB)],.04,'p3',7)]
    else:
        for s in(-1,1):
            q=math.radians(24);L=[(s*(at(y)+.1)*math.cos(q),y,BY+(at(y)+.1)*math.sin(q)) for y in(fb if D.get('bel') else c1,D['sb'][1]-.15)]
            if D.get('bel'):L=[(s*(BR+.13),c1,L[0][2])]+[(s*(BR+.13),fb-.1,L[0][2])]+[L[1]]
            ex.append(tube(L,.018,'steel',6));ex.extend(tube([(s*(at(y)+.1)*math.cos(q),y,BY+(at(y)+.1)*math.sin(q)),(s*at(y)*.98*math.cos(q),y,BY+at(y)*math.sin(q))],.013,'steel',5) for y in frange(fb+.3,D['sb'][1]-.2,1.3))
    if D.get('dome'):
        y,rr,h=D['dome'];d.append(dome(rr,h,y,BY,at(y)-.05,'p1',D.get('dt','p1')))
    sy=D.get('sy',c1+.7);safety(ex,sy,BY+at(sy)+(.05 if D.get('bel') and sy<fb else 0)-.01);whistle(ex,-.32,c1+.22,BY+BR*.92)
    if not ten:
        o=box(2.5,c0-y0-.12,1.36,0,(c0+y0)/2+.02,RB+.68,'p1',.05,3);o=boolean(o,box(2.26,c0-y0-.4,1.4,0,(c0+y0)/2,RB+1.0,'black',0));o=slices(o,zs=(RB+.35,RB+.8),ys=(.9,));tk.append(o);d.append(coal(3,1.05,y0+.22,c0-y0-.42,RB+.95));lamp(d,.8,y0+.02,RB+.5,-1);lamp(d,-.8,y0+.02,RB+.5,-1)
        for k in range(3):ex.append(box(.3,.1,.03,-.8,y0+.05,RB+.25+k*.35,'metal',.006,1))
    for s in(-1,1):
        lamp(d,s*.72,y1-.12,RB+.34);ex.append(box(.05,.06,.75,s*.72,y1-.12,1.35,'black',.012))
        if D.get('sand'):ex.append(box(.4,.7,.42,s*1.0,D['sb'][1]-.1,RB+.22,'p1',.04))
    b=[('b',b),('b',sm)]+([('b',join(tk))] if tk else []);export(name,b+[('x',join([e for e in ex if e]))]+[('d',o) for o in d])
def ten(name,L,ax,h,r):
    """tender: water tank with a rolled top edge, coal, outside frames with springs"""
    ex=[];d=[];z=2.32;W=2.56;b=prism(rrect(W,L-.75,.2,5),'Z',z,z+h,'p1',0,L/2-.1,0);b=boolean(b,box(2.1,L*.66,1.4,0,L*.56,z+h+.35,'black',0));b=slices(b,zs=(z+.35,z+.8),ys=frange(.8,L-.4,.6))
    ex+=[box(2.62,L-.2,.05,0,L/2,z-.02,'black',.01,1)]+[box(.045,L-.2,.16,s*1.29,L/2,z-.09,'p1',.012,2) for s in(-1,1)]
    P=rrect(W+.12,L-.63,.24,5);ex.append(tube([(x,y+L/2-.1,z+h+.02) for x,y in P],.05,'p1',7,True))
    for s in(-1,1):
        x=s*(W/2+.004);y0,y1=.5,L-.7;ex+=[box(.01,y1-y0,.022,x,(y0+y1)/2,z+q,'p3',.003,1) for q in(.12,h-.14)]+[box(.01,.022,h-.26,x,y,z+h/2-.01,'p3',.003,1) for y in(y0,y1)]
        ex.append(prism([(.3,1.95),(.3,2.24),(L-.3,2.24),(L-.3,1.95)]+[q for y in reversed(ax) for q in((y+.34,1.95),(y+.2,1.3),(y-.2,1.3),(y-.34,1.95))],'X',s*1.0-.02,s*1.0+.02,'black'))
        for y in ax:
            ex+=[box(.16,.26,.28,s*1.06,y,.9+r,'black',.03),cyl(.09,.03,'X',s*1.15,y,.9+r,'metal',14)]
            for k in range(4):ex.append(tube([(s*1.09,y-.45+k*.09,2.0-k*.035),(s*1.09,y,1.88-k*.03),(s*1.09,y+.45-k*.09,2.0-k*.035)],.02,'metal',4))
        for y in(.42,L-.35):rail(ex,s*(W/2-.02),y,z+.15,z+h-.1,s*.07)
        for k in range(2):ex.append(box(.32,.4,.035,s*1.16,L-.4,z-.4-.36*k,'metal',.008,1))
        lamp(d,s*.8,.16,z+.36,-1)
    ex+=[box(1.0,L-.8,.3,0,L/2,1.75,'black',.03),box(1.7,.12,.5,0,L-.35,z+.25,'black',.03),lathe([(0,0),(.2,0),(.2,.09),(.16,.12),(0,.12)],20,'Z',0,.75,z+h,'p1')];beam(ex,d,.12,-1);d.append(coal(L*.8,.98,L*.24,L*.64,z+h-.35))
    export(name,[('b',b),('x',join(ex))]+[('d',o) for o in d],28)
LY28=dict(RD=.775,AX=[2.8,5.42,7.78],RB=2.32,BY=3.42,BR=.76,B1=.74,y0=.1,y1=9.9,cab=(.25,2.3),sb=(8.05,9.3),fb=4.3,bel=1,ten=1,dome=(6.1,.33,.55),sand=1,sy=4.75,ch=.8)
K2=dict(RD=.914,AX=[2.95,5.55],RB=2.36,BY=3.36,BR=.7,y0=.1,y1=9.95,cab=(.25,2.2),sb=(7.75,8.9),fb=4.2,ten=1,dome=(5.3,.33,.7),dt='p3',sy=3.3,ch=1.0)
FIVE=dict(RD=.914,AX=[3.0,5.44,7.57],RB=2.78,BY=3.78,BR=.86,B1=.76,y0=.1,y1=12.2,cab=(.25,2.45),sb=(9.35,10.9),fb=5.2,bel=1,ten=1,cz=10.35,cr=1.18,sy=5.6,ch=.62)
A3=dict(RD=1.016,AX=[4.0,6.21,8.42],RB=2.62,BY=3.8,BR=.95,B1=.88,y0=.1,y1=12.9,cab=(.25,2.45),sb=(10.2,12.0),fb=4.7,ten=1,cz=11.15,cr=1.15,dome=(7.2,.36,.4),sy=4.2,ch=.5)
ST=dict(RD=1.232,AX=[4.35],RB=2.3,BY=3.3,BR=.62,y0=.1,y1=9.6,cab=(.25,2.1),sb=(7.35,8.4),fb=4.0,ten=1,cz=7.75,cr=1.05,sy=3.2,ch=1.05)
W57=dict(RD=.705,AX=[2.25,4.76,6.97],RB=2.35,BY=3.42,BR=.72,B1=.68,y0=.4,y1=9.0,cab=(1.5,3.3),sb=(7.2,8.3),pan=1,dome=(5.2,.33,.62),dt='p3',sy=4.1,ch=.86)
def tram():
    """the boxed-in tram engine: plank body with windows all round, side skirts over the wheels, cowcatchers, chimney and bell through the roof"""
    ex=[];d=[];RB=2.05;y0,y1=.35,6.35;L=y1-y0;W=2.6;m=(y0+y1)/2;z=RB;H=2.3
    o=box(W,L,H,0,m,z+H/2,'p1',.035,2);o=boolean(o,box(W-.14,L-.14,H+.4,0,m,z+H/2+.05,'cream',0));cut=[];ys=[1.05,2.35,3.65,4.95]
    for s in(-1,1):
        for y in ys:
            if y==1.05:cut.append(prism([(-.33,.05),(.33,.05),(.33,2.0),(-.33,2.0)],'X',s*1.0,s*1.8,'black',0,y+.1,z));continue
            cut.append(prism(rrect(.86,.72,.06,3),'X',s*1.0,s*1.8,'black',0,y+.2,z+1.6));ex+=[ring('X',.94,.8,.09,.045,s*(W/2-.02),s*(W/2+.02),'p2',0,y+.2,z+1.6),box(.012,.84,.7,s*(W/2-.04),y+.2,z+1.6,'glass',0)]
        for x in(-.84,0,.84):
            y,q=(y1,1) if s>0 else (y0,-1);cut.append(prism(rrect(.58,.72,.06,3),'Y',y-.4,y+.4,'black',x,0,z+1.62));ex+=[ring('Y',.66,.8,.09,.045,y-.02,y+.02,'p2',x,0,z+1.62),box(.56,.012,.7,x,y-q*.04,z+1.62,'glass',0)]
    o=boolean(o,join(cut))
    for s in(-1,1):
        x=s*(W/2+.002)
        for k in range(1,7):ex+=[box(.01,L-1.4,.012,x,m+.62,z+k*.17,'dark',.002,1)]
        for k in range(1,7):y=y1 if s>0 else y0;ex.append(box(W-.12,.01,.012,0,y+s*.002,z+k*.17,'dark',.002,1))
        for y in(y0+.04,1.62,3.2,4.5,5.8,y1-.04):ex.append(box(.03,.08,H-.1,s*(W/2+.012),y,z+H/2,'p1',.008,1))
        ex+=[box(.03,L-.1,.07,s*(W/2+.012),m+(.6 if q==1.17 else 0),z+q,'p2',.008,1) if q>2 else box(.03,L-1.5,.07,s*(W/2+.012),m+.7,z+q,'p2',.008,1) for q in(1.17,2.2)]
        # skirts with lifting flaps
        for k in range(4):y=y0+L*(k+.5)/4;ex+=[box(.035,L/4-.03,.78,s*(W/2-.02),y,1.62,'p3',.012,1),box(.03,.05,.12,s*(W/2+.01),y-.5,1.93,'metal',.006,1),box(.03,.05,.12,s*(W/2+.01),y+.5,1.93,'metal',.006,1),box(.03,.16,.03,s*(W/2+.01),y,1.45,'metal',.006,1)]
        for y in(.8,1.5):rail(ex,s*(W/2),y,z+.2,z+1.3,s*.06)
        ex+=[box(.04,L,.2,s*(W/2-.02),m,z-.03,'black',.01,1),box(.04,L-.4,.5,s*.52,m,1.6,'black',.01,1),box(.25,.5,.035,s*1.36,1.15,1.35,'metal',.008,1)]
        # cowcatcher: a bowed grille of flat bars
        y=y1+.3 if s>0 else y0-.3;n=11
        for i in range(n):q=-1.15+2.3*i/(n-1);b=(1-(q/1.15)**2)*.22;ex.append(tube([(q,y+s*(b-.2),1.62),(q,y+s*(b+.02),1.12)],.022,'black',5))
        for zz,g in((1.6,-.19),(1.14,.01)):ex.append(tube([(-1.15+2.3*i/12,y+s*((1-((-1.15+2.3*i/12)/1.15)**2)*.22+g),zz) for i in range(13)],.03,'black',6))
        beam(ex,d,y1 if s>0 else y0,s,1.93,2.3);lamp(d,.8*1,(y1+.12 if s>0 else y0-.12),z+.5,s);lamp(d,-.8,(y1+.12 if s>0 else y0-.12),z+.5,s)
    ex.append(box(W-.1,L-.1,.06,0,m,z,'black',.01,1));P=roof(d,y0-.35,y1+.35,z+H-.05,'p2',2.7,31)
    for y in(y0+.04,y1-.04):ex.append(prism([(x*.9,q-.015) for x,q in P]+[(1.24,z+H-.1),(-1.24,z+H-.1)],'Y',y-.03,y+.03,'p1'))
    ex.append(obj('cl',[(x*.9,y,q-.05) for y in(y0+.07,y1-.07) for x,q in P],[(17+i,18+i,i+1,i) for i in range(16)],'cream'))
    b=lathe([(.52,2.45),(.52,5.3),(.5,5.5),(.3,5.6),(0,5.62)],36,'Y',0,0,z+.85,'black');ex.append(b);top=z+H+.36
    d.append(lathe([(.25,-.1),(.22,0),(.17,.08),(.155,.42),(.2,.46),(.21,.52),(.18,.55),(.13,.55),(.12,.3),(0,.28)],26,'Z',0,4.9,top,'black'));ex.append(lathe([(0,.3),(.03,.3),(.05,.26),(.1,.2),(.12,.05),(.16,0),(.15,-.01),(0,.0)],20,'Z',0,1.7,top+.12,'p3'));ex.append(box(.3,.05,.1,0,1.7,top+.05,'black',.01,1));whistle(ex,.4,2.0,top-.06)
    export('tk_c53',[('b',o),('x',join([e for e in ex if e]))]+[('d',q) for q in d])
def all_more():
    for n,D in(('tk_ly28',LY28),('tk_k2',K2),('tk_five',FIVE),('tk_a3',A3),('tk_single',ST),('tk_w57',W57)):loco(n,D)
    tram();ten('tk_t3',6.5,[1.25,3.25,5.2],1.2,.6);ten('tk_t4',7.8,[1.15,2.9,4.75,6.5],1.5,.6)
def all_tank():
    from cabs import backhead
    backhead(True);e2();saddle();coach4();wagon4();van4()
