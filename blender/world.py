# Four more engines after real prototypes, in liveries of our own.
#  tk_west  : American 4-4-0 of the 1870s - balloon stack, oil headlamp, pilot, wooden cab
#  croc     : Swiss "Crocodile" articulated electric of 1919 - two long low noses, cab in the middle, side rods
#  old64    : the first high-speed train of 1964 - short round nose (body from build.emu)
#  wedge    : British diesel power car of 1976 - long raked front (body from build.emu)
from lib import *
from steam import move,dome,ring,coal
from tank import frames,beam,boiler,cylinders,splash,safety,whistle,roof,rail,lamp,RAIL,frange
def west():
    D=dict(RD=.8,AX=[3.0,5.5],RB=2.35,BY=3.32,BR=.66,B1=.62,y0=.1,y1=10.2,cab=(.25,2.3),sb=(7.7,9.0),fb=4.1,ten=1,cz=8.35,cr=1.05,ch=.9)
    ex=[];d=[];tk=[];RB,BY,BR=D['RB'],D['BY'],D['BR'];y0,y1=D['y0'],D['y1'];c0,c1=D['cab'];frames(D,ex);ex.append(box(2.4,.12,.4,0,y0+.05,1.95,'black',.02))
    b,sm=boiler(D,ex,d,False);d.pop();splash(D,ex,tk);n=len(ex);cylinders(D,ex)
    for o in ex[n:]:
        if 'black' in [m.name for m in o.data.materials]:o.data.transform(Matrix.Translation((0,D['cz']-1-4.72,0)))
    # balloon stack: narrow neck, wide cone, spark cap
    cy=D['sb'][0]+.62;z=BY+BR+.0
    d.append(lathe([(.40,-.12),(.37,-.02),(.24,.1),(.2,.3),(.2,.42),(.25,.5),(.56,1.02),(.6,1.1),(.6,1.16),(.56,1.2),(.36,1.42),(.33,1.47),(.29,1.47),(.27,1.4),(.27,1.2),(0,1.15)],36,'Z',0,cy,z,'p2'))
    ex+=[lathe([(.605,-.025),(.625,-.015),(.625,.015),(.605,.025)],36,'Z',0,cy,z+1.13,'p3',None,False),lathe([(.255,-.03),(.275,-.02),(.275,.02),(.255,.03)],30,'Z',0,cy,z+.48,'p3',None,False)]
    # big square oil lamp on a bracket
    zl=BY+BR+.42;yl=D['sb'][1]-.18;ex+=[box(.62,.5,.62,0,yl,zl,'p1',.03,2),prism([(-.34,0),(.34,0),(.2,.13),(-.2,.13)],'Y',yl-.28,yl+.28,'p1',0,0,zl+.31),cyl(.09,.16,'Z',0,yl,zl+.5,'p2',14),box(.5,.5,.05,0,yl,zl-.36,'p2',.01,1)]
    ex+=[lathe([(.26,-.02),(.285,.02),(.285,.06),(.25,.07),(.245,.03),(.12,-.02),(0,-.03)],32,'Y',0,yl+.25,zl,['p3','lamp'],[0,0,0,0,1,1],False)]+[tube([(s*.2,yl-.1,zl-.36),(s*.24,yl-.1,BY+BR*.8)],.022,'p2',6) for s in(-1,1)]+[box(.012,.3,.3,s*.313,yl,zl,'p3',.004,1) for s in(-1,1)]
    # pilot: a V of round bars from the beam down to just above the rail
    beam(ex,d,y1,1,1.93,2.4);yb=y1+.12
    for s in(-1,1):
        for i in range(8):
            q=(i+.35)/8;x=s*1.12*q;tip=yb+.18+.98*(1-q);ex.append(tube([(x*.92,yb+.02,1.92-.1),(x,tip,1.06)],.033,'yellow',6))
        ex.append(tube([(0,yb+1.2,1.04),(s*1.16,yb+.14,1.04)],.045,'yellow',8));ex.append(tube([(0,yb+.42,1.52),(s*1.06,yb+.07,1.52)],.03,'yellow',6))
        # braces from the smokebox to the beam and flag irons
        ex+=[tube([(s*.42,D['sb'][1]-.08,BY-.1),(s*.6,y1-.05,RB+.02)],.024,'steel',7),tube([(s*1.02,y1-.1,RB),(s*1.02,y1-.1,RB+.7)],.016,'p3',6),lathe([(0,-.04),(.035,0),(0,.04)],10,'Z',s*1.02,y1-.1,RB+.73,'p3')]
    # wooden cab: arched windows, panels, wide overhanging roof
    z=RB-.02;W=2.6;L=c1-c0;m=(c0+c1)/2;o=box(W,L,2.2,0,m,z+1.1,'wood',.03,2);o=boolean(o,box(W-.14,L+.9,2.4,0,m-.55,z+1.15,'cream',0));cut=[]
    arch=[(-.3,0),(.3,0),(.3,.62)]+[(.3*math.cos(a*math.pi/10),.62+.3*math.sin(a*math.pi/10)) for a in range(1,10)]+[(-.3,.62)]
    for s in(-1,1):
        for y in(.78,1.62):cut.append(prism(arch,'X',s*1.0,s*1.8,'black',0,y,z+1.0));ex+=[tube([(s*(W/2+.006),y+u*1.06,z+1.0+v*1.03) for u,v in arch],.022,'p3',5,True),box(.012,.6,.92,s*(W/2-.05),y,z+1.45,'glass',0)]
        cut.append(prism(rrect(.42,.62,.18,6),'Y',c1-.4,c1+.3,'black',s*.98,0,z+1.62));ex.append(box(.4,.012,.6,s*.98,c1-.05,z+1.62,'glass',0));ex.append(ring('Y',.48,.68,.2,.03,c1,c1+.02,'p3',s*.98,0,z+1.62))
    o=boolean(o,join(cut));tk.append(o)
    for s in(-1,1):
        x=s*(W/2+.006);ex+=[ring('X',L-.2,.68,.05,.05,s*W/2,s*(W/2+.02),'p1',0,m,z+.5),box(.03,L,.09,x,m,z+.06,'p1',.01,1),box(.03,L,.07,x,m,z+.92,'p1',.01,1),box(.03,L,.09,x,m,z+2.13,'p1',.01,1)]+[box(.03,.07,2.15,x,y,z+1.1,'p1',.01,1) for y in(c0+.04,1.2,c1-.04)]
        for y in(c0+.02,):rail(ex,s*(W/2),y,z+.3,z+1.5,s*.06)
        for k in range(2):ex.append(box(.34,.44,.035,s*1.14,.6,z-.38-.38*k,'metal',.008,1))
        for q in(-.2,.2):ex.append(box(.035,.03,.8,s*1.26,.6+q,z-.42,'black',.006,1))
    ex.append(box(W-.1,L,.07,0,m,z+.02,'black',.01,1));P=roof(d,c0-.55,c1+.28,z+2.14,'p1',3.4,26);ex.append(prism([(x*.86,q-.015) for x,q in P]+[(1.27,z+2.1),(-1.27,z+2.1)],'Y',c1-.055,c1-.005,'wood'))
    ex.append(obj('cl',[(x*.88,y,q-.05) for y in(c0+.05,c1-.05) for x,q in P],[(17+i,18+i,i+1,i) for i in range(16)],'cream'))
    # two flared domes with brass bands, the bell in its yoke between them
    for y,h in((4.35,.78),(6.75,.6)):
        zz=BY+BR-.06;d.append(lathe([(.4,-.04),(.38,.03),(.29,.09),(.27,.13),(.27,h-.22),(.31,h-.19),(.31,h-.14),(.27,h-.1),(.2,h-.03),(.1,h+.02),(0,h+.03)],30,'Z',0,y,zz,['p1','p3'],[1,1,1,0,1,1,1,0,0,0]))
    yb=5.6;zz=BY+BR;ex+=[box(.5,.16,.05,0,yb,zz+.0,'p2',.01,1)]+[tube([(s*.21,yb,zz),(s*.23,yb,zz+.3),(s*.15,yb,zz+.5),(0,yb,zz+.56)],.02,'steel',7) for s in(-1,1)]
    d.append(lathe([(0,.5),(.03,.5),(.05,.45),(.1,.4),(.125,.24),(.17,.13),(.175,.1),(.14,.11),(0,.2)],26,'Z',0,yb,zz,'p3'))
    safety(ex,3.45,BY+BR-.01);whistle(ex,.25,3.2,BY+BR-.05)
    for s in(-1,1):
        q=math.radians(24);X=s*(BR+.1)*math.cos(q);Z=BY+(BR+.1)*math.sin(q);ex.append(tube([(X,c1,Z),(X,D['sb'][1]-.1,Z)],.018,'p3',6));ex+=[lathe([(0,-.035),(.03,0),(0,.035)],8,'Y',X,y,Z,'p3') for y in frange(c1+.4,8.8,1.25)]
        ex.append(tube([(s*.7,c1+.2,RB+.3),(s*.86,4.3,RB+.36),(s*.8,6.6,RB+.4),(s*.6,7.0,BY-.1)],.028,'p3',7))
    export('tk_west',[('b',b),('b',sm),('b',join(tk)),('x',join([e for e in ex if e]))]+[('d',q) for q in d])
CR=dict(L=19.4,AX=[2.75,4.25,5.75],RD=.675,lead=1.28)
def croc(louvre,ringprism):
    L=CR['L'];C=L/2;ex=[];b=[];d=[];ZF=2.3;YA=RAIL+CR['RD']
    def mir(o):
        o=o.copy();o.data=o.data.copy();bpy.context.scene.collection.objects.link(o)
        for v in o.data.vertices:v.co.y=L-v.co.y
        o.data.flip_normals();return o
    # one end (y from 0): nose, frame, beam, lamps
    E=[];N=[];w=.93;ht=1.42;S=[(-w,0),(w,0),(w,.95)]+[(w-.3+.3*math.cos(a*math.pi/12),ht-.42+.42*math.sin(a*math.pi/12)) for a in range(1,7)]+[(-w+.3-.3*math.cos(a*math.pi/12),ht-.42+.42*math.sin(a*math.pi/12)) for a in range(6,0,-1)]+[(-w,.95)]
    Y0,Y1=.62,6.62;o=prism(S,'Y',Y0,Y1,'p1',0,0,ZF);o=slices(o,ys=frange(Y0+.5,Y1-.2,.5),zs=(ZF+.5,))
    for v in o.data.vertices:
        t=max(0,(2.2-v.co.y)/1.6);
        if v.co.z>ZF+.6:v.co.z-=.30*min(1,t)**1.6
        v.co.x*=1-.05*min(1,t)**2
    mod(o,'BEVEL',width=.07,segments=4,limit_method='ANGLE',angle_limit=math.radians(50));o=apply(o);cut=[]
    for s in(-1,1):
        cut+=[prism(rrect(.92,.72,.05,3),'X',s*(w-.05),s*(w+.3),'black',0,y,ZF+.55) for y in(1.75,3.35,4.95)]+[ringprism(1.42,1.02,.06,.016,'X',s*(w-.1),s*(w+.3),'black',0,y,ZF+.55,3) for y in(1.75,3.35,4.95)]
    o=boolean(o,join(cut));N.append(o)
    for s in(-1,1):
        for y in(1.75,3.35,4.95):
            E+=louvre(.88,.68,10,'X',0,s*(w-.03),y,ZF+.55,'grey',s);E.append(ringprism(1.0,.80,.06,.03,'X',s*(w-.01),s*(w+.018),'p1',0,y,ZF+.55,3))
            for q in(-.64,.64):E+=[cyl(.02,.08,'Z',s*(w+.01),y+q,ZF+z,'metal',8) for z in(.2,.9)]
        # running board, its rail, frame plate with lightening holes, springs and boxes
        E+=[box(.62,6.2,.05,s*1.17,3.62,ZF-.03,'black',.01,1),box(.04,6.2,.2,s*1.46,3.62,ZF-.12,'p1',.012,2),box(.045,6.2,.03,s*1.462,3.62,ZF-.03,'p3',.005,1)]
        E+=[tube([(s*1.42,y,ZF),(s*1.42,y,ZF+.92)],.017,'p3',6) for y in(.75,2.3,3.85,5.4,6.5)]+[tube([(s*1.42,.75,ZF+.92),(s*1.42,6.5,ZF+.92)],.019,'p3',7),tube([(s*1.42,.75,ZF+.5),(s*1.42,6.5,ZF+.5)],.012,'p3',6)]
        fr=prism([(.35,1.5),(.7,1.42),(1.9,1.25),(6.6,1.25),(6.6,ZF-.06),(.35,ZF-.06)],'X',s*.5-.03,s*.5+.03,'black');E.append(fr)
        for y in CR['AX']:E+=[box(.12,.32,.36,s*.59,y,YA,'black',.02),tube([(s*.6,y-.46,YA+.42),(s*.6,y,YA+.3),(s*.6,y+.46,YA+.42)],.04,'metal',6),box(.1,.09,.4,s*.72,y-CR['RD']-.06,YA,'black',.02)]
        # sand boxes on the board, pipes down to the rail
        for y in(2.02,6.15):E+=[box(.34,.4,.3,s*1.2,y,ZF+.15,'p1',.03),cyl(.07,.05,'Z',s*1.2,y,ZF+.32,'p3',12),tube([(s*1.1,y,ZF),(s*.8,y-.02,1.7),(s*.74,y+.06,RAIL+.12)],.02,'metal',6)]
        for k in range(3):E.append(box(.36,.3,.035,s*1.24,.62,ZF-.28-.3*k,'metal',.008,1))
        E+=[box(.035,.03,1.0,s*1.41,.62+q,ZF-.5,'black',.006,1) for q in(-.14,.14)]
        lamp(E,s*.82,.34,ZF+.17,-1);E.append(tube([(s*.6,.6,ZF+.22),(s*.6,.5,ZF+.25),(s*.6,.5,ZF+.85),(s*.6,.6,ZF+.88)],.016,'p3',6));E.append(tube([(s*.45,Y0+.6,ZF+ht-.18),(s*.45,1.3,ZF+ht-.05),(s*.45,2.4,ZF+ht+.1),(s*.45,6.5,ZF+ht+.1)],.018,'p3',6))
        E+=[tube([(s*.45,y,ZF+ht-.05),(s*.45,y,ZF+ht+.1)],.014,'p3',5) for y in(2.4,3.8,5.2,6.4)]
    lamp(E,0,.60,ZF+1.0,-1);beam(E,E,.42,-1,1.93,2.7)
    for y,l in((3.0,1.2),(4.9,1.6)):E+=[box(1.1,l,.07,0,y,ZF+ht+.02,'p1',.02,2)]+[box(1.0,.03,.03,0,y-l/2+.15+.2*i,ZF+ht+.065,'dark',.008,1) for i in range(int(l/.2)-1)]
    E+=[box(1.0,5.8,.3,0,3.6,1.75,'black',.03)]
    # the cab in the middle
    y0,y1=6.72,L-6.72;W=2.84;H=2.2;z=ZF;ln=y1-y0;q=box(W,ln,H,0,C,z+H/2,'p1',.07,3);q=boolean(q,box(W-.16,ln-.16,H-.1,0,C,z+H/2+.02,'cream',0));cut=[]
    for s in(-1,1):
        for y in(y0+.62,C,y1-.62):cut.append(prism(rrect(.86 if y!=C else 1.0,.78,.07,4),'X',s*1.0,s*1.8,'black',0,y,z+1.52));ex+=[ring('X',(.86 if y!=C else 1.0)+.1,.88,.1,.05,s*(W/2-.01),s*(W/2+.02),'p3',0,y,z+1.52),box(.012,1.0,.8,s*(W/2-.05),y,z+1.52,'glass',0)]
        for x in(-1.08,1.08) :
            yy,k=(y0,-1) if s<0 else (y1,1);cut.append(prism(rrect(.46,.76,.07,4),'Y',yy-.4,yy+.4,'black',x,0,z+1.56));ex+=[ring('Y',.56,.86,.1,.05,yy-.02,yy+.02,'p3',x,0,z+1.56),box(.46,.012,.76,x,yy-k*.05,z+1.56,'glass',0)]
        for y in(C-1.42,C+1.42):
            cut.append(ringprism(.74,1.98,.06,.02,'X',s*(W/2-.05),s*(W/2+.3),'black',0,y,z+1.06,3))
            for p in(-.46,.46):rail(ex,s*(W/2),y+p,z+.15,z+1.35,s*.06)
            ex+=[box(.05,.04,.13,s*(W/2+.02),y+.25,z+1.0,'metal',.01,1)]+[box(.34,.5,.035,s*1.34,y,z-.3-.32*k,'metal',.008,1) for k in range(3)]+[box(.03,.03,1.0,s*1.5,y+p,z-.5,'black',.006,1) for p in(-.24,.24)]
        ex+=[box(.03,ln-.1,.05,s*(W/2+.006),C,z+v,'p3',.008,1) for v in(.98,2.1)]+[box(.05,ln,.22,s*(W/2-.02),C,z-.1,'black',.012,1)]
    q=boolean(q,join(cut));q=slices(q,ys=frange(y0+.6,y1-.3,.6),zs=(z+.5,z+1.0));b.append(q)
    ex+=[box(W-.2,ln-.1,.08,0,C,z,'black',.01,1),box(2.2,ln-.6,.75,0,C,1.72,'black',.08,3)]+[cyl(.2,1.6,'Y',s*.95,C,1.62,'grey',18,.06) for s in(-1,1)]
    P=roof(d,y0-.28,y1+.28,z+H-.04,'roof',4.2,20.6);
    for y in(y0+.05,y1-.05):ex.append(prism([(x*.93,v-.015) for x,v in P]+[(1.36,z+H-.1),(-1.36,z+H-.1)],'Y',y-.04,y+.04,'p1'))
    ex.append(obj('cl',[(x*.9,y,v-.05) for y in(y0+.1,y1-.1) for x,v in P],[(17+i,18+i,i+1,i) for i in range(16)],'cream'))
    zt=z+H+.27;ex+=[tube([(s*.75,y0+.5,zt+.05),(s*.75,y0+.9,zt+.2),(s*.75,y1-.9,zt+.2),(s*.75,y1-.5,zt+.05)],.022,'copper',7) for s in(1,)]+[lathe([(0,0),(.05,0),(.085,.03),(.05,.06),(.085,.09),(.05,.12),(.03,.18),(0,.18)],12,'Z',.75,y,zt-.0,'metal') for y in(y0+1.0,C,y1-1.0)]+[box(.7,1.0,.2,-.6,C,zt+.05,'dark',.04)]
    for o in E:
        if o:
            for i,m in enumerate(o.data.materials):
                if m.name=='tail':o.data.materials[i]=mat('lamp')
    b+=N+[mir(o) for o in N];ex+=E+[mir(o) for o in E if o]
    export('croc',[('b',join(b)),('x',join([e for e in ex if e]))]+[('d',o) for o in d])
def old64(emu):
    emu('old64',1.6,3.5,2.8,23,4.8,'bullet',[(.62,.98,'p2'),(1.62,2.62,'p2')],dict(z=(1.78,2.44),pitch=1.05,w=.72),[1.8,21.2],3.02,tip=1.45,opt=dict(G=[(0,1),(.1,.985),(.165,.93),(.335,.62),(.5,.49),(.7,.36),(.88,.21),(1,0)],we=2.6,wp=.5,lens=1))
def wedge(emu,models):
    emu('wedge',1.44,3.55,2.98,14.2,3.6,'flat',[(.40,.95,'p2'),(2.9,2.98,'p3')],dict(z=(1.75,2.72),grill=[(1.3,3.7),(5.4,7.6),(7.9,10.1)],pitch=2,w=1.5),[12.9],3.2,doorpaint='p1',opt=dict(slope=.80,z1=1.55,zt=.97,lz=.86,sign=False,cabwin=(14.45,2.5,.95,.74)))
    for k in('wedge_mid','wedge_panto'):models.pop(k,None)
