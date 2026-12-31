#!/usr/bin/env python3
"""Stamp a new version before every push:  python3 tools/release.py "وش الجديد"
Writes the version number into index.html and lists every game file with its SHA-256 in version.json.
The game (in the browser and in the Android app) compares that number with its own and shows the update button."""
import sys,re,json,hashlib,glob,os,time
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
v=int(time.strftime('%y%m%d%H%M',time.gmtime()))
s=open('index.html',encoding='utf8').read();s,n=re.subn(r'const VER=\d+,',f'const VER={v},',s);assert n==1
open('index.html','w',encoding='utf8').write(s)
F=['index.html']+sorted(glob.glob('*.js')+glob.glob('phys/*.js')+[f for f in glob.glob('tex/**',recursive=True) if os.path.isfile(f)])
code=int(re.search(r'SHELL = (\d+)',open('android/src/app/train/desert/Main.java',encoding='utf8').read()).group(1))
json.dump(dict(v=v,note=sys.argv[1],apk=dict(code=code),files={f:[hashlib.sha256(open(f,'rb').read()).hexdigest(),os.path.getsize(f)] for f in F}),open('version.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
print(v,len(F),'files')
