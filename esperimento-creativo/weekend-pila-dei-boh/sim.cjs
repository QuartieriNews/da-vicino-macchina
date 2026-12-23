// fisica della pila di messaggi e dei regali: matter.js in Node, posizioni salvate fotogramma per fotogramma
const M=require('/home/claude/lab/tools/node_modules/matter-js'),fs=require('fs');const {Engine,Bodies,Composite,Body}=M;const D=JSON.parse(fs.readFileSync(__dirname+'/dati.json'));
function rnd(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const FPS=30,SUB=4;function giro(items,T0,T1,muri,opz){const e=Engine.create({positionIterations:12,velocityIterations:10});e.gravity.y=opz.g||1.7;const W=muri.map(m=>Bodies.rectangle(m[0],m[1],m[2],m[3],{isStatic:true,friction:.8}));Composite.add(e.world,W);
 const B=items.map(q=>({q,b:null,f:[]}));const N=Math.round((T1-T0)*FPS);let scoppiato=false;
 for(let i=0;i<=N;i++){const t=T0+i/FPS;for(let s=0;s<SUB;s++){const tt=t+s/(FPS*SUB);B.forEach(o=>{if(!o.b&&tt>=o.q.t){o.b=Bodies.rectangle(o.q.x,o.q.y,o.q.w,o.q.h,{chamfer:{radius:Math.min(o.q.w,o.q.h)*(o.q.cr||.42)},restitution:o.q.re||.28,friction:.5,density:.0012,angle:o.q.a||0});Body.setVelocity(o.b,{x:o.q.vx||0,y:o.q.vy||6});Body.setAngularVelocity(o.b,o.q.va||0);Composite.add(e.world,o.b)}});
   if(opz.boom&&!scoppiato&&tt>=opz.boom){scoppiato=true;Composite.remove(e.world,W);const R=rnd(5);B.forEach(o=>{if(!o.b)return;const dx=o.b.position.x-540,dy=o.b.position.y-1000,d=Math.hypot(dx,dy)||1;o.b.collisionFilter={group:-1,category:2,mask:0};Body.setVelocity(o.b,{x:dx/d*(15+R()*14)+(R()-.5)*8,y:dy/d*13-12-R()*12});Body.setAngularVelocity(o.b,(R()-.5)*.24)})}
   Engine.update(e,1000/(FPS*SUB))}
  B.forEach(o=>{o.f.push(o.b?[Math.round(o.b.position.x*10)/10,Math.round(o.b.position.y*10)/10,Math.round(o.b.angle*1000)/1000]:0)})}
 return B.map(o=>Object.assign({},o.q,{f:o.f}))}
const R=rnd(D.seme||11);const lar=(s,fs)=>Math.max(...s.split('\n').map(r=>r.length))*fs*.545+fs*1.25,alt=(s,fs)=>s.split('\n').length*fs*1.05+fs*1.05;
// messaggi parlati + pioggia
const P=[];D.chat.forEach(c=>{const fs_=c.fs||76;P.push({t:c.cade||c.t,s:c.s,c:c.chi,fs:fs_,w:lar(c.s,fs_),h:alt(c.s,fs_)+(c.nome?fs_*.42:0),x:c.x,y:c.y||-160,a:c.a||0,va:c.va||0,vy:c.vy===undefined?14:c.vy,n:c.nome||'',primo:c.primo||0,t0:c.t})});
const pio=D.pioggia,n=pio.n;for(let i=0;i<n;i++){const s=pio.frasi[Math.floor(R()*pio.frasi.length)],fs_=46+Math.floor(R()*42),chi=['dario','ilaria','marta'][Math.floor(R()*3)];P.push({t:pio.da+Math.pow(i/n,.72)*(pio.a-pio.da),s,c:chi,fs:fs_,w:lar(s,fs_),h:alt(s,fs_),x:140+R()*800,y:-150-R()*140,a:(R()-.5)*.8,va:(R()-.5)*.08,vy:16+R()*10})}
P.sort((a,b)=>a.t-b.t);
const pila=giro(P,0,D.boom+1.4,[[540,D.pavimento+100,2400,200],[-110,400,200,4400],[1190,400,200,4400]],{boom:D.boom,g:2.0});
const RG=[];for(let i=0;i<D.regali.n;i++){const w=110+R()*120,h=100+R()*110;RG.push({t:D.regali.da+i*.13,w,h,x:250+R()*580,y:120-R()*120,a:(R()-.5)*.9,va:(R()-.5)*.1,vy:8,cr:.08,re:.22,k:i})}
const Rb=D.regali.box,reg=giro(RG,D.regali.da-.1,D.regali.a,[[540,Rb.y1+60,2000,120],[Rb.x0-60,500,120,3000],[Rb.x1+60,500,120,3000]],{g:1.8});
fs.writeFileSync(__dirname+'/assets/fisica.js','window.FISICA='+JSON.stringify({pila,reg,r0:D.regali.da-.1})+';');console.log(pila.length,'messaggi',reg.length,'regali',fs.statSync(__dirname+'/assets/fisica.js').size);
