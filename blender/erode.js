// Mountain relief by stream-power erosion on a seamless grid: rain collects into streams, streams cut valleys, slopes collapse at the angle of repose.
// usage: node erode.js <n> <iterations> <out.bin>   (float32, 0..1, n*n)
const [,,n_,it_,out]=process.argv,n=+n_,IT=+it_,N=n*n,fs=require('fs');let sd=12345;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;
const h=new Float64Array(N),up=new Float64Array(N);
// periodic value noise
function noise(f,seed){const g=new Float64Array(f*f);sd=seed;for(let i=0;i<f*f;i++)g[i]=R();return(x,y)=>{const u=x/n*f,v=y/n*f,i=Math.floor(u),j=Math.floor(v);let a=u-i,b=v-j;a=a*a*a*(a*(a*6-15)+10);b=b*b*b*(b*(b*6-15)+10);const q=(I,J)=>g[((J%f)+f)%f*f+((I%f)+f)%f];return(q(i,j)*(1-a)+q(i+1,j)*a)*(1-b)+(q(i,j+1)*(1-a)+q(i+1,j+1)*a)*b}}
const L=[3,6,12,24,48,96].map((f,i)=>noise(f,77+i*911));
for(let y=0;y<n;y++)for(let x=0;x<n;x++){let s=0,a=1,t=0;for(const l of L){s+=l(x,y)*a;t+=a;a*=.5}s/=t;const i=y*n+x;h[i]=s*.12+R()*.002;{const q=Math.max(0,Math.min(1,(s-.30)/.36));up[i]=.10+.90*q*q*(3-2*q)}}
const dx=8000/n,D=[[1,0,1],[-1,0,1],[0,1,1],[0,-1,1],[1,1,Math.SQRT2],[1,-1,Math.SQRT2],[-1,1,Math.SQRT2],[-1,-1,Math.SQRT2]];
const nb=new Int32Array(N*8);for(let y=0;y<n;y++)for(let x=0;x<n;x++)for(let k=0;k<8;k++)nb[(y*n+x)*8+k]=((y+D[k][1]+n)%n)*n+(x+D[k][0]+n)%n;
for(let i=0;i<N;i++)h[i]*=900;const rec=new Int32Array(N),dl=new Float64Array(N),A=new Float64Array(N),ord=new Int32Array(N),cnt=new Int32Array(N+1),don=new Int32Array(N);
// flood depressions with a heap so every cell drains to the valley floors (cells without uplift)
const heap=new Int32Array(N+1),key=new Float64Array(N);let hs=0;const push=(i,k)=>{key[i]=k;let p=++hs;while(p>1&&key[heap[p>>1]]>k){heap[p]=heap[p>>1];p>>=1}heap[p]=i},pop=()=>{const t=heap[1],l=heap[hs--],k=key[l];let p=1;while(p*2<=hs){let c=p*2;if(c<hs&&key[heap[c+1]]<key[heap[c]])c++;if(key[heap[c]]>=k)break;heap[p]=heap[c];p=c}heap[p]=l;return t};
const base=new Uint8Array(N);{const v=Float64Array.from(up).sort()[Math.floor(N*.012)];for(let i=0;i<N;i++)base[i]=up[i]<=v?1:0}
const done=new Uint8Array(N),dt=2500,K=+(process.argv[5]||4.5e-5),m=.45;
for(let t=0;t<IT;t++){for(let i=0;i<N;i++)h[i]+=base[i]?0:up[i]*(1.0e-3)*dt;
 done.fill(0);hs=0;let c=0;for(let i=0;i<N;i++)if(base[i]){rec[i]=i;done[i]=1;push(i,h[i])}
 while(hs){const i=pop();ord[c++]=i;for(let k=0;k<8;k++){const j=nb[i*8+k];if(!done[j]){done[j]=1;rec[j]=i;dl[j]=D[k][2]*dx;push(j,Math.max(h[j],key[i]+1e-4))}}}
 // steepest receiver where one exists
 for(let i=0;i<N;i++){if(base[i])continue;let b=0;for(let k=0;k<8;k++){const j=nb[i*8+k],s=(key[i]-key[j])/(D[k][2]*dx);if(s>b){b=s;rec[i]=j;dl[i]=D[k][2]*dx}}}
 A.fill(dx*dx);for(let q=N-1;q>=0;q--){const i=ord[q];if(rec[i]!==i)A[rec[i]]+=A[i]}
 for(let q=0;q<N;q++){const i=ord[q];if(rec[i]===i)continue;const r=h[rec[i]],f=K*dt*Math.pow(A[i],m)/dl[i];let v=(h[i]+f*Math.max(r,0))/(1+f);const lim=.92*dl[i];if(v>r+lim)v=r+lim;h[i]=v}
 // soil creep rounds the crests a little
 for(let r=0;r<(t>IT-3?1:2);r++){for(let i=0;i<N;i++){let q=0;for(let k=0;k<4;k++)q+=h[nb[i*8+k]];key[i]=base[i]?h[i]:h[i]+.11*(q-4*h[i])}h.set(key)}
}
let lo=1e9,hi=-1e9;for(const v of h){lo=Math.min(lo,v);hi=Math.max(hi,v)}const o=new Float32Array(N);for(let i=0;i<N;i++)o[i]=(h[i]-lo)/(hi-lo);fs.writeFileSync(out,Buffer.from(o.buffer));fs.writeFileSync(out+'.flow',Buffer.from(Float32Array.from(A,v=>Math.log(v/dx/dx)).buffer));console.log('relief m',hi-lo);
