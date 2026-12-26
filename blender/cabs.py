# Driving cabs (original designs). Origin = the driver's eye; Y forward, Z up. In the game the driver's right hand is on -X.
from lib import *
from steam import ring,frange,move
SL=math.atan2(.26,.28)          # slope of the instrument panel
def knob(x,y,z,m,r=.014,h=.016,bez='metal'):return [cyl(r+.005,.006,'Z',x,y,z+.003,bez,14,.002),cyl(r,h,'Z',x,y,z+.006+h/2,m,14,.004)]
def tilt(objs,cy,cz,a=SL):
    """build flat at z=0 around (0,0), then lay on the sloped panel through (cy,cz)"""
    o=join(objs);o.data.transform(Matrix.Translation((0,cy,cz))@Matrix.Rotation(a,4,'X'));return o
def seat(x,y,rot=0):
    L=[]
    def pad(w,l,h,X,Y,Z,m='fabric',rx=0):
        o=box(w,l,h,0,0,0,m,min(h*.42,.05),4)
        if rx:o.data.transform(Matrix.Rotation(rx,4,'X'))
        return move(o,X,Y,Z)
    L+=[pad(.5,.5,.12,0,0,-.80),pad(.1,.46,.15,-.23,.01,-.775,'leather'),pad(.1,.46,.15,.23,.01,-.775,'leather'),pad(.48,.13,.62,0,-.29,-.42,'fabric',.16),pad(.1,.15,.56,-.225,-.27,-.44,'leather',.16),pad(.1,.15,.56,.225,-.27,-.44,'leather',.16),pad(.3,.11,.19,0,-.385,.0,'leather',.12)]
    for s in(-1,1):L+=[tube([(s*.07,-.36,-.16),(s*.07,-.38,-.04)],.01,'metal',7),pad(.07,.34,.045,s*.31,-.06,-.56,'leather'),tube([(s*.31,-.22,-.56),(s*.31,-.27,-.72)],.018,'dark',8)]
    L+=[cyl(.06,.36,'Z',0,-.02,-1.06,'metal',18),lathe([(0,0),(.27,0),(.27,.03),(.1,.07),(.09,.1),(0,.1)],26,'Z',0,-.02,-1.38,'dark'),box(.44,.4,.05,0,-.01,-.89,'dark',.015)]
    o=join(L)
    if rot:o.data.transform(Matrix.Rotation(rot,4,'Z'))
    return move(o,x,y,0)
def handset(x,y,z):
    L=[box(.075,.21,.03,0,0,.015,'dark',.01),box(.05,.055,.045,0,.075,.055,'black',.018,3),box(.05,.055,.045,0,-.075,.055,'black',.018,3),box(.035,.17,.028,0,0,.08,'black',.013,3)];o=join(L);move(o,x,y,z)
    c=[(x+.03+.011*math.cos(i*.9),y-.10-.0011*i,z+.03-.0012*i+.011*math.sin(i*.9)) for i in range(70)];return [o,tube(c,.0032,'black',4)]
CW=((-.85,.92),(.50,1.62))
def cab(name,classic):
    W,F,B,T,FL=1.46,1.28,-1.55,.93,-1.38;L=[];body='cream' if classic else 'p1';low='p3' if classic else 'p2'
    # --- shell: front wall with windscreen openings, side walls with sliding windows, ceiling, floor
    fr=box(2*W+.1,.1,T-FL+.1,0,F+.05,(T+FL)/2,body,.01,1);cut=[]
    if classic:cut=[prism(rrect(w,.96,.12,6),'Y',F-.3,F+.4,'black',x,0,.16) for x,w in CW]
    else:cut=[prism(rrect(2.62,1.04,.2,8),'Y',F-.3,F+.4,'black',0,0,.165)]
    fr=boolean(fr,join(cut));L.append(fr)
    if classic:
        for x,w in CW:L+=[ring('Y',w+.05,1.01,.145,.035,F-.022,F+.004,'black',x,0,.16,6)]
    else:L.append(ring('Y',2.68,1.10,.225,.04,F-.028,F+.004,'black',0,0,.165,8))
    for s in(-1,1):
        w=box(.1,F-B+.1,T-FL+.1,s*(W+.05),(F+B)/2,(T+FL)/2,body,.01,1);w=boolean(w,join([prism(rrect(.98,.78,.11,5),'X',s*(W-.2),s*(W+.3),'black',0,.42,.12),prism(rrect(.62,.62,.1,5),'X',s*(W-.2),s*(W+.3),'black',0,-.62,.16)]));L.append(w)
        L+=[ring('X',1.03,.83,.13,.035,s*(W-.022),s*(W+.004),'black',0,.42,.12,5),ring('X',.67,.67,.12,.035,s*(W-.022),s*(W+.004),'black',0,-.62,.16,5),box(.02,.03,.80,s*(W-.005),.42,.12,'metal',.005,1),box(.03,.05,.11,s*(W-.03),.47,-.05,'black',.012,2)]
        L+=[box(.03,F-B,.98,s*(W-.012),(F+B)/2,FL+.49,low,.01,1),box(.045,F-B-.04,.05,s*(W-.02),(F+B)/2,-.36,'black',.018,2),box(.05,1.0,.045,s*(W-.03),.42,-.305,'black',.02,3)]
        # A-pillar cover and grab rail
        L+=[box(.17,.17,T-FL,s*(W-.05),F-.05,(T+FL)/2,body,.06,4),tube([(s*(W-.16),F-.14,-.12),(s*(W-.2),F-.19,-.09),(s*(W-.2),F-.19,.34),(s*(W-.16),F-.14,.37)],.013,'yellow' if classic else 'metal',8)]
        # louvred heater at foot level
        L+=[box(.03,.5,.2,s*(W-.035),-.3,FL+.2,'dark',.01,1)]+[box(.03,.46,.008,s*(W-.052),-.3,FL+.13+.02*k,'metal',0) for k in range(8)]
    # ceiling: padded panels, light strips, air outlets, speaker
    L+=[box(2*W+.1,F-B+.1,.06,0,(F+B)/2,T+.03,body,.01,1),box(.95,F-B-.5,.05,0,(F+B)/2+.05,T-.02,body,.022,3)]
    for s in(-1,1):L+=[box(.13,1.1,.03,s*.72,-.1,T-.012,'metal',.012,2),box(.09,1.04,.012,s*.72,-.1,T-.03,'lamp',.004,1)]
    for x in(-.3,.3):
        L.append(lathe([(0,-.012),(.03,-.014),(.034,-.004),(.055,-.004),(.06,-.016),(.07,-.01),(.07,.01)],20,'Z',x,.85,T-.05,'black'))
    L+=[cyl(.075,.012,'Z',0,.3,T-.05,'black',22,.004)]+[cyl(.006,.004,'Z',.022*i,.3+.022*j,T-.058,'dark',5,0) for i in range(-2,3) for j in range(-2,3) if i*i+j*j<7]
    # roller sun blind over the driver's half
    L+=[cyl(.028,1.5,'X',.45,F-.07,.69,'metal',12),box(1.46,.004,.09,.45,F-.07,.64,'fabric' if classic else 'dark',0),box(1.48,.016,.016,.45,F-.07,.595,'metal',.005,1)]
    # floor, kick plate, foot rest with vigilance pedal
    L+=[box(2*W,F-B,.04,0,(F+B)/2,FL-.02,'dark',.005,1)]+[box(2*W-.1,.012,.006,0,y,FL+.003,'black',0) for y in frange(B+.1,F-.1,.075)]
    L+=[box(.62,.34,.05,0,.86,FL+.12,'dark',.02,2,('X',.42)),box(.2,.2,.03,.06,.84,FL+.165,'metal',.01,2,('X',.42))]
    # back wall: door with window, extinguisher, hooks, breaker cabinet
    bk=box(2*W+.1,.08,T-FL+.1,0,B-.04,(T+FL)/2,body,.01,1);L.append(bk)
    L+=[box(.78,.035,2.05,.35,B+.018,FL+1.03,low,.02,2),ring('Y',.42,.6,.08,.03,B+.034,B+.045,'black',.35,0,.22,4),box(.36,.01,.54,.35,B+.037,.22,'glass',0),tube([(.64,B+.035,-.42),(.64,B+.09,-.42),(.52,B+.09,-.42)],.011,'metal',7)]
    L+=[box(.62,.12,1.15,-.85,B+.06,-.1,'grey',.02,2),box(.56,.02,1.08,-.85,B+.125,-.1,body,.01,1),cyl(.02,.02,'Y',-.62,B+.14,-.1,'metal',10)]+[box(.06,.012,.035,-1.05+.08*i,B+.138,.28-.09*j,'black' if (i+j)%4 else 'red',.003,1) for i in range(5) for j in range(3)]
    L+=[lathe([(0,0),(.065,0),(.07,.02),(.07,.36),(.05,.41),(.022,.43),(.022,.47),(0,.48)],18,'Z',1.18,B+.1,FL+.05,'red'),box(.03,.09,.05,1.18,B+.1,FL+.55,'black',.01,2),tube([(1.18,B+.13,FL+.53),(1.09,B+.17,FL+.4),(1.09,B+.17,FL+.2)],.009,'black',6)]
    # --- desk: wrap-around top with soft front edge
    n=18;inner=[(1.02*math.sin(math.radians(a))*1.0,.86-.62*math.cos(math.radians(a))**.8*1.0*0+(-.42)*abs(math.sin(math.radians(a)))**2.2) for a in[-90+180*i/n for i in range(n+1)]]
    inner=[(x*1.0,.50+(y-.86)*.95) for x,y in inner]
    out=[(-W+.03,.10),(-W+.03,F),(W-.03,F),(W-.03,.10)];poly=[(x,y) for x,y in inner][::-1]
    top=prism([(-W+.03,inner[0][1])]+[(-W+.03,F),(W-.03,F),(W-.03,inner[-1][1])]+poly,'Z',-.555,-.51,'p2');mod(top,'BEVEL',width=.012,segments=3,limit_method='ANGLE',angle_limit=math.radians(50));L.append(apply(top))
    ap=prism([(-W+.03,inner[0][1]+.06)]+[(-W+.03,F),(W-.03,F),(W-.03,inner[-1][1]+.06)]+[(x*.97,y+.07) for x,y in poly],'Z',FL+.0,-.55,low if classic else 'p2');L.append(ap)
    L.append(tube([(x,y-.004,-.532) for x,y in inner],.026,'leather',10))
    # binnacle carrying the instruments
    prof=[(.655,-.52),(.70,-.475),(.985,-.21),(1.03,-.188),(1.09,-.19),(F-.02,-.235),(F-.02,-.52)]
    bn=prism(prof,'X',-.93,.93,'p2');mod(bn,'BEVEL',width=.022,segments=4,limit_method='ANGLE',angle_limit=math.radians(20));L.append(apply(bn))
    L.append(prism([(.98,-.2),(1.03,-.165),(1.10,-.168),(1.10,-.19),(1.03,-.187),(.985,-.215)],'X',-.95,.95,'leather'))
    cy,cz=.84,-.345;P=[]
    if classic:
        P+=[box(1.5,.34,.012,0,0,.004,'p3',.004,1)]
        for x,r in((-.0,.135),(-.33,.1),(.33,.1)):P.append(lathe([(r+.022,0),(r+.022,.016),(r+.012,.024),(r+.002,.02),(r-.004,.006)],36,'Z',x,0,.006,'metal',None,False))
        for i in range(8):P+=knob(-.62+.035*0,-.12+.034*i,.008,['red','amber','green','blue','white','amber','green','red'][i],.011,.012);P+=knob(.62,-.12+.034*i,.008,['white','green','amber','red','blue','green','white','amber'][i],.011,.012)
        for i in range(6):
            for s in(-1,1):P+=[box(.03,.03,.008,s*.53,-.13+.05*i,.012,'metal',.003,1),tube([(s*.53,-.13+.05*i,.015),(s*.53,-.122+.05*i,.036)],.0045,'steel',6)]
    else:
        for x,w,h in((0,.47,.31),(-.49,.43,.29),(.49,.43,.29)):
            o=box(w+.034,h+.034,.026,x,0,.008,'black',.011,3);o=boolean(o,box(w,h,.05,x,0,.034,'screen',0));P.append(o)
            for i in range(7):P.append(box(.03,.012,.006,x-.15+.05*i,-h/2-.0105,.022,'grey',.002,1))
        for s in(-1,1):
            for i in range(4):P+=knob(s*.775,-.10+.06*i,.0,['red','amber','green','blue'][i],.014,.012)
            for i in range(4):P+=knob(s*.835,-.10+.06*i,.0,['white','green','amber','white'][i],.012,.01)
    L.append(tilt(P,cy,cz))
    # consoles either side: button rows, keys, mushroom stop, radio handset, gooseneck mic, clipboard, mug
    Z=-.51
    for i in range(5):
        for j in range(2):L+=knob(-.60-.045*i,.50+.05*j,Z,['white','green','amber','blue','red','white','white','amber','green','blue'][i*2+j],.013,.012)
    for i in range(4):
        for j in range(3):L+=[box(.034,.034,.008,.62+.05*i,.44+.05*j,Z+.004,'black',.004,2),box(.024,.024,.008,.62+.05*i,.44+.05*j,Z+.01,['white','amber','green','red'][(i+2*j)%4],.004,2)]
    L+=[box(.13,.13,.014,-1.16,.52,Z+.007,'yellow',.006,2),lathe([(0,0),(.022,0),(.022,.03),(.05,.034),(.053,.05),(.04,.064),(0,.07)],24,'Z',-1.16,.52,Z+.013,'red')]
    L+=handset(1.12,.36,Z);L+=[tube([(.99,.86,Z)]+[(.99-.10*math.sin(t*.4),.86-.02*t,Z+.05*t) for t in range(1,6)],.006,'black',7),lathe([(0,0),(.016,0),(.019,.02),(.016,.045),(0,.05)],12,'Z',.90,.75,Z+.25,'black')]
    L+=[box(.24,.32,.008,1.13,.74,Z+.004,'wood',.003,1,('Z',.15)),box(.205,.285,.004,1.13,.735,Z+.01,'white',.001,1,('Z',.15)),box(.09,.02,.012,1.10,.875,Z+.016,'metal',.004,1,('Z',.15))]+[box(.15-.03*(i%3),.004,.001,1.13-.006*i,.65+.02*i,Z+.0127,'dark',0,1,('Z',.15)) for i in range(10)]
    L+=[lathe([(0,.004),(.034,.0),(.04,.01),(.041,.095),(.037,.095),(.035,.012),(0,.01)],22,'Z',-1.22,.86,Z,'blue' if not classic else 'cream'),lathe([(0,0),(.036,0)],18,'Z',-1.22,.86,Z+.08,'wood'),tube([(-1.262,.86,Z+.075),(-1.288,.86,Z+.068),(-1.29,.86,Z+.035),(-1.262,.86,Z+.025)],.006,'blue' if not classic else 'cream',7)]
    # lever housings (the levers themselves move in the game)
    for x in(-.42,.42):
        L+=[box(.115,.33,.05,x,.42,Z+.02,'dark',.018,3),box(.03,.25,.012,x,.42,Z+.045,'black',.004,1)]+[box(.022,.003,.002,x+(.035 if x<0 else -.035),.31+.022*i,Z+.0465,'white',0) for i in range(11)]
    L+=[seat(0,-.12),seat(1.02,-.45,-.25)]
    # hanging coat and a duty bag: somebody works here
    if classic:L+=[box(.36,.12,.3,1.08,.05-.95,FL+.16,'leather',.04,3),tube([(.98,-.9,FL+.31),(.98,-.9,FL+.38),(1.18,-.9,FL+.38),(1.18,-.9,FL+.31)],.012,'leather',7)]
    # screen glass borders outside view + mirrors
    o=refine(join(L),.19);export(name,[('b',o)],35,.55)
def lever(name,m):
    L=[tube([(0,0,-.02),(0,.0,.13)],.0095,'steel',10),cyl(.014,.03,'Z',0,0,.012,'black',12)]
    if m=='red':L+=[box(.10,.036,.034,0,0,.145,'red',.015,4)]
    else:L+=[lathe([(0,0),(.012,.0),(.019,.012),(.024,.04),(.02,.062),(0,.07)],18,'Z',0,0,.115,'black'),lathe([(0,.069),(.012,.068),(.012,.072),(0,.073)],12,'Z',0,0,.115,'metal')]
    export(name,[('b',join(L))],40,.2)
def wiper():
    export('wiper',[('b',join([tube([(0,0,0),(.10,0,.004),(.52,0,.0)],.008,'black',6),box(.68,.012,.03,.52,.012,0,'black',.004,1),cyl(.022,.03,'Y',0,0,0,'dark',12)]))],35,0)
def backhead(small=False):
    """steam footplate: boiler front with everything on it. Origin: cab floor level, face at y=0, looking towards -Y"""
    B=.60;R=.88;L=[lathe([(0,-.05),(R-.09,-.05),(R-.02,-.03),(R,.02),(R,.2),(0,.2)],48,'Y',0,0,B,'black')]
    P=[(-.80,-.0),(.80,0),(.86,.62),(-.86,.62)];L.append(prism(P,'Y',-.048,.2,'black',0,0,0))
    L+=[cyl(.013,.02,'Y',(R-.06)*math.cos(a*math.pi/18),-.055,B+(R-.06)*math.sin(a*math.pi/18),'dark',6,.004) for a in range(0,19)]
    # firehole: ring, sliding doors ajar, the fire behind
    L+=[lathe([(.17,-.07),(.23,-.075),(.24,-.05),(.24,-.03)],30,'Y',0,0,.36,'dark',None,False),lathe([(0,-.052),(.18,-.052)],26,'Y',0,0,.36,'fire')]
    for s in(-1,1):o=prism([(s*q,z) for q,z in((.055,-.19),(.25,-.19),(.25,.19),(.055,.19))],'Y',-.095,-.078,'dark',0,0,.36);L.append(o)
    L+=[box(.62,.03,.022,0,-.085,.565,'steel',.006,1),box(.62,.03,.022,0,-.085,.155,'steel',.006,1),tube([(.25,-.09,.36),(.33,-.13,.42),(.36,-.16,.62)],.011,'steel',8),box(.6,.24,.025,0,-.16,.12,'metal',.008,1)]
    # manifold and copper pipework
    L+=[cyl(.045,.8,'X',0,-.14,B+.70,'copper',16)]+[cyl(.06,.03,'X',x,-.14,B+.70,'brass',14) for x in(-.4,-.2,0,.2,.4)]
    for i,x in enumerate((-.34,-.12,.12,.34)):L.append(tube([(x,-.14,B+.70),(x,-.17,B+.56),(x*1.7,-.15,B+.42),(x*1.9,-.11,B+.1-.05*i),(x*2.1,-.08,-.0)],.014 if i%2 else .019,'copper',9))
    def valve(x,z,r=.05,m='red',y=-.14):
        return [tube([(x,y+.08,z),(x,y,z)],.011,'brass',8),cyl(.022,.05,'Y',x,y+.05,z,'brass',10)]+[tube([(x+r*math.cos(a*math.pi/10),y,z+r*math.sin(a*math.pi/10)) for a in range(20)],.0075,m,6,True)]+[tube([(x,y,z),(x+r*math.cos(a*2.094),y,z+r*math.sin(a*2.094))],.005,m,5) for a in range(3)]
    for x,z,r in((-.4,B+.80,.045),(-.2,B+.81,.05),(.2,B+.81,.05),(.4,B+.80,.045),(-.62,B+.25,.055),(.62,B+.25,.055),(-.55,B-.1,.05),(.58,B-.12,.05)):L+=valve(x,z,r)
    # water gauges with protector glass
    for x in(-.27,.27):
        L+=[cyl(.013,.26,'Z',x,-.13,B+.22,'white',10),tube([(x-.03,-.155,B+.09),(x-.03,-.155,B+.35)],.004,'brass',5),tube([(x+.03,-.155,B+.09),(x+.03,-.155,B+.35)],.004,'brass',5)]
        for z in(.075,.365):L+=[box(.06,.09,.045,x,-.11,B+z,'brass',.012,2),tube([(x,-.15,B+z),(x+.05,-.19,B+z-.03)],.006,'steel',6)]
    # gauge bezels (faces are live in the game)
    for x,z,r in((0,B+.47,.125),(-.30,B+.56,.085),(.30,B+.56,.085)):L.append(lathe([(r-.004,-.122),(r+.004,-.142),(r+.018,-.14),(r+.02,-.12),(r+.016,-.05)],34,'Y',x,0,z,'brass',None,False));L.append(cyl(r+.012,.05,'Y',x,-.085,z,'black',28))
    # regulator quadrant, reverser column with wheel, brake pedestal, seats, tools
    L+=[tube([(.27*math.cos(math.radians(a)),-.12,B-.02+.27*math.sin(math.radians(a))) for a in range(-20,60,8)],.008,'steel',6),cyl(.05,.07,'Y',0,-.09,B-.02,'brass',18)]
    L+=[box(.12,.16,.72,.98,-.30,.36,'black',.03),tube([(.98+.17*math.cos(a*math.pi/14),-.40,.78+.17*math.sin(a*math.pi/14)) for a in range(28)],.012,'steel',8,True)]+[tube([(.98,-.40,.78),(.98+.17*math.cos(a*math.pi/2+.4),-.40,.78+.17*math.sin(a*math.pi/2+.4))],.009,'steel',6) for a in range(4)]+[cyl(.03,.12,'Y',.98,-.36,.78,'brass',12),tube([(.98+.155,-.40,.84),(.98+.155,-.48,.84)],.013,'wood',8)]
    L+=[lathe([(0,0),(.07,0),(.05,.05),(.035,.5),(.055,.56),(.055,.66),(0,.68)],16,'Z',.62,-.34,.0,'black'),tube([(.62,-.34,.64),(.75,-.46,.67)],.012,'brass',8),cyl(.018,.09,'X',.79,-.49,.675,'wood',10)]
    for s in(-1,1):L+=[box(.36,.34,.06,s*1.06,-1.12,.62,'leather',.025,3),box(.3,.28,.56,s*1.1,-1.12,.3,'wood',.012,1)]+([] if small else [box(.06,1.2,.045,s*1.28,-.75,1.22,'wood',.015,2)])
    F=1.35 if small else 2.5;W=2.42 if small else 2.56;L+=[box(W,F,.03,0,-.1-F/2,.045,'wood',.004,1)]+[box(W,.008,.034,0,-.2-.18*i,.047,'dark',0) for i in range(7 if small else 13)]
    L+=[tube([(-.95,-.5,.09),(-.72,-.22,1.0)],.015,'wood',8),box(.24,.30,.02,-.98,-.56,.09,'steel',.01,1,('Y',.2)),lathe([(0,0),(.05,.0),(.06,.03),(.06,.12),(.02,.17),(.018,.2),(0,.2)],14,'Z',-.55,-.2,B+.0,'brass') if False else box(.01,.01,.01,0,0,.3,'dark',0),lathe([(0,0),(.075,0),(.08,.02),(.08,.16),(.05,.2),(.05,.24),(0,.26)],16,'Z',-1.12,-.35,.06,'copper'),tube([(-1.06,-.35,.2),(-.96,-.35,.34)],.008,'copper',6)]
    export('backheadS' if small else 'backhead',[('b',refine(join(L),.3))],36,.5)
    if small:return
    export('regul',[('b',join([tube([(0,0,0),(.12,-.02,.03),(.34,-.03,.05)],.015,'steel',9),cyl(.022,.11,'X',.38,-.03,.053,'red',12,.008),cyl(.035,.05,'Y',0,0,0,'brass',16)]))],40,.2)
def cabs():
    cab('cabE',False);cab('cabD',True);lever('levA','black');lever('levB','red');wiper();backhead()
