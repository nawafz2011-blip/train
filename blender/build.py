# Original rolling stock for the train game, modelled in Blender. Run: python3 build.py ../models.js
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
reset()
def frange(a,b,s):
    r=[];
    while a<b-1e-6:r.append(a);a+=s
    return r
def move(o,x=0,y=0,z=0):o.data.transform(Matrix.Translation((x,y,z)));return o
def ringprism(w,h,r,t,axis,d0,d1,m,x=0,y=0,z=0,n=4):
    """hollow rounded frame"""
    A=rrect(w,h,r,n);B=rrect(w-2*t,h-2*t,max(r-t,.01),n);N=len(A);v=[]
    for d in(d0,d1):
        for P in(A,B):
            for a,b in P:v.append((d+x,a+y,b+z) if axis=='X' else (a+x,d+y,b+z))
    f=[]
    for i in range(N):
        j=(i+1)%N;f+=[(i,j,N+j,N+i),(2*N+i,2*N+j,3*N+j,3*N+i),(i,j,2*N+j,2*N+i),(N+i,N+j,3*N+j,3*N+i)]
    return obj('f',v,f,m)
def louvre(w,h,n,axis,d,x,y,z,m='black',s=1):
    """row of slats standing slightly proud"""
    L=[]
    for i in range(n):
        zz=z-h/2+h*(i+.5)/n
        L.append(box(.03,w,h/n*.45,x,y,zz,m,.004,1,('Y',s*.5)) if axis=='X' else box(w,.03,h/n*.45,x,y,zz,m,.004,1,('X',s*.5)))
    return L
def louvre_flat(w,h,nx,x,y,z,m='black'):
    return [box(.035,h,.02,x-w/2+w*(i+.5)/nx,y,z,m,.004,1) for i in range(nx)]
# ---------------------------------------------------------------- wheels and bogies
def wheelset(r,brake=True):
    L=[];n=26
    for s in(-1,1):
        prof=[(.09,-.09),(.12,-.09),(.13,-.03),(r*.62,-.012),(r*.8,-.045),(r-.012,-.05),(r,-.04),(r+.006,.03),(r+.034,.045),(r+.034,.062),(r+.01,.075),(r*.8,.075),(r*.66,.03),(.13,.05),(.12,.1),(.09,.1)]
        mats=[0,0,1,1,1,0,0,0,0,0,1,1,1,0,0]
        o=lathe([(a,b) for a,b in prof],n,'X',0,0,0,['steel','dark'],mats)
        if s>0:o.data.transform(Matrix.Scale(-1,4,(1,0,0)));o.data.flip_normals()
        L.append(move(o,-s*.7175 if s>0 else .7175)) if False else L.append(move(o,(-.7175 if s<0 else .7175)))
    L.append(cyl(.085,1.3,'X',0,0,0,'metal',14))
    if brake:
        for x in(-.28,.28):L.append(lathe([(.09,-.05),(r*.66,-.05),(r*.66,-.03),(r*.62,-.028),(r*.62,.028),(r*.66,.03),(r*.66,.05),(.09,.05)],28,'X',x,0,0,'metal'))
    return [('w',join(L))]
def bogie(r,span,axles,freight=False):
    zc=.9+r;L=[];ys=[0] if axles==1 else [(i/(axles-1)-.5)*span for i in range(axles)];E=span/2+.42
    for s in(-1,1):
        x=s*1.0
        if freight: P=[(-E,zc-.1),(-E,zc+.17),(-.62,zc+.3),(.62,zc+.3),(E,zc+.17),(E,zc-.1),(E-.3,zc-.1),(.5,zc-.27),(-.5,zc-.27),(-E+.3,zc-.1)]
        else: P=[(-E,zc+.16),(-E,zc+.34),(-span/2+.35,zc+.38),(-.75,zc+.2),(.75,zc+.2),(span/2-.35,zc+.38),(E,zc+.34),(E,zc+.16),(span/2-.3,zc+.14),(.6,zc-.06),(-.6,zc-.06),(-span/2+.3,zc+.14)]
        o=prism(P,'X',x-.07,x+.07,'dark');mod(o,'BEVEL',width=.022,segments=2,limit_method='ANGLE');L.append(apply(o))
        for y in ys:
            L.append(box(.2,.34,.27,x,y,zc,'black',.04));L.append(cyl(.115,.06,'X',x+s*.12,y,zc,'metal',18));L.append(cyl(.045,.03,'X',x+s*.16,y,zc,'steel',10))
            if not freight:
                for d in(-.24,.24):
                    L.append(coil(.075,.017,.2,3.5,x,y+d,zc+.11));L.append(cyl(.09,.025,'Z',x,y+d,zc-.0,'dark',12))
                    L.append(box(.16,.16,.05,x,y+d,zc-.03,'black',.01,1))
            L.append(box(.07,.05,.28,s*.74,y+(r+.055)*(1 if y<=0 else -1),zc,'black',.015,1))
        if freight:
            for d in(-.17,0,.17):L.append(coil(.07,.018,.24,3.5,x,d,zc+.02))
            L.append(box(.2,.62,.07,x,0,zc-.15,'dark',.015))
        else:
            L.append(lathe([(0,-.1),(.2,-.1),(.25,-.06),(.25,-.02),(.22,0),(.25,.02),(.25,.06),(.2,.1),(0,.1)],22,'Z',s*.92,0,zc+.33,'black'))
            L.append(tube([(x+s*.12,-.55,zc+.02),(x+s*.12,.25,zc+.3)],.035,'steel',10));L.append(tube([(x+s*.12,-.25,zc+.125),(x+s*.12,.25,zc+.3)],.05,'black',10))
    L.append(box(1.9,.5,.2,0,0,zc+.14,'dark',.04))
    for y in(-E+.06,E-.06):L.append(box(1.95,.1,.13,0,y,zc+(.03 if freight else .25),'dark',.02))
    if not freight:
        for y in ys:L.append(box(.5,.34,.3,.28 if y<0 else -.28,y+(.42 if y<0 else -.42),zc+.02,'black',.05))
    for s in(-1,1):L.append(box(.03,.24,.2,s*.72,s*(E+.02),zc-r+.2,'dark',.008,1))
    return [('f',join(L))]
# ---------------------------------------------------------------- shared car parts
def body_loft(sec,rows,rings,insets=0,m=None):
    """sec: list of (x,z); rows: material per segment; rings: list of functions mapping (x,z)->(x,y,z)"""
    if insets:
        cz=max(z for _,z in sec)/2;H=max(z for _,z in sec);W=max(x for x,_ in sec);sec=[(x*(1-insets/W),cz+(z-cz)*(1-insets*2/H)) for x,z in sec]
    R=[[f(x,z) for x,z in sec] for f in rings];n=len(sec);mats=['p1','p2','p3','roof','grey','dark'] if m is None else [m]
    v=[p for r in R for p in r];f=[];fm=[]
    for j in range(len(R)-1):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i));fm.append(mats.index(rows[i]) if m is None else 0)
    f+=[tuple(range(n)),tuple((len(R)-1)*n+i for i in range(n))];fm+=[0,0];return obj('body',v,f,mats,fm)
def with_bands(sec,bands,roof_z,skirt_z):
    """insert points at band heights so liveries follow the shape exactly; bands: (z0,z1,mat)"""
    cuts=sorted({q for a,b,_ in bands for q in(a,b)}|{roof_z,skirt_z});out=[]
    n=len(sec)
    for i in range(n):
        a,b=sec[i],sec[(i+1)%n];out.append(a);c=[q for q in cuts if min(a[1],b[1])+1e-4<q<max(a[1],b[1])-1e-4]
        for q in(c if b[1]>a[1] else c[::-1]):t=(q-a[1])/(b[1]-a[1]);out.append((a[0]+(b[0]-a[0])*t,q))
    rows=[]
    for i in range(len(out)):
        z=(out[i][1]+out[(i+1)%len(out)][1])/2;m='p1'
        if z>roof_z:m='roof'
        elif z<skirt_z:m='grey'
        for a,b,k in bands:
            if a<=z<=b:m=k
        rows.append(m)
    return out,rows
def dentable(o,L,step=.55):return clean(slices(o,ys=frange(step,L,step)))
def ac_unit(y,z,w=1.7,l=2.4,h=.26):
    L=[box(w,l,h,0,y,z+h/2,'grey',.06,3)]
    for d in(-l*.25,l*.25):
        L.append(cyl(.36,.03,'Z',0,y+d,z+h+.01,'black',24));L.append(tube([(.36*math.cos(a*math.pi/8),y+d+.36*math.sin(a*math.pi/8),z+h+.03) for a in range(16)],.018,'metal',5,True))
        for k in range(4):a=k*math.pi/4;L.append(tube([(.36*math.cos(a),y+d+.36*math.sin(a),z+h+.03),(-.36*math.cos(a),y+d-.36*math.sin(a),z+h+.03)],.009,'metal',4))
    for s in(-1,1):
        for i in range(7):L.append(box(.02,.05,h*.5,s*(w/2+.002),y-l/2+.3+i*(l-.6)/6,z+h*.5,'black',.004,1))
    return join(L)
def pantograph(y,z):
    L=[box(1.3,1.5,.07,0,y,z+.12,'dark',.02)]
    for sx in(-1,1):
        for sy in(-1,1):L.append(lathe([(0,0),(.07,0),(.07,.02),(.04,.03),(.07,.05),(.04,.065),(.07,.085),(.04,.1),(0,.1)],10,'Z',sx*.55,y+sy*.6,z,'p1'))
    k=(0,y-.75,z+.62);L.append(tube([(0,y+.55,z+.2),k],.042,'dark',10));L.append(tube([(.12,y+.35,z+.2),(.06,y-.7,z+.55)],.018,'metal',6))
    top=z+1.28
    for s in(-1,1):L.append(tube([(s*.05,k[1],k[2]),(s*.42,y+.42,top-.06)],.024,'dark',8))
    L.append(tube([(-.42,y+.42,top-.06),(.42,y+.42,top-.06)],.02,'dark',8))
    for d in(-.14,.14):L.append(tube([(-.95,y+.42+d,top-.16),(-.72,y+.42+d,top-.02),(-.5,y+.42+d,top),(.5,y+.42+d,top),(.72,y+.42+d,top-.02),(.95,y+.42+d,top-.16)],.022,'metal',8))
    for s in(-1,1):L.append(tube([(s*.45,y+.28,top-.01),(s*.45,y+.56,top-.01)],.015,'metal',6))
    return join(L)
def gangway(hw,h,z0,y,s):
    L=[]
    for i in range(4):L.append(ringprism(hw*2*.62,h*.74,.18,.07,'Y',y+s*(.02+i*.085),y+s*(.075+i*.085),'black',0,0,z0+h*.46))
    L.append(prism(rrect(hw*2*.56,h*.68,.15),'Y',y-.01,y+s*.05,'dark',0,0,z0+h*.46));return L
def coupler(y,s,z=1.5):
    return [box(.5,.12,.42,0,y,z,'dark',.03),box(.2,.5,.2,0,y+s*.2,z,'metal',.04),box(.32,.22,.32,0,y+s*.42,z,'dark',.05)]
# ---------------------------------------------------------------- electric multiple units
def emu(name,hw,h,sh,L,nl,kind,bands,win,doors,roof_z,z0=1.18,tip=1.25,doorpaint=None):
    def make(nose):
        h1=h-(z0-.98);sec=section(hw,h1,sh-(z0-.98),under=.3,lean=.06);sec,rows=with_bands(sec,[(a-(z0-.98),b-(z0-.98),m) for a,b,m in bands],roof_z-(z0-.98),.34)
        H=h1;end=L+(nl if nose else 0);ident=lambda y:(lambda x,z:(x,y,z));rings=[ident(0),ident(L)]
        slope=.26
        if nose and kind=='bullet':
            rings=[ident(0),ident(L)];N=34;zc=.52
            for i in range(1,N+1):
                q=i/N;t=1-(1-q)**1.7
                w=max(1e-3,(1-t**2.5))**.56;top=H-(H-tip)*(t**1.32*(1-.10*math.sin(math.pi*t)));vr=max(1e-3,(1-t**16))**.5;bz=.16*t*t
                def fn(x,z,t=t,w=w,top=top,vr=vr,bz=bz):
                    zz=bz+z/H*(top-bz);bump=.13*math.exp(-((t-.3)/.13)**2)*max(0,1-(x/.95)**2)*(z/H)**4;return(x*max(w,.015),L+nl*t,zc+(zz+bump-zc)*max(vr,.02))
                rings.append(fn)
        elif nose:
            N=18
            for i in range(1,N+1):
                q=i/N;t=1-(1-q)**1.6;w=1-.07*t*t;e=max(0,(t-.8)/.2);k=1-.075*(1-math.sqrt(max(0,1-e*e)));top=H-.16*t*t
                def fn(x,z,t=t,w=w,k=k,top=top):zz=z/H*top;zz=H*.45+(zz-H*.45)*k;return(x*w*k,L+nl*t-max(0,zz-.95)*slope*t*t,zz)
                rings.append(fn)
        b=body_loft(sec,rows,rings);cz=lambda z:z-(z0-.98)
        # ribbon + windows
        w0,w1=cz(win['z'][0]),cz(win['z'][1]);cut=[];loco='grill' in win
        free=[(1.25,L-1.25)]
        dd=[y for y in doors]
        spans=[];edge=1.15
        ds=sorted(dd);a=edge
        for y in ds:
            if y-.75-a>1.2:spans.append((a,y-.75))
            a=y+.75
        if L-edge-a>1.2:spans.append((a,L-edge))
        for s in(-1,1):
            if doorpaint:cut+=[prism(rrect(1.22,2.16,.1,4),'X',s*(hw-.05),s*(hw+.3),doorpaint,0,y,1.42) for y in dd]
            for a,c in(win['grill'] if loco else spans):cut.append(prism(rrect(c-a-.14,w1-w0+.2,.13,5),'X',s*(hw-.022-.06*.7),s*(hw+.3),'black',0,(a+c)/2,(w0+w1)/2))
        b=boolean(b,join(cut));cut=[]
        for s in(-1,1):
            for a,c in([] if loco else spans):
                n=max(1,round((c-a-.3)/win['pitch']));p=(c-a-.3)/n
                for i in range(n):cut.append(prism(rrect(min(win['w'],p-.16),w1-w0,.11,4),'X',s*(hw-.075-.06*.7),s*(hw+.3),'glass',0,a+.15+p*(i+.5),(w0+w1)/2))
            for y in dd:
                cut.append(ringprism(1.24,2.18,.1,.03,'X',s*(hw-.1),s*(hw+.3),'black',0,y,.3+1.12,4))
                cut.append(box(.4,.022,2.1,s*(hw+.1),y,.3+1.12,'black',0))
                for d in(-.3,.3):cut.append(prism(rrect(.34,.95,.08),'X',s*(hw-.075-.04),s*(hw+.3),'glass',0,y+d,.3+1.5))
            # equipment louvres in the skirt
            for y in frange(5.2,L-5,1.9):
                for i in range(5):cut.append(box(.12,.6,.028,s*(hw-.02),y,.1+i*.05,'black',0))
        b=boolean(b,join(cut))
        # wheel arches
        arch=[prism([(-1.72,-.3),(1.72,-.3),(1.72,.2),(1.45,.44),(-1.45,.44),(-1.72,.2)],'X',-3,3,'dark',0,y,0) for y in(2.6,L-2.6)];b=boolean(b,join(arch))
        extra=[]
        if loco:
            for s in(-1,1):
                for a,c in win['grill']:extra+=louvre(c-a-.24,w1-w0+.08,9,'X',0,s*(hw-.05),(a+c)/2,(w0+w1)/2,'grey',s)
        if nose and kind=='bullet':
            inner=body_loft(sec,rows,rings[1:],.045,'glass')
            def shell(outline,axis,d0,d1,side,inn,**k):
                c=prism(outline,axis,d0,d1,side,**k);i2=inn.copy();i2.data=inn.data.copy();bpy.context.scene.collection.objects.link(i2);return boolean(c,i2)
            ya,yb=(L+nl*.17,L+nl*.49) if nl<15 else (L+nl*.13,L+nl*.40);yy=ya+.0
            def screen(g):
                P=[];lo,hi=ya-g,yb+g
                for i in range(25):
                    a=math.pi*i/24;P.append(((.66+g)*math.copysign(abs(math.cos(a))**.7,math.cos(a)),(lo+hi)/2+0*a+(hi-lo)/2*math.sin(a)**.8))
                for i in range(1,24):
                    a=math.pi+math.pi*i/24;P.append(((.98+g)*math.copysign(abs(math.cos(a))**.55,math.cos(a)),(lo+hi)/2+(hi-lo)/2*-(abs(math.sin(a))**.6)))
                return P
            inn2=body_loft(sec,rows,rings[1:],.014,'black')
            b=boolean(b,shell(screen(.09),'Z',1.0,4.6,'black',inn2));b=boolean(b,shell(screen(0),'Z',1.0,4.6,'black',inner))
            # lenses and their dark surrounds: slices of the nose itself, standing a few millimetres proud
            for s in(-1,1):
                for g,off,mt in((.05,-.004,'black'),(0,-.010,'lamp')):
                    y0=L+nl*.73;lo=lambda y:.98-.20*(y-y0)/1.0
                    P=[(y0-.85-g,lo(y0-.85)+.05+g),(y0-.2,lo(y0-.2)+.13+g),(y0+.45,lo(y0+.45)+.10+g),(y0+.7+g,lo(y0+.7)),(y0+.4,lo(y0+.4)-.07-g),(y0-.3,lo(y0-.3)-.02-g),(y0-.85-g,lo(y0-.85)-g)]
                    c=prism(P,'X',s*.10,s*2.2,mt);o2=body_loft(sec,rows,rings[1:],off,mt);extra.append(boolean(c,o2,'INTERSECT'))
            g2=body_loft(sec,rows,rings[1:],.016,'black')
            for t0 in(.88,):b=boolean(b,shell([(-2,L+nl*t0-.011),(2,L+nl*t0-.011),(2,L+nl*t0+.011),(-2,L+nl*t0+.011)],'Z',-1,5,'black',g2))
            lampi=g2
            for o in(inner,inn2,lampi):bpy.data.objects.remove(o)
            extra+=[ringprism(.7,.42,.12,.02,'Y',0,.01,'black')] if False else []
        elif nose:
            fy=lambda z:L+nl-max(0,z-.95)*slope
            def shear(o):
                for v in o.data.vertices:v.co.y-=max(0,v.co.z-.95)*slope
                return o
            f0=L+nl;zt=cz(sh)*.985
            b=boolean(b,shear(prism(rrect(hw*1.72,zt-1.2,.2,6),'Y',f0-.02,f0+1.2,'black',0,0,(zt+1.2)/2)))
            z1=1.36;b=boolean(b,shear(prism(rrect(hw*1.58,zt-z1-.36,.15,6),'Y',f0-.075,f0+1.2,'glass',0,0,(zt-.36+z1)/2+.02)))
            b=boolean(b,shear(prism(rrect(1.2,.2,.04,3),'Y',f0-.05,f0+1.2,'yellow',0,0,zt-.17)))
            for s in(-1,1):extra.append(shear(prism(rrect(.52,.23,.1,6),'Y',f0-.08,f0+.006,'black',s*(hw*.62),0,.86)))
            for s in(-1,1):
                for d in(-.11,.11):extra.append(lathe([(0,.0),(.075,.0),(.085,.02),(.07,.045),(0,.055)],16,'Y',s*hw*.62+d,f0-.012,.86,'lamp'))
                extra.append(shear(box(.028,.02,.62,s*.32,f0-.05,1.68,'dark',.004,1,('Y',-s*.45))));extra.append(shear(cyl(.03,.05,'Y',s*.18,f0-.04,1.4,'dark',8)))
                extra+=[tube([(s*(hw*.93),f0-.55,1.62),(s*(hw+.22),f0-.42,1.66),(s*(hw+.22),f0-.42,1.45)],.016,'dark',6),box(.05,.16,.32,s*(hw+.23),f0-.42,1.5,'black',.02)]
            extra+=[box(hw*1.5,.22,.34,0,f0-.02,.16,'dark',.06),box(hw*1.62,.06,.05,0,f0+.02,.42,'dark',.015)]+coupler(f0+.0,1,.36)
        # roof equipment, underframe, ends
        extra+=[box(hw*1.5,L-6.2,.42,0,L/2,.22,'dark',.05)]
        for y in frange(5.4,L-5,2.6):extra.append(box(hw*1.55,1.5,.3,0,y+.6,-.02,'black',.05))
        extra+=gangway(hw,H,0,0,-1)
        if not nose:extra+=gangway(hw,H,0,L,1)
        extra+=[box(.05,L-3,.05,s*hw*.55,L/2,H-.055,'grey',.015,1) for s in(-1,1)]
        b=dentable(b,L+(nl*.8 if nose else 0),.6 if not nose else .7);move(b,0,0,z0);move(ex:=join(extra),0,0,z0)
        P=[('b',b),('x',ex)]
        for y in((L*.3,) if nose else (L*.24,L*.76)):P.append(('d',ac_unit(y,z0+H-.05,hw*1.05)))
        return P
    export(name+'_head',make(True));export(name+'_mid',make(False));export(name+'_panto',[('d',pantograph(0,0))])
# ---------------------------------------------------------------- passenger coach
def coach():
    L=17;hw,h,sh=1.45,3.2,2.72;z0=1.3;sec=section(hw,h,sh,under=.12,lean=.03,ex=2.1);sec,rows=with_bands(sec,[(.98,1.05,'p2'),(2.12,2.19,'p2')],2.66,.3)
    b=body_loft(sec,rows,[lambda x,z:(x,0,z),lambda x,z:(x,L,z)]);cut=[];ex=[];ws=[1.95+i*1.455 for i in range(10)]
    for s in(-1,1):
        for y in ws:cut.append(prism(rrect(.98,.8,.1,4),'X',s*(hw-.075),s*2,'glass',0,y,1.6));ex.append(ringprism(1.07,.89,.13,.05,'X',s*(hw-.045),s*(hw+.012),'metal',0,y,1.6));ex.append(box(.02,.98,.022,s*(hw-.05),y,1.78,'metal',.004,1))
        for y in(.8,L-.8):
            cut.append(prism(rrect(.82,2.05,.05,2),'X',s*(hw-.05),s*2,'p3',0,y,1.38));cut.append(prism(rrect(.5,.72,.08,3),'X',s*(hw-.1),s*2,'glass',0,y,1.72))
            for d in(-.5,.5):ex.append(tube([(s*(hw+.0),y+d,.75),(s*(hw+.055),y+d,.78),(s*(hw+.055),y+d,1.75),(s*(hw+.0),y+d,1.78)],.016,'yellow',6))
            ex.append(box(.05,.05,.12,s*(hw-.03),y+.3,1.22,'metal',.01,1));
            for k in range(2):ex.append(box(.3,.72,.04,s*(hw-.1),y,-.02-.27*k,'dark',.01,1));
            for d in(-.36,.36):ex.append(box(.05,.03,.55,s*(hw-.1),y+d,-.1,'dark',.006,1))
    b=boolean(b,join(cut))
    for y in(0,L):
        q=-1 if y==0 else 1;ex+=gangway(hw,h,0,y,q);ex+=[box(.12,.1,.34,s*1.12,y+q*.02,2.4,'tail' if q<0 else 'dark',.03) for s in(-1,1)]
        for s in(-1,1):ex+=[cyl(.16,.05,'Y',s*.86,y+q*.42,.02,'metal',18),cyl(.07,.4,'Y',s*.86,y+q*.2,.02,'dark',12)]
        ex.append(tube([(1.2,y+q*.05,.4),(1.2,y+q*.05,2.5)],.014,'metal',5))
    ex+=[box(.22,L-.6,.26,s*.62,L/2,-.02,'dark',.03) for s in(-1,1)]
    ex+=[box(2.3,1.9,.55,0,6.3,-.2,'black',.05),box(2.1,1.3,.5,0,9.9,-.18,'dark',.05),box(2.2,.9,.42,0,11.7,-.15,'grey',.05),cyl(.24,1.7,'Y',-.7,8.3,-.18,'dark',18,.06),cyl(.24,1.7,'Y',.7,8.3,-.18,'dark',18,.06)]
    for s in(-1,1):ex+=louvre(1.7,.36,5,'X',0,s*1.155,6.3,-.2,'dark',s)
    ex+=[box(.045,L-.4,.035,s*.98,L/2,h-.17,'roof',.01,1) for s in(-1,1)]
    P=[('b',move(dentable(b,L,.55),0,0,z0)),('x',move(join(ex),0,0,z0))]
    for i,y in enumerate((2.6,5.55,8.5,11.45,14.4)):P.append(('d',lathe([(0,0),(.2,0),(.2,.05),(.3,.06),(.31,.11),(.2,.19),(0,.21)],18,'Z',0,y,z0+h-.03,'roof')))
    export('coach',P)
# ---------------------------------------------------------------- diesel locomotive
def diesel():
    L=21;ex=[];b=[]
    b.append(box(3.0,20.3,.34,0,10.5,2.03,'dark',.03));ex+=[box(.05,20.3,.16,s*1.5,10.5,2.0,'p3',.012,1) for s in(-1,1)]
    hood=box(2.24,14.3,2.42,0,7.95,3.4,'p1',.14,4);cut=[]
    for s in(-1,1):
        for i in range(8):cut.append(ringprism(1.55,1.62,.05,.018,'X',s*1.1,s*1.5,'black',0,1.75+i*1.66,3.28,2))
        cut.append(prism(rrect(2.3,.85,.05,2),'X',s*1.07,s*1.5,'black',0,2.55,4.05));cut.append(prism(rrect(2.0,.62,.05,2),'X',s*1.07,s*1.5,'black',0,10.4,4.12))
    hood=boolean(hood,join(cut));hood=slices(hood,zs=(2.98,3.04,3.56));paint(hood,lambda c,n,m:('p2' if 3.04<c.z<3.56 else 'p3' if 2.98<c.z<3.04 else None) if m=='p1' and abs(n.x)>.5 else None);b.append(dentable(hood,16,.6))
    for s in(-1,1):
        for y,w,z,h,n in((2.55,2.24,4.05,.78,8),(10.4,1.94,4.12,.56,6)):ex+=louvre(w,h,n,'X',0,s*1.1,y,z,'grey',s)
        for i in range(8):ex+=louvre(.95,.42,5,'X',0,s*1.115,1.75+i*1.66,2.75,'dark',s) if i%2==0 else [];ex.append(box(.05,.05,.16,s*1.13,1.75+i*1.66+.6,3.3,'metal',.012,1))
    # cab
    cab=box(2.98,3.4,2.95,0,16.9,3.62,'p1',.12,4);cut=[]
    for s in(-1,1):
        cut.append(prism(rrect(1.15,.86,.1,4),'X',s*1.42,s*2,'glass',0,17.65,4.32));cut.append(prism(rrect(.82,.86,.1,4),'X',s*1.42,s*2,'glass',0,16.2,4.32));cut.append(prism(rrect(1.14,.84,.09,4),'Y',18.52,19.2,'glass',s*.68,0,4.38));cut.append(prism(rrect(.62,.62,.08,4),'Y',14.4,15.27,'glass',s*1.28*.9,0,4.5))
        cut.append(ringprism(.8,2.2,.05,.02,'X',s*1.44,s*2,'black',0,16.2,3.5,2))
    cab=boolean(cab,join(cut));cab=slices(cab,zs=(2.98,3.04,3.56));paint(cab,lambda c,n,m:('p2' if 3.04<c.z<3.56 else 'p3' if 2.98<c.z<3.04 else None) if m=='p1' else None);b.append(cab)
    rf=box(3.12,3.72,.16,0,16.95,5.1,'dark',.06,3);ex.append(rf);ex+=[box(3.0,.16,.05,0,18.78,4.98,'dark',.015,1)]
    for s in(-1,1):
        ex+=[ringprism(1.23,.94,.13,.045,'X',s*1.47,s*1.515,'black',0,17.65,4.32),ringprism(.9,.94,.13,.045,'X',s*1.47,s*1.515,'black',0,16.2,4.32),ringprism(1.22,.92,.12,.045,'Y',18.58,18.625,'black',s*.68,0,4.38),box(.028,.03,.7,s*.62,18.64,4.36,'dark',.005,1,('Y',s*.4))]
        ex+=[tube([(s*1.5,18.35,4.55),(s*1.78,18.42,4.55),(s*1.78,18.42,4.2)],.015,'dark',6),box(.05,.2,.36,s*1.79,18.42,4.38,'black',.02)]
    # short nose
    nose=box(2.24,1.9,1.55,0,19.42,2.95,'p1',.16,5);nose=boolean(nose,ringprism(.8,1.25,.05,.018,'Y',20.33,20.6,'black',0,0,2.95,2));nose=slices(nose,zs=(2.98,3.04,3.56));paint(nose,lambda c,n,m:('p2' if 3.04<c.z<3.56 else 'p3' if 2.98<c.z<3.04 else None) if m=='p1' and n.z<.7 else None);b.append(nose)
    for y,q in((20.37,1),(.78,-1)):
        for s in(-1,1):ex+=[lathe([(0,0),(.17,0),(.17,.07),(.14,.08),(.13,.05),(0,.05)] if q>0 else [(0,0),(.17,0),(.17,-.07),(.14,-.08),(.13,-.05),(0,-.05)],18,'Y',s*.78,y,3.32,['metal','lamp'],[0,0,0,0,1])]
    ex+=[lathe([(0,0),(.2,0),(.2,.08),(.17,.09),(.16,.05),(0,.05)],20,'Y',0,18.62,4.93,['metal','lamp'],[0,0,0,0,1])]
    # ends: beam, plough, coupler, steps, hoses
    for y,q in((20.62,1),(.38,-1)):
        ex+=[box(3.0,.16,.62,0,y,1.72,'p3',.03),box(.5,.2,.5,0,y+q*.05,1.62,'dark',.04)]
        pl=prism([(-1.35,.0),(1.35,0),(1.2,.55),(-1.2,.55)],'Y',y+q*.02,y+q*.1,'dark',0,0,.98);ex.append(pl)
        ex+=[box(.24,.42,.24,0,y+q*.3,1.6,'metal',.05),box(.36,.2,.34,0,y+q*.5,1.6,'dark',.06)]
        for s in(-1,1):
            ex.append(tube([(s*.45,y+q*.08,1.72),(s*.47,y+q*.24,1.45),(s*.4,y+q*.24,1.2)],.028,'black',7))
            for k in range(3):ex.append(box(.42,.36,.04,s*1.3,y-q*.32,1.88-.3*k,'metal',.008,1))
            for z in(1.0,):ex.append(box(.04,.5,1.05,s*1.08,y-q*.32,1.55,'dark',.01,1))
            ex.append(tube([(s*1.44,y-q*.05,2.2),(s*1.44,y-q*.05,3.15),(s*.95,y-q*.02,3.15),(s*.95,y-q*.02,2.2)],.022,'yellow',7))
    for s in(-1,1):
        P=[(s*1.44,.9,2.2),(s*1.44,.9,3.2),(s*1.44,15.1,3.2),(s*1.44,15.1,2.2)];ex.append(tube(P,.022,'yellow',7));ex.append(tube([(s*1.44,.9,2.7),(s*1.44,15.1,2.7)],.016,'yellow',6))
        for y in frange(2.7,15,1.77):ex.append(tube([(s*1.44,y,2.2),(s*1.44,y,3.2)],.018,'yellow',6))
    tank=prism([(-1.32,1.0),(-1.0,.0),(1.0,0),(1.32,1.0)],'Y',7.4,13.6,'dark',0,0,.98);mod(tank,'BEVEL',width=.09,segments=3,limit_method='ANGLE');ex.append(apply(tank))
    for s in(-1,1):ex+=[cyl(.2,2.6,'Y',s*1.24,10.5,1.35,'grey',18,.08),cyl(.06,.04,'X',s*1.26,8.0,1.7,'yellow',10)]
    P=[('b',join(b)),('x',join(ex))]
    for y in(2.0,3.75):
        F=[cyl(.72,.14,'Z',0,y,4.66,'grey',30,.03),cyl(.62,.03,'Z',0,y,4.74,'black',30)]+[tube([(q*math.cos(a*math.pi/12),y+q*math.sin(a*math.pi/12),4.765) for a in range(24)],.011,'metal',4,True) for q in(.2,.41,.62)]
        for k in range(6):a=k*math.pi/6;F.append(tube([(.62*math.cos(a),y+.62*math.sin(a),4.77),(-.62*math.cos(a),y-.62*math.sin(a),4.77)],.011,'metal',4))
        P.append(('d',join(F)))
    st=box(.55,.95,.3,0,11,4.7,'dark',.05);st=boolean(st,box(.3,.65,.4,0,11,4.86,'black',0));P.append(('d',join([st]+[box(1.1,1.5,.12,0,7.2,4.64,'grey',.03),box(1.3,1.1,.16,0,13.6,4.66,'grey',.04)])))
    H=[box(.3,.2,.08,.5,16.2,5.22,'dark',.02)]+[lathe([(0,0),(.03,0),(.035,.2),(.05,.28),(.09,.36),(.08,.36),(0,.3)],12,'Y',.4+.1*i,16.2,5.32,'metal') for i in range(3)];P.append(('d',join(H)))
    export('diesel',P)
# ---------------------------------------------------------------- freight
def tank():
    b=lathe([(0,-6.45),(.55,-6.38),(.95,-6.2),(1.2,-5.93),(1.3,-5.6),(1.3,5.6),(1.2,5.93),(.95,6.2),(.55,6.38),(0,6.45)],40,'Y',0,7.6,3.12,'p1');b=dentable(b,14,.45)
    ex=[box(.42,15,.3,0,7.6,1.62,'dark',.03)]+[box(.16,15,.24,s*1.05,7.6,1.7,'dark',.02) for s in(-1,1)]
    for y in(1.0,3.1,7.6,12.1,14.2):ex.append(box(2.2,.18,.22,0,y,1.68,'dark',.02))
    for y in(3.1,12.1):
        sd=prism([(-1.1,1.75),(1.1,1.75),(1.22,2.6),(.95,2.28),(.5,2.02),(0,1.9),(-.5,2.02),(-.95,2.28),(-1.22,2.6)],'Y',y-.09,y+.09,'dark');ex.append(sd);ex.append(tube([(1.325*math.cos(a*math.pi/20),y,3.12+1.325*math.sin(a*math.pi/20)) for a in range(-6,27)],.03,'dark',6))
    for y in(5.2,7.6,10.0):ex.append(tube([(1.306*math.cos(a*math.pi/16),y,3.12+1.306*math.sin(a*math.pi/16)) for a in range(32)],.012,'p1',5,True))
    ex+=[lathe([(0,0),(.42,0),(.42,.28),(.5,.29),(.5,.36),(.3,.44),(0,.46)],24,'Z',0,7.6,4.36,'p1'),box(1.25,3.6,.035,0,7.6,4.44,'metal',.008,1)]
    for a in range(8):ex.append(cyl(.028,.05,'Z',.45*math.cos(a*math.pi/4),7.6+.45*math.sin(a*math.pi/4),4.75,'steel',6))
    for s in(-1,1):
        ex.append(tube([(s*.6,5.85,4.45),(s*.6,5.85,5.05),(s*.6,9.35,5.05),(s*.6,9.35,4.45)],.02,'yellow',6));ex.append(tube([(s*.6,7.6,4.45),(s*.6,7.6,5.05)],.018,'yellow',6))
        for d in(-.2,.2):ex.append(tube([(s*1.18,7.6+d,1.75),(s*1.45,7.6+d,2.5),(s*1.42,7.6+d,3.7),(s*.95,7.6+d,4.35),(s*.62,7.6+d,4.5)],.018,'metal',6))
        for k in range(9):
            t=k/8;P=[(1.2,1.85),(1.36,2.25),(1.45,2.6),(1.45,2.95),(1.43,3.3),(1.41,3.65),(1.25,3.95),(1.02,4.2),(.8,4.4)][k];ex.append(tube([(s*P[0],7.4,P[1]),(s*P[0],7.8,P[1])],.014,'metal',5))
        ex.append(box(.02,1.2,.62,s*1.315,4.35,3.12,'plate',.004,1) if False else None)
        ex.append(cyl(.2,1.0,'Y',s*.6,9.4,1.4,'dark',16,.05))
    for y,q in((0,-1),(15.2,1)):ex+=[box(2.5,.14,.42,0,y-q*.1,1.66,'dark',.03),box(.22,.4,.22,0,y+q*.1,1.55,'metal',.04)]+[z for s in(-1,1) for z in(cyl(.19,.06,'Y',s*.88,y+q*.22,1.62,'metal',18),cyl(.08,.28,'Y',s*.88,y+q*.06,1.62,'dark',12))]
    export('tank',[('b',b),('x',join([e for e in ex if e]))])
def flat():
    L=18.6;ex=[]
    for s in(-1,1):
        w=prism([(.1,.38),(L-.1,.38),(L-.1,.05),(L-4.2,.05),(L-5.4,-.28),(5.4,-.28),(4.2,.05),(.1,.05)],'X',s*1.22-.06,s*1.22+.06,'p1',0,0,1.42);mod(w,'BEVEL',width=.02,segments=1,limit_method='ANGLE');ex.append(apply(w));ex+=[box(.2,L-.2,.05,s*1.2,L/2,1.8,'p1',.012,1)]
    ex.append(box(.4,L-.3,.34,0,L/2,1.6,'dark',.03))
    for y in frange(.6,L,1.45):ex.append(box(2.4,.12,.2,0,y,1.66,'dark',.015,1))
    for y in(.55,8.9,9.7,18.05):
        for s in(-1,1):ex.append(box(.2,.2,.1,s*1.1,y,1.84,'metal',.02))
    ex+=[cyl(.2,1.1,'Y',.45,8.0,1.35,'dark',16,.05),box(.7,.6,.4,-.5,10.6,1.32,'black',.03)]
    for y,q in((0,-1),(L,1)):ex+=[box(2.55,.12,.44,0,y-q*.08,1.62,'dark',.03),box(.22,.4,.22,0,y+q*.1,1.5,'metal',.04)]+[z for s in(-1,1) for z in(cyl(.19,.06,'Y',s*.88,y+q*.24,1.6,'metal',18),cyl(.08,.3,'Y',s*.88,y+q*.08,1.6,'dark',12))]
    export('flat',[('b',join(ex))])
    # container: real corrugation, corner posts, door end with lock bars
    W,H,D=2.44,2.6,8.6;ex=[];
    def corr(n,l,depth,h,duv):
        P=[];p=l/n
        for i in range(n):P+=[(i*p,0),(i*p+p*.34,0),(i*p+p*.5,-depth),(i*p+p*.84,-depth)]
        return P+[(l,0)]
    b=[]
    for s in(-1,1):
        C=corr(26,D-.34,.045,H,0);v=[];
        for y,d in C:v+=[(s*(W/2-.02+d),y-D/2+.17,-H/2+.1),(s*(W/2-.02+d),y-D/2+.17,H/2-.08)]
        b.append(obj('c',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(C)-1)],'p1'))
    C=corr(22,D-.3,.03,H,0);v=[]
    for y,d in C:v+=[(-W/2+.04,y-D/2+.15,H/2-.02+d),(W/2-.04,y-D/2+.15,H/2-.02+d)]
    b.append(obj('c',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(C)-1)],'p1'))
    C=corr(8,W-.3,.04,H,0);v=[]
    for x,d in C:v+=[(x-W/2+.15,-D/2+.03-d,-H/2+.1),(x-W/2+.15,-D/2+.03-d,H/2-.08)]
    b.append(obj('c',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(C)-1)],'p1'))
    # outward normals for the open sheets
    for o,c in zip(b,((-1,0,0),(1,0,0),(0,0,1),(0,-1,0))):
        me=o.data;tot=sum((p.normal*p.area for p in me.polygons),Vector());
        if tot.dot(Vector(c))<0:me.flip_normals()
    for sx in(-1,1):
        for sy in(-1,1):ex.append(box(.16,.17,H,sx*(W/2-.08),sy*(D/2-.085),0,'p1',.015,1));[ex.append(box(.18,.18,.12,sx*(W/2-.085),sy*(D/2-.085),sz*(H/2-.06),'dark',.015,1)) for sz in(-1,1)]
        ex+=[box(.1,D-.2,.12,sx*(W/2-.05),0,-H/2+.06,'p1',.015,1),box(.09,D-.2,.09,sx*(W/2-.045),0,H/2-.045,'p1',.015,1)]
    ex+=[box(W-.2,.05,H-.12,0,D/2-.05,0,'p1',.012,1),box(.03,.02,H-.2,0,D/2-.02,0,'black',.004,1)]
    for x in(-.85,-.4,.4,.85):
        ex.append(tube([(x,D/2+.0,-H/2+.08),(x,D/2+.0,H/2-.08)],.02,'metal',6));ex.append(box(.3,.03,.05,x+(.1 if x<0 else -.1),D/2+.02,-.25,'metal',.008,1))
        for z in(-1,-.4,.4,1):ex.append(box(.1,.03,.07,x,D/2-.01,z,'metal',.008,1))
    export('container',[('d',join(b+ex))],25)
def boxcar():
    L=16;W=2.9;H=2.86;y0=.3;D=L-.6;ex=[];b=[]
    core=box(W-.12,D,H,0,L/2,3.28,'p1',.03,2);cut=[prism(rrect(2.7,2.3,.04,1),'X',s*(W/2-.13),s*2,'p1',0,L/2,3.2) for s in(-1,1)];core=boolean(core,join(cut));b.append(dentable(core,L,.5))
    for s in(-1,1):
        for y in frange(.9,L-.3,.62):
            if abs(y-L/2)<1.55:continue
            b.append(box(.075,.11,H-.2,s*(W/2-.05),y,3.28,'p1',.018,1))
        ex+=[box(.06,2.75,2.25,s*(W/2-.035),L/2+.05,3.2,'p2',.02),box(.07,5.8,.07,s*(W/2+.0),L/2+1.3,4.4,'dark',.012,1),box(.07,5.8,.06,s*(W/2+.0),L/2+1.3,2.02,'dark',.012,1)]
        for d in(-1.0,-.35,.35,1.0):ex.append(box(.05,.07,2.2,s*(W/2+.0),L/2+.05+d,3.2,'p2',.012,1))
        ex.append(tube([(s*(W/2+.0),L/2+1.15,2.9),(s*(W/2+.06),L/2+1.15,2.92),(s*(W/2+.06),L/2+1.15,3.4),(s*(W/2+.0),L/2+1.15,3.42)],.016,'metal',6))
        for y in(.62,L-.62):
            for k in range(6):ex.append(tube([(s*(W/2+.0),y-.22,1.9+k*.4),(s*(W/2+.07),y-.22,1.9+k*.4),(s*(W/2+.07),y+.22,1.9+k*.4),(s*(W/2+.0),y+.22,1.9+k*.4)],.013,'metal',5))
    rf=prism([(-1.5,0),(1.5,0),(1.5,.05),(.75,.2),(0,.26),(-.75,.2),(-1.5,.05)],'Y',.22,L-.22,'grey',0,0,4.66);b.append(rf)
    for y in frange(.8,L-.3,.95):ex.append(prism([(-1.52,.04),(-1.52,.075),(-.75,.235),(0,.295),(.75,.235),(1.52,.075),(1.52,.04),(.75,.19),(0,.25),(-.75,.19)],'Y',y-.035,y+.035,'grey',0,0,4.66))
    ex+=[box(.5,L-1.2,.035,0,L/2,4.98,'metal',.008,1),box(2.7,L-.4,.2,0,L/2,1.76,'dark',.03),box(.4,L-.3,.3,0,L/2,1.55,'dark',.03),cyl(.2,1.2,'Y',.6,8,1.38,'dark',16,.05),box(.7,.7,.42,-.6,8.4,1.36,'black',.03)]
    for y,q in((0,-1),(L,1)):
        for z in(2.3,2.9,3.5,4.1):ex.append(box(W-.4,.06,.16,0,y-q*.28,z,'p1',.02,1))
        ex+=[box(2.55,.12,.44,0,y-q*.12,1.66,'dark',.03),box(.22,.4,.22,0,y+q*.1,1.5,'metal',.04)]+[z for s in(-1,1) for z in(cyl(.19,.06,'Y',s*.88,y+q*.22,1.62,'metal',18),cyl(.08,.3,'Y',s*.88,y+q*.06,1.62,'dark',12))]
    ex.append(tube([(.9+.22*math.cos(a*math.pi/8),L-.16,3.9+.22*math.sin(a*math.pi/8)) for a in range(16)],.018,'metal',6,True))
    export('boxcar',[('b',join(b)),('x',join(ex))])
# ---------------------------------------------------------------- lineside
def lineside():
    # catenary mast: H-section post, stay, registration arm, insulators (origin at the foot, track towards -x)
    H=7.5;L=[box(.24,.035,H,0,-.1,H/2,'metal',0),box(.24,.035,H,0,.1,H/2,'metal',0),box(.03,.17,H,0,0,H/2,'metal',0),box(.7,.7,.5,0,0,.1,'grey',.03,1)]
    L+=[tube([(-.1,0,6.5),(-3.9,0,7.15)],.045,'metal',7),tube([(-.1,0,7.3),(-3.2,0,7.12)],.025,'metal',6),tube([(-.1,0,5.6),(-2.6,0,6.85)],.04,'metal',7),tube([(-1.9,0,6.45),(-3.75,0,5.95),(-3.95,0,5.8)],.025,'metal',6)]
    for a,b in(((-.15,0,6.51),(-.55,0,6.58)),((-.15,0,5.62),(-.5,0,5.8))):
        A,B=Vector(a),Vector(b)
        for k in range(4):p=A.lerp(B,(k+.5)/4);L.append(cyl(.085,.035,'X',p.x,p.y,p.z,'p1',10,.01))
    export('mast',[('b',join(L))])
only=sys.argv[2:] if len(sys.argv)>2 else None
def go(n,f):
    if not only or n in only:f()
go('w46',lambda:export('w46',wheelset(.46)));go('w50',lambda:export('w50',wheelset(.5)))
go('bog',lambda:(export('bog25',bogie(.46,2.5,2)),export('bog22',bogie(.46,2.2,2)),export('bogF',bogie(.46,2.5,2,True)),export('bog3',bogie(.5,3.2,3))))
go('hsr',lambda:emu('hsr',1.62,3.45,2.75,25,12,'bullet',[(1.05,1.32,'p2'),(1.36,1.43,'p3')],dict(z=(1.72,2.5),pitch=1.95,w=1.5),[1.95,23.05],2.98,tip=1.2))
go('super',lambda:emu('super',1.55,3.3,2.65,24,18,'bullet',[(.98,1.2,'p2'),(1.25,1.31,'p3')],dict(z=(1.66,2.34),pitch=1.5,w=1.05),[1.9,22.1],2.86,tip=1.0))
go('commuter',lambda:emu('commuter',1.5,3.7,3.1,20,2.2,'flat',[(.62,1.1,'p2'),(3.2,3.32,'p2')],dict(z=(1.62,2.72),pitch=2.6,w=2.2),[3.6,10,16.4],3.36,doorpaint='p3'))
go('eloco',lambda:emu('eloco',1.5,3.6,3.05,15,1.8,'flat',[(1.0,1.3,'p2'),(3.02,3.1,'p2')],dict(z=(1.85,2.75),grill=[(2.6,5.6),(5.8,8.8),(9.0,12.0)]),[1.4,13.4],3.2))
from steam import all_steam,all_rest
from scenery import scenery
go('scenery',scenery);go('steam',all_steam);go('tender',all_rest)
go('coach',coach);go('diesel',diesel);go('tank',tank);go('flat',flat);go('boxcar',boxcar);go('mast',lineside)
write(sys.argv[1])
