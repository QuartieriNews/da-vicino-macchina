// sim.cjs <cartella>: fisica (matter.js) della pila di messaggi e delle cose che cadono in ogni evento. Legge dati.json, scrive assets/fisica.js: posizioni fotogramma per fotogramma, sempre uguali a parita' di «seme».
const M=require('/home/claude/lab/tools/node_modules/matter-js'),fs=require('fs'),path=require('path');const {Engine,Bodies,Composite,Body}=M;const Q=path.resolve(process.argv[2]),D=JSON.parse(fs.readFileSync(Q+'/dati.json')),O=require(__dirname+'/oggetti.js').OGG;
const rnd=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const FPS=30,SUB=4;
function giro(items,T0,T1,muri,opz){const e=Engine.create({positionIterations:12,velocityIterations:10});e.gravity.y=opz.g||1.7;const W=muri.map(m=>Bodies.rectangle(m[0],m[1],m[2],m[3],{isStatic:true,friction:.8}));Composite.add(e.world,W);
 const B=items.map(q=>({q,b:null,f:[]})),N=Math.round((T1-T0)*FPS);let scoppiato=false;
 for(let i=0;i<=N;i++){const t=T0+i/FPS;for(let s=0;s<SUB;s++){const tt=t+s/(FPS*SUB);
   B.forEach(o=>{if(!o.b&&tt>=o.q.t){const c={restitution:o.q.re||.28,friction:.5,density:.0012,angle:o.q.a||0};o.b=o.q.tondo?Bodies.circle(o.q.x,o.q.y,o.q.w/2,c):Bodies.rectangle(o.q.x,o.q.y,o.q.w,o.q.h,Object.assign({chamfer:{radius:Math.min(o.q.w,o.q.h)*(o.q.cr||.42)}},c));Body.setVelocity(o.b,{x:0,y:o.q.vy||6});Body.setAngularVelocity(o.b,o.q.va||0);Composite.add(e.world,o.b)}});
   if(opz.boom&&!scoppiato&&tt>=opz.boom){scoppiato=true;Composite.remove(e.world,W);const R=rnd(5);B.forEach(o=>{if(!o.b)return;const dx=o.b.position.x-540,dy=o.b.position.y-1000,d=Math.hypot(dx,dy)||1;o.b.collisionFilter={group:-1,category:2,mask:0};Body.setVelocity(o.b,{x:dx/d*(15+R()*14)+(R()-.5)*8,y:dy/d*13-12-R()*12});Body.setAngularVelocity(o.b,(R()-.5)*.24)})}
   if(opz.salti&&s===0){const k=t-T0-2.4;if(k>=0&&Math.abs(k%1.45)<.5/FPS+1e-6){const r=rnd(Math.round(t*30)+7);B.forEach(o=>{if(o.b&&r()<.55){Body.setVelocity(o.b,{x:(r()-.5)*5,y:-7-r()*9});Body.setAngularVelocity(o.b,(r()-.5)*.22)}})}}
   Engine.update(e,1000/(FPS*SUB))}
  B.forEach(o=>o.f.push(o.b?[Math.round(o.b.position.x*10)/10,Math.round(o.b.position.y*10)/10,Math.round(o.b.angle*1000)/1000]:0))}
 return B.map(o=>Object.assign({},o.q,{f:o.f}))}
const R=rnd(D.seme||11),lar=(s,f)=>Math.max(...s.split('\n').map(r=>r.length))*f*.545+f*1.25,alt=(s,f)=>s.split('\n').length*f*1.05+f*1.05;
const P=D.chat.map(c=>({t:c.cade,s:c.s,c:c.chi,fs:c.fs,w:lar(c.s,c.fs),h:alt(c.s,c.fs)+(c.nome?c.fs*.42:0),x:c.x,y:c.y,a:c.a||0,va:c.va||0,vy:c.vy,n:c.nome||'',primo:c.primo||0,t0:c.t}));
const pio=D.pioggia,CH=['dario','ilaria','marta'];for(let i=0;i<pio.n;i++){const s=pio.frasi[Math.floor(R()*pio.frasi.length)],f=46+Math.floor(R()*42);P.push({t:pio.da+Math.pow(i/pio.n,.72)*(pio.a-pio.da),s,c:CH[Math.floor(R()*3)],fs:f,w:lar(s,f),h:alt(s,f),x:140+R()*800,y:-150-R()*140,a:(R()-.5)*.8,va:(R()-.5)*.08,vy:16+R()*10})}
P.sort((a,b)=>a.t-b.t);
const pila=giro(P,0,D.boom+1.4,[[540,D.pavimento+100,2400,200],[-110,400,200,4400],[1190,400,200,4400]],{boom:D.boom,g:2.0});
const ev=D.eventi.map((e,j)=>{const V=O.TIPI[e.tipo]||O.TIPI.festa,G=[],r=rnd(31+j*17+(D.seme||0));for(let i=0;i<e.n;i++){const n=V[i%V.length],f=O.F[n],s=e.scala||1,w=(f[0]+r()*(f[1]-f[0]))*s,h=f[4]?w:(f[2]+r()*(f[3]-f[2]))*s;G.push({o:n,t:e.da+i*.12,w,h,tondo:f[4]||0,x:250+r()*580,y:80-r()*120,a:(r()-.5)*.9,va:(r()-.5)*.1,vy:8,cr:.08,re:.22,k:Math.floor(r()*6)+i})}
 const b=e.box;return {t0:e.da-.1,c:giro(G,e.da-.1,e.a,[[540,b.y1+60,2000,120],[b.x0-60,500,120,3000],[b.x1+60,500,120,3000]],{g:1.8,salti:1})}});
fs.writeFileSync(Q+'/assets/fisica.js','window.FISICA='+JSON.stringify({pila,ev})+';');console.log(pila.length,'messaggi,',ev.map(e=>e.c.length).join('+'),'oggetti,',Math.round(fs.statSync(Q+'/assets/fisica.js').size/1024),'KB');
