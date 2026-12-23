// Radici dei platani: crescita per colonizzazione dello spazio, saldature tra alberi vicini, distanza dal malato lungo la rete.
const fs=require('fs');function rng(s){return function(){s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const TX=[-1640,-820,0,820,1640,2460],MAL=3,STEP=13,INF=170,KILL=24;let nodes=[];const byTree=[];
TX.forEach((tx,ti)=>{const R=rng(41+ti*17);const A=[];
  for(let i=0;i<1500;i++){const u=(R()+R()+R())/3*2-1;let x=tx+u*820,y=70+Math.pow(R(),1.55)*1150*(1-.42*Math.abs(u));if(y<95&&Math.abs(x-tx)>250)y+=70;A.push([x,y,1])}
  const N=[];const add=(x,y,p)=>{N.push({x,y,p,c:0,n:1,t:ti});return N.length-1};
  [[-70,22],[-34,48],[0,60],[38,46],[74,20]].forEach(([dx,dy])=>{add(tx+dx,dy-20,-1)});
  for(let it=0;it<520;it++){const G=new Map();const cell=INF;const K=(a,b)=>a+'_'+b;N.forEach((n,i)=>{const k=K(Math.floor(n.x/cell),Math.floor(n.y/cell));(G.get(k)||G.set(k,[]).get(k)).push(i)});
    const D=new Map();let any=false;
    for(const a of A){if(!a[2])continue;let b=-1,bd=INF*INF;const gx=Math.floor(a[0]/cell),gy=Math.floor(a[1]/cell);
      for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)for(const k of G.get(K(gx+i,gy+j))||[]){const d=(N[k].x-a[0])**2+(N[k].y-a[1])**2;if(d<bd){bd=d;b=k}}
      if(b<0)continue;if(bd<KILL*KILL){a[2]=0;continue}any=true;const l=Math.sqrt(bd);const v=D.get(b)||[0,0];v[0]+=(a[0]-N[b].x)/l;v[1]+=(a[1]-N[b].y)/l;D.set(b,v)}
    if(!any)break;let grew=0;for(const[b,v]of D){let l=Math.hypot(v[0],v[1])||1;const w=(R()-.5)*.75;let dx=v[0]/l,dy=v[1]/l;const c=Math.cos(w),s=Math.sin(w);[dx,dy]=[dx*c-dy*s,dx*s+dy*c];
      const x=N[b].x+dx*STEP,y=Math.max(14,N[b].y+dy*STEP);if(N[b].c>3)continue;N[b].c++;add(x,y,b);grew++}if(!grew||N.length>4200)break}
  for(let i=N.length-1;i>=0;i--)if(N[i].p>=0)N[N[i].p].n+=N[i].n;
  N.forEach(n=>{n.w=Math.min(46,1.5+1.02*Math.pow(n.n,.52))});byTree.push(N)});
// indici globali
let off=[];nodes=[];byTree.forEach(N=>{off.push(nodes.length);N.forEach(n=>nodes.push(Object.assign({},n,{p:n.p<0?-1:n.p+off[off.length-1]})))});
const adj=nodes.map(()=>[]);const link=(a,b)=>{const d=Math.hypot(nodes[a].x-nodes[b].x,nodes[a].y-nodes[b].y);adj[a].push([b,d]);adj[b].push([a,d])};
nodes.forEach((n,i)=>{if(n.p>=0)link(i,n.p)});TX.forEach((x,ti)=>{for(let k=1;k<5;k++)link(off[ti],off[ti]+k)});
// saldature: coppie vicine di radici di alberi diversi
const S=[];for(let ti=0;ti<TX.length-1;ti++){const mid=(TX[ti]+TX[ti+1])/2,C=[];const a=byTree[ti].map((n,i)=>[n,off[ti]+i]).filter(q=>Math.abs(q[0].x-mid)<210&&q[0].w>3.6),b=byTree[ti+1].map((n,i)=>[n,off[ti+1]+i]).filter(q=>Math.abs(q[0].x-mid)<210&&q[0].w>3.6);
  for(const[p,i]of a)for(const[q,j]of b){const d=Math.hypot(p.x-q.x,p.y-q.y);if(d<46)C.push([d-1.6*Math.min(p.w,q.w),i,j,(p.x+q.x)/2,(p.y+q.y)/2])}
  C.sort((u,v)=>u[0]-v[0]);const T=[];for(const c of C){if(T.every(t=>Math.hypot(t[3]-c[3],t[4]-c[4])>170)){T.push(c)}if(T.length>=4)break}T.forEach(c=>{link(c[1],c[2]);S.push({x:c[3],y:c[4],a:c[1],b:c[2],t:ti})});console.log('coppia',ti,C.length,'saldature',T.length)}
function dij(src){const D=new Float64Array(nodes.length).fill(1e9),H=[[0,src]];D[src]=0;while(H.length){H.sort((a,b)=>b[0]-a[0]);let batch=H.splice(-60);for(const[d,u]of batch.reverse()){if(d>D[u])continue;for(const[v,l]of adj[u])if(d+l<D[v]-1e-6){D[v]=d+l;H.push([d+l,v])}}}return D}
const Dm=dij(off[MAL]);const own=[];TX.forEach((x,ti)=>{const N=byTree[ti];const d=new Float64Array(N.length);N.forEach((n,i)=>{d[i]=n.p<0?0:d[n.p]+Math.hypot(n.x-N[n.p].x,n.y-N[n.p].y)});own.push(d)});
const r=v=>Math.round(v*10)/10;const seg=[];nodes.forEach((n,i)=>{if(n.p<0)return;const p=nodes[n.p];seg.push([r(p.x),r(p.y),r(n.x),r(n.y),r(n.w),n.t,r(own[n.t][i-off[n.t]]),r(Math.max(Dm[i],Dm[n.p]))])});
S.forEach(s=>{const a=nodes[s.a],b=nodes[s.b];s.w=r(Math.max(a.w,b.w)*.9);s.d=r(Math.min(Dm[s.a],Dm[s.b]));s.x1=r(a.x);s.y1=r(a.y);s.x2=r(b.x);s.y2=r(b.y);s.x=r(s.x);s.y=r(s.y);delete s.a;delete s.b});
const base=TX.map((x,ti)=>r(Dm[off[ti]]));console.log('segmenti',seg.length,'basi',base,'saldature',S.map(s=>[s.t,s.x,s.y,s.w,s.d].join('/')).join(' '));
fs.writeFileSync('assets/radici.js','window.RADICI='+JSON.stringify({TX,MAL,seg,sald:S,base})+';');
