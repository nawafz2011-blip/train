// Wrecks as real solid bodies (Rapier, Apache-2.0): weight, ground, couplers and every car against every car.
import * as RM from './rapier.js';
let R=null,G=null,W=null,tiles=null,B=null,J=null,pool=null;
const V=(x,y,z)=>({x,y,z}),TS=32,CELL=1;
export async function init(g){G=g;R=RM.default&&RM.default.init?RM.default:RM;await R.init()}
export const ready=()=>!!R;
export function begin(){end();W=new R.World(V(0,-9.81,0));W.integrationParameters.numSolverIterations=6;tiles=new Map();B=new Map();J=new Map();for(const c of G.cars)clr(c)}
export function end(){if(W){W.free();W=null;tiles=B=J=null}}
export const on=()=>!!W;
const ss=(x,a,b)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
function height(x,z,s0){const {MP}=G,q=G.toSU(x,z,s0),s=q[0],u=q[1];
 if(s<=1||s>=G.TOTAL-1)return G.drawnH(x,z);
 // the bed is one smooth, flat-topped bank here: rails and sleepers as bumps would stop a sliding wreck dead
 const b=MP.elev?G.railY(s):0,d=u>G.LANE2&&u<0?0:Math.min(Math.abs(u),Math.abs(u-G.LANE2)),bed=d<2.3?.74:d<4.4?.74*(4.4-d)/2.1:0;
 if(MP.drop){const g=G.gndDrop(s,x,1e9,z);return g>b-1&&d<4.4?(d<2.3?b+bed:Math.max(Math.min(g,b+bed+.05),b+bed)):g}
 if(d<3.4)return b+bed;
 let h=G.drawnH(x,z);if(MP.elev)h=Math.max(h,d<4.4?b+bed-2.5*(d-3.4)/8.6:d<12?b-2.5*(d-3.4)/8.6:d<26?b-2.5-6.5*(d-12)/14:-1e9);else if(d<14)h=Math.max(h,b+bed);return h}
function tile(ix,iz,s0){const k=ix+','+iz;if(tiles.has(k))return;const n=TS/CELL,H=new Float32Array((n+1)*(n+1)),x0=ix*TS,z0=iz*TS;
 for(let c=0;c<=n;c++)for(let r=0;r<=n;r++){const h=height(x0+c*CELL,z0+r*CELL,s0);H[c*(n+1)+r]=isFinite(h)?h:0}
 const f=R.HeightFieldFlags?R.HeightFieldFlags.FIX_INTERNAL_EDGES:undefined;
 const d=R.ColliderDesc.heightfield(n,n,H,V(TS,1,TS),f).setTranslation(x0+TS/2,0,z0+TS/2).setFriction(G.MP.drop?(G.groundKind()==='rock'?.55:.72):G.groundKind()==='rock'?.42:.48).setRestitution(0).setCollisionGroups(0x0004ffff);
 tiles.set(k,W.createCollider(d))}
function ground(c,v){const p=c.pivot.position,L=c.half.z+3;for(const t of[0,.35]){const x=p.x+v.x*t,z=p.z+v.z*t;for(let a=Math.floor((x-L)/TS);a<=Math.floor((x+L)/TS);a++)for(let b=Math.floor((z-L)/TS);b<=Math.floor((z+L)/TS);b++)tile(a,b,c.gs)}}
const clr=c=>{c.rollT=0;c.rollS=0;c.rollM=0;c.lay=0};const M=c=>(c.m||1)*36000;
function shape(c,body){const h=c.half,m=M(c),wl=c.frag?0:G.wheelLow(c)-c.comY,out=[];
 const add=(d,x,y,z,mass,fr)=>{const k=W.createCollider(d.setTranslation(x,y,z).setMass(mass).setFriction(fr).setRestitution(.02),body);k.car=c;out.push(k)};
 if(c.frag){add(R.ColliderDesc.cuboid(h.x*.95,h.y*.95,Math.max(.4,h.z-.15)),0,0,0,m*.5,.42);return out}
 add(R.ColliderDesc.roundCuboid(h.x*.93-.12,h.y*.96-.12,Math.max(.6,h.z-.12)-.12,.12),0,0,0,m*.62,.40);
 const lo=-h.y,bh=Math.max(.2,(lo-wl)/2+.12);for(const s of[-1,1])add(R.ColliderDesc.roundCuboid(.8-.18,Math.max(.03,bh-.18),Math.min(1.3,h.z*.28)-.18,.18),0,wl+bh,s*h.z*.64,m*.19,.55);
 return out}
function body(c,kin){const p=c.pivot.position,q=c.pivot.quaternion,v=c.rb.vel,w=c.rb.ang;
 // a car that has started to go over keeps going over to that side
 if(!kin&&!c.frag){const T=G.THREE,u=new T.Vector3(0,1,0).applyQuaternion(q),f=G.fwdOf(c),o=c.tipGo?c.sv.clone().multiplyScalar(c.tipGo):c.lean>.05&&c.leanS?c.sv.clone().multiplyScalar(c.leanS):u.y<.93&&u.y>.1?u.clone().setY(0).normalize():null;c.rollT=0;if(o){c.rollS=Math.sign(new T.Vector3(0,1,0).cross(o).dot(f))||1;c.rollT=3.2;c.rollM=0}c.tipGo=0}
 const d=(kin?R.RigidBodyDesc.kinematicPositionBased():R.RigidBodyDesc.dynamic()).setTranslation(p.x,p.y,p.z).setRotation({x:q.x,y:q.y,z:q.z,w:q.w});
 if(!kin)d.setLinvel(v.x,v.y,v.z).setAngvel(V(w.x,w.y,w.z)).setAngularDamping(.25).setLinearDamping(.01).setCcdEnabled(true);
 const b=W.createRigidBody(d),e={b,kin,hz:c.half.z,v:v.clone(),w:w.clone(),p:p.clone(),cd:0};e.k=shape(c,b);if(G.cars.includes(c))for(const k of e.k)k.setCollisionGroups(0xfff7ffff);B.set(c,e);return e}
// the crushed length of a car's ends no longer stands in the way of the next one
function trim(c,e){const f=c.frag?0:c.wrF||0,b=c.frag?c.wrEnd||0:c.split?0:c.wrR||0;if(e.cf===f&&e.cb===b)return;e.cf=f;e.cb=b;const h=c.half;e.k[0].setHalfExtents(V(h.x*.93-.12,h.y*.96-.12,Math.max(.6,h.z-.24-(f+b)/2)));e.k[0].setTranslationWrtParent(V(0,0,(b-f)/2))}
// two trains meeting: every car stays on its rails, with its own speed, until the blow reaches it and is stronger than the flanges
export function rail(list,dir,own){list.forEach((c,i)=>{const y=G.MP.elev?G.railY(c.gs):0;c.rail={s:c.gs,dir,own,hy:c.pivot.position.y-y,q:0,j:0,lim:2+2.6*(c.fate??.5),side:(i%2?1:-1)*(own?1:-1),vf:null}})}
function onRail(c,e,h){const r=c.rail,T=G.THREE,P=c.pivot.position,v=c.rb.vel,w=c.rb.ang,pt=s=>r.own?G.atL(s):G.at(s,G.LANE2),ry=s=>G.MP.elev?G.railY(s):0;
 if(!r.on){r.on=1;e.b.setGravityScale(0,true);for(const k of e.k){k.setFriction(0);k.setCollisionGroups(r.own?0x0001fffb:0x0009fffb)}}
 if(r.s<3||r.s>G.TOTAL-3)return derail(c,e,0);
 {const a=pt(r.s),f=G.fwd(r.s);r.s+=(P.x-a.x)*f.x+(P.z-a.z)*f.z}
 const a=pt(r.s),a1=pt(r.s+2),f=a1.clone().sub(a).setY((ry(r.s+2)-ry(r.s))).normalize(),sv=G.sideV(r.s),lat=(P.x-a.x)*sv.x+(P.z-a.z)*sv.z,ve=P.y-ry(r.s)-r.hy;let vf=v.dot(f);
 const dl=r.vf===null?0:Math.abs(vf-r.vf);r.j=Math.max(r.j*Math.exp(-4*h),dl);if(dl>2.5)r.q+=(dl-2.5)*.4;
 vf-=Math.sign(vf)*Math.min(Math.abs(vf),1.2*h);r.vf=vf;
 const want=f.clone().multiplyScalar(vf).addScaledVector(sv,-lat*10);want.y-=ve*10;
 const z=f.clone().multiplyScalar(r.dir),x=new T.Vector3(0,1,0).cross(z).normalize(),y=z.clone().cross(x),q=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z)).multiply(c.pivot.quaternion.clone().invert());if(q.w<0)q.set(-q.x,-q.y,-q.z,-q.w);
 const wa=new T.Vector3(q.x,q.y,q.z).multiplyScalar(20);r.q=Math.max(0,r.q-7*h)+want.distanceTo(v)+wa.distanceTo(w)*c.half.z*.35*(r.t>.1?1:0);r.t=(r.t||0)+h;if(r.t<.05)r.q=0;
 if(r.q>r.lim||Math.abs(lat)>.5)return derail(c,e,1,sv);
 v.copy(want);w.copy(wa);e.b.setLinvel(v,true);e.b.setAngvel(w,true)}
function derail(c,e,k,sv){const r=c.rail;c.rail=null;e.b.setGravityScale(1,true);e.k.forEach((k,i)=>{k.setFriction(i?.55:.40);k.setCollisionGroups(r.own?0xfff7ffff:0xffffffff)});c.rollS=0;c.rollM=0;c.rollT=0;e.age=0;
 // a pushed row of cars folds up zig-zag: part of the blow goes sideways
 if(k){const p=Math.min(1,r.j/16);c.rb.vel.addScaledVector(sv,r.side*(.5+3.6*p)*(.6+.8*(c.fate??.5)));c.rb.ang.y+=r.side*r.dir*(.15+.75*p);e.b.setLinvel(c.rb.vel,true);e.b.setAngvel(c.rb.ang,true)}G.offRail&&G.offRail(c,r)}
function drop(c){const e=B.get(c);if(e){for(const [k,j] of J)if(j.a===c||j.b===c)J.delete(k);W.removeRigidBody(e.b);B.delete(c)}}
const same=(a,b)=>Math.abs(a.x-b.x)+Math.abs(a.y-b.y)+Math.abs(a.z-b.z)<1e-5;
// the real contact of the car body (not of its wheels) that best explains the change of speed
function blow(e,c,dx,dy,dz){const T=G.THREE,k=e.k[0],L=Math.hypot(dx,dy,dz);let P=null,N=null,best=0;W.contactPairsWith(k,o=>{if(!o.car&&e.age<.45)return;W.contactPair(k,o,(m,flip)=>{const n=m.numContacts();if(!n)return;const l=m.normal(),s=flip?1:-1,w=(l.x*dx+l.y*dy+l.z*dz)*s/L;if(w<.12)return;for(let i=0;i<n;i++){const d=m.contactDist(i);if(d>.05)continue;const q=w*(1-d*4);if(q>best){const p=flip?m.localContactPoint2(i):m.localContactPoint1(i);if(!p)continue;best=q;P=p;N=[l.x*s,l.y*s,l.z*s]}}})});
 return P?{p:new T.Vector3(P.x,P.y,P.z).applyQuaternion(c.pivot.quaternion).add(c.pivot.position),d:new T.Vector3(dx,dy,dz).divideScalar(L).add(new T.Vector3(...N)).normalize()}:null}
// called for every small step, after the cars that are still on the rails have moved
let born=0;
export function step(h){born-=h;const cars=G.cars,all=cars.concat(G.AICR,G.FRAGS),T=G.THREE;
 for(const c of [...B.keys()])if(!all.includes(c)||!c.pivot)drop(c);
 for(const c of all){if(!c.pivot||!c.rb)continue;let e=B.get(c);if(e&&(e.kin!==!!c.onTrack||Math.abs(e.hz-c.half.z)>.05)){drop(c);e=null}
  if(!e){e=body(c,!!c.onTrack);if(!e.kin)born=.14}
  const p=c.pivot.position,q=c.pivot.quaternion;
  if(e.kin){e.b.setNextKinematicTranslation(p);e.b.setNextKinematicRotation({x:q.x,y:q.y,z:q.z,w:q.w})}
  else{ground(c,c.rb.vel);if(!same(p,e.p))e.b.setTranslation(p,true);if(!same(c.rb.vel,e.v))e.b.setLinvel(c.rb.vel,true);if(!same(c.rb.ang,e.w))e.b.setAngvel(c.rb.ang,true);trim(c,e);if(c.rail)onRail(c,e,h);e.v.copy(c.rb.vel)}}
 // the car behind the last loose one is pushed by the game's own rule, so its shape stays out of the way
 cars.forEach((c,i)=>{const e=B.get(c);if(e&&e.kin){const near=[cars[i-1],cars[i+1]].some(o=>o&&!o.onTrack)?1:0;if(e.near!==near){e.near=near;for(const k of e.k)k.setCollisionGroups(near?0x00020008:0xfff7ffff)}}});
 for(const [L,k0] of[[cars,0],[G.AICR,1000]])for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],k=k0+i;let j=J.get(k);if(a.onTrack||b.onTrack||a.split||b.split||a.rail||b.rail){continue}
  if(a.broken){if(j){W.removeImpulseJoint(j.j,true);J.delete(k)}continue}
  const pa=G.cplPoint(a,false),pb=G.cplPoint(b,true),gap=pa.distanceTo(pb);
  if(!j){if(gap>.55){a.broken=true;if(!k0)G.cplBreak(a,i,gap);continue}
   const ya=G.CPL_Y-a.comY,yb=G.CPL_Y-b.comY,at=pa.clone().sub(b.pivot.position).applyQuaternion(b.pivot.quaternion.clone().invert()),d=R.JointData.spherical(V(0,ya,-a.len/2-G.GAP/2),V(at.x,at.y,at.z));J.set(k,{j:W.createImpulseJoint(d,B.get(a).b,B.get(b).b,true),a,b,g0:gap,t:0});continue}
  j.t+=h;const fa=G.fwdOf(a),fb=G.fwdOf(b),bend=fa.dot(fb),lim=Math.cos(.55+.75*(a.fate??.5)),tw=a.pivot.position.y-b.pivot.position.y;
  // a coupler gives way when it is folded too far or pulled apart; stronger ones hold longer
  if(bend<lim||j.t>.25&&gap-j.g0>.10+.035*G.TR.cpl||Math.abs(tw)>3.2){W.removeImpulseJoint(j.j,true);J.delete(k);a.broken=true;if(!k0)G.cplBreak(a,i,gap)}}
 W.timestep=h;W.step();
 for(const c of all){const e=B.get(c);if(!e||e.kin)continue;const t=e.b.translation(),r=e.b.rotation(),v=e.b.linvel(),w=e.b.angvel();
  // a car weighs dozens of tons: it neither spins like a stick nor hops
  let k=Math.hypot(w.x,w.y,w.z),lim=c.dn?3.2:2.4;if(k>lim){w.x*=lim/k;w.y*=lim/k;w.z*=lim/k;e.b.setAngvel(w,true)}{const q=.15,up=c.frag?1.9:Math.min(1.9,Math.max(0,(height(t.x+v.x*q,t.z+v.z*q,c.gs)-height(t.x,t.z,c.gs))/q)+.55);if(v.y>up){v.y=up;e.b.setLinvel(v,true)}}
  // two hulls that overlap the moment one leaves the rails must not fling each other apart
 let hx=0,hy=0,hz=0;{const x=v.x-e.v.x,y=v.y-e.v.y,z=v.z-e.v.z,d=Math.hypot(x,y,z),m=(G.AICR.length?900:born>0?90:260)*h;if(!c.frag&&!c.rail&&d>m){const q=m/d;v.x=e.v.x+x*q;v.y=e.v.y+y*q;v.z=e.v.z+z*q;e.b.setLinvel(v,true);const w=Math.min(d-m,born>0?0:2.5)/d;hx=x*w;hy=y*w;hz=z*w}}
  {const a=Math.hypot(e.v.x,e.v.y,e.v.z),b=Math.hypot(v.x,v.y,v.z),hi=a+(G.AICR.length?900:40)*h,lo=born>0?a-45*h:0,t=b>hi?hi:b<lo?lo:b;if(!c.frag&&t!==b&&b>.5&&a>1){const q=t/b;v.x*=q;v.y*=q;v.z*=q;e.b.setLinvel(v,true)}}
  const dx=v.x-e.v.x,dy=v.y-e.v.y+(c.rail?0:9.81*h),dz=v.z-e.v.z,dv=Math.hypot(dx,dy,dz);
  c.pivot.position.set(t.x,t.y,t.z);c.pivot.quaternion.set(r.x,r.y,r.z,r.w);c.rb.vel.set(v.x,v.y,v.z);c.rb.ang.set(w.x,w.y,w.z);const soft=c.touch?(c.dn?.22:Math.hypot(v.x,v.z)<5?.12:.012):.01;if(e.soft!==soft){e.soft=soft;e.b.setLinearDamping(soft)}e.v.copy(c.rb.vel);e.w.copy(c.rb.ang);e.p.copy(c.pivot.position);
  // the side it leans to is the side it falls to: the curve keeps throwing it that way until it is down
  // once down on its side it stays down, a wreck does not roll back over the other way
  if(!c.frag&&!c.rail){const f=G.fwdOf(c),u=new T.Vector3(0,1,0).applyQuaternion(c.pivot.quaternion),ti=Math.acos(Math.max(-1,Math.min(1,u.y)));if(c.rollT>0)c.rollT-=h;
   if((ti>.55||ti>.16&&!c.rollS)&&!(c.rollT>0&&ti<1.2)&&!(c.rollM>.12)){c.rollS=Math.sign(new T.Vector3(0,1,0).cross(u).dot(f))||1}
   if(c.rollS&&(c.rollT>0||ti>.55)&&!(c.rollT<=0&&ti<=.55)){const r=c.rb.ang.dot(f)*c.rollS,lo=ti<1.4?.35+.75*Math.min(1,ti):-.12,hi=ti<1.4?9:ti<1.75?.5:.15,w=r<lo?lo-r:r>hi?hi-r:0;if(w)c.rb.ang.addScaledVector(f,c.rollS*Math.sign(w)*Math.min(Math.abs(w),(ti<1.4?16:40)*h))}}
  // it never comes back up: whatever tilt it has reached towards its side it keeps, even when others shove it from behind
  if(!c.frag&&!c.rail&&c.rollS){const f=G.fwdOf(c),u=new T.Vector3(0,1,0).applyQuaternion(c.pivot.quaternion),x=new T.Vector3(0,1,0).cross(u).dot(f)*c.rollS,st=Math.atan2(x,u.y);if(st>-1.4){c.rollM=Math.min(1.3,Math.max(c.rollM||0,st));
   const d=c.rollM-.03-st;if(c.rollM>.12&&d>0){c.pivot.quaternion.premultiply(new T.Quaternion().setFromAxisAngle(f,c.rollS*Math.min(d,(5+(d<.5?60*d:0))*h)));const q=c.pivot.quaternion;e.b.setRotation({x:q.x,y:q.y,z:q.z,w:q.w},true);const w=c.rb.ang.dot(f)*c.rollS;if(w<0)c.rb.ang.addScaledVector(f,-w*c.rollS)}}}
  // and it ends on its side, not on its roof
  if(!c.frag&&c.rollS&&c.rollM>1){const f=G.fwdOf(c),u=new T.Vector3(0,1,0).applyQuaternion(c.pivot.quaternion),x=new T.Vector3(0,1,0).cross(u).dot(f)*c.rollS;let st=Math.atan2(x,u.y);if(st<-1.4)st+=6.2832;const d=st-1.88;
   if(d>0){c.pivot.quaternion.premultiply(new T.Quaternion().setFromAxisAngle(f,-c.rollS*Math.min(d,3*h)));const q=c.pivot.quaternion;e.b.setRotation({x:q.x,y:q.y,z:q.z,w:q.w},true);const w=c.rb.ang.dot(f)*c.rollS;if(w>0)c.rb.ang.addScaledVector(f,-w*c.rollS)}}
  // sheet metal only gives where the body itself touches something; a jolt through the couplers or the wheels is heard, not seen
  if(!c.lay&&!c.frag&&c.touch&&G.layGlass){const u=new T.Vector3(0,1,0).applyQuaternion(c.pivot.quaternion);if(u.y<.3){c.lay=1;G.layGlass(c)}}
  e.cd-=h;e.age=(e.age||0)+h;const A=e.acc||(e.acc=new T.Vector3());A.multiplyScalar(Math.exp(-10*h));A.x+=dx+hx;A.y+=dy+hy;A.z+=dz+hz;const al=A.length();if(e.cd<=0&&al>1.9){const q=Math.min(1,al/8.5),n=blow(e,c,A.x,A.y,A.z);
    if(n){const o=n.p.sub(c.pivot.position);G.impactSnd(q,n.p.clone().add(c.pivot.position));G.crashFx(c,o,q,n.d,{dv:al});e.cd=.3;A.set(0,0,0)}else if(dv>2){G.impactSnd(q*.6,c.pivot.position);e.cd=.3}}}
 // cars still on the rails that run into the heap
 for(const c of cars){const e=B.get(c);if(!e||!e.kin||c.vT<.5)continue;let hit=null;for(const k of e.k)W.contactPairsWith(k,o=>{if(o.car&&!o.car.onTrack)hit=o.car});if(hit){const f=G.fwdOf(c),rel=c.vT-hit.rb.vel.dot(f);if(rel>5&&!G.state.safe){G.freeCar(c,f.clone().multiplyScalar(c.vT*.8),new T.Vector3(0,(c.fate-.5)*.6,0))}else c.vT=Math.max(0,c.vT-9*h)}}
}
// how each wreck lies on the ground, once a frame: dust, sparks and the scraping sound use it
export function touch(c){const e=B&&B.get(c);if(!e||c.rail)return null;let low=null,lh=1e9;const p=c.pivot.position,h=c.half,T=G.THREE,wl=c.frag?-h.y:G.wheelLow(c)-c.comY;for(const x of[-1,1])for(const y of[wl,h.y])for(const z of[-1,0,1]){const o=new T.Vector3(x*h.x,y,z*h.z).applyQuaternion(c.pivot.quaternion).add(p),g=o.y-height(o.x,o.z,c.gs);if(g<lh){lh=g;low=o}}return lh<.3?low:null}
export {height as _h};
export const count=()=>W?[B.size,J.size,tiles.size]:null;
