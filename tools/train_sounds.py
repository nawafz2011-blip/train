"""Builds trains.js from recordings of real trains, all CC0 (Freesound, through the FSD50K dataset).
usage: python3 tools/train_sounds.py RAW_DIR [WAV_OUT]     RAW_DIR holds <freesound id>.wav
203175 Jacobite steam train   188240 steam train at speed   125849 New Zealand Ja locomotive, standing   9922 steam whistle, Kyoto
330660 diesel idling, Ottawa   323055 diesel train pulling away, Zagreb   186940 idling engine   278176 diesel locomotive horn
174023 Berlin S-Bahn motors   364866 train leaving, Tokyo   367437 train horn   348852 tube train braking   140036 brake air   200338 crossing bell"""
import sys,subprocess,os,base64,json,tempfile
import numpy as np
SR=44100;RAW=sys.argv[1]
def rec(i,a=0,b=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{RAW}/{i}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    return x[int(a*SR):None if b is None else int(b*SR)]
def filt(x,lo=None,hi=None):
    n=len(x);X=np.fft.rfft(np.r_[x,x[::-1]]);f=np.fft.rfftfreq(2*n,1/SR)
    if lo:X*=1/np.sqrt(1+(lo/np.maximum(f,1))**6)
    if hi:X*=1/np.sqrt(1+(f/hi)**4)
    return np.fft.irfft(X,2*n)[:n]
def rms(x):return np.sqrt((x**2).mean())
def level(x,r):return np.tanh(x*r/rms(x)*1.02)
def even(x,w=.4):   # keep the loudness of a loop steady, so that it does not pump
    n=int(w*SR)|1;p=np.r_[x[-n:],x,x[:n]]**2;c=np.cumsum(np.r_[0,p]);e=np.sqrt((c[n:]-c[:-n])/n)[n//2+1:][:len(x)];return x/np.maximum(e,e.max()*.2)
def loop(x,xf=.4):
    """joins the end to the start where the two fit best"""
    n=int(xf*SR);h=x[:n];best=(-9,0)
    for d in range(0,int(.03*SR),2):
        t=x[len(x)-n-d:len(x)-d];c=(h*t).sum()/np.sqrt((h**2).sum()*(t**2).sum()+1e-12)
        if c>best[0]:best=(c,d)
    c,d=best;x=x[:len(x)-d];w=np.linspace(0,1,n);c=max(0,c);k=np.sqrt((1-w)**2+w**2+2*w*(1-w)*c)
    y=x[n:].copy();y[-n:]=(y[-n:]*(1-w)+x[:n]*w)/k;print('   join',round(c,2));return y
def shot(x,r=.94,tail=.12,head=.004):
    n=int(tail*SR);h=int(head*SR);x=x.copy();x[-n:]*=np.linspace(1,0,n)**1.6;x[:h]*=np.linspace(0,1,h);return x/np.abs(x).max()*r
S={};LEN={}
def L(k,x,r=.16):LEN[k]=[0,len(x)/SR];S[k]=level(x,r)
# eight beats of one real engine working hard
J=filt(rec('203175'),45);q=int(.01*SR);e=np.sqrt(np.convolve(filt(J,150)**2,np.ones(4*q)/(4*q),'same'));t=.25;on=[]
while t<9.2:
    a=int(t*SR);seg=e[a:a+int(.62*SR)];p=a+int(seg.argmax());on.append((p,seg.max()));t=p/SR+.34
print('beats',[round(p/SR,2) for p,_ in on]);good=sorted(sorted(on,key=lambda v:-v[1])[:10]);good=[g for g in good if g[0]>.1*SR][:8]
for i,(p,_) in enumerate(good):
    x=J[p-int(.075*SR):p+int(.40*SR)].copy();n=len(x);w=np.ones(n);h=int(.05*SR);w[:h]=np.linspace(0,1,h)**2;m=int(.13*SR);w[m:]=np.exp(-np.arange(n-m)/SR/.13);S[f'puff{i}']=shot(x*w,.94,.1)
L('steamFast',even(loop(filt(rec('188240',4.2,11.5),130),.8),.8),.14)
L('steamStand',even(loop(filt(rec('125849',4,12.6),90,4200),.6)),.10)
i0=even(loop(filt(rec('330660',2,12.4),38,4200),.8));i1=even(loop(filt(rec('186940',.05,3.7),45,3800),.4));n=len(i0);L('dieselIdle',i0+.75*np.resize(i1,n)*1.0)
p0=even(loop(filt(rec('323055',1.6,6.2),40,6000),.6));n=len(p0);b=rec('186940',.05,3.7);b=np.interp(np.arange(int(len(b)/1.32))*1.32,np.arange(len(b)),b);L('dieselPull',p0+.6*np.resize(even(loop(filt(b,60,5000),.3)),n))
L('motor',even(loop(filt(rec('174023',6.2,11.6),170,6500),.7)),.14)
L('motorLow',even(loop(filt(rec('364866',.3,4.6),120,6000),.6)),.14)
L('brake',even(loop(filt(rec('348852',12.75,14.95),1100),.3)),.10)
def hold(x,secs,xf=.09):
    """a held note out of a short one: pieces from ever different places, each laid where its waves fit those before it"""
    rg=np.random.default_rng(3);n=int(xf*SR);x=even(x,.05);o=x.copy();w=np.linspace(0,1,n);last=0
    while len(o)<secs*SR:
        t=o[-n:];c0=[int(v) for v in rg.uniform(0,len(x)*.55,60)];bs=(-9,0)
        for a in c0:
            for d in range(0,110,2):
                h=x[a+d:a+d+n]
                if len(h)<n or abs(a+d-last)<.03*SR:continue
                c=(h*t).sum()/np.sqrt((h**2).sum()*(t**2).sum()+1e-12)
                if c>bs[0]:bs=(c,a+d)
        c,a=bs;last=a;L_=min(len(x)-a,n+int(rg.uniform(.10,.24)*SR));k=np.sqrt((1-w)**2+w**2+2*w*(1-w)*max(0,c));o[-n:]=(t*(1-w)+x[a:a+n]*w)/k;o=np.r_[o,x[a+n:a+L_]]
    print('   hold',round(c,2));return o
# horns keep the way they really begin; only the held note goes round
def hornclip(k,i,a,s,b,lo,xf,r,long=0):
    x=filt(rec(i,a,b),lo);A=int((s-a)*SR)
    if long:x=np.r_[even(x,.05)[:A],hold(x[A:],long)]
    y=loop(x[A:],xf);nx=int(xf*SR);z=np.r_[x[:A+nx],y,y[:int(.25*SR)]] if len(y)>.25*SR else np.r_[x[:A+nx],y,np.resize(y,int(.25*SR))]
    m=int(.12*SR);cs=np.cumsum(np.r_[0,np.r_[z[:m][::-1],z,z[-m-1:]]**2]);en=np.sqrt((cs[2*m+1:]-cs[:-2*m-1])/(2*m+1))[:len(z)];g=1/np.maximum(en,rms(y)*.12);g[:int(.06*SR)]=g[int(.06*SR)];z=z*g*r;z[:120]*=np.linspace(0,1,120)
    LEN[k]=[(A+nx)/SR,len(y)/SR];S[k]=np.tanh(z)
hornclip('hornSteam','9922',4.45,6.6,10.2,180,.5,.22)
hornclip('hornDiesel','278176',11.83,11.95,12.33,120,.10,.22,3.4)
hornclip('hornElec','367437',.0,.06,.62,150,.10,.22,3)
S['airOut']=shot(filt(rec('140036',.18,2.5),150),.8,.6);S['doorAir']=shot(filt(rec('341200',.92,3.2),200),.8,.9)
g=filt(rec('200338',0,9.6),250);e=np.convolve(np.abs(g),np.ones(400)/400,'same');d=np.maximum(0,np.convolve(e,np.r_[np.ones(900),-np.ones(900)]/900,'same'));p=int(1*SR)+int(d[int(1*SR):int(3*SR)].argmax());S['bell']=shot(g[p-200:p+int(.44*SR)],.8,.12)
out={};tot=0
for k,x in S.items():
    lp=k in LEN and not k.startswith('horn');y=np.r_[x[-4410:],x,x[:8820]] if lp else x
    if lp:LEN[k][0]=.05
    f=tempfile.mktemp('.mp3');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','80k',f],input=y.astype('<f4').tobytes(),check=True)
    b=open(f,'rb').read();os.remove(f);tot+=len(b);out[k]=base64.b64encode(b).decode();print(k.ljust(11),round(len(x)/SR,2),'peak %.2f rms %.3f'%(np.abs(x).max(),rms(x)),len(b))
    if len(sys.argv)>2:subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f'{sys.argv[2]}/{k}.wav'],input=x.astype('<f4').tobytes(),check=True)
open(os.path.join(os.path.dirname(__file__),'..','trains.js'),'w').write('export const LOOPS='+json.dumps({k:[round(v,5) for v in q] for k,q in LEN.items()})+';\nexport const TSND='+json.dumps(out,separators=(',',':'))+';\n');print(tot)
