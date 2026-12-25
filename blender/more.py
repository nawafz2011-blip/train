# More original rolling stock: hood diesel, streamlined diesel, double-deck and tram units, fluted coach, coal hopper, log wagon
from lib import *
import __main__ as B
import random
def rect(a,b,c,d):return [(a,c),(b,c),(b,d),(a,d)]
def ends(L,y0=0,z=1.62,w=2.55):
    ex=[]
    for y,q in((y0,-1),(L,1)):
        ex+=[box(w,.12,.44,0,y-q*.1,z,'dark',.03),box(.22,.4,.22,0,y+q*.1,z-.1,'metal',.04)]
        for s in(-1,1):ex+=[cyl(.19,.06,'Y',s*.88,y+q*.22,z,'metal',18),cyl(.08,.3,'Y',s*.88,y+q*.06,z,'dark',12),tube([(s*.45,y+q*.02,z),(s*.42,y+q*.2,z-.22),(s*.36,y+q*.18,z-.5)],.022,'black',6)]
    return ex
def lamp2(x,y,z,q=1,r=.1,m='lamp'):return lathe([(r+.005,-.05*q),(r+.005,.03*q),(r-.01,.045*q),(r-.02,.02*q),(0,0)],18,'Y',x,y,z,['metal',m],[0,0,0,1],False)
def rail(P,r=.018,m='yellow'):return tube(P,r,m,6)
def hood():
    """six-axle freight diesel: low short nose, tall cab, narrow long hood between open walkways, winged radiators at the back"""
    W=1.5;b=[];ex=[];D=[]
    b.append(box(3.0,18.6,.32,0,9.75,2.03,'dark',.03))
    for s in(-1,1):ex+=[box(.05,18.6,.22,s*1.5,9.75,2.02,'p3',.012,1),box(.3,18.3,.02,s*1.32,9.75,2.2,'grey',0)]
    # short nose with a sloping lid
    P=[(16.9,2.18),(18.55,2.18),(18.62,2.3),(18.58,3.18),(18.42,3.34),(16.9,3.62)];n=slices(prism(P,'X',-1.12,1.12,'p1'),ys=(17.5,18.1),zs=(2.62,))
    for v in n.data.vertices:v.co.x*=1-.13*max(0,(v.co.y-17.3)/1.3)**1.6
    mod(n,'BEVEL',width=.09,segments=4,limit_method='ANGLE',angle_limit=math.radians(28));n=apply(n);n=boolean(n,join([B.ringprism(.72,1.02,.07,.018,'Y',18.52,18.8,'black',0,0,2.76),prism(rrect(.9,.3,.05,3),'Y',18.5,19,'black',0,0,3.05)]));b.append(paint(n,lambda c,q,m:'p2' if m=='p1' and c.z<2.62 else None))
    for s in(-1,1):ex.append(lamp2(s*.2,18.58,3.05))
    # cab: crowned roof with overhang, split screens, side windows with sunshades
    c=prism([(14.35,2.18),(16.95,2.18),(16.95,3.75),(16.72,4.86),(14.35,4.86)],'X',-W,W,'p1');c=slices(c,zs=(2.62,3.55,3.65,4.3))
    for v in c.data.vertices:
        if v.co.z>3.7:v.co.x*=1-.06*(v.co.z-3.7)/1.1
    mod(c,'BEVEL',width=.07,segments=3,limit_method='ANGLE',angle_limit=math.radians(28));c=apply(c);cut=[]
    A=math.atan2(.23,1.11)
    def sl(o,x=0):o.data.transform(Matrix.Translation((x,16.835,4.30))@Matrix.Rotation(A,4,'X'));return o
    for s in(-1,1):
        cut+=[sl(prism(rrect(.98,.72,.09,5),'Y',-.05,.5,'glass'),s*.68),prism(rrect(1.42,.76,.08,4),'X',s*(W-.11),s*2,'glass',0,15.62,4.18),B.ringprism(.72,1.55,.07,.016,'X',s*(W-.05),s*2,'black',0,14.78,3.05)]
        ex+=[sl(B.ringprism(1.06,.80,.11,.035,'Y',-.012,.02,'black'),s*.68),sl(tube([(-.1,.03,.38),(.15,.045,.05),(.1,.045,-.2)],.011,'black',5),s*.68),B.ringprism(1.5,.84,.1,.035,'X',s*(W-.045),s*(W-.004),'black',0,15.62,4.18),box(.03,.05,.76,s*(W-.03),15.62,4.18,'black',.006,1)]
        ex+=[box(.34,1.6,.03,s*(W+.10),15.62,4.68,'p1',.01,1,('Y',s*.35)),tube([(s*1.42,16.75,4.4),(s*1.72,16.9,4.4),(s*1.72,16.9,4.0)],.013,'dark',5),box(.05,.2,.4,s*1.73,16.9,4.2,'black',.02)]
    ex+=[box(1.35,.10,.26,0,16.76,4.80,'black',.03)];ex+=[lamp2(s*.13,16.83,4.80,1,.095) for s in(-1,1)]
    c=boolean(c,join(cut));b.append(paint(c,lambda q,n,m:('p2' if q.z<2.62 else 'p3' if 3.55<q.z<3.65 else None) if m=='p1' else None))
    r=prism([(-1.46,0),(1.46,0),(1.46,.05),(1.05,.17),(.5,.22),(-.5,.22),(-1.05,.17),(-1.46,.05)],'Y',14.28,17.05,'p1',0,0,4.85);mod(r,'BEVEL',width=.025,segments=2,limit_method='ANGLE');b.append(apply(r))
    # long hood with doors, latches and dynamic brake blister
    h=box(1.92,9.75,2.36,0,9.45,3.36,'p1',.12,5);cut=[]
    for s in(-1,1):
        for i in range(12):cut.append(B.ringprism(.68,1.72,.04,.014,'X',s*.94,s*1.4,'black',0,4.98+i*.735,3.22,2))
        for y in(12.4,8.2):cut.append(prism(rrect(1.35,.5,.04,2),'X',s*.9,s*1.4,'black',0,y,4.24 if False else 4.27))
    h=boolean(h,join(cut));h=slices(h,zs=(2.62,3.55,3.65));h=paint(h,lambda q,n,m:('p2' if q.z<2.62 else 'p3' if 3.55<q.z<3.65 else None) if m=='p1' and abs(n.x)>.5 else None);b.append(B.dentable(h,16,.6))
    for s in(-1,1):
        for y in(12.4,8.2):ex+=B.louvre(1.3,.45,6,'X',0,s*.94,y,4.27,'grey',s)
        for i in range(12):
            y=4.98+i*.735;ex.append(box(.04,.045,.17,s*.98,y+.25,3.2,'metal',.01,1));ex+=[cyl(.018,.09,'Z',s*.975,y-.32,z,'metal',6) for z in(2.62,3.8)]
            if i%3==1:ex+=[box(.012,.42,.012,s*.965,y,2.86+.06*k,'black',0) for k in range(5)]
        ex.append(rail([(s*1.02,4.9,4.42),(s*1.02,14.1,4.42)],.016,'metal'));ex+=[cyl(.013,.1,'X',s*.99,y,4.42,'metal',6) for y in B.frange(5.2,14.2,1.7)]
    # radiator section with flared wings and big sloping grilles
    R=[(-.96,0),(.96,0),(.96,1.28),(1.46,1.66),(1.46,2.16),(1.3,2.62),(-1.3,2.62),(-1.46,2.16),(-1.46,1.66),(-.96,1.28)];rd=prism(R,'Y',1.05,4.62,'p1',0,0,2.18);mod(rd,'BEVEL',width=.045,segments=3,limit_method='ANGLE',angle_limit=math.radians(20));rd=apply(rd)
    rd=boolean(rd,join([prism(rrect(3.0,.40,.04,2),'X',s*1.41,s*2,'black',0,2.83,4.09) for s in(-1,1)]+[prism(rrect(1.1,1.5,.05,2),'Y',.5,1.1,'black',0,0,3.3)]));rd=slices(rd,zs=(2.62,));b.append(paint(rd,lambda q,n,m:'p2' if m=='p1' and q.z<2.62 else None))
    for s in(-1,1):
        ex+=B.louvre(2.95,.36,6,'X',0,s*1.445,2.83,4.09,'grey',s)
        for i in range(7):y=1.35+i*.49;o=box(.03,.05,.5,s*1.39,y,4.56,'dark',0,1,('Y',-s*.33));ex.append(o)
    ex+=B.louvre(1.05,1.4,9,'Y',0,0,1.06,3.3,'grey');ex+=[lamp2(s*.13,1.0,4.42,-1,.09) for s in(-1,1)]
    # pilots, steps, coupler, hoses, hazard stripes
    for y,q in((18.95,1),(.50,-1)):
        ex+=[box(2.95,.14,.62,0,y,1.74,'p2',.03),box(.5,.2,.5,0,y+q*.05,1.6,'dark',.04),box(.24,.42,.24,0,y+q*.28,1.58,'metal',.05),box(.17,.26,.36,-.1,y+q*.5,1.58,'metal',.06,3),box(.17,.2,.36,.12,y+q*.54,1.58,'metal',.06,3)]
        for k in(-1,1):o=prism([(0,0),(k*1.32,0),(k*1.26,.46),(0,.58)],'Y',-.035,.035,'dark');o.data.transform(Matrix.Rotation(-k*q*.26,4,'Z'));ex.append(B.move(o,0,y+q*.26,.99))
        for i in range(8):ex.append(prism([(0,0),(.12,0),(.30,.42),(.18,.42)],'Y',y+q*.072,y+q*.078,'yellow' if i%2 else 'black',-1.42+i*.36,0,1.5))
        for s in(-1,1):
            for m_ in range(3):ex.append(tube([(s*(.42+.12*m_),y+q*.07,1.7),(s*(.44+.12*m_),y+q*.24,1.42),(s*(.4+.1*m_),y+q*.22,1.1)],.022,'black',6))
            for k in range(3):ex.append(box(.40,.34,.035,s*1.3,y-q*.36,1.86-.3*k,'metal',.008,1))
            ex+=[box(.04,.46,1.0,s*1.08,y-q*.36,1.52,'dark',.01,1),rail([(s*1.46,y-q*.62,1.3),(s*1.46,y-q*.62,3.2)]),rail([(s*1.46,y-q*.1,1.3),(s*1.46,y-q*.1,3.2),(s*.62,y-q*.03,3.2),(s*.62,y-q*.03,2.2)]),lamp2(s*1.02,y+q*.07,2.36,q,.075)]
    for s in(-1,1):
        L=[(s*1.46,1.12,3.2),(s*1.46,14.25,3.2)];ex+=[rail(L),rail([(s*1.46,1.12,2.72),(s*1.46,14.25,2.72)],.012),rail([(s*1.46,17.05,3.2),(s*1.46,18.33,3.2)])]+[rail([(s*1.46,y,2.15),(s*1.46,y,3.2)],.015) for y in B.frange(1.12,14.3,1.64)]
    # under the deck: fuel tank, reservoirs, sand pipes
    t=prism([(-1.4,.96),(-1.4,.42),(-1.0,.0),(1.0,0),(1.4,.42),(1.4,.96)],'Y',7.0,12.2,'dark',0,0,1.0);mod(t,'BEVEL',width=.07,segments=3,limit_method='ANGLE');ex.append(apply(t))
    for s in(-1,1):ex+=[cyl(.16,2.6,'Y',s*1.16,9.6,1.92,'grey',16,.06),cyl(.07,.05,'X',s*1.41,11.4,1.72,'yellow',12),box(.02,.5,.16,s*1.42,8.6,1.7,'steel',.004,1)]+[box(.03,.05,.9,s*1.38,y,1.5,'black',.008,1) for y in(7.8,9.0,10.3,11.6)]
    for y in(1.95,3.55):
        F=[cyl(.70,.12,'Z',0,y,4.84,'grey',30,.03),cyl(.62,.03,'Z',0,y,4.905,'black',30)]+[tube([(q*math.cos(a*math.pi/12),y+q*math.sin(a*math.pi/12),4.925) for a in range(24)],.011,'metal',4,True) for q in(.2,.4,.61)]+[tube([(.62*math.cos(k*math.pi/6),y+.62*math.sin(k*math.pi/6),4.93),(-.62*math.cos(k*math.pi/6),y-.62*math.sin(k*math.pi/6),4.93)],.011,'metal',4) for k in range(6)];D.append(('d',join(F)))
    st=boolean(box(.42,1.05,.34,0,8.6,4.68,'dark',.05),box(.2,.8,.4,0,8.6,4.85,'black',0));D.append(('d',join([st]+[box(1.5,1.9,.2,0,12.0,4.62,'p1',.06,3),box(1.0,.9,.12,0,6.2,4.6,'grey',.03)]+[cyl(.40,.05,'Z',0,y,4.74,'black',24) for y in(11.55,12.45)])))
    D.append(('d',join([box(.9,1.1,.24,0,15.4,5.16,'grey',.06,3)]+[lathe([(0,0),(.03,0),(.035,.2),(.05,.28),(.09,.36),(.08,.36),(0,.3)],12,'Y',.62+.11*i,16.2,5.16,'metal') for i in range(3)]+[cyl(.02,.5,'Z',-.8,14.8,5.2,'black',6)])))
    export('hood',[('b',join(b)),('x',join(ex))]+D)
def fuse():
    """streamlined full-width passenger diesel: bulldog nose, raked split screen, portholes, fluted lower flanks"""
    L=19.4;W=1.5;z0=1.28;sec=section(W,3.72,3.12,under=.08,lean=.03,ex=2.3);sec,rows=B.with_bands(sec,[(1.12,1.2,'p2'),(1.95,2.03,'p2')],3.28,.28)
    yb=15.35;rk=.42
    def bk(x,z):return(x,yb+.55-max(0,z-1.95)*rk,z)
    b=B.body_loft(sec,rows,[lambda x,z:(x,0,z),lambda x,z:(x,14.0,z),bk])
    # nose
    sn,rn=B.with_bands(section(W,2.42,1.75,under=.08,lean=.02,ex=2.2),[(1.12,1.2,'p2')],9,.28);H=2.42;rings=[lambda x,z:(x*.998,yb-1.0,z)];N=26;nl=3.55
    for i in range(N+1):
        t=1-(1-i/N)**1.5
        def f(x,z,t=t):
            w=max(.02,(1-t**3.0))**.46;top=H-.36*t**1.6;zz=z/H*top;zc=.95;vr=max(.02,(1-t**7))**.42;return(x*w,yb+.25+nl*t+.10*math.sin(max(0,min(1,zz/1.6))*math.pi)*t,zc+(zz-zc)*vr)
        rings.append(f)
    ns=B.body_loft(sn,rn,rings);ns=paint(ns,lambda c,n,m:'p2' if m=='p1' and c.z<1.12 and c.y>yb+.3 and False else None)
    A=math.atan(rk);cut=[];ex=[]
    ym=yb+.55-(2.88-1.95)*rk
    def sl(o,x,yaw):o.data.transform(Matrix.Translation((x,ym,2.88))@Matrix.Rotation(-yaw,4,'Z')@Matrix.Rotation(A,4,'X'));return o
    for s in(-1,1):
        cut+=[sl(prism(rrect(1.05,.64,.16,6),'Y',-.05,.5,'glass'),s*.60,0),prism(rrect(.95,.66,.13,5),'X',s*(W-.12),s*2,'glass',0,14.15,2.62),prism(rrect(.60,1.95,.08,4),'X',s*(W-.03),s*2,'p3',0,13.0,1.55),prism(rrect(.42,.60,.08,4),'X',s*(W-.09),s*2,'glass',0,13.0,2.05),B.ringprism(.66,2.0,.1,.018,'X',s*(W-.06),s*2,'black',0,13.0,1.55)]
        for y in(2.6,5.0,7.4,9.8):cut.append(lathe([(0,0),(.25,0),(.25,.6),(0,.6)],26,'X',s*(W+.24)-.3,y,1.60,'glass'));ex.append(tube([(s*(W+.004),y+.27*math.cos(a*math.pi/14),1.60+.27*math.sin(a*math.pi/14)) for a in range(28)],.026,'metal',6,True))
        cut.append(prism(rrect(9.2,.40,.05,2),'X',s*(W-.09),s*2,'black',0,6.2,2.62))
    b=boolean(b,join(cut));b=B.dentable(b,14,.6)
    for s in(-1,1):
        ex+=B.louvre(9.1,.36,6,'X',0,s*(W-.055),6.2,2.62,'metal',s);ex+=[box(.03,.05,.4,s*(W-.03),y,2.62,'metal',.006,1) for y in B.frange(2.6,11,1.02)]
        for i in range(7):ex.append(box(.03,13.6,.045,s*(W+.002),7.0,.40+.10*i,'plate',.012,2))
        ex+=[sl(B.ringprism(1.13,.72,.18,.035,'Y',-.012,.022,'metal'),s*.60,0),sl(tube([(s*-.2,.03,-.34),(s*.12,.045,-.05),(s*.2,.045,.18)],.011,'black',5),s*.60,0),B.ringprism(1.02,.73,.15,.03,'X',s*(W-.05),s*(W+.004),'metal',0,14.15,2.62)]
        for d in(-.42,.42):ex.append(tube([(s*(W),13.0+d,.62),(s*(W+.07),13.0+d,.66),(s*(W+.07),13.0+d,2.35),(s*W,13.0+d,2.4)],.017,'metal',6))
        for k in range(3):ex.append(box(.2,.46,.035,s*(W-.12),13.0,.42-.26*k,'metal',.008,1))
        ex.append(tube([(s*1.44,14.55,2.5),(s*1.76,14.75,2.5),(s*1.76,14.75,2.1)],.013,'dark',5));ex.append(box(.05,.18,.4,s*1.77,14.75,2.3,'black',.02))
    # nose fittings: lamps, brow, number panels, door seam, anti-climber, plough
    yf=yb+.25+nl;ex+=[lathe([(.24,-.5),(.24,.03),(.21,.06),(.19,.01),(0,-.02)],28,'Y',0,yf-.12,1.86,['metal','lamp'],[0,0,0,1],False),lathe([(.17,-.4),(.17,.03),(.145,.05),(.13,.01),(0,-.02)],24,'Y',0,yf+.05,1.36,['metal','lamp'],[0,0,0,1],False)]
    for s in(-1,1):
        ex+=[lathe([(.075,-.3),(.075,.02),(.055,.03),(0,.035)],16,'Y',s*.60,yf-.30,1.36,['metal','glass'],[0,0,1],False),tube([(s*1.18,yf-1.35,.75),(s*1.24,yf-1.30,.78),(s*1.2,yf-1.55,1.6),(s*1.12,yf-1.62,1.62)],.016,'metal',6)]
        pl=[(s*1.42*max(0,1-t**2.6)**.5,yf-1.75+1.95*t) for t in(0,.2,.4,.6,.75,.87,.95,1)];pl=pl+[(0,yf-1.75)];o=prism(pl if s>0 else pl[::-1],'Z',-.24,.36,'dark')
        for v in o.data.vertices:
            if v.co.z<0:v.co.x*=.88;v.co.y-=.14
        ex.append(o)
    for i in range(5):ex.append(tube([(1.30*math.cos(math.pi*k/14),yf-1.55+1.72*math.sin(math.pi*k/14)**.8,-.12+i*.09) for k in range(15)],.018,'metal',5))
    ex+=[box(.26,.46,.24,0,yf+.18,.16,'metal',.05),box(.18,.24,.34,0,yf+.4,.16,'metal',.06,3)]
    # rear, underframe
    ex+=B.gangway(W,3.72,0,0,-1)+[box(.5,.12,.42,0,0,.2,'dark',.03),box(2.5,4.6,.62,0,7.6,-.02,'black',.07,3),box(.42,16,.3,0,8.2,.14,'dark',.03)]
    for s in(-1,1):ex+=[cyl(.17,1.5,'Y',s*1.0,11.0,.02,'grey',16,.05),tube([(s*1.2,-.03,.5),(s*1.2,-.03,2.9)],.014,'metal',5)]
    P=[('b',B.move(join([b,ns]),0,0,z0)),('x',B.move(join(ex),0,0,z0))]
    top=z0+3.70
    for y in(2.2,3.9,9.6):
        F=[cyl(.56,.10,'Z',0,y,top+.03,'grey',28,.03),cyl(.48,.03,'Z',0,y,top+.085,'black',28)]+[tube([(q*math.cos(a*math.pi/12),y+q*math.sin(a*math.pi/12),top+.105) for a in range(24)],.011,'metal',4,True) for q in(.18,.33,.47)];P.append(('d',join(F)))
    P.append(('d',join([boolean(box(.36,.8,.3,0,6.7,top+.08,'dark',.05),box(.18,.6,.4,0,6.7,top+.2,'black',0)),box(1.1,1.4,.10,0,7.9+.2,top+.02,'grey',.03)]+[lathe([(0,0),(.03,0),(.035,.2),(.05,.28),(.09,.36),(.08,.36),(0,.3)],12,'Y',.35+.11*i,13.4,top-.02,'metal') for i in range(3)])))
    export('fuse',P)
def coach2():
    """stainless coach: corrugated flanks, wide panoramic windows, one folding door at each end"""
    L=20;hw,h,sh=1.47,3.42,2.86;z0=1.3;sec=section(hw,h,sh,under=.10,lean=.03,ex=2.2);sec,rows=B.with_bands(sec,[(1.10,1.24,'p2'),(2.26,2.36,'p2')],2.98,.26);b=B.body_loft(sec,rows,[lambda x,z:(x,0,z),lambda x,z:(x,L,z)]);cut=[];ex=[];ws=[2.95+i*1.762 for i in range(9)]
    for s in(-1,1):
        cut.append(prism(rrect(15.9,.96,.14,5),'X',s*(hw-.03),s*2,'black',0,L/2,1.75))
        for y in ws:ex.append(box(.02,.04,.9,s*(hw-.02),y+.881,1.75,'metal',.004,1)) if y<ws[-1] else None
        for y in(.95,L-.95):ex+=[tube([(s*hw,y+d,.5),(s*(hw+.06),y+d,.54),(s*(hw+.06),y+d,2.0),(s*hw,y+d,2.04)],.016,'metal',6) for d in(-.5,.5)]+[box(.3,.74,.035,s*(hw-.1),y,-.02-.26*k,'metal',.01,1) for k in range(3)]
        for i in range(8):ex.append(box(.03,17.0,.05,s*(hw+.001),L/2,.32+.095*i,'plate',.013,2))
        for i in range(4):ex.append(box(.03,L-.1,.045,s*(hw-.022),L/2,2.45+.09*i,'plate',.013,2))
    b=boolean(b,join(cut));cut=[]
    for s in(-1,1):
        cut+=[prism(rrect(1.55,.82,.12,5),'X',s*(hw-.075),s*2,'glass',0,y,1.75) for y in ws]
        for y in(.95,L-.95):cut+=[prism(rrect(.82,2.12,.06,3),'X',s*(hw-.05),s*2,'p3',0,y,1.38),prism(rrect(.46,.8,.08,3),'X',s*(hw-.10),s*2,'glass',0,y,1.78),box(.4,.018,2.1,s*(hw+.1),y,1.38,'black',0)]
    b=boolean(b,join(cut))
    for y,q in((0,-1),(L,1)):ex+=B.gangway(hw,h,0,y,q)+[box(.12,.1,.3,s*1.14,y+q*.02,2.4,'tail' if q<0 else 'dark',.03) for s in(-1,1)]+[cyl(.07,.4,'Y',s*.86,y+q*.2,.02,'dark',12) for s in(-1,1)]
    ex+=[box(.22,L-.6,.26,s*.62,L/2,-.02,'dark',.03) for s in(-1,1)]+[box(2.3,2.6,.56,0,7.0,-.22,'grey',.06,3),box(2.2,1.5,.5,0,10.0,-.2,'dark',.05),box(2.25,1.8,.5,0,12.4,-.2,'black',.05)]
    for s in(-1,1):ex+=B.louvre(2.3,.4,6,'X',0,s*1.155,7.0,-.22,'dark',s)+[cyl(.17,1.3,'Y',s*.8,14.3,-.15,'grey',16,.05),box(.02,.5,.3,s*1.13,12.0,-.2,'yellow',.004,1)]
    for y in B.frange(1.2,L-.6,1.76):ex.append(tube([(x,y,z+.004) for x,z in sec if z>2.9 ],.014,'roof',4)) if False else None
    for i in range(7):ex.append(box(.04,L-.3,.03,-.72+.24*i,L/2,h-.012-.045*abs(i-3)**1.6*.3,'roof',.01,1))
    P=[('b',B.move(B.dentable(b,L,.6),0,0,z0)),('x',B.move(join([e for e in ex if e]),0,0,z0))]
    for y in(3.4,16.6):P.append(('d',B.ac_unit(y,z0+h-.07,1.5,2.2,.24)))
    export('coach2',P)
def hopper():
    """four-bay coal hopper: steel tub with ribs, sloping ends, chutes below, heaped load"""
    L=14.4;ex=[];b=[];W=1.46;y0,y1=.55,L-.55;zt=4.45;R=random.Random(4)
    th=.05
    # side sheets + ribs
    for s in(-1,1):
        o=box(th,y1-y0,2.5,s*(W-.06),L/2,zt-1.25,'p1',0);b.append(B.dentable(o,L,.6))
        for i in range(12):b.append(box(.11,.12,2.46,s*(W-.0),y0+.35+i*(y1-y0-.7)/11,zt-1.25,'p1',.02,1))
        b+=[box(.16,y1-y0+.1,.14,s*(W-.03),L/2,zt,'p1',.03,2),box(.16,y1-y0,.18,s*(W-.03),L/2,zt-2.5,'p1',.03,2)]
        ex.append(box(.02,2.3,.62,s*(W+.012),L/2-.2,3.45,'p2',.004,1)) if False else None
        for q in(0,1):
            y=(y0+.02) if q==0 else (y1-.02)
            for k in range(7):ex.append(tube([(s*W,y+(.05 if q==0 else -.55),1.75+k*.4),(s*(W+.07),y+(.05 if q==0 else -.55),1.75+k*.4),(s*(W+.07),y+(.55 if q==0 else -.05),1.75+k*.4),(s*W,y+(.55 if q==0 else -.05),1.75+k*.4)],.013,'metal',5))
    # sloping end sheets and posts
    for y,q in((y0,1),(y1,-1)):
        b.append(obj('e',[(-W+.06,y,zt),(W-.06,y,zt),(W-.06,y+q*2.25,1.95),(-W+.06,y+q*2.25,1.95),(-W+.06,y+q*.06,zt),(W-.06,y+q*.06,zt),(W-.06,y+q*2.33,1.97),(-W+.06,y+q*2.33,1.97)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'p1'))
        b.append(box(2*W,.14,.14,0,y,zt,'p1',.03,2))
        for x in(-1.2,-.4,.4,1.2):ex.append(box(.09,.09,2.6,x,y+q*.03,3.1,'p1',.015,1))
        for x in(-.8,.8):ex.append(tube([(x,y+q*.05,1.85),(x,y+q*1.3,3.0)],.045,'dark',6))
        ex.append(box(.9,.5,.06,0,y+q*.1,2.0,'metal',.01,1))
    # chutes
    for i in range(4):
        y=3.75+i*2.3
        for s in(-1,1):
            c=prism([(-.95,.75),(.95,.75),(.42,0),(-.42,0)],'X',s*.10 if s>0 else -1.30,1.30 if s>0 else -.10,'p1',0,y,1.28);b.append(c);ex.append(box(.9,.9,.06,s*.72,y,1.27,'dark',.01,1));ex.append(cyl(.05,.2,'X',s*1.36,y,1.34,'metal',8))
    ex+=[box(.42,L-.2,.3,0,L/2,1.62,'dark',.03)]+[box(.16,L-.8,.14,s*1.05,L/2,1.92,'dark',.02) for s in(-1,1)]
    # heaped load
    nx,ny=15,60;v=[];f=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u=i/nx*2-1;w=j/ny;e=min(1,min(w,1-w)*7);hh=.42*(1-abs(u)**2.2)*e*(.78+.3*abs(math.sin(w*4*math.pi)))+R.uniform(-.045,.045)*(abs(u)<.98);v.append((u*(W-.09),y0+.05+(y1-y0-.1)*w,zt-.16+hh))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;f.append((a,a+1,a+nx+2,a+nx+1))
    load=obj('load',v,f,'copper')
    for p in load.data.polygons:pass
    if sum(p.normal.z for p in load.data.polygons)<0:load.data.flip_normals()
    L2=[load]
    for i in range(170):
        x=R.uniform(-1.2,1.2);y=R.uniform(y0+.5,y1-.5);w=(y-y0)/(y1-y0);r=R.uniform(.05,.12);z=zt-.16+.42*(1-abs(x/W)**2.2)*min(1,min(w,1-w)*7)*(.78+.3*abs(math.sin(w*4*math.pi)));o=box(r*2,r*1.6,r*1.5,x,y,z,'copper',0,1,('Z',R.uniform(0,3)));L2.append(o)
    ex+=ends(L);export('hopper',[('b',join(b)),('x',join([e for e in ex if e])),('l',join(L2))],20)
def logs():
    """flat wagon with end bulkheads and stanchions, loaded with tree trunks; every trunk is its own piece"""
    L=16.4;ex=[];R=random.Random(9)
    for s in(-1,1):
        w=prism([(.1,.36),(L-.1,.36),(L-.1,.05),(L-4,.05),(L-5,-.26),(5,-.26),(4,.05),(.1,.05)],'X',s*1.2-.06,s*1.2+.06,'p1',0,0,1.42);mod(w,'BEVEL',width=.02,segments=1,limit_method='ANGLE');ex.append(apply(w))
        for y in(2.0,4.1,6.2,10.2,12.3,14.4):ex+=[box(.13,.16,2.35,s*1.36,y,2.95,'p1',.02,1),box(.2,.3,.3,s*1.33,y,1.75,'dark',.02,1)]
    ex.append(box(2.72,L-.3,.09,0,L/2,1.81,'wood',.01,1))
    for y in B.frange(.8,L,.55):ex.append(box(2.7,.02,.012,0,y,1.858,'black',0))
    ex.append(box(.4,L-.3,.34,0,L/2,1.6,'dark',.03))
    for y,q in((.42,1),(L-.42,-1)):
        ex+=[box(2.7,.10,2.6,0,y,3.12,'p1',.02,1)]+[box(.12,.16,2.6,x,y-q*.1,3.12,'p1',.02,1) for x in(-1.2,-.4,.4,1.2)]+[box(2.7,.18,.14,0,y,4.42,'p1',.03,2)]+[tube([(x,y,2.1),(x,y+q*1.1,1.88)],.04,'dark',6) for x in(-.9,.9)]
    ex+=ends(L)+[cyl(.2,1.1,'Y',.45,7.4,1.35,'dark',16,.05)]
    P=[('b',join(ex))]
    # trunks
    row=[(-.93,2.17),(-.31,2.17),(.31,2.17),(.93,2.17),(-.62,2.70),(0,2.70),(.62,2.70),(-.92,3.22),(-.31,3.24),(.31,3.23),(.92,3.22),(-.6,3.76),(0,3.78),(.6,3.76)]
    for x,z in row:
        r0=R.uniform(.265,.305);ln=R.uniform(13.4,14.6);ya=L/2-ln/2+R.uniform(-.25,.25);n=14;v=[];K=11;ph=R.random()*6;lob=[R.uniform(-.018,.018) for _ in range(n)]
        for j in range(K+1):
            t=j/K;r=r0*(1.03-.12*t)
            for i in range(n):a=2*math.pi*i/n;rr=r+lob[i]+R.uniform(-.007,.007);v.append((x+.02*math.sin(t*5+ph)+rr*math.cos(a),ya+ln*t,z+.02*math.sin(t*4+ph*2)+rr*math.sin(a)))
        f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(K) for i in range(n)];fm=[0]*len(f)+[1,1];f+=[tuple(range(n)),tuple(K*n+i for i in range(n))];o=obj('log',v,f,['copper','cream'],fm);P.append(('d',o))
    export('logs',P,40)
def all_more():
    fuse();coach2();hopper();logs()
