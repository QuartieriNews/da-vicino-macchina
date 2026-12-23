(function(){
/* attrezzi comuni dei reel di Pietralata (in testa a ogni scena.js) */
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,TAU=Math.PI*2,PI=Math.PI,g,B={};
var CR='#fbf1da',INK='#2a1a2c',GI='#f3b73b',RO='#d42a1e',BO='#fdf6e6',BL='#24365e',VE='#2f6b3a',PT='#a1462f';
function W(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0]===w&&n--===0)return PAROLE[i][1];throw new Error('W '+w)}
function T(f){g.save();f();g.restore()}
function box(x,y,w,h,c,b,r){b=b===undefined?8:b;if(b){g.fillStyle=BO;g.beginPath();g.roundRect(x-b,y-b,w+2*b,h+2*b,(r||0)+b*.6);g.fill()}g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r||0);g.fill()}
function sag(p,c,w){g.lineJoin='round';g.strokeStyle=BO;g.lineWidth=w===undefined?16:w;if(w!==0)g.stroke(p);g.fillStyle=c;g.fill(p)}
function circ(x,y,r,c,b){if(b!==0){g.fillStyle=BO;g.beginPath();g.arc(x,y,r+(b===undefined?8:b),0,TAU);g.fill()}g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
function lin(pts,c,w,cap){g.strokeStyle=c;g.lineWidth=w;g.lineCap=cap||'round';g.lineJoin='round';g.beginPath();pts.forEach(function(q,i){g[i?'lineTo':'moveTo'](q[0],q[1])});g.stroke()}
function vgr(y0,y1,cols){var q=g.createLinearGradient(0,y0,0,y1);cols.forEach(function(c,i){q.addColorStop(i/(cols.length-1),c)});return q}
function sfondo(cols,y0,y1){g.fillStyle=vgr(y0||0,y1||1150,cols);g.fillRect(-2400,-1600,7600,5600)}
function txt(s,x,y,z,c,o){o=o||{};g.font=(o.it?'italic ':'')+(o.f==='Osw'?'700 ':'')+z+'px '+(o.f||'Abr');g.textAlign=o.al||'center';g.textBaseline='alphabetic';g.fillStyle=c;if(o.ls)g.letterSpacing=o.ls+'px';if(o.max){var w=g.measureText(s).width;if(w>o.max){g.save();g.translate(x,y);g.scale(o.max/w,1);g.fillText(s,0,0);g.restore();g.letterSpacing='0px';return}}g.fillText(s,x,y);g.letterSpacing='0px'}
// sprite disegnato con gli stessi attrezzi
function spr(w,h,f,o){return C.sprite(w,h,function(x){var G=g,K=C.K.g;g=x;C.K.g=x;f(x);g=G;C.K.g=K},o)}
function iride(cx,cy,r,f){if(r>=1450){f();return}if(r<=0)return;g.save();g.fillStyle=BO;g.beginPath();g.arc(cx,cy,r+16,0,TAU);g.fill();g.beginPath();g.arc(cx,cy,r,0,TAU);g.clip();f();g.restore()}
function zo(cx,cy,z,f,r){g.save();g.translate(540,860);g.scale(z,z);if(r)g.rotate(r);g.translate(-cx,-cy);f();g.restore()}
// scritta su carta strappata, visibile da a a b
function scr(t,s,a,b,x,y,z,o){C.strip(s,x,y,z,Object.assign({a:seg(t,a-.08,a+.14)*(1-seg(t,b-.16,b-.02))},o||{}))}
function trema(t,t0,d,k){var p=seg(t,t0,t0+d);if(p<=0||p>=1)return[0,0];return[Math.sin(t*97)*k*(1-p),Math.cos(t*83)*k*(1-p)]}
// cancellatura a zig-zag: punti, avanzamento 0..1 -> parte percorsa; ultimo punto = dove sta la gomma
function zig(x0,y0,x1,y1,n){var p=[];for(var i=0;i<=n;i++)p.push([i%2?x1:x0,lerp(y0,y1,i/n)]);return p}
function parte(pts,p){var n=pts.length-1,m=clamp(p)*n,o=[pts[0]];for(var i=1;i<=n;i++){var z=clamp(m-(i-1));if(z<=0)break;o.push([lerp(pts[i-1][0],pts[i][0],z),lerp(pts[i-1][1],pts[i][1],z)])}return o}
var TMP={};function strato(k,w,h){var c=TMP[k]||(TMP[k]=C.mk(w,h)),x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.clearRect(0,0,w,h);return c}
function gratta(c,pts,lw,al){var x=c.getContext('2d');x.save();x.globalCompositeOperation='destination-out';x.globalAlpha=al===undefined?1:al;x.lineWidth=lw;x.lineCap='round';x.lineJoin='round';x.beginPath();pts.forEach(function(q,i){x[i?'lineTo':'moveTo'](q[0],q[1])});x.stroke();x.restore()}
function occhi(x,y,d,r,o){o=o||{};var bl=o.chiusi?.08:((o.t||0)+(o.f||0))%3.1>2.96?.1:1;[-1,1].forEach(function(z){g.save();g.translate(x+z*d,y);g.scale(1,bl);g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=r*.2;g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.stroke();g.fillStyle=INK;g.beginPath();g.arc((o.sx||0)*r*.42,(o.sy||0)*r*.42,r*.46,0,TAU);g.fill();g.fillStyle='#fff';g.beginPath();g.arc((o.sx||0)*r*.42+r*.15,(o.sy||0)*r*.42-r*.16,r*.14,0,TAU);g.fill();g.restore();if(o.sop){g.strokeStyle=INK;g.lineWidth=r*.30;g.lineCap='round';g.beginPath();g.moveTo(x+z*(d+r*.95),y-r*(o.sop<0?1.75:1.35));g.lineTo(x+z*(d-r*.75),y-r*(o.sop<0?1.05:1.75));g.stroke()}})}
function targa(a,b,o){o=o||{};return spr(760,330,function(x){C.ritaglia(x,[[P('M14 14 L746 14 L746 316 L14 316 Z'),'#f4f1ea']],18);x.strokeStyle=INK;x.lineWidth=8;x.strokeRect(40,40,680,250);txt('S·P·Q·R',387,100,40,INK,{f:'Osw',ls:14});if(!o.vuota){txt(a,380,182,76,INK,{max:620});txt(b,380,272,100,INK,{max:620})}x.fillStyle='#8a7f78';[[58,58],[702,58],[58,272],[702,272]].forEach(function(q){x.beginPath();x.arc(q[0],q[1],8,0,TAU);x.fill()})},{s:1})}
function moneta(x,y,r,o){o=o||{};T(function(){g.translate(x,y);g.scale(o.gira===undefined?1:Math.max(.05,Math.abs(o.gira)),1);circ(0,0,r,'#e0a02c',r*.05+4);g.fillStyle='#f6cb58';g.beginPath();g.arc(0,0,r*.86,0,TAU);g.fill();g.strokeStyle='#c98a1e';g.lineWidth=r*.05;g.beginPath();g.arc(0,0,r*.74,0,TAU);g.stroke();if(o.dentro)o.dentro(r);else{g.fillStyle='#b87a18';g.beginPath();g.ellipse(0,-r*.12,r*.13,r*.42,0,0,TAU);g.fill();[-1,1].forEach(function(z){g.beginPath();g.ellipse(z*r*.27,-r*.02,r*.10,r*.30,z*.7,0,TAU);g.fill()});g.fillRect(-r*.34,r*.14,r*.68,r*.09);g.beginPath();g.ellipse(0,r*.36,r*.07,r*.18,0,0,TAU);g.fill()}g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.ellipse(-r*.38,-r*.5,r*.24,r*.08,-.7,0,TAU);g.fill()})}
function vetroRiflesso(){}
function baracca(x,y,s,i){T(function(){g.translate(x,y);g.scale(s,s);box(-74,-110,148,112,['#9a6a48','#7f8a94','#a8583a','#8a7a5a','#6b7a8a'][i%5],8);for(var k=0;k<6;k++){g.fillStyle='rgba(20,8,20,.16)';g.fillRect(-72+k*25,-108,5,108)}sag(P('M-92 -106 L-60 -146 L96 -130 L88 -98 Z'),['#6b7a8a','#a84a34','#5a6b74','#8a4a3a','#7a8a94'][i%5],9);box(-20,-70,40,72,'#2a1a22',5);if(i%2)box(36,-76,28,28,GI,5);else box(-62,-76,28,28,'#2a1a22',5);circ(-58,-142,9,'#4a4a54',4);box(56,-168,14,40,'#4a4a54',5)})}
function baffi(c){return function(x){x.fillStyle=c;x.beginPath();x.moveTo(221,226);x.bezierCurveTo(200,214,176,226,172,240);x.bezierCurveTo(190,246,210,244,221,236);x.bezierCurveTo(232,244,252,246,270,240);x.bezierCurveTo(266,226,242,214,221,226);x.fill()}}
function goccia(x,y,r,c,a){T(function(){g.translate(x,y);g.rotate(a||0);sag(P('M0 '+(-r*1.7)+' C'+r*.9+' '+(-r*.5)+' '+r+' '+r*.3+' 0 '+r+' C'+(-r)+' '+r*.3+' '+(-r*.9)+' '+(-r*.5)+' 0 '+(-r*1.7)+' Z'),c||'#5fb0d6',5)})}
function secchio(x,y,s,r,pieno){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.strokeStyle=INK;g.lineWidth=7;g.beginPath();g.arc(0,-60,52,PI*1.05,PI*1.95);g.stroke();sag(P('M-56 -62 L56 -62 L42 50 L-42 50 Z'),'#8f9bab',12);g.fillStyle=pieno?'#5fb0d6':'#4a5262';g.beginPath();g.ellipse(0,-62,54,13,0,0,TAU);g.fill();g.fillStyle='rgba(255,255,255,.3)';g.fillRect(-36,-40,12,78)})}
function pioggia(t,n,a,x0,x1,y0,y1,c){g.strokeStyle=c||'rgba(200,225,245,.55)';g.lineWidth=5;g.lineCap='round';var R=L.rng(8);g.globalAlpha*=a;for(var i=0;i<n;i++){var x=lerp(x0,x1,R()),v=((t*(1.5+R()*.7)+R())%1),y=lerp(y0,y1,v);g.beginPath();g.moveTo(x-v*50,y);g.lineTo(x-v*50-9,y+44);g.stroke()}g.globalAlpha=1}
/* libro pop-up: fondo a pagina aperta con il testo che si vede sotto la scena */
function libroBase(tav){C.pagine(1330,{tavolo:tav||'#5b2a2f'})}
function terreno(k,x0,x1,y,h,col,f,o){C.inpiedi(Math.min(k,1),1330,function(){C.striscia(x0,x1,y,h,col,f,o)})}
/* attrezzi dei libri pop-up di Pietralata: camera, pagine che si voltano, copertina e domanda finale */
function K1(a,t){return typeof a==='number'?a:key(a,t)}
function cam(t,o,f){var z=K1(o.z||1,t),x=K1(o.x||540,t),y=K1(o.y||960,t);g.save();g.translate(540,960);g.scale(z,z);if(o.r)g.rotate(K1(o.r,t));g.translate(-x,-y);f(x,y,z);g.restore()}
// k con ritardo: elemento che si alza a t0 e scende a t1
function su(t,t0,t1,d,e){return C.apertura(t,t0,t1===undefined?999:t1,d||.5,e||.24)}
// PG=[[inizio, scena(t,k,a,b)],...]; T4 = copertina
function libro(t,PG,T4,fine,tav){tav=tav||'#5b2a2f';g.fillStyle=tav;g.fillRect(0,0,1080,1920);if(t<T4+.1)C.pagine(1330,{tavolo:tav});
 PG.forEach(function(p,i){var a=p[0],b=PG[i+1]?PG[i+1][0]:T4;if(t>=a&&t<b+.25){g.save();p[1](t,C.apertura(t,i?a+.22:-1,b+.2),a,b);g.restore()}if(PG[i+1])C.volta(t,b+.02)});
 if(t>=T4-.24){var u=seg(t,T4-.24,T4+.24);if(t>=T4)fine(t);if(u<1){var x=lerp(-1500,1500,E.io(u));g.fillStyle='rgba(28,10,30,.35)';g.fillRect(x-160,0,1420,1920);g.fillStyle=C.BO;g.fillRect(x-140,0,1380,1920);g.fillStyle=C.GI;g.fillRect(x-122,0,1344,1920)}}}
// copertina che poi vola via a T5
function cop(t,T4,T5,o){var via=E.io(seg(t,T5-.1,T5+.5));if(via<1)T(function(){g.translate(-via*1200,via*60);g.rotate(-via*.3);C.copertina(t,T4+.05,o)})}
// domanda finale: righe [testo, istante, sfondo, colore]
function domanda(t,R,tS,y,z){z=z||104;y=y||440;R.forEach(function(r,i){C.strip(r[0],540,y+i*z*1.13,r[3]||z,{a:seg(t,r[1]-.1,r[1]+.15),r:[-.02,.02,-.015,.012][i%4],bg:r[2]||[CR,GI,RO,CR][i%4],c:(r[2]||[CR,GI,RO,CR][i%4])===RO?'#fff6dc':INK})});C.strip('Scrivilo nei commenti',540,y+R.length*z*1.13+8,70,{a:seg(t,tS,tS+.25),bg:INK,c:'#fff6dc',r:.01})}
function cielo(k,c1,c2,cx,cy,t,n){C.fondale(k,c1,c2,cx||540,cy||760,(t||0)*.03,n)}
function sole(x,y,r,c){g.fillStyle=c||'#fff3c8';g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
function fiocchi(t,n,y0,y1,f,s){var R=L.rng(s||5);for(var i=0;i<n;i++){var x=R()*1500-200,v=(t*(.25+R()*.3)+R())%1;T(function(){g.translate(x+Math.sin(t*2+i)*30,lerp(y0,y1,v));g.rotate(t*2+i);f(i)})}}
function coriandoli(t,t0,x,y,n,o){o=o||{};var u=t-t0;if(u<0||u>(o.d||1.8))return;var R=L.rng(o.s||9);for(var i=0;i<n;i++){var a=-PI*(.08+.84*R()),v=700+R()*900,px=x+Math.cos(a)*v*u*(1-u*.22),py=y+Math.sin(a)*v*u+980*u*u;T(function(){g.globalAlpha*=1-seg(u,(o.d||1.8)-.4,o.d||1.8);g.translate(px,py);g.rotate(u*8+i);g.fillStyle=[RO,GI,'#24618f','#2f8a5a','#fff6dc'][i%5];g.fillRect(-11,-7*Math.abs(Math.cos(u*9+i))-2,22,14*Math.abs(Math.cos(u*9+i))+4)})}}
function schizzi(t,t0,x,y,n,o){o=o||{};var u=t-t0;if(u<0||u>.9)return;var R=L.rng(o.s||4);for(var i=0;i<n;i++){var a=-PI*(.02+.96*R()),v=280+R()*620,px=x+Math.cos(a)*v*u,py=y+Math.sin(a)*v*u+1300*u*u;goccia(px,py,(8+R()*16)*(1-u*.7),i%3?'#5fb0d6':'#a9dcee',Math.atan2(Math.sin(a)*v+2600*u,Math.cos(a)*v)-PI/2+PI)}}
function foglio(x,y,w,h,r,righe,o){o=o||{};T(function(){g.translate(x,y);g.rotate(r||0);if(o.k)g.scale(o.k,o.k);g.fillStyle='rgba(28,10,30,.28)';g.fillRect(-w/2+7,-h/2+11,w,h);box(-w/2,-h/2,w,h,o.c||'#fffaf0',6);if(righe)righe(w,h)})}
function acqua(x0,x1,y,h,t,o){o=o||{};[['#4fa3b8',0,120,26],['#3b8ca6',46,150,-34],['#2d7690',100,180,42]].forEach(function(q,i){C.striscia(x0,x1,y+q[1]*(o.k||1),h,(o.c||[])[i]||q[0],C.festone(q[2],13+i*3,t*q[3]),{st:14,om:.18,bordo:8})})}
function chiave(x,y,s,r){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.lineJoin='round';var p=P('M-8 0 L8 0 L8 150 L44 150 L44 176 L8 176 L8 190 L52 190 L52 216 L-8 216 Z');g.strokeStyle=BO;g.lineWidth=18;g.stroke(p);g.beginPath();g.arc(0,-44,48,0,TAU);g.stroke();g.lineWidth=40;g.stroke();g.fillStyle='#f0b32e';g.fill(p);g.strokeStyle='#f0b32e';g.lineWidth=22;g.stroke();g.strokeStyle='rgba(120,70,10,.35)';g.lineWidth=5;g.beginPath();g.arc(0,-44,36,0,TAU);g.stroke()})}
function valigia(x,y,s,r,c){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.strokeStyle=INK;g.lineWidth=10;g.beginPath();g.arc(0,-92,22,PI,0);g.stroke();box(-72,-92,144,92,c||'#8a4a2f',8,10);g.fillStyle='rgba(255,240,200,.55)';g.fillRect(-46,-92,12,92);g.fillRect(34,-92,12,92)})}
var DUR=40.2;
/* Scritto qui · Ina casa (Una vita violenta) */
var tTor=W('Torquato,'),tTom=W('Tommaso,'),tChi=W('chiede'),tAnn=W('anni.'),tMa=W('Ma'),tBar=W('baracca,'),tFiu=W('fiume.'),tPoi=W('Poi,'),tTib=W('Tiburtina,'),tFor=W('Forte,'),tSpu=W('spuntano'),tPal=W('palazzi'),tIna=W("dell'INA"),tLa=W('La'),tAli=W('Alice'),tPae=W('Paese'),tMer=W('Meraviglie.'),tUn=W('Un'),tNot=W('notizia:'),tApp=W('appartamento'),tLui=W('lui!'),tE=W('E'),tBut=W('butta'),tSec=W('secchio'),tAcq=W("d'acqua:"),tLi=W('lì'),tMai=W('mai'),tQue=W('Questa'),tVio=W('violenta,'),tPie=W('Pier'),tTu=W('E',1),tRic=W('ricordi'),tGio=W('giorno'),tTra=W('trasloco?');
var P2=tPoi-.18,P3=tLa-.16,P4=tUn-.18,P5=tE-.16,T6=tQue-.16,T7=tTu-.05;
function prepara(){g=C.K.g;
 function tq(o){return C.persona(Object.assign({tipo:'giacca',c1:'#7a5a3e',c2:'#3d3a48',c3:'#f0e2c2',crav:0,hair:'corti',cap:'#8b8078',hat:'coppola',hatc:'#5b6b52',hatc2:'#434f3c',pelle:1,extra:baffi('#8b8078')},o))}
 B.tq=tq({});B.tqG=tq({occhi:'gioia'});B.tqO=tq({occhi:'aperti'});
 B.tom=C.persona({tipo:'canotta',c1:'#f4efe2',c2:'#4a6b8a',hair:'ricci',cap:'#2a1712',pelle:1});B.tomG=C.persona({tipo:'canotta',c1:'#f4efe2',c2:'#4a6b8a',hair:'ricci',cap:'#2a1712',pelle:1,occhi:'gioia',bocca:'ride'});
 B.ge=[['gonna','#c2313a','#f3b73b','lunghi','#2a1712'],['giacca','#24618f','#2f2a34','corti','#5a3a20'],['gonna','#2f8a5a','#fff3da','velo','#7a2f5c'],['canotta','#fffaf0','#5b6b78','corti','#3a241c']].map(function(q,i){return C.persona({tipo:q[0],c1:q[1],c2:q[2],c3:'#fffaf0',crav:i===1?'#d42a1e':0,hair:q[3],cap:q[4],pelle:i%4,occhi:'gioia',bocca:'ride'})});
 B.ina=[['#d98a5a','#7a3b2e',300,560,1],['#ecc479','#a83a2a',340,680,0],['#c9694a','#5a2f3b',300,620,1],['#8fb7a5','#3f5f5a',320,740,0],['#e9a86a','#a83a2a',300,520,1],['#d9785a','#5a2f3b',330,660,0]].map(function(q,i){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:3,piani:5,piatto:q[4],pers:i%2?'#2f6b5a':'#8a4a2f'})});
 B.nuv=C.nuvola();B.pin=C.pino();B.pio=C.pioppo();
 B.bus=spr(420,210,function(x){C.ritaglia(x,[[P('M14 178 L14 40 C14 22 24 14 42 14 L386 14 C402 14 408 24 408 40 L408 178 Z'),'#2f6b3a']],14);x.fillStyle='#f4ead4';x.fillRect(14,112,394,16);x.fillStyle='#bfe0e6';[32,106,180,254].forEach(function(X){x.beginPath();x.roundRect(X,34,62,62,7);x.fill()});x.beginPath();x.roundRect(328,34,68,80,7);x.fill();circ(96,180,26,INK,6);circ(320,180,26,INK,6);circ(96,180,10,'#cfc3b4',0);circ(320,180,10,'#cfc3b4',0)});
 // la baracca grande: assi, lamiera, stufa
 B.bar=spr(700,600,function(x){var i,R=L.rng(5);box(480,20,34,150,'#4a4a54',8);box(464,8,66,22,'#4a4a54',8);box(70,170,560,430,'#9a6a48',12);for(i=0;i<14;i++){x.fillStyle=['#a87552','#8c5d3e','#b5835e','#946446'][Math.floor(R()*4)];x.fillRect(72+i*40,172,37,428);x.fillStyle='rgba(30,12,20,.4)';x.beginPath();x.arc(90+i*40,196,3.4,0,TAU);x.arc(90+i*40,576,3.4,0,TAU);x.fill()}
  T(function(){x.translate(150,360);x.rotate(-.05);box(-60,-20,150,60,'#8f9bab',6);for(i=0;i<5;i++){x.fillStyle='rgba(20,20,40,.18)';x.fillRect(-54+i*30,-18,8,56)}});
  sag(P('M16 188 L96 92 L668 62 L690 170 Z'),'#7a8a94',14);x.strokeStyle='rgba(20,20,40,.22)';x.lineWidth=7;for(i=0;i<15;i++){x.beginPath();x.moveTo(110+i*38,92-i*2);x.lineTo(50+i*43,182-i*1.4);x.stroke()}circ(240,86,20,'#8a7f78',6);circ(560,64,24,'#a59a90',6);
  box(262,280,176,320,'#5a3322',10);for(i=0;i<4;i++){x.fillStyle='rgba(255,220,180,.10)';x.fillRect(270+i*42,286,34,314)}lin([[268,340],[432,300]],'#7a4a30',18);circ(412,450,9,'#e0b84a',4);
  box(490,300,104,104,'#2a1a30',10);x.fillStyle='#e8a03a';x.fillRect(494,304,96,96);lin([[542,300],[542,404]],BO,9);lin([[490,352],[594,352]],BO,9);x.fillStyle='#c2313a';x.beginPath();x.moveTo(490,300);x.lineTo(536,300);x.quadraticCurveTo(520,350,490,372);x.fill()},{m:40});
 // il carretto del trasloco
 B.car=spr(620,520,function(x){box(60,300,500,60,'#8a4a2f',10);lin([[560,330],[616,250]],'#6b3a24',16);
  T(function(){x.translate(170,300);x.rotate(-.04);box(-90,-190,300,92,'#f4efe2',9,30);for(var i=0;i<7;i++){x.fillStyle=i%2?'#7aa6c9':'#c96a5a';x.fillRect(-70+i*42,-190,14,92)}box(-80,-96,280,92,'#5a7a52',9,8);x.fillStyle='rgba(255,255,255,.2)';x.fillRect(-60,-60,240,8)});
  T(function(){x.translate(440,300);lin([[-40,0],[-40,-180]],'#b5651d',14);lin([[50,0],[50,-90]],'#b5651d',14);lin([[-46,-90],[56,-90]],'#d98a3a',18);lin([[-46,-180],[-46,-90]],'#d98a3a',18)});
  T(function(){x.translate(300,110);lin([[0,0],[0,-40]],INK,8);sag(P('M-34 -40 L34 -40 L52 6 L-52 6 Z'),GI,10)});
  [[170,410],[450,410]].forEach(function(q){circ(q[0],q[1],74,'#6b3a24',8);circ(q[0],q[1],54,'#c9a26b',0);for(var i=0;i<6;i++)lin([[q[0],q[1]],[q[0]+Math.cos(i*PI/3)*60,q[1]+Math.sin(i*PI/3)*60]],'#6b3a24',10);circ(q[0],q[1],14,'#6b3a24',0)})},{m:30});
 B.taz=spr(420,300,function(x){x.lineWidth=60;x.strokeStyle=BO;x.beginPath();x.arc(330,120,56,-1.6,1.7);x.stroke();x.lineWidth=36;x.strokeStyle='#e8679a';x.stroke();sag(P('M20 280 C90 306 290 306 360 280 C330 262 60 262 20 280 Z'),'#f7c3d8',14);sag(P('M40 40 C50 210 110 268 190 270 C270 268 330 210 340 40 Z'),'#fdf6e6',14);x.fillStyle='#e8679a';for(var i=0;i<6;i++){x.beginPath();x.arc(78+i*45,110+(i%2)*46,14,0,TAU);x.fill()}x.fillStyle='#8a4a2f';x.beginPath();x.ellipse(190,42,146,20,0,0,TAU);x.fill()});
 B.fun=spr(260,320,function(x){sag(P('M96 310 C104 230 100 180 92 140 L168 140 C160 190 156 230 164 310 Z'),'#f6e8c8',14);sag(P('M10 160 C10 50 80 14 130 14 C180 14 250 50 250 160 C200 186 60 186 10 160 Z'),'#d42a1e',14);x.fillStyle='#fff6dc';[[70,100,20],[130,56,22],[190,104,19],[126,128,14]].forEach(function(q){x.beginPath();x.arc(q[0],q[1],q[2],0,TAU);x.fill()})});
 B.ca=['♥','♠','♦'].map(function(s,i){return spr(180,260,function(x){box(8,8,164,244,'#fffaf0',8,16);x.fillStyle=i%2?INK:RO;x.textAlign='center';x.font='130px sans-serif';if(i===0){x.fill(P('M90 190 C20 130 40 80 72 84 C84 86 90 98 90 104 C90 98 96 86 108 84 C140 80 160 130 90 190 Z'))}else if(i===2){x.fill(P('M90 70 L140 130 L90 190 L40 130 Z'))}else{x.fill(P('M90 64 C150 120 150 164 112 160 C104 158 98 152 96 148 L104 190 L76 190 L84 148 C82 152 76 158 68 160 C30 164 30 120 90 64 Z'))}txt('7',34,58,44,i%2?INK:RO);txt('7',146,240,44,i%2?INK:RO)})});
 S.scatto(scena)}
function targh(t,s,x,y,z,t0,t1,o){C.strip(s,x,y,z,Object.assign({a:seg(t,t0-.08,t0+.16)*(1-seg(t,t1-.2,t1))},o||{}))}
function panni(x0,y0,x1,y1,t,n){lin([[x0,y0],[(x0+x1)/2,(y0+y1)/2+34],[x1,y1]],BO,5);for(var i=0;i<n;i++){var u=(i+.6)/n,x=lerp(x0,x1,u),y=lerp(y0,y1,u)+4*u*(1-u)*28;T(function(){g.translate(x,y);g.rotate(Math.sin(t*2+i)*.10);box(-30,0,60,i%2?72:90,['#fffaf0','#c2503a','#7aa6c9','#f3b73b'][i%4],6,4)})}}
/* 1 · la domanda di casa, poi la baracca sul fiume */
function s1(t,k){var st=Math.floor(clamp((t-tChi)/.42,0,4.99)),in4=t>tChi&&t<tMa-.05,cc=[['#8fcadb','#a0d5e3'],['#f0b45a','#f5c273'],['#c9804a','#d6935c'],['#9cb8d6','#adc6e0'],['#8fc9a0','#a2d5b0'],['#8fcadb','#a0d5e3']][in4?st+1:0]||['#8fcadb','#a0d5e3'];
 cam(t,{x:[[0,540],[tMa-.1,540],[tBar-.1,1980,'io'],[P2,2040,'sine']],y:[[0,960],[tMa-.1,960],[tBar,930,'io']],z:[[0,1.0],[tTom,1.04,'sine'],[tMa-.1,1.06,'sine'],[tBar,1.0,'io'],[P2,1.05,'sine']]},function(cx){
  T(function(){g.translate(cx-540,0);cielo(k,cc[0],cc[1],540,760,t);C.inpiedi(k,1330,function(){sole(860-(cx-540)*.05,620,100);[[160,560,.7],[880,480,.55]].forEach(function(n,i){C.put(B.nuv,n[0]-(cx-540)*.12+Math.sin(t*.5+i)*20,n[1],{k:n[2]})})})});
  C.inpiedi(k,1330,function(){C.striscia(-500,3200,1180,300,in4&&st===2?'#eef3f8':'#8fb27a',C.ondina(190,34,.4));for(var i=0;i<12;i++)C.put(i%3?B.pio:B.pin,-300+i*270,1215,{k:.42+(i%2)*.1})});
  C.inpiedi(k,1370,function(){for(var i=0;i<5;i++)baracca(-120+i*330,1380,1.15+.15*(i%2),i)});
  C.striscia(-600,3400,1372,900,in4&&st===2?'#f3f6fa':'#c99a6a',C.ondina(210,9,1));C.striscia(-600,3400,1530,900,in4&&st===2?'#e3eaf2':'#b07f55',C.ondina(180,11,2));
  // stagioni
  if(in4)fiocchi(t,26,300,1500,function(i){if(st===2)circ(0,0,10,'#fff',0);else if(st===1)sag(P('M0 -16 Q16 0 0 16 Q-16 0 0 -16'),i%2?'#d9622b':'#c93a2a',4);else if(st>=3)sag(P('M0 -12 Q12 0 0 12 Q-12 0 0 -12'),i%2?'#f5a9c4':'#fff',3)},7);
  // fogli della domanda che si ammucchiano
  var n=0;for(var i=0;i<11;i++){var ti=tChi-.12+i*.155,u=seg(t,ti,ti+.42);if(u<=0)continue;var q=E.o(u),x=lerp(740,900+(i%2)*14,q),y=lerp(1150,1690-i*14,q)-Math.sin(u*PI)*260;foglio(x,y,190,i<10?24+(1-q)*200:150,lerp(-.6,(i%3-1)*.04,q),i===10||u<1?function(w,h){if(h>60){txt('DOMANDA',0,-h/2+56,34,RO);txt('di casa',0,-h/2+92,34,INK,{f:'Fel',it:1})}}:null)}
  // Torquato e Tommaso
  var via=seg(t,tMa-.05,tBar-.05),px=lerp(540,1650,E.sine?E.sine(via):via),tt=t<tMa-.1;
  if(t<tMa+1.2)C.attore(B.tom,250,1700,540,{sy:su(t,tTom-.25,tMa+.1),b1:2.3+Math.sin(t*6)*.12,b2:.9,corta:true});
  // la baracca grande e il fiume
  C.inpiedi(k,1420,function(){C.put(B.bar,2060,1440,{k:1.02,sy:su(t,tBar-.45,undefined,.6)});if(t>tBar){var f=t-tBar;for(var i=0;i<4;i++){var u=((f*.5+i*.25)%1);circ(2210+u*70+Math.sin(u*6+i)*14,830-u*230,20+u*34,'rgba(253,246,230,'+(.75*(1-u))+')',0)}}var kp=seg(t,tBar+.1,tBar+.5);if(kp>0)T(function(){g.globalAlpha*=kp;panni(2350,1010,2640,980,t,4);lin([[2350,1430],[2350,1000]],'#6b3a24',14);lin([[2640,1430],[2640,970]],'#6b3a24',14)})});
  C.attore(t>tBar?B.tqO:t<tChi||t>tAnn?B.tq:B.tqO,px,1725,820,{passo:via>0&&via<1?t*9:0,b1:t>tBar?2.2:1.9,b2:t>=tChi-.2&&tt?-.55+Math.sin(t*20)*.12:t>tBar?-.35:1.2,r:t<2.5?Math.sin(t*2)*.02:0});
  var ka=E.o(seg(t,tFiu-.75,tFiu-.05));if(ka>0)acqua(1300,2900,lerp(2200,1650,ka),600,t);
 });
 // il sogno
 var qs=1-E.i(seg(t,tTor-.42,tTor-.12));if(qs>0)T(function(){g.translate(840,830+Math.sin(t*2)*8);g.scale(qs,qs);C.put(B.nuv,0,130,{k:1.5});C.put(B.ina[1],-6,60,{k:.33});[[-120,190,20],[-164,226,12]].forEach(function(q){circ(q[0],q[1],q[2],BO,0)})});
 var v=E.i(seg(t,tTor-.4,tTor));if(v<1)T(function(){g.translate(0,-v*900);C.strip('A Pietralata',470,424,104,{r:-.03});C.lettere("C'È ALICE?",540,610,190,[RO,BL,'#2f8a5a'],{max:900,st:1.04,t:t,balla:1})});
 targh(t,'Torquato',540,470,110,tTor,tTom+.55,{f:'Fel',it:1,r:-.02});targh(t,'il papà di Tommaso',540,590,78,W('padre'),tTom+.55,{bg:GI,r:.015});
 targh(t,'Una casa?',540,470,120,tChi,tMa-.05,{r:-.02,bg:CR});targh(t,'Da anni.',620,604,104,W('da')-.02,tMa-.05,{bg:RO,c:'#fff6dc',r:.02});
 targh(t,'La baracca',480,460,112,tBar,P2-.02,{r:-.025});targh(t,'vicino al fiume',580,585,84,W('vicino'),P2-.02,{bg:'#2d7690',c:'#fff6dc',r:.02});}
/* 2 · sulla Tiburtina spuntano i palazzi */
function s2(t,k){
 cam(t,{x:[[P2,540],[tFor+.1,620,'sine'],[tPal,1500,'io'],[P3,1580,'sine']],z:[[P2,1],[tFor,1.03,'sine'],[tPal,.92,'io'],[P3,.96,'sine']]},function(cx,cy,z){
  T(function(){g.translate(cx-540,0);cielo(k,'#f3c46a','#f7d183',540,840,t);C.inpiedi(k,1330,function(){sole(300-(cx-540)*.05,600,110,'#fff3c8');[[760,520,.7],[120,430,.5]].forEach(function(n,i){C.put(B.nuv,n[0]-(cx-540)*.1+Math.sin(t*.5+i)*20,n[1],{k:n[2]})})})});
  C.inpiedi(k,1330,function(){C.striscia(-700,3000,1150,400,'#a9b46a',C.ondina(210,40,1.1))});
  // il forte: collina, muro basso, portone
  C.inpiedi(k,1370,function(){T(function(){g.translate(420,1380);g.scale(1,su(t,tFor-1.0,undefined,.55));sag(P('M-420 0 C-360 -210 -200 -262 0 -262 C200 -262 380 -210 450 0 Z'),'#7f9a55',16);box(-250,-176,500,176,'#c08a5e',12);var R=L.rng(3);for(var j=0;j<6;j++)for(var i=0;i<10;i++){g.fillStyle=['#b57c50','#cc9a70','#a86f46'][Math.floor(R()*3)];g.fillRect(-248+i*50+(j%2)*20-(j%2&&i===9?20:0),-172+j*29,44,24)}sag(P('M-62 0 L-62 -84 C-62 -146 62 -146 62 -84 L62 0 Z'),'#4a2f3a',12);for(i=0;i<4;i++)box(-222+(i>1?250:0)+i*56,-120,16,52,'#4a2f3a',5)})});
  // i palazzi
  C.inpiedi(k,1400,function(){[[1130,0,tSpu-.05,1.0],[1880,2,tSpu+.3,1.05],[1400,1,tPal-.05,1.02],[2140,4,tIna-.1,1.05],[1650,3,tIna+.22,1.06],[2330,5,tIna+.5,1.0]].forEach(function(q,i){C.put(B.ina[q[1]],q[0],1400+(i%2)*10,{k:q[3],sy:su(t,q[2],undefined,.5),sk:Math.sin(t*9)*.02*(1-seg(t,q[2],q[2]+.9))})})});
  // la strada
  C.striscia(-900,3400,1405,900,'#c9a06a',C.ondina(300,5,1));g.fillStyle='#5b5664';g.fillRect(-900,1470,4400,190);g.fillStyle=BO;g.fillRect(-900,1462,4400,8);g.fillRect(-900,1660,4400,8);for(var i=0;i<30;i++)g.fillRect(-880+i*150,1560,80,10);C.striscia(-900,3400,1672,700,'#b58a56',C.ondina(280,6,2));
  C.put(B.bus,lerp(-500,2700,seg(t,P2+.1,P3+.4)),1600+Math.sin(t*22)*2,{k:1.25});
  T(function(){var a=su(t,tTib-.3,undefined,.5);if(a<=0)return;g.translate(860,1450);g.scale(1,a);box(-9,-330,18,330,'#7a5a3a',7);C.strip('Tiburtina',0,-350,100,{bg:BL,c:'#fff6dc',r:-.03})});
  // la gente che guarda in su
  [[1250,0],[2010,1],[1760,3]].forEach(function(q,i){C.attore(B.ge[q[1]],q[0],1800,500,{sy:su(t,tPal+.2+i*.15),b1:2.4+Math.sin(t*6+i)*.2,b2:-1.2+Math.sin(t*6+i)*.15,corta:q[1]===3})});
 });
 targh(t,'Il Forte',520,470,110,tFor-.02,tSpu+.35,{r:-.02,f:'Fel',it:1});
 targh(t,"INA CASA",540,540,150,tIna,P3-.02,{r:-.02,bg:RO,c:'#fff6dc'});}
/* 3 · Alice nel Paese delle Meraviglie */
function s3(t,k){
 cam(t,{z:[[P3,1],[P4,1.07,'sine']],r:[[P3,0],[P4,.02,'sine']]},function(){cielo(k,'#7a2f7a','#8f3d8c',540,900,t*2.2,14);
  C.inpiedi(k,1330,function(){for(var i=0;i<3;i++)C.put(B.ca[i],[150,560,930][i]+Math.sin(t*1.5+i)*26,[760,600,740][i]+Math.cos(t*1.8+i)*22,{k:.9*E.back(seg(t,tPae-.2+i*.12,tPae+.1+i*.12)),r:Math.sin(t*1.7+i*2)*.4,ay:.5})});
  // palazzi storti che ballano
  C.inpiedi(k,1400,function(){[[60,0,.95],[330,3,.86],[780,1,.95],[1040,2,.95]].forEach(function(q,i){C.put(B.ina[q[1]],q[0],1400,{k:q[2],sy:su(t,P3+.35+i*.07)*(1+Math.sin(t*4+i*1.7)*.05),sk:Math.sin(t*2.6+i*1.4)*.20})})});
  // scacchiera
  g.fillStyle='#f6e8c8';g.fillRect(-300,1396,1700,700);for(var r=0;r<6;r++){var y0=1396+[0,40,95,170,270,400][r],y1=1396+[40,95,170,270,400,580][r];for(var c=-9;c<9;c++)if((c+r)%2===0){g.fillStyle='#2a1a2c';g.beginPath();var f0=1+(y0-1396)/420,f1=1+(y1-1396)/420;g.moveTo(540+c*120*f0,y0);g.lineTo(540+(c+1)*120*f0,y0);g.lineTo(540+(c+1)*120*f1,y1);g.lineTo(540+c*120*f1,y1);g.fill()}}
  C.put(B.fun,130,1640,{k:1.15,sy:su(t,tMer-.35)});C.put(B.fun,985,1590,{k:.8,sy:su(t,tMer-.15)});C.put(B.taz,560,1500+Math.sin(t*3)*8,{k:1.35,sy:su(t,tAli-.35),r:Math.sin(t*3)*.05});
  if(t>tAli-.1)[[470,B.ge[0],0],[650,B.ge[1],1]].forEach(function(q){T(function(){g.beginPath();g.rect(0,-900,1080,2062+Math.sin(t*3)*8);g.clip();C.attore(q[1],q[0],1560,600,{sy:su(t,tAli+q[2]*.12),b1:2.5+Math.sin(t*7+q[2])*.25,b2:-.6+Math.sin(t*7+q[2])*.25})})});
 });
 targh(t,'«Alice',430,440,140,tAli,P4-.02,{f:'Fel',it:1,r:-.04});targh(t,'nel Paese delle',560,570,92,tPae-.2,P4-.02,{bg:GI,r:.02});targh(t,'Meraviglie»',560,705,140,tMer,P4-.02,{f:'Fel',it:1,bg:RO,c:'#fff6dc',r:-.02});}
/* 4 · la notizia */
function s4(t,k){var al=E.back(seg(t,tNot-.05,tNot+.4)),su4=E.back(seg(t,tApp-.25,tApp+.35)),fe=t>tLui-.12;
 cam(t,{z:[[P4,1],[tNot,1.05,'sine'],[tLui-.1,1.0,'io'],[P5,1.06,'sine']]},function(){cielo(k,'#2f8a7a','#3b9a89',540,900,t*1.4,18);
  C.striscia(-300,1400,1392,900,'#f0c27a',C.ondina(210,8,1));C.striscia(-300,1400,1560,900,'#dca85e',C.ondina(190,9,2));
  C.inpiedi(k,1400,function(){T(function(){g.translate(540,1400);
   // busta aperta: retro, lettera, fronte
   sag(P('M-330 0 L-330 -330 L330 -330 L330 0 Z'),'#e9d3a0',16);T(function(){g.translate(0,-326);g.scale(1,lerp(1,-1,al));sag(P('M-330 0 L0 210 L330 0 Z'),al>.5?'#d9bd84':'#f3e2b8',12)});
   if(su4>0)T(function(){g.beginPath();g.rect(-500,-1400,1000,1390);g.clip();g.translate(0,lerp(120,-330,su4));box(-250,-330,500,520,'#fffaf0',10);C.put(B.ina[1],0,60,{k:.56});g.fillStyle='#24618f';g.fillRect(-210,86,420,10);g.fillRect(-210,112,300,10)});
   sag(P('M-330 0 L-330 -320 L0 -120 L330 -320 L330 0 Z'),'#f3e2b8',14);lin([[-320,-6],[-60,-156]],'rgba(120,80,40,.35)',6);lin([[320,-6],[60,-156]],'rgba(120,80,40,.35)',6);
   box(214,-92,84,78,'#c2503a',6);circ(256,-54,20,'#f6cb58',0)})});
  if(fe){var j=Math.abs(Math.sin((t-tLui)*6))*70*(1-seg(t,tLui+.4,tLui+1.4));C.attore(B.tqG,540,1690-j,700,{sy:su(t,tLui-.2),b1:2.7+Math.sin(t*10)*.18,b2:-.42+Math.sin(t*10)*.18,mano:function(gg,m1,m2){if(m2)chiave(m2[0]+6,m2[1]+60,1.3,.2+Math.sin(t*9)*.25)}});C.attore(B.tomG,205,1730-j*.8,500,{sy:su(t,tLui),b1:2.6,b2:-.5+Math.sin(t*9)*.2,corta:true})}
  coriandoli(t,tLui+.02,540,1160,54,{d:1.5});
 });
 targh(t,'La notizia!',540,460,130,tNot-.02,tApp-.1,{r:-.02,f:'Fel',it:1});targh(t,'Un appartamento',540,440,98,tApp,P5-.02,{r:-.02});targh(t,'tocca a lui!',560,568,112,W('tocca'),P5-.02,{bg:RO,c:'#fff6dc',r:.02});}
/* 5 · il secchio d'acqua, e via */
function s5(t,k){var car=seg(t,tBut-.2,tSec+.25),lan=seg(t,tSec+.25,tAcq+.05),tH=tAcq+.02,via=E.io(seg(t,tLi+.1,tMai+.9)),giu=seg(t,tMai-.05,tMai+.55),sh=trema(t,tH,.4,16),kb=giu<=0?1:Math.max(.02,1-E.i(giu)*(1));
 cam(t,{x:[[P5,540],[tBut,550,'sine'],[tH,590,'io'],[tLi+.1,590],[tMai+.8,330,'io'],[T6,310]],y:[[P5,960],[tH,980]],z:[[P5,1.02],[tBut,1.08,'sine'],[tH,1.14,'io'],[tLi+.3,1.1],[tMai,1.0,'io']]},function(){g.translate(sh[0],sh[1]);cielo(k,'#e8936a','#eda27d',700,820,t);
  C.inpiedi(k,1330,function(){sole(230,760,120,'#fff0c4');C.striscia(-500,1600,1170,400,'#a86a5a',C.ondina(190,34,.4));[[90,B.ina[0]],[330,B.ina[3]]].forEach(function(q){C.put(q[1],q[0],1250,{k:.42})})});
  C.inpiedi(k,1410,function(){C.put(B.bar,860,1430,{k:1.0,sy:kb})});
  if(t>tH&&t<tMai+.3){T(function(){g.globalAlpha*=.55*(1-giu);for(var i=0;i<7;i++){var x=780+i*28,l=seg(t,tH+i*.03,tH+.9+i*.05)*230;lin([[x,1180+i%3*18],[x,1190+i%3*18+l*.95]],'#bfe3ef',11)}})}
  C.striscia(-500,1700,1405,900,'#b98a6a',C.ondina(210,8,1));C.striscia(-500,1700,1570,900,'#a3744f',C.ondina(190,10,2));
  if(t>tH){var pz=E.o(seg(t,tH+.1,tH+.9));g.fillStyle='rgba(95,176,214,.75)';g.beginPath();g.ellipse(850,1500,210*pz,26*pz,0,0,TAU);g.fill()}
  if(giu>.3&&giu<1)for(var i=0;i<7;i++){var u=seg(giu,.3,1);circ(620+i*78,1420-u*50,46*(1-u)+8,'rgba(246,232,200,'+(.8*(1-u))+')',0)}
  // Torquato col secchio
  var px=lerp(280,40,via),a1=t<tSec+.25?lerp(1.3,2.75,E.o(car)):lerp(2.75,-.25,E.o(seg(t,tSec+.25,tSec+.5)));
  T(function(){var corr=via>0;C.put(B.car,lerp(-130,-330,via),1700,{k:.95,r:corr?Math.sin(t*20)*.01:0,mir:true});
   C.attore(corr?B.tqG:t>tBut?B.tqO:B.tq,corr?px:280,1710,790,{mir:corr&&via<.96,passo:corr&&via<.96?t*9:0,r:corr?0:lerp(0,-.12,E.o(car))+.26*E.o(seg(t,tSec+.25,tSec+.5))*(1-seg(t,tLi-.4,tLi)),b1:1.9,b2:corr?(via>=.96?-.75+Math.sin(t*8)*.25:.5):a1,mano:!corr?function(gg,m1,m2){if(m2)secchio(m2[0],m2[1]+72,1.0,clamp(a1<1.0?.9:0,0,1)*.9,t<tSec+.3)}:null})});
  // l'acqua
  if(t>tSec+.24&&t<tH+.45){var a=seg(t,tSec+.24,tH+.02),b=seg(t,tSec+.42,tH+.42),N=26,Q=[],i;for(i=0;i<=N;i++){var u=lerp(b,a,i/N);Q.push([lerp(500,850,u),lerp(1330,1230,u)-Math.sin(u*PI)*150,lerp(10,74,u)*(1-.55*b)*(.82+.18*Math.sin(i*1.9+t*14))])}
   if(b<1){Q.forEach(function(q){circ(q[0],q[1],q[2]+9,BO,0)});Q.forEach(function(q){circ(q[0],q[1],q[2],'#5fb0d6',0)});Q.forEach(function(q){circ(q[0]-q[2]*.12,q[1]-q[2]*.36,q[2]*.34,'#a9dcee',0)})}
   var R=L.rng(6);for(i=0;i<22;i++){var d=R()*.2,w=(t-(tSec+.26+d))/.4;if(w<=0||w>=1)continue;goccia(lerp(500,830+R()*50,w),lerp(1330,1130+R()*230,w)-Math.sin(w*PI)*(170+R()*150),9+R()*13,i%3?'#5fb0d6':'#a9dcee',PI/2+lerp(.8,-1,w))}}
  schizzi(t,tH-.02,840,1230,34);schizzi(t,tH+.12,860,1260,20,{s:8});
 });
 targh(t,'SPLASH!',600,560,190,tH,tLi+.15,{bg:'#24618f',c:'#fff6dc',r:-.05});
 targh(t,'Qui, mai più!',540,470,130,tMai-.02,T6-.02,{bg:RO,c:'#fff6dc',r:-.02});}
/* 6 · il libro e la domanda */
function s6(t){C.raggi('#a1462f','#b0533a',540,820,t*.05,20);
 if(t>T7-.2){C.inpiedi(E.back(seg(t,T7+.05,T7+.6)),1400,function(){[[70,0,.9],[330,1,.8],[800,3,.8],[1040,5,.9]].forEach(function(q){C.put(B.ina[q[1]],q[0],1420,{k:q[2]})})});C.striscia(-200,1300,lerp(2300,1400,E.o(seg(t,T7,T7+.5))),900,'#e9b36a',C.ondina(200,9,1));C.striscia(-200,1300,lerp(2400,1580,E.o(seg(t,T7,T7+.5))),900,'#d99c50',C.ondina(180,9,2));
  var ax=lerp(-800,0,E.o(seg(t,T7+.1,T7+1.1))),mo=t<T7+1.1;C.put(B.car,300+ax,1740,{k:1.0,r:mo?Math.sin(t*20)*.012:0});C.attore(mo?B.tq:B.tqG,730+ax,1740,680,{passo:mo?t*9:0,b1:mo?2.4:2.3,b2:mo?1.1:-.7+Math.sin(t*6)*.22});C.attore(B.tomG,955+ax,1770,480,{passo:mo?t*10:0,b1:2.4+Math.sin(t*7)*.2,b2:-.7+Math.sin(t*7+1)*.2,corta:true})}
 cop(t,T6,T7,{c1:'#24365e',titolo:'Una vita',titolo2:'violenta',ty:120,sz:112,autore:'Pier Paolo Pasolini',anno:'Garzanti, 1959',ta:tPie,disegno:function(gg,w,h,t){sole(110,-60,86,'#fbe3b4');var R=L.rng(2);for(var i=0;i<22;i++)circ(-300+R()*600,-250+R()*260,3+R()*3,'#fbe3b4',0);C.striscia(-w/2-20,w/2+20,60,600,'#1b2747',C.ondina(120,16,.6),{st:10,bordo:7});for(i=0;i<5;i++)baracca(-250+i*125,196,.72,i);C.striscia(-w/2-20,w/2+20,190,600,'#3b6d86',C.festone(100,10,t*26),{st:10,bordo:7});C.striscia(-w/2-20,w/2+20,232,600,'#2d5870',C.festone(120,12,-t*30),{st:10,bordo:7})}});
 if(t>T7)domanda(t,[['Pietralata:',W('Pietralata,',1)],['il trasloco',tRic],['te lo ricordi?',tTra-.1]],tTra+.55)}
function scena(t){libro(t,[[0,s1],[P2,s2],[P3,s3],[P4,s4],[P5,s5]],T6,s6);S.anello(t,DUR)}
C.avvia(DUR,prepara,scena,{segui:12.75,max:22,muti:function(w){return w[1]>=tQue+1.75}});
})();
