// La nutria: testa e corpo dipinti pelo per pelo una volta sola, zampe e coda mosse a ogni fotogramma.
(function(){
var L=LAB,TAU=Math.PI*2,clamp=L.clamp,lerp=L.lerp;
function mk(w,h){var c=document.createElement('canvas');c.width=Math.ceil(w);c.height=Math.ceil(h);return c}
var PEL=['#24120d','#3a1f14','#54301c','#734527','#94602f','#b8833f','#dcab5c','#f3cf86'];
function smooth(x,P){x.moveTo(P[0][0],P[0][1]);for(var i=0;i<P.length;i++){var a=P[(i-1+P.length)%P.length],b=P[i],c=P[(i+1)%P.length],d=P[(i+2)%P.length];x.bezierCurveTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])}x.closePath()}
function pelo(x,path,box,n,seed,dir,luce,lung,sp){ // riempie una forma di peli: dir(x,y)->angolo, luce(x,y)->0..1
  var R=L.rng(seed);x.lineCap='round';for(var i=0;i<n;i++){var px=box[0]+R()*(box[2]-box[0]),py=box[1]+R()*(box[3]-box[1]);if(!x.isPointInPath(path,px*x.__s+x.__ox,py*x.__s+x.__oy))continue;
    var a=dir(px,py)+(R()-.5)*.42,l=lung*(.55+R()*.8),v=clamp(luce(px,py)+(R()-.5)*.26,0,.999);x.strokeStyle=PEL[Math.floor(v*PEL.length)];x.globalAlpha=.55+R()*.45;x.lineWidth=sp*(.5+R()*.9);x.beginPath();x.moveTo(px,py);x.quadraticCurveTo(px+Math.cos(a+.18)*l*.5,py+Math.sin(a+.18)*l*.5,px+Math.cos(a)*l,py+Math.sin(a)*l);x.stroke()}x.globalAlpha=1}
function tela(w,h,s,ox,oy){var c=mk(w*s,h*s),x=c.getContext('2d');x.setTransform(s,0,0,s,ox*s,oy*s);x.__s=s;x.__ox=ox*s;x.__oy=oy*s;return{c:c,x:x,w:w,h:h,ox:ox,oy:oy}}
// ---------- testa (disegno 1000 x 800, collo a sinistra, muso a destra) ----------
var TP=[[60,470],[70,330],[170,215],[330,150],[480,140],[640,172],[790,222],[885,262],[925,315],[930,375],[905,420],[868,440],[872,492],[838,545],[740,585],[590,640],[420,700],[230,735],[100,650]];
function testa(s,aperta){var T=tela(1160,900,s,60,60),x=T.x,p=new Path2D();smooth(p,TP);
  // orecchio dietro
  // incisivi inferiori e superiori
  function dente(X,Y,w,h,k){x.save();x.translate(X,Y);x.rotate(k);var g=x.createLinearGradient(-w/2,0,w/2,0);g.addColorStop(0,'#c9430a');g.addColorStop(.45,'#ff8a1f');g.addColorStop(1,'#e2590f');x.fillStyle=g;x.beginPath();x.moveTo(-w/2,-h*.2);x.quadraticCurveTo(-w*.62,h*.55,-w*.34,h);x.lineTo(w*.4,h*.93);x.quadraticCurveTo(w*.6,h*.4,w/2,-h*.2);x.closePath();x.fill();x.lineWidth=5;x.strokeStyle='#5a1c08';x.stroke();x.strokeStyle='#ffd08a';x.lineWidth=6;x.lineCap='round';x.beginPath();x.moveTo(-w*.05,h*.05);x.quadraticCurveTo(-w*.12,h*.4,-w*.02,h*.72);x.stroke();x.restore()}
  x.fillStyle='#3a1f14';x.fill(p);x.save();x.clip(p);
  pelo(x,p,[40,120,950,760],7200,3,function(a,b){return Math.PI+ (b-360)/900 + (a<500?.25*(b-400)/300:0)},function(a,b){var u=(b-150-(a>500?(a-500)*.12:0))/520;return clamp(.80-u*.95+(a>760?.06:0))},64,7);
  // muso chiaro
  var g=x.createRadialGradient(872,372,10,850,372,175);g.addColorStop(0,'rgba(246,230,200,.98)');g.addColorStop(.55,'rgba(232,205,165,.85)');g.addColorStop(1,'rgba(200,160,110,0)');x.fillStyle=g;x.beginPath();x.ellipse(850,380,180,150,0,0,TAU);x.fill();
  var R=L.rng(8);x.lineCap='round';for(var i=0;i<900;i++){var a=R()*TAU,r=Math.sqrt(R())*150,px=856+Math.cos(a)*r,py=380+Math.sin(a)*r*.85;x.strokeStyle=['#fff3da','#e6cda2','#cfae7e','#f6e4c1'][i%4];x.globalAlpha=.7*(1-r/170);x.lineWidth=2+R()*4;x.beginPath();x.moveTo(px,py);x.lineTo(px-26-R()*18,py+(py-370)*.12);x.stroke()}x.globalAlpha=1;
  // guancia in ombra e luce sul cranio
  g=x.createLinearGradient(0,500,0,760);g.addColorStop(0,'rgba(20,8,12,0)');g.addColorStop(1,'rgba(20,8,12,.34)');x.fillStyle=g;x.fillRect(0,400,1000,400);
  x.restore();
  // naso
  x.fillStyle='#3b1c1a';x.beginPath();x.ellipse(912,292,40,32,.35,0,TAU);x.fill();x.fillStyle='#170a0b';x.beginPath();x.ellipse(922,298,15,10,.7,0,TAU);x.fill();x.fillStyle='rgba(255,225,200,.65)';x.beginPath();x.ellipse(902,276,16,7,.35,0,TAU);x.fill();
  // bocca e denti
  x.strokeStyle='#1d0b0c';x.lineWidth=11;x.lineCap='round';x.beginPath();x.moveTo(914,392);x.quadraticCurveTo(850,436,742,424);x.stroke();
  dente(866,520,40,-86,-.05);dente(884,412,44,104,.10);dente(846,418,42,100,.13);
  x.fillStyle='#e9d3aa';x.beginPath();x.moveTo(934,372);x.quadraticCurveTo(930,428,872,430);x.quadraticCurveTo(822,432,800,416);x.quadraticCurveTo(870,404,934,372);x.fill();
  // occhio
  x.fillStyle='#e9b86a';x.beginPath();x.ellipse(604,262,46,38,.1,0,TAU);x.fill();x.fillStyle='#1a0a0a';x.beginPath();x.ellipse(608,264,38,33,.1,0,TAU);x.fill();x.fillStyle='#5a2a16';x.beginPath();x.ellipse(612,272,24,18,.1,0,TAU);x.fill();x.fillStyle='#0b0405';x.beginPath();x.ellipse(612,266,18,18,0,0,TAU);x.fill();x.fillStyle='#fff8e6';x.beginPath();x.arc(596,250,10,0,TAU);x.fill();x.beginPath();x.arc(622,280,4.5,0,TAU);x.fill();
  // orecchio
  x.save();x.translate(318,178);x.rotate(-.35);x.fillStyle='#4a2818';x.beginPath();x.ellipse(0,0,64,58,0,0,TAU);x.fill();x.fillStyle='#9a5a3a';x.beginPath();x.ellipse(8,6,40,36,0,0,TAU);x.fill();x.fillStyle='#2a120c';x.beginPath();x.ellipse(14,14,24,22,0,0,TAU);x.fill();x.lineCap='round';R=L.rng(4);for(i=0;i<70;i++){var a=Math.PI*.8+R()*2.6;x.strokeStyle=PEL[2+i%4];x.lineWidth=4;x.beginPath();x.moveTo(Math.cos(a)*52,Math.sin(a)*48);x.lineTo(Math.cos(a+.35)*(58+R()*8),Math.sin(a+.35)*(54+R()*8));x.stroke()}x.restore();
  return T}
// ---------- corpo (disegno 1000 x 700) ----------
var CP=[[880,330],[790,235],[650,180],[470,150],[300,175],[160,265],[85,400],[110,520],[230,590],[420,618],[620,612],[780,570],[880,480]];
function corpo(s){var T=tela(1040,760,s,20,60),x=T.x,p=new Path2D();smooth(p,CP);x.fillStyle='#2f1810';x.fill(p);
  pelo(x,p,[70,140,900,630],7600,21,function(a,b){return Math.PI-.15+(b-380)/420*.5+(a<300?(300-a)/300*(b<380?-.75:.35)*-1:0)},function(a,b){var u=(b-150-Math.pow((a-480)/420,2)*90)/430;return clamp(.84-u*1.02)},78,8.5);
  x.save();x.clip(p);var g=x.createLinearGradient(0,380,0,640);g.addColorStop(0,'rgba(20,8,14,0)');g.addColorStop(1,'rgba(20,8,14,.66)');x.fillStyle=g;x.fillRect(0,360,1000,300);x.restore();return T}
function collo(s){var T=tela(520,520,s,260,260),x=T.x,R=L.rng(17);x.lineCap='round';for(var i=0;i<2600;i++){var r=Math.sqrt(R())*200,a=R()*TAU,X=Math.cos(a)*r*.75,Y=Math.sin(a)*r;if(R()<Math.pow(r/200,2)*.8)continue;var v=clamp(.70-(Y+170)/420+(R()-.5)*.28,0,.999),d=Math.PI+(R()-.5)*.5+Y/900;x.strokeStyle=PEL[Math.floor(v*PEL.length)];x.globalAlpha=(.4+R()*.5)*(1-Math.pow(r/205,3));x.lineWidth=3+R()*4;x.beginPath();x.moveTo(X,Y);x.lineTo(X+Math.cos(d)*44,Y+Math.sin(d)*44);x.stroke()}x.globalAlpha=1;return T}
var CI=collo(1),CL=collo(.34);
var HI=testa(1.05),HL=testa(.34),BI=corpo(1.0),BL=corpo(.34);
function put(g,T){g.drawImage(T.c,-T.ox,-T.oy,T.w,T.h)}
function baffi(g,t,ph,w,a){g.lineCap='round';for(var i=0;i<16;i++){var k=i/15,u=i%2;var an=lerp(-1.05,1.75,k)+Math.sin(t*9+ph+i*1.7)*.035+Math.PI*(u?0:.0),l=(210+((i*53)%90))*(1-.25*Math.abs(k-.45));var x0=842-((i*37)%70),y0=345+((i*29)%52);var dx=Math.cos(an+ (k>.62?1.1:0)),dy=Math.sin(an+(k>.62?1.1:0));g.strokeStyle=i%3?'rgba(255,250,236,'+a+')':'rgba(60,30,24,'+a*.8+')';g.lineWidth=w*(i%3?1:.8);g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(x0+dx*l*.6,y0+dy*l*.6-26,x0+dx*l,y0+dy*l+18);g.stroke()}}
function zampa(g,x,y,a,l,post){g.save();g.translate(x,y);g.rotate(a);g.lineCap='round';g.strokeStyle='#3a1f14';g.lineWidth=post?86:56;g.beginPath();g.moveTo(0,-20);g.lineTo(post?-10:0,l*.55);g.stroke();g.strokeStyle='#6d3f27';g.lineWidth=post?34:24;g.beginPath();g.moveTo(post?-10:0,l*.5);g.lineTo(0,l);g.stroke();
  g.translate(0,l);g.fillStyle=post?'#c67a48':'#a8643c';if(post){g.beginPath();g.moveTo(-24,-14);g.lineTo(26,-16);g.lineTo(118,8);g.lineTo(112,24);g.lineTo(86,22);g.lineTo(96,40);g.lineTo(60,30);g.lineTo(52,46);g.lineTo(-10,26);g.closePath();g.fill();g.strokeStyle='#7a4226';g.lineWidth=5;[[118,12],[100,34],[56,42]].forEach(function(q){g.beginPath();g.moveTo(0,4);g.lineTo(q[0],q[1]);g.stroke()})}else{g.beginPath();g.ellipse(16,8,34,16,.1,0,TAU);g.fill();g.strokeStyle='#4a2418';g.lineWidth=5;[30,42,50].forEach(function(q,i){g.beginPath();g.moveTo(q-6,4+i*4);g.lineTo(q+8,8+i*5);g.stroke()})}g.restore()}
function coda(g,t,ph,amp,su){var P=[],n=18;for(var i=0;i<=n;i++){var u=i/n;P.push([118-u*560,470+su*u*u*150+Math.sin(t*5+ph-u*4.2)*amp*u])}
  g.lineCap='round';g.lineJoin='round';[['#2c140f',1.0],['#8a5238',.72],['#c98a5c',.22]].forEach(function(q,k){for(var i=0;i<n;i++){var u=i/n;g.strokeStyle=q[0];g.lineWidth=(62*(1-u)+13)*q[1];g.beginPath();g.moveTo(P[i][0],P[i][1]-(k===2?10*(1-u):0));g.lineTo(P[i+1][0],P[i+1][1]-(k===2?10*(1-u):0));g.stroke()}});
  g.strokeStyle='rgba(44,20,15,.55)';g.lineWidth=4;for(i=1;i<n;i++){var u=i/n,w=(58*(1-u)+12)*.36,dx=P[i+1][0]-P[i-1][0],dy=P[i+1][1]-P[i-1][1],l=Math.hypot(dx,dy);g.beginPath();g.moveTo(P[i][0]-dy/l*w,P[i][1]+dx/l*w);g.lineTo(P[i][0]+dy/l*w,P[i][1]-dx/l*w);g.stroke()}}
// nutria(g, {x,y,s,rot,flip,t,ph,posa:'nuota'|'corre'|'ferma',fine,capo}) : x,y = centro del corpo; s=1 -> circa 620 unita' dal naso alla groppa
function nutria(g,o){var t=o.t||0,ph=o.ph||0,s=(o.s||1)*.46,B=o.fine?BI:BL,H=o.fine?HI:HL;g.save();g.translate(o.x,o.y);if(o.rot)g.rotate(o.rot*(o.flip?-1:1));g.scale(o.flip?-s:s,s);g.translate(-520,-390);
  var v=o.posa==='corre'?14:o.posa==='nuota'?7:0,A=o.posa==='ferma'?0:1,bob=o.posa==='corre'?Math.abs(Math.sin(t*v*.5+ph))*-26:0;g.translate(0,bob);
  coda(g,t,ph,o.posa==='nuota'?44:20,o.su===undefined?(o.posa==='nuota'?.25:.9):o.su);
  var nq=o.posa==='nuota';
  zampa(g,300,520,(nq?.75:0)+A*Math.sin(t*v+ph+2.4)*.6,nq?150:150,true);zampa(g,740,520,(nq?.5:0)+A*Math.sin(t*v+ph+.6)*.55,125,false);
  put(g,B);
  zampa(g,235,530,(nq?.75:0)+A*Math.sin(t*v+ph)*.65,150,true);zampa(g,690,540,(nq?.5:0)+A*Math.sin(t*v+ph+3.4)*.55,125,false);
  g.save();g.translate(800,395);g.rotate((o.capo||0)+A*Math.sin(t*v*.5+ph)*.03);g.scale(.52,.52);g.translate(-150,-450);put(g,H);baffi(g,t,ph,o.fine?5.5:8,o.fine?.92:.7);g.restore();
  g.save();g.translate(786,408);put(g,o.fine?CI:CL);g.restore();
  g.restore()}
function soloTesta(g,o){g.save();g.translate(o.x,o.y);g.rotate(o.rot||0);var s=(o.s||1)*.24;g.scale(o.flip?-s:s,s);g.translate(-500,-400);put(g,o.fine?HI:HL);baffi(g,o.t||0,o.ph||0,o.fine?5.5:9,.8);g.restore()}
window.NUTRIA={nutria:nutria,testa:soloTesta,PEL:PEL,smooth:smooth,pelo:pelo,tela:tela,put:put,BI:BI};
})();
