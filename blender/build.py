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
def mono(P):
    """monotone cubic through control points"""
    n=len(P);d=[(P[i+1][1]-P[i][1])/(P[i+1][0]-P[i][0]) for i in range(n-1)];m=[d[0]]+[0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i]) for i in range(1,n-1)]+[d[-1]]
    def f(x):
        x=max(P[0][0],min(P[-1][0],x));i=max(j for j in range(n-1) if P[j][0]<=x);h=P[i+1][0]-P[i][0];t=(x-P[i][0])/h
        return(2*t**3-3*t*t+1)*P[i][1]+(t**3-2*t*t+t)*h*m[i]+(3*t*t-2*t**3)*P[i+1][1]+(t**3-t*t)*h*m[i+1]
    return f
def emu(name,hw,h,sh,L,nl,kind,bands,win,doors,roof_z,z0=1.18,tip=1.25,doorpaint=None,opt={}):
    def make(nose):
        h1=h-(z0-.98);sec=section(hw,h1,sh-(z0-.98),under=.3,lean=.06);sec,rows=with_bands(sec,[(a-(z0-.98),b-(z0-.98),m) for a,b,m in bands],roof_z-(z0-.98),.34)
        H=h1;end=L+(nl if nose else 0);ident=lambda y:(lambda x,z:(x,y,z));rings=[ident(0),ident(L)]
        slope=opt.get('slope',.26)
        if nose and kind=='bullet':
            rings=[ident(0),ident(L)];N=46;zc=.52;G=mono([(0,1),(.09,.99),(.155,.93),(.33,.50),(.48,.36),(.7,.21),(.87,.09),(1,0)] if nl<15 else [(0,1),(.08,.99),(.13,.93),(.255,.52),(.45,.35),(.7,.19),(.88,.075),(1,0)])
            if 'G' in opt:G=mono(opt['G'])
            for i in range(1,N+1):
                q=i/N;t=1-(1-q)**1.35
                w=max(1e-3,(1-t**opt.get('we',2.5)))**opt.get('wp',.56);top=tip+(H-tip)*G(t);vr=max(1e-3,(1-t**16))**.5;bz=.16*t*t
                def fn(x,z,t=t,w=w,top=top,vr=vr,bz=bz):
                    zz=bz+z/H*(top-bz);bump=0;return(x*max(w,.015),L+nl*t,zc+(zz+bump-zc)*max(vr,.02))
                rings.append(fn)
        elif nose:
            N=18
            for i in range(1,N+1):
                q=i/N;t=1-(1-q)**1.6;w=1-.07*t*t;e=max(0,(t-.8)/.2);k=1-.075*(1-math.sqrt(max(0,1-e*e)));top=H-.16*t*t
                def fn(x,z,t=t,w=w,k=k,top=top):zz=z/H*top;zz=H*.45+(zz-H*.45)*k;return(x*w*k,L+nl*t-max(0,zz-.95)*slope*t*t,zz)
                rings.append(fn)
        b=body_loft(sec,rows,rings);cz=lambda z:z-(z0-.98)
        nf=opt.get('G');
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
        if 'inner' in opt:spans=[q for q in spans if q[0]>edge+.1 and q[1]<L-edge-.1]
        if 'win2' in opt:
            u=opt['win2'];uz=(cz(u['z'][0]),cz(u['z'][1]));uh=hw-.06*(1 if uz[1]>sh*.7 else .7);up=[]
            for s in(-1,1):cut.append(prism(rrect(L-1.1,uz[1]-uz[0]+.2,.13,5),'X',s*(uh-.03),s*(hw+.3),'black',0,L/2,sum(uz)/2));n=round((L-1.5)/u['pitch']);p=(L-1.5)/n;up+=[prism(rrect(u['w'],uz[1]-uz[0],.11,4),'X',s*(uh-.085),s*(hw+.3),'glass',0,.75+p*(i+.5),sum(uz)/2) for i in range(n)]
        for s in(-1,1):
            if doorpaint:cut+=[prism(rrect(1.22,2.16,.1,4),'X',s*(hw-.05),s*(hw+.3),doorpaint,0,y,1.42) for y in dd]
            for a,c in(win['grill'] if loco else spans):cut.append(prism(rrect(c-a-.14,w1-w0+.2,.13,5),'X',s*(hw-.022-.06*.7),s*(hw+.3),'black',0,(a+c)/2,(w0+w1)/2))
        b=boolean(b,join(cut));cut=up if 'win2' in opt else []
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
            ya,yb=(L+nl*.165,L+nl*.335) if nl<15 else (L+nl*.135,L+nl*.262);yy=ya+.0
            def screen(g):
                P=[];lo,hi=ya-g,yb+g
                for i in range(25):
                    a=math.pi*i/24;P.append(((.98+g)*math.copysign(abs(math.cos(a))**.7,math.cos(a)),(lo+hi)/2+0*a+(hi-lo)/2*math.sin(a)**.8))
                for i in range(1,24):
                    a=math.pi+math.pi*i/24;P.append(((1.06+g)*math.copysign(abs(math.cos(a))**.55,math.cos(a)),(lo+hi)/2+(hi-lo)/2*-(abs(math.sin(a))**.6)))
                return P
            inn2=body_loft(sec,rows,rings[1:],.014,'black')
            b=boolean(b,shell(screen(.09),'Z',1.0,4.6,'black',inn2));b=boolean(b,shell(screen(0),'Z',1.0,4.6,'black',inner))
            # wiper, cab side windows, coupler hatch seam, chin intake
            for s in(-1,1):
                yc=L+nl*(.085 if nl<15 else .062);b=boolean(b,join([prism(rrect(1.02,.60,.16,6),'X',s*(hw-.10),s*(hw+.3),'glass',0,yc,(w0+w1)/2+.10)]));b=boolean(b,ringprism(.80,1.9,.1,.022,'X',s*(hw-.12),s*(hw+.3),'black',0,yc-1.05,1.3,4))
            # lenses and their dark surrounds: slices of the nose itself, standing a few millimetres proud
            y0=L+nl*.70;lo=lambda y:1.02-.17*(y-y0)
            def ell(yc,zc_,r):return [(yc+r*1.25*math.cos(k*math.pi/10),zc_+r*math.sin(k*math.pi/10)) for k in range(20)]
            hous=[(y0-1.25,lo(y0-1.25)+.03),(y0-.6,lo(y0-.6)+.15),(y0+.1,lo(y0+.1)+.17),(y0+.65,lo(y0+.65)+.12),(y0+.92,lo(y0+.92)),(y0+.6,lo(y0+.6)-.10),(y0,lo(y0)-.10),(y0-.7,lo(y0-.7)-.05)]
            strip=[(y0-1.05,lo(y0-1.05)+.012),(y0-.7,lo(y0-.7)-.022),(y0,lo(y0)-.066),(y0+.58,lo(y0+.58)-.066),(y0+.80,lo(y0+.80)-.0),(y0+.56,lo(y0+.56)-.038),(y0,lo(y0)-.038),(y0-.7,lo(y0-.7)+.004)]
            rd=opt.get('lens');yq=L+nl*.60;LN=((-.004,'black',[ell(yq,1.12,.24)]),(-.009,'metal',[ell(yq+.02,1.12,.19)]),(-.013,'lamp',[ell(yq+.03,1.12,.155)])) if rd else None
            for s in(-1,1):
                for off,mt,Ps in LN or ((-.004,'black',[hous]),(-.009,'metal',[ell(y0+.36,lo(y0+.36)+.035,.078),ell(y0+.03,lo(y0+.03)+.045,.078),ell(y0-.28,lo(y0-.28)+.045,.062)]),(-.013,'lamp',[ell(y0+.36,lo(y0+.36)+.035,.056),ell(y0+.03,lo(y0+.03)+.045,.056),strip])):
                    for P in Ps:extra.append(boolean(prism(P,'X',s*.10,s*2.2,mt),body_loft(sec,rows,rings[1:],off,mt),'INTERSECT'))
            # snow plough and valance close the gap between nose and rails
            pl=[(math.copysign(1,s)*hw*.90*max(0,1-t**2.5)**.56,L+nl*t) for s,ts in((-1,frange(0,.951,.05)),(1,frange(0,.951,.05)[::-1])) for t in ts]
            o=prism(pl,'Z',-.20,.42,'dark')
            for v in o.data.vertices:
                if v.co.z<0:v.co.x*=.90;v.co.y-=.16*max(0,(v.co.y-L)/nl)
            extra.append(o)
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
            f0=L+nl;zt=cz(sh)*opt.get('zt',.985);z1=opt.get('z1',1.36);wn=1-.07-opt.get('dw',0)
            b=boolean(b,shear(prism(rrect(hw*1.72,zt-z1+.16,.24,7),'Y',f0-.02,f0+1.2,'black',0,0,(zt+z1-.16)/2)))
            sg=opt.get('sign',True);b=boolean(b,shear(prism(rrect(hw*1.60,zt-z1-(.36 if sg else .10),.18,7),'Y',f0-.075,f0+1.2,'glass',0,0,(zt-(.36 if sg else .10)+z1)/2+.02)))
            if sg:b=boolean(b,shear(prism(rrect(1.2,.2,.04,3),'Y',f0-.05,f0+1.2,'yellow',0,0,zt-.17)))
            if 'cabwin' in opt:
                y_,z_,w_,h_=opt['cabwin'];b=boolean(b,join([prism([(y_-w_/2,cz(z_)-h_/2),(y_+w_/2+h_*slope*.9,cz(z_)-h_/2),(y_+w_/2,cz(z_)+h_/2),(y_-w_/2,cz(z_)+h_/2)],'X',s*(hw-.12),s*(hw+.3),'glass') for s in(-1,1)]))
            lz=opt.get('lz',.90);b=boolean(b,join([shear(prism([(s*hw*.36,lz-.10),(s*hw*.84,lz-.04),(s*hw*.86,lz+.17),(s*hw*.70,lz+.15),(s*hw*.36,lz+.02)][::s],'Y',f0-.07,f0+1.2,'black')) for s in(-1,1)]))
            for s in(-1,1):
                for d,r in((.0,.062),(.17,.062)):extra.append(shear(lathe([(0,.0),(r,.0),(r+.012,.02),(r-.005,.045),(0,.05)],16,'Y',s*(hw*.60+d),f0-.068,lz+.035,['lamp','metal'],[0,1,1,0])))
                extra.append(shear(tube([(s*hw*.38,f0-.045,lz-.03),(s*hw*.55,f0-.045,lz+.115),(s*hw*.83,f0-.045,lz+.145)],.013,'lamp',6)));extra.append(shear(box(.05,.03,.09,s*hw*.42,f0-.055,lz-.045,'tail',.01,1)))
                extra.append(shear(box(.028,.02,.66,s*.32,f0-.05,z1+.34,'dark',.004,1,('Y',-s*.45))));extra.append(shear(cyl(.03,.05,'Y',s*.18,f0-.04,z1+.03,'dark',8)))
                extra+=[box(.20,.10,.08,s*(hw+.07),L+.30,cz(sh)*.9,'black',.03,3),lathe([(0,0),(.028,0),(.028,.02),(0,.025)],10,'Y',s*(hw+.13),L+.35,cz(sh)*.9,'glass')]
                extra.append(shear(box(.022,.015,.46,s*hw*.30,f0-.004,.62,'black',.003,1)))
            for z in(.42,.58):extra.append(shear(box(hw*1.25,.015,.02,0,f0-.004,z,'black',.003,1)))
            extra+=[box(hw*1.5,.22,.34,0,f0-.02,.16,'dark',.06),box(hw*1.62,.06,.05,0,f0+.02,.42,'dark',.015)]
            for k in(-1,1):o=prism([(0,0),(k*hw*.84,0),(k*hw*.80,.30),(0,.38)],'Y',-.03,.03,'dark');o.data.transform(Matrix.Rotation(-k*.22,4,'Z'));extra.append(move(o,0,f0+.12,-.16))
            extra+=coupler(f0+.05,1,.36)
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
    export(name+'_head',make(True));export(name+'_mid',make(False));pg=pantograph(0,0);pg.data.transform(Matrix.Scale(opt.get('ps',1),4,(0,0,1)));export(name+'_panto',[('d',pg)])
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
    for s in(-1,1):
        ex+=[box(.012,L-2.6,.02,s*(hw+.0),L/2,z,'p1',.004,1) for z in(.55,.62,2.42)]+[box(.03,1.7,.17,s*(hw-.012),L/2,2.32,'plate',.01,1)]
        ex+=[box(.42,1.5,.46,s*.82,13.0,-.2,'grey',.03),box(.03,.03,.40,s*1.04,12.7,-.2,'black',0),box(.03,.03,.40,s*1.04,13.3,-.2,'black',0),cyl(.03,L-6.4,'Y',s*.98,L/2,.10,'metal',6)]
        for y in(3.75,4.2,4.65):ex.append(cyl(.12,.3,'X',s*.85,y,-.06,'dark',12))
    for y in frange(1.1,L-.5,1.48):ex.append(tube([(x,y,z+.002) for x,z in sec if z>2.70],.013,'roof',4))
    for y,q in((0,-1),(L,1)):
        for k in range(8):ex.append(box(.34,.03,.02,-1.12,y+q*.05,.42+.3*k,'metal',.004,1))
    P=[('b',move(dentable(b,L,.55),0,0,z0)),('x',move(join(ex),0,0,z0))]
    for i,y in enumerate((2.6,5.55,8.5,11.45,14.4)):P.append(('d',lathe([(0,0),(.2,0),(.2,.05),(.3,.06),(.31,.11),(.2,.19),(0,.21)],18,'Z',0,y,z0+h-.03,'roof')))
    export('coach',P)
# ---------------------------------------------------------------- diesel locomotive
def diesel():
    """six-axle road diesel: raked full-width cab with a crash nose, equipment cabinet, engine hood with doors, flared radiator wings"""
    L=21;ex=[];b=[];W=1.5
    b.append(box(3.0,20.0,.30,0,10.5,2.05,'dark',.03))
    for s in(-1,1):ex+=[box(.05,20.0,.2,s*1.5,10.5,2.02,'p3',.012,1),box(.02,20.0,.03,s*1.53,10.5,2.02,'yellow',0)]
    # cab: side silhouette extruded, then drawn in towards the nose
    P=[(15.7,2.2),(20.5,2.2),(20.66,2.45),(20.62,3.25),(20.42,3.55),(19.42,3.86),(18.72,4.92),(18.3,5.1),(15.7,5.1)];cab=prism(P,'X',-W,W,'p1');cab=slices(cab,ys=(18.9,19.6,20.2),xs=(-1.05,1.05)) if False else slices(cab,ys=(17.2,18.3,18.9,19.5,20.1))
    for v in cab.data.vertices:
        y=v.co.y
        if y>18.3:t=(y-18.3)/2.36;v.co.x*=1-.17*t**1.8
        if v.co.z>4.4:v.co.x*=1-.075*(v.co.z-4.4)/.7
    mod(cab,'BEVEL',width=.13,segments=5,limit_method='ANGLE',angle_limit=math.radians(28));cab=apply(cab)
    A=math.atan2(.70,1.06);cut=[]
    def slope(o,y,z):o.data.transform(Matrix.Translation((0,y,z))@Matrix.Rotation(A,4,'X'));return o
    ym,zm=19.07,4.39;cut.append(slope(prism(rrect(2.36,.90,.16,6),'Y',-.045,.5,'glass'),ym,zm))
    for s in(-1,1):
        cut+=[prism(rrect(1.0,.74,.12,5),'X',s*1.36,s*2,'glass',0,17.72,4.32),prism(rrect(.46,.74,.1,5),'X',s*1.36,s*2,'glass',0,16.3,4.32),ringprism(.84,2.5,.08,.018,'X',s*1.42,s*2,'black',0,16.3,3.5,3)]
        cut.append(prism(rrect(.52,.26,.07,4),'Y',20.52,21,'black',s*.80,0,2.98))
    cut+=[ringprism(.9,.86,.06,.018,'Y',20.56,21,'black',0,0,2.86,2)];cab=boolean(cab,join(cut))
    # livery: sill band low, sweeping up over the cab sides
    paint(cab,lambda c,n,m:'p2' if m=='p1' and n.y>.6 and c.z<3.3 and False else None);b.append(cab)
    ex+=[slope(ringprism(2.42,.96,.19,.04,'Y',-.02,.022,'black'),ym,zm),slope(box(.05,.05,.9,0,-.02,0,'black',.01,1),ym,zm)]
    for s in(-1,1):
        ex+=[ringprism(1.06,.80,.14,.035,'X',s*1.485,s*1.512,'black',0,17.72,4.32),ringprism(.52,.80,.12,.035,'X',s*1.485,s*1.512,'black',0,16.3,4.32),box(.03,.05,.8,s*1.5,17.72,4.32,'black',.008,1)]
        ex.append(slope(tube([(s*.18,.03,-.46),(s*.5,.045,-.1),(s*.56,.045,.28)],.011,'black',5),ym,zm))
        ex+=[tube([(s*1.42,18.3,4.62),(s*1.76,18.42,4.62),(s*1.76,18.42,4.1)],.014,'dark',6),box(.05,.2,.42,s*1.77,18.42,4.34,'black',.02)]
        # twin lamp cluster in a dark pocket
        for q in(-.12,.12):ex.append(lathe([(.105,-.05),(.105,.03),(.09,.045),(.08,.02),(0,.0)],20,'Y',s*.80+q,20.56,2.98,['metal','lamp'],[0,0,0,1],False))
        ex.append(lathe([(.05,-.03),(.05,.02),(0,.03)],12,'Y',s*1.08,20.5,2.62,'tail',None,False))
        V=[(15.72,2.24),(16.9,2.24),(19.3,3.05),(18.6,3.05),(17.4,2.86),(15.72,2.86)]
        # colour sweep and pinstripe on the flat sides
        ex+=[prism([(13.35,2.3),(18.1,2.3),(18.1,2.78),(16.8,2.78),(14.6,3.55),(13.35,4.65)],'X',s*1.497,s*1.507,'p2'),prism([(13.35,4.78),(14.66,3.64),(16.85,2.87),(18.1,2.87),(18.1,2.93),(16.88,2.93),(14.72,3.72),(13.35,4.92)],'X',s*1.497,s*1.506,'p3')]
        ex+=[tube([(s*1.53,q,2.5),(s*1.57,q,2.55),(s*1.57,q,3.9),(s*1.53,q,3.95)],.018,'yellow',6) for q in(15.78,16.86)]
    ex+=[lathe([(.10,-.1),(.10,.05),(.085,.06),(.08,.02),(0,.0)],18,'Y',q,18.62,5.06,['metal','lamp'],[0,0,0,1],False) for q in(-.13,.13)]+[box(.62,.4,.2,0,18.42,5.08,'dark',.05,3),box(.9,1.3,.22,0,16.9,5.2,'grey',.06,3)]+[box(.03,1.1,.05,-.35+.14*i,16.9,5.32,'dark',.01,1) for i in range(6)]
    # equipment cabinet, engine hood, radiator section
    cb=box(3.0,2.5,2.86,0,14.5,3.62,'p1',.1,4);hd=box(2.3,9.4,2.56,0,8.7,3.47,'p1',.16,5)
    R=[(-1.12,0),(1.12,0),(1.12,1.15),(1.49,1.62),(1.49,2.62),(1.36,2.78),(-1.36,2.78),(-1.49,2.62),(-1.49,1.62),(-1.12,1.15)];rd=prism(R,'Y',.75,5.1,'p1',0,0,2.2);mod(rd,'BEVEL',width=.045,segments=3,limit_method='ANGLE',angle_limit=math.radians(25));rd=apply(rd);cut=[];c2=[];c3=[]
    for s in(-1,1):
        c3.append(prism(rrect(1.9,1.15,.06,2),'X',s*1.44,s*2,'black',0,14.45,4.15));c2+=[prism(rrect(1.94,.70,.05,2),'X',s*1.43,s*2,'black',0,y,4.32) for y in(1.85,4.0)]
        for i in range(7):cut.append(ringprism(1.14,1.95,.05,.016,'X',s*1.12,s*1.6,'black',0,5.85+i*1.18,3.42,2))
        cut+=[prism(rrect(.8,.42,.04,2),'X',s*1.10,s*1.6,'black',0,5.85+i*1.18,3.95) for i in(1,2,4,5)]
    cb=boolean(cb,join(c3));rd=boolean(rd,join(c2));hd=boolean(hd,join(cut))
    # hood carries the colour as a long low band
    for o,k in((hd,.6),(rd,.7)):o=slices(o,zs=(2.78,2.87,2.93));paint(o,lambda c,n,m:('p2' if c.z<2.78 else 'p3' if 2.87<c.z<2.93 else None) if m=='p1' and abs(n.x)>.5 else None);b.append(dentable(o,16,k))
    b.append(cb)
    for s in(-1,1):
        ex+=louvre(1.84,1.08,11,'X',0,s*1.475,14.45,4.15,'grey',s)
        for y in(1.85,4.0):ex+=louvre(1.88,.64,9,'X',0,s*1.465,y,4.32,'grey',s);ex.append(ringprism(2.0,.76,.06,.03,'X',s*1.48,s*1.51,'dark',0,y,4.32,2))
        for i in(1,2,4,5):ex+=louvre(.76,.38,5,'X',0,s*1.13,5.85+i*1.18,3.95,'grey',s)
        for i in range(7):
            for z in(2.7,4.1):ex.append(cyl(.022,.1,'Z',s*1.16,5.85+i*1.18-.54,z,'metal',8))
            ex.append(box(.05,.05,.2,s*1.17,5.85+i*1.18+.46,3.35,'metal',.012,1))
    # ends: beam, snowplough, knuckle coupler, hoses, steps, rails
    for y,q in((20.60,1),(.40,-1)):
        ex+=[box(2.9,.16,.58,0,y,1.74,'p3' if q<0 else 'dark',.04),box(.56,.2,.5,0,y+q*.05,1.62,'dark',.04)]
        for k in(-1,1):o=prism([(0,.0),(k*1.32,0),(k*1.26,.5),(0,.62)],'Y',-.04,.04,'dark');o.data.transform(Matrix.Rotation(-k*q*.28,4,'Z'));ex.append(move(o,0,y+q*.3,.98))
        for i in range(9):ex.append(prism([(0,0),(.13,0),(.30,.55),(.17,.55)],'Y',y+q*.085,y+q*.09,'yellow' if i%2 else 'black',-1.35+i*.3,0,1.46))
        ex+=[box(.24,.42,.24,0,y+q*.3,1.6,'metal',.05),box(.17,.26,.36,-.1,y+q*.52,1.6,'metal',.06,3),box(.17,.2,.36,.12,y+q*.56,1.6,'metal',.06,3)]
        for s in(-1,1):
            for m_ in range(2):ex.append(tube([(s*(.45+.14*m_),y+q*.08,1.72),(s*(.47+.14*m_),y+q*.26,1.45),(s*(.42+.12*m_),y+q*.24,1.12)],.024,'black',7))
            for k in range(3):ex.append(box(.42,.36,.04,s*1.3,y-q*.34,1.88-.3*k,'metal',.008,1))
            ex.append(box(.04,.5,1.05,s*1.08,y-q*.34,1.55,'dark',.01,1))
            if q<0:ex.append(tube([(s*1.44,y+.05,2.2),(s*1.44,y+.05,3.15),(s*.5,y+.05,3.15),(s*.5,y+.05,2.2)],.02,'yellow',7))
            else:ex.append(tube([(s*1.38,y-.25,2.3),(s*1.44,y-.22,2.35),(s*1.44,y-.3,3.2),(s*1.32,y-.33,3.25)],.018,'yellow',7))
    ex+=[lathe([(.105,.05),(.105,-.03),(.09,-.045),(.08,-.02),(0,0)],18,'Y',s*.8,.74,3.1,['metal','lamp'],[0,0,0,1],False) for s in(-1,1)]
    for s in(-1,1):
        ex+=[tube([(s*1.45,.75,2.2),(s*1.45,.75,3.2),(s*1.45,13.1,3.2),(s*1.45,13.1,2.2)],.02,'yellow',7),tube([(s*1.45,.75,2.72),(s*1.45,13.1,2.72)],.013,'yellow',6)]+[tube([(s*1.45,y,2.2),(s*1.45,y,3.2)],.016,'yellow',6) for y in frange(2.5,13,1.75)]
    tank=prism([(-1.42,.98),(-1.42,.45),(-1.05,.0),(1.05,0),(1.42,.45),(1.42,.98)],'Y',7.3,13.7,'dark',0,0,1.0);mod(tank,'BEVEL',width=.07,segments=3,limit_method='ANGLE');ex.append(apply(tank))
    for s in(-1,1):
        ex+=[cyl(.17,2.4,'Y',s*1.30,14.95-.0,1.55,'grey',18,.07) if False else cyl(.15,2.2,'Y',s*1.18,8.6,1.9,'grey',16,.06),cyl(.07,.05,'X',s*1.43,12.9,1.75,'yellow',12),box(.02,.5,.16,s*1.43,10.5,1.72,'steel',.004,1)]+[box(.03,.05,.95,s*1.40,y,1.5,'black',.008,1) for y in(8.2,9.7,11.3,12.8)]
    P=[('b',join(b)),('x',join(ex))]
    for y in(1.65,3.05,4.4):
        F=[cyl(.66,.1,'Z',0,y,5.0,'grey',30,.03),cyl(.58,.03,'Z',0,y,5.055,'black',30)]+[tube([(q*math.cos(a*math.pi/12),y+q*math.sin(a*math.pi/12),5.075) for a in range(24)],.011,'metal',4,True) for q in(.2,.38,.57)]
        for k in range(6):a=k*math.pi/6;F.append(tube([(.58*math.cos(a),y+.58*math.sin(a),5.08),(-.58*math.cos(a),y-.58*math.sin(a),5.08)],.011,'metal',4))
        P.append(('d',join(F)))
    st=box(.55,.95,.3,0,11,4.84,'dark',.05);st=boolean(st,box(.3,.65,.4,0,11,5.0,'black',0));P.append(('d',join([st]+[box(1.1,1.5,.12,0,7.2,4.80,'grey',.03),box(1.7,2.0,.12,0,14.5,5.1,'grey',.04)]+louvre_flat(1.5,1.7,10,0,14.5,5.17,'black'))))
    H=[box(.3,.2,.08,.8,17.6,5.13,'dark',.02)]+[lathe([(0,0),(.03,0),(.035,.2),(.05,.28),(.09,.36),(.08,.36),(0,.3)],12,'Y',.7+.1*i,17.6,5.22,'metal') for i in range(3)];P.append(('d',join(H)))
    export('diesel',P)
# ---------------------------------------------------------------- freight
def eloco():
    """four-axle main-line electric: twin raked cabs, ribbed flanks, filter grilles high up, busy roof"""
    L=16.8;W=1.5;C=L/2;ex=[];cut=[]
    def mir(o):
        o=o.copy();o.data=o.data.copy();bpy.context.scene.collection.objects.link(o)
        for v in o.data.vertices:v.co.y=L-v.co.y
        o.data.flip_normals();return o
    half=[(C,1.42),(16.55,1.42),(16.80,1.62),(16.86,2.2),(16.78,2.62),(16.12,3.98),(15.72,4.28),(C,4.28)];P=half+[(L-y,z) for y,z in half[::-1] if y>C+.01];b=prism(P,'X',-W,W,'p1');b=slices(b,ys=(.7,1.1,1.6,2.1,L-2.1,L-1.6,L-1.1,L-.7),zs=(3.55,3.95))
    for v in b.data.vertices:
        d=min(v.co.y,L-v.co.y);z=v.co.z;q=max(0,(2.1-d)/2.1);v.co.x*=(1-.13*q**2)*(1-.17*max(0,(z-3.55)/.73)**1.4)
    mod(b,'BEVEL',width=.10,segments=5,limit_method='ANGLE',angle_limit=math.radians(24));b=apply(b)
    A=math.atan2(.66,1.36)
    def slope(o,y=16.45,z=3.30):o.data.transform(Matrix.Translation((0,y,z))@Matrix.Rotation(A,4,'X'));return o
    e=[slope(prism(rrect(2.50,1.36,.16,6),'Y',-.022,.6,'black'))];g=[slope(prism(rrect(1.10,.88,.10,5),'Y',-.055,.6,'glass',s*.585,0,-.12)) for s in(-1,1)]+[slope(prism(rrect(1.5,.2,.04,3),'Y',-.045,.6,'yellow',0,0,.50))]
    for s in(-1,1):
        g+=[prism(rrect(.86,.72,.12,5),'X',s*(W-.12),s*2,'glass',0,15.28,3.28),prism(rrect(.42,.72,.08,4),'X',s*(W-.09),s*2,'glass',0,14.12,3.28),ringprism(.72,2.2,.09,.02,'X',s*(W-.05),s*2,'black',0,14.12,2.62,4)]
        e.append(prism(rrect(.74,.34,.12,6),'Y',16.80,17.4,'black',s*.86,0,2.08))
    mid=[]
    for s in(-1,1):
        for y in(4.75,7.18,9.62,12.05):mid.append(prism(rrect(2.24,.62,.06,3),'X',s*(W-.05),s*2,'black',0,y,3.42))
    b=boolean(b,join(e+[mir(o) for o in e]+mid));b=boolean(b,join(g+[mir(o) for o in g]));b=slices(b,ys=frange(2.6,L-2.4,.7))
    end=[]
    for s in(-1,1):
        end+=[ringprism(.94,.80,.16,.04,'X',s*(W-.022),s*(W+.012),'black',0,15.28,3.28,5),box(.03,.05,.74,s*(W-.005),15.28,3.28,'black',.008,1)]
        for d in(-.46,.46):end.append(tube([(s*1.49,14.12+d,1.75),(s*1.56,14.12+d,1.8),(s*1.56,14.12+d,3.45),(s*1.49,14.12+d,3.5)],.017,'metal',6))
        for k in range(3):end.append(box(.26,.5,.04,s*1.34,14.12,1.36-.25*k,'metal',.008,1))
        for d in(-.24,.24):end.append(box(.03,.03,.72,s*1.42,14.12+d,1.14,'dark',.006,1))
        # light cluster: main beam, dipped, red marker, chrome bezels
        for q,m,rr in((-.2,'lamp',.105),(.03,'lamp',.085),(.22,'tail',.06)):end.append(lathe([(rr+.02,-.03),(rr+.022,.02),(rr+.004,.03),(rr-.01,.01),(0,.025)],20,'Y',s*(.86+q),16.80,2.08,['metal','metal',m],[0,0,0,2],False))
        end.append(slope(tube([(s*.12,.05,-.62),(s*.42,.05,-.25),(s*.50,.05,.12)],.011,'black',5)));end.append(slope(tube([(s*.38,.04,-.2),(s*.62,.045,.2)],.009,'black',4)))
        end+=[tube([(s*1.40,15.75,3.5),(s*1.72,15.86,3.5),(s*1.72,15.86,3.1)],.014,'dark',6),box(.05,.18,.42,s*1.73,15.86,3.28,'black',.02)]
        # buffers and end rails
        end.append(lathe([(0,0),(.19,0),(.19,.05),(.14,.07),(.12,.32),(.09,.33),(.09,.42),(.25,.44),(.27,.47),(.25,.5),(0,.525)],24,'Y',s*.88,16.84,1.52,['dark','metal'],[0]*4+[1]*6))
        end.append(tube([(s*1.18,16.74,2.42),(s*1.18,16.94,2.44),(s*.35,16.98,2.44),(s*.35,16.78,2.42)],.016,'metal',6))
        for k in(0,1):end.append(tube([(s*(.36+.15*k),16.86,1.5),(s*(.38+.15*k),17.05,1.3),(s*(.34+.14*k),17.0,1.02)],.024,'black',7))
        # wrap of the light colour round the cab
        end.append(prism([(13.45,1.50),(15.6,1.50),(15.6,1.98),(14.75,1.98),(13.15,3.02),(12.55,3.02)],'X',s*(W-.004),s*(W+.006),'p2')) if False else None
    end+=[box(2.72,.24,.32,0,16.74,1.40,'dark',.06,3),box(.30,.3,.22,0,17.0,1.5,'metal',.05,3),tube([(0,17.05,1.52),(0,17.28,1.52),(0,17.34,1.44),(0,17.28,1.36)],.035,'metal',8)]
    for k in(-1,1):o=prism([(0,0),(k*1.28,0),(k*1.2,.42),(0,.5)],'Y',-.035,.035,'dark');o.data.transform(Matrix.Rotation(-k*.25,4,'Z'));end.append(move(o,0,16.98,.98))
    end+=[lathe([(.10,-.1),(.10,.05),(.085,.06),(.08,.02),(0,0)],18,'Y',0,16.02,4.20,['metal','lamp'],[0,0,0,1],False),box(.34,.42,.2,0,15.8,4.24,'dark',.05,3)]
    end=[o for o in end if o];ex+=end+[mir(o) for o in end]
    # flanks: pressed ribs, filter slats, livery band, sole bar
    for s in(-1,1):
        for i in range(6):ex.append(box(.022,8.9,.05,s*(W+.004),C,2.18+.13*i,'p1',.01,2))
        for y in(4.75,7.18,9.62,12.05):ex+=louvre(2.18,.56,8,'X',0,s*(W-.026),y,3.42,'grey',s);ex.append(ringprism(2.32,.70,.08,.035,'X',s*(W-.02),s*(W+.014),'metal',0,y,3.42,3))
        ex+=[prism([(3.05,1.60),(L-3.05,1.60),(L-3.05,1.98),(3.05,1.98)],'X',s*(W-.004),s*(W+.007),'p2'),box(.05,L-1.6,.15,s*(W-.02),C,1.40,'dark',.015,1)]
        for y in(5.9,8.4,10.9):ex.append(box(.02,.7,.4,s*(W-.10),y,1.12,'grey',.01,1))
    b=slices(b,zs=(1.60,1.98,2.92,3.0));paint(b,lambda c,n,m:'p2' if m=='p1' and (1.6<c.z<1.98 or (2.92<c.z<3.0 and abs(n.x)>.5)) else None)
    # underframe: transformer, compressors, reservoirs, sand pipes
    ex+=[box(2.3,L-1.2,.18,0,C,1.42,'dark',.03),box(2.5,4.2,.68,0,C,1.05,'black',.07,3)]+[box(.05,.05,.6,s*1.25,C-1.9+.38*i,1.05,'dark',.01,1) for s in(-1,1) for i in range(11)]
    for s in(-1,1):ex+=[cyl(.17,1.0,'Y',s*1.0,5.65,1.12,'grey',16,.05),cyl(.17,1.0,'Y',s*1.0,L-5.65,1.12,'grey',16,.05)]
    P2=[('b',b),('x',join(ex))]
    # roof: raised pods with side louvres, busbar on insulators, breaker, resistor vents, horns
    R=[]
    for y,l in((6.2,2.5),(8.4,1.5),(10.6,2.5)):
        o=prism([(-1.12,0),(1.12,0),(.98,.24),(-.98,.24)],'Y',y-l/2,y+l/2,'roof',0,0,4.24);mod(o,'BEVEL',width=.04,segments=3,limit_method='ANGLE');q=[apply(o)];n=int(l/.42)
        for i in range(n):q.append(box(1.5,.24,.03,0,y-l/2+.3+i*(l-.6)/max(1,n-1),4.485,'dark',.008,1))
        P2.append(('d',join(q)))
    for y in(4.35,7.5,9.3,12.45):R+=[lathe([(0,0),(.05,0),(.085,.03),(.05,.06),(.085,.09),(.05,.12),(.085,.15),(.05,.18),(.03,.24),(0,.24)],12,'Z',.62,y,4.48 if 4.95<y<11.85 else 4.26,'yellow' if False else 'metal')]
    R+=[tube([(.62,4.35,4.5),(.62,4.9,4.72),(.62,11.9,4.72),(.62,12.45,4.5)],.022,'copper',7),box(.4,.9,.22,-.55,4.45,4.36,'dark',.03),box(.4,.9,.22,-.55,12.35,4.36,'dark',.03)]+[lathe([(0,0),(.03,0),(.035,.2),(.05,.28),(.085,.36),(0,.3)],12,'Y',-.35-.1*i,14.9,4.36,'metal') for i in range(2)]
    ex2=join(R);P2.append(('x',ex2));export('eloco_head',P2);export('eloco_panto',[('d',pantograph(0,0))])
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
    b=slices(b,ys=(6.55,8.65));paint(b,lambda c,n,m:'p2' if 6.55<c.y<8.65 and c.z<4.2 else None)
    for s in(-1,1):
        for y in(3.9,11.3):o=box(.02,.46,.46,s*1.335,y,3.12,'yellow',.004,1);o.data.transform(Matrix.Translation((0,y,3.12))@Matrix.Rotation(math.pi/4,4,'X')@Matrix.Translation((0,-y,-3.12)));ex.append(o);ex.append(box(.022,.16,.2,s*1.34,y,3.12,'black',.004,1))
        ex+=[box(.36,.8,.5,s*.95,10.2,1.42,'grey',.03),cyl(.09,.24,'X',s*1.1,7.6,1.40,'metal',12)]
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
go('thunder',lambda:emu('thunder',1.6,3.5,2.8,24,9,'bullet',[(.62,.98,'p2'),(1.02,1.08,'p3')],dict(z=(1.70,2.46),pitch=1.7,w=1.3),[1.9,22.1],3.02,tip=1.5,opt=dict(G=[(0,1),(.1,.985),(.17,.92),(.34,.42),(.5,.24),(.75,.10),(1,0)],we=3.6,wp=.50)))
go('dd',lambda:emu('dd',1.5,4.5,4.02,22,3.2,'flat',[(.40,.78,'p2'),(2.92,3.02,'p3')],dict(z=(1.10,1.86),pitch=1.9,w=1.6),[4.9,17.1],4.24,doorpaint='p3',opt=dict(slope=.42,z1=1.75,zt=.93,lz=1.10,inner=1,win2=dict(z=(3.22,3.98),pitch=1.9,w=1.6),ps=.40)))
go('tram',lambda:emu('tram',1.36,3.3,2.86,12.5,2.0,'flat',[(.30,.52,'p3'),(.52,1.10,'p2')],dict(z=(1.42,2.62),pitch=2.2,w=1.95),[4.4,8.1],3.02,z0=1.12,doorpaint='p2',opt=dict(slope=.40,z1=1.16,zt=.99,lz=.72)))
from more import hood,all_more
go('hood',hood);go('more',all_more)
from road import all_road
go('road',all_road)
go('eloco',eloco)
from world import west,croc,old64,wedge
go('west',west);go('croc',lambda:croc(louvre,ringprism));go('old64',lambda:old64(emu));go('wedge',lambda:wedge(emu,MODELS))
from steam import all_steam,all_rest
from tank import all_tank,all_more as tank_more
go('tankeng',all_tank);go('tankmore',tank_more)
from scenery import scenery
from cabs import cabs
from flora import flora
go("flora",flora)
go('cabs',cabs);go('scenery',scenery);go('steam',all_steam);go('tender',all_rest)
go('coach',coach);go('diesel',diesel);go('tank',tank);go('flat',flat);go('boxcar',boxcar);go('mast',lineside)
write(sys.argv[1])
