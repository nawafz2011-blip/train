"""Builds sounds.js from real recordings, all CC0 (Freesound, through the FSD50K dataset).
usage: python3 tools/sounds.py RAW_DIR     RAW_DIR holds <freesound id>.wav
Trains are far heavier than what was recorded, so most layers are slowed down and get weight underneath."""
import sys,subprocess,os,base64,json,tempfile
import numpy as np
SR=44100;RAW=sys.argv[1];C={}
def rec(i,a=0,b=None,rate=1.0,g=1.0):
    if i not in C:
        C[i]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{RAW}/{i}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=C[i][int(a*SR):None if b is None else int(b*SR)];x=x/np.abs(x).max()
    n=int(len(x)/rate);x=np.interp(np.arange(n)*rate,np.arange(len(x)),x)
    k=min(300,n//8);x[:k//6]*=np.linspace(0,1,k//6);e=min(n//4,int(.08*SR));x[-e:]*=np.linspace(1,0,e)**2;return x*g
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)
    if lo:X*=1/np.sqrt(1+(lo/np.maximum(f,1))**4)
    if hi:X*=1/np.sqrt(1+(f/hi)**4)
    return np.fft.irfft(X,len(x))
def thump(f0,f1,L,g):
    t=np.arange(int(L*SR))/SR;f=f1+(f0-f1)*np.exp(-t*9);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5/L)*np.minimum(1,t*400)*g
def mix(L,*p):
    o=np.zeros(int(L*SR))
    for t,x in p:
        i=int(t*SR);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]
    e=int(min(.35,L*.3)*SR);o[-e:]*=np.linspace(1,0,e)**1.5;return o
def fin(x,drive=1.6,pk=.94,lp=0):
    x=filt(x,24);x=np.tanh(x/np.abs(x).max()*drive);x=x/np.abs(x).max()*pk
    if not lp:x[-5292:]*=np.linspace(1,0,5292)
    return x
def dec(x,k):return x*np.exp(-np.arange(len(x))/SR*k)
def loop(x,xf=.35,flat=1):
    n=int(xf*SR);w=np.linspace(0,1,n);y=x[n:].copy();y[-n:]=y[-n:]*np.sqrt(1-w)+x[:n]*np.sqrt(w)
    if not flat:return y
    env=np.sqrt(np.convolve(np.r_[y[-4000:],y,y[:4000]]**2,np.ones(8001)/8001,'valid'));return y/np.maximum(env,env.max()*.12)
EXT='346299';INT='346300'   # two real cars hitting each other, heard from outside and from inside
S={}
S['big0']=fin(mix(5,(0,rec(EXT,3.60,9,.82)),(0,rec('406197',.38,2.2,.62,.75)),(.02,thump(75,27,1.3,.8)),(.12,rec('414848',.02,1.1,.55,.55)),(.5,rec('171996',.4,3.3,.72,.42)),(1.3,dec(rec('340566',.1,1.6,.5,.2),1.5))),2.6)
S['big1']=fin(mix(4.2,(0,rec(INT,3.55,8,.72)),(0,rec('321143',0,3,.6,.8)),(.01,thump(64,24,1.4,.9)),(.22,rec('48980',.02,1.1,.55,.6)),(.7,rec('340574',.3,2.3,.6,.4))),2.6)
S['hit0']=fin(mix(1.9,(0,rec('414848',.03,1.1,.62)),(0,thump(82,34,.7,.7)),(.03,rec('340494',.1,.6,.6,.5))),2)
S['hit1']=fin(mix(1.8,(0,rec('48980',.02,1.1,.66)),(0,rec(EXT,3.60,4.7,.7,.6)),(0,thump(70,30,.8,.7))),2)
S['hit2']=fin(mix(1.8,(0,rec('406197',.38,1.7,.75)),(0,rec('340583',.25,1.0,.5,.45)),(0,thump(76,32,.7,.6))),2)
S['hit3']=fin(mix(1.9,(0,rec('321143',0,1.6,.7)),(.04,rec('340496',.5,1.05,.5,.4)),(0,thump(66,28,.9,.75))),2)
S['hit4']=fin(mix(1.7,(0,rec(INT,3.55,5.2,.85)),(.02,rec('340494',1.33,1.76,.5,.7)),(0,thump(90,36,.6,.6))),2)
S['crunch0']=fin(mix(2.2,(0,dec(filt(rec('340566',.1,1.5,.55),None,5200),2.2)),(.05,rec('405646',0,.5,.3,.55)),(0,rec(EXT,3.60,5,.6,.5))),1.8)
S['crunch1']=fin(mix(2.0,(0,rec('171996',0,1.9,.62)),(.1,rec('405646',.1,.5,.24,.5)),(.02,rec('340579',.1,.8,.5,.4))),1.8)
S['snap']=fin(mix(1.1,(0,rec('386215',0,.7,.62)),(0,rec('340493',2.58,3.1,.55,.8)),(.05,rec('386218',0,.7,.7,.5)),(0,thump(120,50,.25,.6))),1.8)
S['glass0']=fin(mix(1.7,(0,rec('155620',.99,2.1,.95)),(.35,rec('336425',.7,1.9,1,.35))),1.4)
S['glass1']=fin(mix(2.6,(0,rec('336425',0,3,1.08))),1.8)
S['scrape']=fin(loop(rec('340608',1.05,2.75,.6)[:int(2.7*SR)]+.55*np.resize(rec('340522',.45,3.4,.62),int(2.7*SR))),1.2,.8,1)
S['dirt']=fin(loop(filt(rec('160679',14,19,.7),60,2600)),1.3,.8,1)
S['squeal']=fin(loop(filt(rec('382586',5.3,7.35,.86),350)),1.2,.8,1)
S['roll']=fin(loop(rec('346957',.4,9.1)+.55*filt(np.resize(rec('95067',0,4.4),len(rec('346957',.4,9.1))),None,900),.5,0),1.3,.8,1)
S['air']=fin(loop(filt(rec('422859',2.6,9.2),70)/3+.25*np.resize(rec('390849',1,7.6),len(rec('422859',2.6,9.2))),.8,0),1.1,.7,1)
S['groan']=fin(mix(4.6,(0,rec('399453',.2,3.3,.52))),1.2,.8)
S['settle']=fin(mix(2.6,(0,rec('340579',0,1,.42)),(1.0,rec('340574',.3,2.0,.8,.5)),(.2,rec('386218',0,.7,.5,.3))),1.3,.8)
S['boom']=fin(mix(5.6,(0,filt(rec('388329',.12,4.2,.72),None,7000)),(0,rec('265623',.58,6,.8,.8)),(0,thump(58,17,2.4,1.1))),2)
# ---- by speed: lo under 60 km/h, md to 140, hi (with big0/big1) to 260, ex above
S['lo0']=fin(mix(1.9,(0,rec('54850',.17,1.2,.55)),(0,rec('48980',.02,1.1,.6,.7)),(.25,rec('386215',0,.7,.5,.3)),(0,thump(72,34,.6,.5))),1.6)
S['lo1']=fin(mix(2.1,(0,rec('406197',.38,1.9,.7)),(.10,rec('54850',1.47,2.4,.5,.6)),(.4,dec(rec('340579',.1,.9,.55,.35),1.5)),(0,thump(64,32,.7,.5))),1.6)
S['lo2']=fin(mix(2.2,(0,rec('414848',.03,1.1,.7,.9)),(.06,rec('386214',0,.7,.45,.35)),(.35,rec('340494',.1,.6,.5,.35)),(0,thump(80,36,.6,.5))),1.6)
S['md0']=fin(mix(3.4,(0,rec('426021',1.42,3.3,.8)),(0,rec('406197',.38,2,.62,.5)),(.02,thump(74,28,1.1,.7)),(.5,rec('340579',0,1.1,.5,.35)),(1.1,rec('386215',0,.7,.42,.2))),2.1)
S['md1']=fin(mix(3.4,(0,rec('420356',0,2.3,.68)),(0,rec('414848',.02,1.1,.55,.6)),(.02,thump(68,28,1.1,.7)),(.3,rec('171996',.4,2.4,.72,.4)),(.9,rec('343756',1.88,2.8,.8,.18))),2.1)
S['md2']=fin(mix(3.2,(0,rec(EXT,3.60,6,.88)),(0,rec('332058',0,.9,.5,.5)),(.02,thump(78,30,1.,.7)),(.6,rec('340574',.3,2,.62,.3))),2.1)
S['hi2']=fin(mix(4.8,(0,rec('426021',1.42,3.4,.56)),(0,rec('321143',0,3,.6,.7)),(.01,thump(66,24,1.5,.9)),(.18,rec('420356',0,2.3,.5,.6)),(.7,rec('340566',.1,1.6,.42,.4)),(1.6,rec('171996',.4,2.6,.6,.3))),2.6)
S['ex0']=fin(mix(7,(0,rec('245581',1.99,6.4,.74)),(0,rec(EXT,3.60,8.5,.6,.8)),(.01,thump(56,18,2.2,1.1)),(.3,rec('426021',1.42,3.4,.45,.7)),(1.1,rec('321143',0,3,.5,.6)),(2.2,rec('340566',.1,1.6,.36,.45)),(3.4,dec(rec('340579',0,1.4,.42,.4),.7))),2.9)
S['ex1']=fin(mix(6.6,(0,rec(INT,3.55,8.5,.6)),(0,rec('367622',.02,4.6,.72,.8)),(.01,thump(60,19,2.1,1.1)),(.25,rec('420356',0,2.4,.42,.7)),(.9,rec('426021',1.42,3.4,.5,.6)),(2.0,rec('171996',.4,3.3,.55,.4)),(3.2,rec('340574',.3,2.3,.5,.35))),2.9)
S['hit5']=fin(mix(1.8,(0,rec('54850',2.93,4,.5)),(0,rec('426021',1.42,2.2,.66,.7)),(0,thump(78,30,.8,.7))),2)
S['hit6']=fin(mix(1.9,(0,rec('420356',0,1.2,.62)),(.02,rec('386215',0,.7,.42,.5)),(0,thump(68,28,.9,.7))),2)
S['hit7']=fin(mix(1.9,(0,rec('332058',0,.9,.5)),(0,rec('54850',4.36,5,.42,.6)),(0,thump(84,34,.7,.6))),2)
S['soft0']=fin(mix(1.1,(0,rec('54850',.17,.9,.75)),(.02,rec('386214',0,.7,.6,.4))),1.3,.8)
S['soft1']=fin(mix(1.2,(0,rec('386215',0,.7,.55,.6)),(0,rec('48980',.02,.8,.8,.6))),1.3,.8)
S['soft2']=fin(mix(1.1,(0,rec('340494',1.33,1.76,.6)),(0,rec('54850',1.47,2.2,.8,.7))),1.3,.8)
S['tear0']=fin(mix(2.2,(0,dec(rec('340606',0,None,.42)[:int(2.2*SR)],.9)),(.05,dec(rec('340566',.1,1.4,.6,.6),1.4))),1.8)
S['tear1']=fin(mix(2.0,(0,dec(rec('340605',0,None,.40)[:int(2.*SR)],.8)),(.12,dec(rec('171996',.2,1.6,.8,.5),1.2))),1.8)
S['glass2']=fin(mix(1.6,(0,rec('163364',3.65,4.75,.85)),(.18,rec('163364',7.55,8.3,.9,.6))),1.5)
S['glass3']=fin(mix(2.0,(0,rec('276938',1.85,3.3,.85)),(.3,rec('163364',13.15,14.2,.9,.5))),1.5)
S['rain']=fin(mix(3.8,(0,dec(rec('51105',2.3,5.2,.72,.6),.75)),(.25,rec('386215',0,.7,.6,.6)),(.8,rec('386214',0,.7,.5,.7)),(1.3,rec('340579',0,1.2,.6,.5)),(1.9,rec('386214',0,.7,.7,.35))),1.4,.8)
out={};tot=0
for k,x in S.items():
    f=tempfile.mktemp('.mp3');lp=k in('scrape','dirt','squeal','roll','air')
    y=np.r_[x[-4410:],x,x[:4410]] if lp else x      # a margin round loops: mp3 pads its ends
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','96k',f],input=y.astype('<f4').tobytes(),check=True)
    b=open(f,'rb').read();os.remove(f);tot+=len(b);out[k]=base64.b64encode(b).decode();print(k,round(len(x)/SR,2),len(b))
    if len(sys.argv)>2:subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f'{sys.argv[2]}/{k}.wav'],input=x.astype('<f4').tobytes(),check=True)
open(os.path.join(os.path.dirname(__file__),'..','sounds.js'),'w').write('export const SND='+json.dumps(out,separators=(',',':'))+';\n');print(tot)
