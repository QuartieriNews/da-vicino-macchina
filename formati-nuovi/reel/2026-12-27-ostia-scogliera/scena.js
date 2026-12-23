(function(){
// Aiuti della chat di Ostia: pezzi di scena in piu', sopra carta.js, libro.js e sotto.js. Va in testa a scena.js.
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,S=window.SOTTO,TAU=Math.PI*2,PI=Math.PI,g,B={};
var CR='#fbf1da',INK='#1c1016',GI='#f3b73b',RO='#d42a1e',BO='#fdf6e6',BL='#24365e',AZ='#1f86c9',VE='#2f6b3a',SA='#f1d08c';
function box(x,y,w,h,c,b,r){b=b===undefined?8:b;g.fillStyle=BO;g.beginPath();g.roundRect(x-b,y-b,w+2*b,h+2*b,(r||0)+b*.6);g.fill();g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r||0);g.fill()}
function sag(p,c,b,om){g.lineJoin='round';if(om!==0){g.fillStyle='rgba(20,8,26,.26)';g.save();g.translate(7,11);g.fill(p);g.restore()}g.strokeStyle=BO;g.lineWidth=b===undefined?16:b;if(b!==0)g.stroke(p);g.fillStyle=c;g.fill(p)}
function disco(x,y,r,c,b){g.fillStyle=BO;g.beginPath();g.arc(x,y,r+(b===undefined?8:b),0,TAU);g.fill();g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
function linea(pts,c,w,b){g.lineJoin='round';g.lineCap='round';function tr(){g.beginPath();pts.forEach(function(q,i){g[i?'lineTo':'moveTo'](q[0],q[1])});g.stroke()}if(b!==0){g.strokeStyle=BO;g.lineWidth=w+(b||12);tr()}g.strokeStyle=c;g.lineWidth=w;tr()}
function dentro(p,f){g.save();g.clip(p);f();g.restore()}
function T(x,y,k,r,f){g.save();g.translate(x,y);if(r)g.rotate(r);if(k!==1){if(k&&k.length)g.scale(k[0],k[1]);else g.scale(k,k)}f();g.restore()}
// scritta di carta tra a e b
var SEGUI=-9;function et(t,s,a,b,o){o=o||{};var z=o.z||104,y=o.y||440;if(b>SEGUI&&a<SEGUI+3.3)y=Math.max(y,424+z*.6);if(t>a-.12&&t<b)C.strip(s,o.x||540,y,z,Object.assign({a:seg(t,a-.1,a+.12)*(1-seg(t,b-.14,b)),r:-.018},o))}
function su(t,a,d){var p=seg(t,a,a+(d||.32));return p<=0?0:E.back(p)}
function giu(t,b,d){return 1-E.i(seg(t,b-(d||.25),b))}
// occhio a palla: dx,dy direzione dello sguardo; pal={c,r} palpebra
function occhio(x,y,r,dx,dy,pal,t){var bl=((t||0)%2.9)>2.78?.1:1;g.save();g.translate(x,y);g.scale(1,bl);g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=r*.2;g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.stroke();g.fillStyle=INK;g.beginPath();g.arc(dx*r*.4,dy*r*.4,r*.46,0,TAU);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(dx*r*.4+r*.15,dy*r*.4-r*.17,r*.14,0,TAU);g.fill();g.restore();if(pal){g.save();g.translate(x,y);g.fillStyle=pal.c;g.beginPath();g.arc(0,0,r*1.12,PI+(pal.r||0),TAU+(pal.r||0));g.fill();g.restore()}}
function bocca(x,y,r,tipo,c){g.strokeStyle=c||INK;g.fillStyle=c||INK;g.lineWidth=r*.34;g.lineCap='round';g.beginPath();if(tipo==='giu')g.arc(x,y+r*.8,r,PI*1.15,TAU-.45);else if(tipo==='o'){g.ellipse(x,y,r*.5,r*.65,0,0,TAU);g.fill();return}else if(tipo==='ride'){g.moveTo(x-r,y);g.quadraticCurveTo(x,y+r*1.7,x+r,y);g.closePath();g.fill();return}else g.arc(x,y-r*.3,r,.25,PI-.25);g.stroke()}
/* fondi */
function sfumo(a,b,y0,y1,m){var gr=g.createLinearGradient(0,y0===undefined?100:y0,0,y1===undefined?1100:y1);gr.addColorStop(0,a);if(m)gr.addColorStop(.5,m);gr.addColorStop(1,b);g.fillStyle=gr;g.fillRect(-1200,-1600,9000,5200)}
function sole(x,y,r,c){g.fillStyle=c||'rgba(255,246,214,.95)';g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
function nubi(t,l,c){l.forEach(function(q,i){C.put(c||B.nuv,q[0]+Math.sin(t*.4+i*2)*22+t*(q[3]||0),q[1],{k:q[2]})})}
function onda(y,h,a,f,c,x0,x1,b){C.striscia(x0===undefined?-300:x0,x1===undefined?1400:x1,y,h,c,C.festone(a,a*.12,f),{om:.16,st:14,bordo:b===undefined?8:b})}
function mare(t,y,o){o=o||{};var c=o.c||['#58b2d8','#3f9cc8','#2f86b4','#256f9c'];c.forEach(function(q,i){onda(y+i*(o.p||62),900,130+i*22,t*(28+i*7)*(i%2?-1:1),q,o.x0,o.x1)})}
function terra(y,c,a,l,ph,x0,x1,h){C.striscia(x0===undefined?-300:x0,x1===undefined?1400:x1,y,h||1100,c,C.ondina(l||170,a===undefined?14:a,ph||1),{om:.14})}
/* oggetti */
function ombrellone(x,y,s,c,r,c2){g.save();g.translate(x,y);g.scale(s,s);g.rotate(r||0);linea([[0,0],[0,-190]],'#8a5a34',10,9);var p=P('M-130 -180 C-120 -280 -50 -320 0 -320 C50 -320 120 -280 130 -180 Z');sag(p,c,16,0);dentro(p,function(){g.fillStyle=c2||'#fff';[[-86,-46],[46,86]].forEach(function(q){g.beginPath();g.moveTo(0,-324);g.quadraticCurveTo(q[0]*1.05,-280,q[0],-176);g.lineTo(q[1],-176);g.quadraticCurveTo(q[1]*1.05,-280,0,-324);g.fill()})});g.restore()}
function cartello(x,y,txt,c,k,o){o=o||{};if(k<=0)return;var h=o.h===undefined?130:o.h,z=o.z||72;g.save();g.translate(x,y);g.rotate(o.r||0);g.scale(k,k);g.font=z+'px '+(o.f||'Abr');var w=g.measureText(txt).width+z*.8,H=z*1.42;if(h>0){if(w>420){box(-w*.36-7,-h,14,h,'#6b5a4a',5);box(w*.36-7,-h,14,h,'#6b5a4a',5)}else box(-7,-h,14,h,'#6b5a4a',5)}box(-w/2,-h-H,w,H,c,9,8);g.fillStyle=o.col||'#fff';g.textAlign='center';g.fillText(txt,0,-h-H+z*1.04);g.restore()}
// targa di marmo di una via o di una piazza; giro 0..1 = si gira sul perno
function targa(x,y,s,r1,r2,o){o=o||{};var gi=o.giro===undefined?1:Math.max(.02,Math.abs(Math.cos(o.giro*PI)));g.save();g.translate(x,y);g.rotate(o.r||0);g.scale(s*gi,s);g.fillStyle='rgba(20,8,26,.30)';g.fillRect(-386,-128,790,284);box(-396,-142,792,284,'#f3efe6',12,6);g.strokeStyle='#4a4550';g.lineWidth=5;g.strokeRect(-378,-124,756,248);g.fillStyle='rgba(120,110,130,.13)';for(var i=0;i<7;i++){g.beginPath();g.ellipse(-300+i*98,-60+(i*53)%120,60,8,.5,0,TAU);g.fill()}g.textAlign='center';g.fillStyle='#2a2430';if(o.vuota){g.font='190px Abr';g.fillStyle=RO;g.fillText('?',0,70)}else{var z=o.z||88;g.font=z+'px Abr';g.fillText(r1,0,r2?-22:z*.34,720);if(r2){g.font=(o.z2||62)+'px Fel';g.fillText(r2,0,66,720)}}[[-360,-106],[360,-106],[-360,106],[360,106]].forEach(function(q){g.fillStyle='#8a8492';g.beginPath();g.arc(q[0],q[1],9,0,TAU);g.fill()});g.restore()}
function calendario(x,y,k,m,n,a,r){if(k<=0)return;g.save();g.translate(x,y);g.rotate(r||-.03);g.scale(k,k);g.fillStyle='rgba(28,10,30,.3)';g.fillRect(-236,-236,500,560);box(-250,-250,500,560,'#fffaf0',10,10);g.fillStyle=RO;g.fillRect(-250,-250,500,130);g.fillStyle='#fff';g.textAlign='center';g.font='82px Abr';g.fillText(m,0,-158,470);g.fillStyle=INK;g.font=(String(n).length>2?'190':'290')+'px Abr';g.fillText(n,0,a?150:190);if(a){g.fillStyle=AZ;g.font='92px Abr';g.fillText(a,0,278)}for(var i=0;i<5;i++){g.fillStyle='#5a5462';g.beginPath();g.roundRect(-196+i*92,-286,20,66,10);g.fill()}g.restore()}
function pioggia(t,n,o){o=o||{};var v=o.v||1500,l=o.l||54,w=o.w||5,R=L.rng(o.s||5);g.save();g.lineCap='round';g.strokeStyle=o.c||'rgba(196,220,246,.62)';g.lineWidth=w;g.beginPath();for(var i=0;i<n;i++){var u=R(),q=R(),k=.75+R()*.5,Y=(q*2300+t*v*k)%2300-200,X=(u*1500-Y*.20+3000)%1500-200;g.moveTo(X,Y);g.lineTo(X-l*.20*k,Y+l*k)}g.stroke();g.restore()}
function polvere(t,t0,x,y,c,n,s){var u=t-t0;if(u<0||u>.9)return;g.save();g.globalAlpha=1-u/.9;g.fillStyle=c||'#fdf6e6';for(var i=0;i<(n||9);i++){var a=PI+i/((n||9)-1)*PI,d=E.o(u/.9)*(150+(i%3)*50)*(s||1);g.beginPath();g.arc(x+Math.cos(a)*d*1.3,y+Math.sin(a)*d*.6,(34-(i%3)*7)*(s||1)*(1-u*.5),0,TAU);g.fill()}g.restore()}
function raggiera(t,t0,x,y,r,n,cc){var u=t-t0;if(u<0||u>.8)return;for(var i=0;i<(n||12);i++){var a=i/(n||12)*TAU,d=r*(.6+E.o(u/.8));T(x+Math.cos(a)*d,y+Math.sin(a)*d,1-u/.8,a,function(){g.fillStyle=(cc||[GI,'#fff',RO])[i%3];g.beginPath();for(var k=0;k<8;k++){var q=k%2?12:30;g[k?'lineTo':'moveTo'](Math.cos(k*PI/4)*q,Math.sin(k*PI/4)*q)}g.fill()})}}
/* passaggi tra una scena e l'altra */
function foglio(t,a,c,verso){var u=seg(t,a-.26,a+.26);if(u<=0||u>=1)return;var v=verso||1,x=lerp(-1500*v,1500*v,E.io(u));g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle='rgba(28,10,30,.35)';g.fillRect(x-160,0,1420,1920);g.fillStyle=BO;g.fillRect(x-140,0,1380,1920);g.fillStyle=c||GI;g.fillRect(x-122,0,1344,1920);g.restore()}
function tenda(t,a,c){var u=seg(t,a-.3,a+.3);if(u<=0||u>=1)return;var y=u<.5?lerp(2100,-60,E.io(u*2)):lerp(-60,-2300,E.io(u*2-1));g.save();g.setTransform(1,0,0,1,0,0);[[0,c[0]],[60,c[1]],[130,c[2]]].forEach(function(q,i){C.striscia(-100,1180,y+q[0],u<.5?2300:2160-q[0]*2,q[1],C.festone(150,30,t*(i%2?-140:140)),{st:14,om:.2})});g.restore()}
function nuovo(o){return C.persona(Object.assign({s:.55},o))}
function fine(t,a,r1,r2,DUR,o){S.chiusura(t,a,DUR,r1,r2,o)}
var DUR=49.8;SEGUI=A('dighe')+.6;
var tNas=A('nascosta'),tMar=A('mare'),tLib=A('libero'),tMa=A('ma'),tSot=A('sotto'),tCor=A('corre'),tLun=A('lunga'),tKm=A('chilometri'),tTor=A('torniamo'),tSet=A('settanta'),tTev=A('tevere'),tDig=A('dighe'),tPor=A('porta'),tMen=A('meno'),tESp=A('e',0),tRit=A('ritirarsi'),tGia=A('già'),t57=A('1957'),tSco=A('scogliere'),tFuo=A('fuori'),tPon=A('ponente'),tEro=A("l'erosione"),tSpo=A('sposta'),tLev=A('levante'),tInt=A('intorno'),t90=A('1990'),tSos=A('sospesa'),tSab=A('sabbia',1),tLar=A('largo'),tNav=A('nave'),tVer=A('versata'),tRiv=A('riva'),tTra=A('trattenuta'),tSom=A('sommersa'),tDal=A('dalla'),tVed=A('vede'),tLav=A('lavora'),tPe=A('perché',1),tPq=A('perché',2),tTr=A('trattiene'),tFre=A('frena',1),tSen=A('senza'),tVis=A('vista'),tQ=DUR-2.95;
var T2=tTor-.05,T3=tESp-.12,T4=tInt-.35;
/* scoglio con la faccia */
function scoglio(x,y,s,o){o=o||{};var t=o.t||0,i=o.i||0,cc=['#7d8794','#6b7686','#8b8f98','#5f6b7c'];T(x,y,s,(o.r||0)+Math.sin(t*2+i)*.015,function(){if(o.braccia){[-1,1].forEach(function(q){linea([[q*70,-70],[q*(118+8*Math.sin(t*9+i)),-96],[q*(150+14*Math.sin(t*9+i)),-60]],'#5a6474',22,12);disco(q*(156+14*Math.sin(t*9+i)),-56,17,'#8b95a4',6)})}
 var p=[P('M-112 0 C-130 -60 -104 -128 -52 -144 C-10 -166 60 -160 92 -118 C128 -76 124 -24 108 0 Z'),P('M-120 0 C-128 -46 -122 -96 -76 -112 C-30 -150 34 -136 64 -120 C112 -104 130 -44 112 0 Z')][i%2];sag(p,cc[i%4],14,o.om);dentro(p,function(){g.fillStyle='rgba(255,255,255,.18)';g.beginPath();g.ellipse(-40,-122,60,18,-.2,0,TAU);g.fill();g.fillStyle='rgba(20,20,50,.16)';g.fillRect(-140,-26,280,40);g.fillStyle='#4f8a5a';for(var k=0;k<4;k++){g.beginPath();g.ellipse(-90+k*62,-4,26,18,0,0,TAU);g.fill()}});
 var sx=o.sx===undefined?.4:o.sx;occhio(-26,-78,22,sx,o.sy||0,o.pal,t+i*.7);occhio(28,-78,22,sx,o.sy||0,o.pal?{c:o.pal.c,r:-(o.pal.r||0)}:null,t+i*.7);bocca(2,-36,17,o.b);
 if(o.casco){g.fillStyle=BO;g.beginPath();g.arc(0,-128,66,PI,TAU);g.fill();g.fillRect(-86,-134,172,20);g.fillStyle=GI;g.beginPath();g.arc(0,-128,57,PI,TAU);g.fill();g.fillRect(-78,-130,156,11);g.fillStyle='#fff';g.fillRect(-9,-184,18,54)}
 if(o.sudore)for(k=0;k<3;k++){var u=(t*1.6+k/3+i*.2)%1;g.fillStyle='rgba(210,240,255,'+(1-u)+')';g.beginPath();g.ellipse((k-1)*92,-150-u*60,8,13,(k-1)*.5,0,TAU);g.fill()}})}
/* granello di sabbia */
function granello(x,y,r,t,i,tr){disco(x,y,r,['#f3c763','#eab54f','#f7d584'][i%3],r*.2);occhio(x-r*.32,y-r*.15,r*.3,.4,tr?.5:-.2,null,t+i);occhio(x+r*.36,y-r*.15,r*.3,.4,tr?.5:-.2,null,t+i);bocca(x+r*.03,y+r*.42,r*.24,tr?'giu':0)}
/* onda cattiva: cresta verso dx se v=1 */
function cavallone(x,y,s,t,o){o=o||{};T(x,y,[s*(o.v||1),s],Math.sin(t*3)*.03,function(){var p=P('M-300 0 C-240 -30 -170 -120 -110 -230 C-60 -330 70 -370 150 -300 C210 -246 190 -160 120 -150 C96 -206 40 -210 26 -160 C10 -90 90 -30 240 0 Z');sag(p,o.c||'#2f86b4',18);dentro(p,function(){g.fillStyle='rgba(255,255,255,.22)';g.beginPath();g.moveTo(-300,0);g.bezierCurveTo(-220,-60,-150,-150,-90,-250);g.lineTo(-60,-230);g.bezierCurveTo(-110,-120,-150,-60,-200,0);g.fill()});[[128,-286,34],[168,-250,30],[182,-206,26],[158,-168,24],[92,-318,30],[50,-330,26]].forEach(function(q){g.fillStyle='#fffdf6';g.beginPath();g.arc(q[0],q[1],q[2],0,TAU);g.fill()});
 var pa=o.buona?null:{c:o.c||'#2f86b4',r:.36};occhio(-24,-230,30,.6,.2,pa,t);occhio(48,-236,27,.6,.2,pa?{c:pa.c,r:-.36}:null,t);if(o.buona)bocca(6,-166,24,'ride','#1c3a5a');else bocca(-14,-170,22,'giu','#123')})}
function bagnante(x,y,h,i,t){C.attore(B.p[i%B.p.length],x,y+h*.62+Math.sin(t*2+i)*8,h,{b1:PI*.9+Math.sin(t*4+i)*.3,b2:PI*.1-Math.sin(t*4+i)*.3,l:140})}
/* ---- 1: la spiaggia e, sotto, tre chilometri di scogli ---- */
var CAM1=[[0,[540,-150,1.0]],[tMa-.1,[540,-170,1.05],'sine'],[tSot+.75,[640,1140,1.0],'io'],[tCor,[700,1140,1.0]],[tKm+.1,[5200,1140,.96],'io'],[T2+.5,[5260,1140,1.0],'sine']];
function s1(t){S.vista(CAM1,t,function(V){var x0=V.x0-60,x1=V.x1+60,i,x;
 if(V.y0<400){var gr=g.createLinearGradient(0,-1150,0,-150);gr.addColorStop(0,'#46acd8');gr.addColorStop(1,'#fdeec2');g.fillStyle=gr;g.fillRect(x0,-2600,x1-x0,2700);sole(860,-590,84);nubi(t,[[150,-640,.9],[620,-760,.7],[960,-420,.6]]);
  for(i=0;i<6;i++)C.put(B.pal[i%4],-60+i*235,-268,{k:.62});for(i=0;i<5;i++)C.put(B.pi[i%2],60+i*245,-250,{k:.46});
  terra(-262,SA,8,160,1,x0,x1,500);[[70,'#d42a1e'],[190,'#24618f'],[310,GI],[770,'#2f8a5a'],[890,'#d42a1e'],[1010,'#24618f']].forEach(function(q){C.put(B.cab[q[1]],q[0],-190,{k:.56})});
  [[430,-128,.62,RO],[650,-120,.6,AZ],[120,-96,.7,GI],[930,-92,.72,'#2f9a8f']].forEach(function(q,i){ombrellone(q[0],q[1],q[2],q[3],Math.sin(t*1.3+i)*.03)});
  [[250,-70],[540,-74],[800,-66]].forEach(function(q,i){C.attore(B.p[i],q[0],q[1],250,{b1:PI*.62,b2:-PI*.2+Math.sin(t*5+i)*.2,l:150})})}
 // la superficie, vista da fuori
 var ce=['#7cc9de','#58b2d8','#3f9cc8','#2f86b4','#256f9c'];if(V.y0<900)ce.forEach(function(c,i){onda(-60+i*84,700,140+i*20,t*(26+i*6)*(i%2?-1:1),c,x0-200,x1+200);if(i===0)bagnante(330,20,230,3,t);if(i===1){bagnante(720,96,260,4,t);bagnante(130,120,260,1,t)}if(i===2){T(470+Math.sin(t*.6)*60,196+Math.sin(t*2)*8,1,Math.sin(t*2)*.05,function(){sag(P('M-120 -26 L120 -26 C100 26 -90 30 -120 -26 Z'),RO,12);sag(P('M-6 -34 L-6 -190 L84 -44 Z'),'#fffaf0',10)})}});
 // il mare tagliato
 var gr2=g.createLinearGradient(0,340,0,1700);gr2.addColorStop(0,'#1f6a96');gr2.addColorStop(.5,'#17507c');gr2.addColorStop(1,'#0f3358');C.striscia(x0-200,x1+200,372,2400,gr2,C.festone(190,20,t*50),{om:.2,st:14});
 var ri=E.io(seg(t,tMa,tSot+.6));g.save();g.globalAlpha=.10;g.fillStyle='#cdf2ff';for(i=0;i<9;i++){x=Math.floor(x0/420)*420+i*420;g.beginPath();g.moveTo(x,400);g.lineTo(x+110,400);g.lineTo(x-120+Math.sin(t+i)*30,1500);g.lineTo(x-380,1500);g.fill()}g.restore();
 // occhi nel buio del mare, prima di scendere
 if(ri<1){g.save();g.globalAlpha=1-ri;[[250,560,0],[560,640,1],[850,570,2]].forEach(function(q){var ap=q[2]===1?1:clamp(Math.sin(t*1.3+q[2]*2)*3+1.6);if(ap>.1){occhio(q[0]-30,q[1],27,.1,-.9,null,t+q[2]);occhio(q[0]+34,q[1],27,.1,-.9,null,t+q[2])}});g.restore()}
 if(ri>0){g.save();g.globalAlpha=ri;
  // piloni del Pontile
  for(i=0;i<4;i++){x=280+i*250;if(x>x0-100&&x<x1+100){g.fillStyle=BO;g.fillRect(x-40,380,80,1000);g.fillStyle='#a8a29a';g.fillRect(x-31,380,62,1000);g.fillStyle='rgba(47,138,90,.55)';g.fillRect(x-31,900,62,400)}}
  // pesci
  for(i=0;i<10;i++){x=i*620+((t*90*(i%2?1:-1))%600);var y=640+(i*137)%240;T(x,y,[(i%2?1:-1)*.8,.8],0,function(){sag(P('M-60 0 C-30 -38 30 -34 56 0 C30 34 -30 38 -60 0 Z M-52 0 L-92 -28 L-92 28 Z'),['#f0a22e','#e2574c','#9ad3e0'][i%3],10,0);occhio(26,-6,9,.5,0,null,t+i)})}
  terra(1290,'#d9b478',18,230,1,x0-100,x1+100,900);
  // la fila di scogli
  for(i=Math.max(0,Math.floor((x0-200)/178));i*178<x1+200&&i<33;i++){x=120+i*178;if(i%2===0)scoglio(x+80,1290,1.05,{t:t,i:i+1,sx:clamp((V.c[0]-x)/300,-1,1)})}
  for(i=Math.max(0,Math.floor((x0-200)/178));i*178<x1+200&&i<33;i++){x=120+i*178;scoglio(x,1372+(i%3)*16,1.18,{t:t,i:i,sx:clamp((V.c[0]-x)/300,-1,1),b:i%4===2?'o':0})}
  // la barca al Canale dei Pescatori
  T(5260,760+Math.sin(t*2)*10,1.15,Math.sin(t*1.7)*.03,function(){sag(P('M-250 -120 L250 -120 C220 10 120 60 0 64 C-120 60 -220 10 -250 -120 Z'),'#a83a2a',16);g.fillStyle='#fffaf0';g.fillRect(-236,-92,472,20)});
  terra(1430,'#c49a5e',16,190,3,x0-100,x1+100,900);g.restore()}});
 var u=E.i(seg(t,tMa-.45,tMa-.08));if(u<1){g.save();g.translate(0,-760*u);C.strip('Ostia, davanti alla spiaggia',540,392,66,{r:-.015,bg:GI});C.lettere('UNA SCOGLIERA',540,528,150,[RO,'#24618f'],{max:900,t:t,balla:1});C.lettere('NASCOSTA?',540,672,160,['#24618f',RO],{max:800,t:t,balla:1});g.restore()}
 et(t,'dal Pontile',tCor-.25,tLun,{z:92,bg:CR});if(t>tLun-.1&&t<T2){var km=lerp(.4,3,E.io(seg(t,tLun-.1,tKm+.1)));C.strip('circa '+(t>tKm?'3':km.toFixed(1).replace('.',','))+' km',540,440,124,{a:seg(t,tLun-.1,tLun+.12),bg:t>tKm?RO:GI,c:t>tKm?CR:INK,r:-.02});C.strip('fino al Canale dei Pescatori',540,560,70,{a:seg(t,tKm-.05,tKm+.18),r:.012})}}
/* ---- 2: il Tevere, le dighe e i granelli ---- */
var GR=[];(function(){var R=L.rng(7);for(var i=0;i<26;i++)GR.push({u0:R(),st:i%26<8?0:i<15?1:i<21?2:3,dy:R()})})();
var FX=[-260,330,334,660,664,980,984,1700],FY=[640,664,790,812,930,950,1062,1070];
function fy(x){for(var i=1;i<8;i++)if(x<=FX[i])return lerp(FY[i-1],FY[i],clamp((x-FX[i-1])/(FX[i]-FX[i-1])));return FY[7]}
function s2(t){var i,x;sfumo('#8fcadb','#fdeec2');sole(820,520,74);nubi(t,[[180,470,.8],[600,420,.6]]);terra(700,'#a9c98a',40,240,.6);terra(790,'#86b557',24,190,2);
 for(i=0;i<6;i++)C.put(i%2?B.pio:B.pi[0],40+i*200,810+(i%2)*30+i*22,{k:.42});
 // mare
 g.save();g.beginPath();g.rect(960,0,900,1920);g.clip();mare(t,1068,{x0:800,x1:1900});g.restore();
 // letto del fiume e acqua a gradini
 var a=new Path2D();a.moveTo(-300,2000);for(i=0;i<8;i++)a.lineTo(FX[i],FY[i]+(i<6?96:150));a.lineTo(1000,1200);a.lineTo(1000,2000);a.closePath();
 var w=new Path2D();w.moveTo(-300,2000);for(i=0;i<6;i++)w.lineTo(FX[i],FY[i]);w.lineTo(984,1062);w.lineTo(1010,2000);w.closePath();g.strokeStyle=BO;g.lineWidth=16;g.stroke(w);g.fillStyle='#4fb0bf';g.fill(w);dentro(w,function(){g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=6;g.lineCap='round';for(i=0;i<22;i++){x=((i*97+t*170)%1400)-300;var y=fy(x)+22+(i%3)*22;g.beginPath();g.moveTo(x,y);g.lineTo(x+46,fy(x+46)+22+(i%3)*22);g.stroke()}});
 // dighe
 var TD=[tDig-.45,tDig-.2,tDig+.05];
 // granelli
 GR.forEach(function(q,k){var v=250,s=(q.u0*1500+(t-T2)*v),lim=[300,630,950,9e9][q.st],T0=TD[Math.min(q.st,2)];x=((s)%1500)-260;var fermo=0;
  if(q.st<3&&t>T0){var sT=q.u0*1500+(T0-T2)*v,xT=(sT%1500)-260,n=0;for(var j=0;j<k;j++)if(GR[j].st===q.st)n++;var tar=lim-26-(n%3)*50-((n/3)|0)*24;if(xT>lim+10)xT-=1500;x=Math.min(xT+(t-T0)*v*1.15,tar);fermo=x>=tar-1;if(x<-250&&0)return;var yy=fy(x)+(fermo?34-((n/3)|0)*46:26+q.dy*36);granello(x,yy+Math.sin(t*6+k)*(fermo?1:5),25,t,k,fermo);return}
  if(x>980){var m=x-980;granello(980+m*.55,1086+Math.sin(t*3+k)*6,25,t,k,0)}else granello(x,fy(x)+26+q.dy*36+Math.sin(t*6+k)*5,25,t,k,0)});
 [[331,700,TD[0]],[661,846,TD[1]],[981,980,TD[2]]].forEach(function(q,i){var k=su(t,q[2],.35);if(k>0){T(q[0],q[1]+230,[1,k],0,function(){sag(P('M-36 0 L-28 -330 L30 -330 L52 0 Z'),'#b9b3ad',14);g.fillStyle='rgba(30,20,50,.16)';g.fillRect(-32,-300,68,14);g.fillRect(-32,-220,72,12);g.fillStyle='#7f8fa6';g.fillRect(-14,-190,30,90)});polvere(t,q[2]+.1,q[0],q[1]+40,'#fff',7,.7)}});
 terra(1330,'#7fa368',14,170,4,-300,1000);terra(1480,'#5f8a50',18,210,1);
 C.strip('Tevere',190,604,84,{a:seg(t,tTev-.1,tTev+.15),bg:'#24618f',c:CR,r:-.04});
 S.anni(t,tTor+.05,tSet+.15,tTev-.05,2026,1970,470);et(t,'le dighe',tDig-.3,tPor+.2,{x:610,z:104,bg:RO,c:CR});et(t,'sempre meno sabbia',tMen-.35,T3+.1,{z:92,bg:GI})}
/* ---- 3: la spiaggia si ritira; Ponente e Levante ---- */
function riva(t,x){var r=E.io(seg(t,tESp+.3,tRit+.45))*150,salv=E.io(seg(t,tSco,tPon+.3)),lev=E.io(seg(t,tEro-.1,tLev+.25)),q=1/(1+Math.exp(-(x-540)/46));return 1120-r+salv*(1-q)*110-lev*q*190}
function s3(t){var i;sfumo('#7cc4dd','#fdeec2');sole(850,470,76);nubi(t,[[160,480,.8],[560,410,.6]]);for(i=0;i<7;i++)C.put(B.pal[i%4],i*180,760,{k:.62});for(i=0;i<8;i++)C.put(B.pi[i%2],-20+i*160,790,{k:.5});terra(770,SA,8,170,1);
 var gu=E.back(seg(t,T3+.1,T3+.5));cartello(236,860,'PONENTE','#24618f',gu,{z:66,h:150});cartello(830,860,'LEVANTE','#c8741c',gu,{z:66,h:150});
 // ombrelloni e gente: chi ha l'acqua ai piedi scappa
 [[90,905,.56,RO],[380,900,.56,GI],[660,905,.56,AZ],[980,900,.56,'#2f9a8f'],[200,985,.7,'#2f8a5a'],[470,990,.7,'#e0447c'],[720,985,.7,GI],[930,992,.7,RO],[80,1070,.84,AZ],[360,1078,.84,RO],[610,1074,.84,'#2f9a8f'],[880,1080,.84,'#e0447c']].forEach(function(q,k){var yr=riva(t,q[0])-18,aff=clamp((q[1]-yr)/70);if(aff>=1)return;ombrellone(q[0]+aff*70,q[1]+aff*50,q[2],q[3],aff*1.1+Math.sin(t*1.5+k)*.03)});
 [[290,950,0],[560,945,1],[800,955,2],[1010,1040,3],[160,1060,4],[500,1066,0]].forEach(function(q,k){var yr=riva(t,q[0])-26,y=Math.min(q[1],yr),sc=q[1]>yr;C.attore(B.p[q[2]],q[0]+Math.sin(t+k)*10,y,200+(q[1]-940)*.4,{passo:sc?t*13:0,b1:sc?-PI*.72:PI*.62,b2:sc?-PI*.28:PI*.36,l:140})});
 // il mare in primo piano, che mangia la spiaggia
 ['#9adbe6','#58b2d8','#3f9cc8','#2f86b4','#256f9c'].forEach(function(c,k){var f=C.festone(120+k*20,18,t*(30+k*8)*(k%2?-1:1));C.striscia(-200,1300,0,2600,c,function(x){return riva(t,x)+k*72+f(x)},{st:14,om:.16,bordo:k?8:12});
  if(k===1)[70,190,310,430].forEach(function(x,j){var T0=tSco-.35+j*.2,u=seg(t,T0,T0+.36);if(u<=0)return;scoglio(x,lerp(-200,1218,E.i(Math.min(1,u*1.15)))+(j%2)*18,1.05,{t:t,i:j,sx:.9,b:0});polvere(t,T0+.32,x,1200,'#eaf8ff',9,.9)});
  if(k===2){var ap=E.o(seg(t,tESp-.1,tESp+.5)),bx=key([[tESp,700],[tRit,480,'io'],[tGia,340],[tSco+.45,330],[tPon,560,'o'],[tEro,600],[tLev,860,'io'],[T4+.4,880]],t),by=riva(t,bx)+250+(1-ap)*400+Math.sin(t*4)*14;cavallone(bx,by,.92,t,{v:t>tSco+.4||t<tRit-.5&&0?1:-1})}});
 et(t,'la spiaggia si ritira',tESp+.1,tGia-.1,{z:92,bg:RO,c:CR});et(t,'1957',t57,tSco-.05,{z:170,bg:CR,y:470});et(t,'scogli fuori dall\'acqua',tSco+.05,tEro-.1,{z:88,bg:GI});et(t,'tocca a Levante!',tSpo,T4,{z:98,bg:RO,c:CR})}
/* ---- 4: la spiaggia sospesa, in sezione ---- */
function fondo0(x){return x<140?-90:-90+Math.pow((x-140)/900,1.15)*640}
function fondo1(x){return x<420?-90+Math.max(0,x-300)*.10:x<770?lerp(-78,250,E.sine((x-420)/350)):fondo0(x)}
var CAM4=[[T4,[1760,20,.86]],[tNav+.05,[1700,60,.92],'sine'],[tVer+.45,[640,-30,.94],'io'],[tTra-.1,[640,-10,.96],'sine'],[tSom-.2,[700,200,1.02],'io'],[tDal-.05,[700,205,1.04],'sine'],[tDal+.55,[430,-250,1.2],'io'],[tVed+.12,[440,-250,1.24],'sine'],[tLav-.05,[790,275,1.28],'io'],[tPe-.1,[790,278,1.34],'sine'],[tPq-.05,[720,255,1.0],'io'],[tFre-.12,[715,255,1.04],'sine'],[tFre+.35,[930,170,.9],'io'],[tSen-.1,[930,165,.9]],[tVis+.05,[560,-190,1.02],'io'],[DUR,[540,-200,1.06],'sine']];
function pelo(x,t){var am=lerp(8,34,1/(1+Math.exp(-(x-860)/50)));if(t<tTra)am=20;return Math.sin(x/62+t*2.6)*am*.6+Math.sin(x/140-t*2)*am*.5}
function s4(t){S.vista(CAM4,t,function(V){var x0=V.x0-40,x1=V.x1+40,i,x,tr=E.io(seg(t,tVis-.4,tVis+.4)),gr=g.createLinearGradient(0,-900,0,0);gr.addColorStop(0,tr>.5?'#f0905a':'#5fb7dc');gr.addColorStop(1,'#fdeec2');g.fillStyle=gr;g.fillRect(x0,-2400,x1-x0,5200);if(tr>0&&tr<1){g.save();g.globalAlpha=tr;g.fillStyle='#f3a468';g.fillRect(x0,-2400,x1-x0,5200);g.restore()}
 sole(lerp(V.c[0]+280,880,tr),lerp(-560,-130,tr),lerp(80,130,tr),'#fff3c8');nubi(t,[[V.c[0]-300,-600,.8],[V.c[0]+80,-680,.6]]);
 var nx=key([[T4,1780],[tNav+.05,1780],[tVer+.4,1060,'io'],[tTra-.2,1040],[tTra+.7,1700,'i']],t),su1=t<tVer-.1,vers=seg(t,tVer+.1,tVer+.3)*(1-seg(t,tTra-.3,tTra-.1));
 // acqua di fondo
 var k=E.io(seg(t,tVer+.35,tTra+.3));function f(x){return lerp(fondo0(x),fondo1(x),k)}var a=new Path2D(),xr=0;for(x=140;x<900;x+=5)if(f(x)>pelo(x,t)){xr=x;break}for(x=xr;x<=x1+60;x+=20)a.lineTo(x,pelo(x,t));for(x=x1+60;x>=xr;x-=20)a.lineTo(x,f(x)+8);a.closePath();var g2=g.createLinearGradient(0,0,0,900);g2.addColorStop(0,'#58b8d8');g2.addColorStop(1,'#1c5f8c');
 // nave draga
 if(nx<2300&&t<tDal){T(nx,-6+Math.sin(t*2)*6,1,Math.sin(t*1.6)*.02,function(){if(su1){linea([[-40,10],[-150,250],[-120,560-0]],'#4a4456',34,14);disco(-120,560,44,'#6b6478',9)}sag(P('M-330 -90 L330 -110 L270 60 L-270 60 Z'),'#a83a2a',18);g.fillStyle='#fffaf0';g.fillRect(-300,-84,596,18);box(120,-230,150,130,'#f7f2e8',9,8);box(150,-300,60,70,RO,8,4);for(i=0;i<3;i++)disco(144+i*46,-170,14,'#24365e',5);sag(P('M-280 -96 C-250 '+(-150-(t<tNav?seg(t,tSab,tNav)*70:70-seg(t,tVer,tTra)*70))+' 40 '+(-150-(t<tNav?seg(t,tSab,tNav)*70:70-seg(t,tVer,tTra)*70))+' 70 -100 Z'),'#eab54f',12);linea([[-250,-110],[-330,-260]],'#4a4456',26,12)});
  // granelli aspirati o spruzzati
  if(su1&&t>tSab-.3)for(i=0;i<9;i++){var u=((t*.9+i/9)%1),px=nx-(u<.6?lerp(120,150,u/.6):lerp(150,40,(u-.6)/.4)),py=u<.6?lerp(560,250,u/.6):lerp(250,-100,(u-.6)/.4);granello(px,py,20,t,i,0)}}
 g.strokeStyle=BO;g.lineWidth=14;g.stroke(a);g.save();g.globalAlpha=.80;g.fillStyle=g2;g.fill(a);g.restore();
 if(vers>0)for(i=0;i<16;i++){u=((t*1.1+i/16)%1);px=lerp(nx-330,300-(i%5)*40,u);py=-270-Math.sin(u*PI)*330+u*170;g.save();g.globalAlpha=vers;granello(px,py,20,t,i,0);g.restore()}
 // sabbia: profilo vecchio -> nuovo
 C.striscia(Math.floor(x0/20)*20-20,x1+20,0,2600,'#fadf96',f,{st:20,om:.12});
 g.save();var cl=new Path2D();cl.moveTo(-600,2600);for(x=-600;x<=2600;x+=20)cl.lineTo(x,fondo0(x)+lerp(46,10,k));cl.lineTo(2600,2600);cl.closePath();g.fillStyle='#d9a45c';g.fill(cl);if(k>.05){g.setLineDash([26,18]);g.lineWidth=7;g.strokeStyle='rgba(253,246,230,.8)';g.beginPath();for(x=330;x<860;x+=20)g.lineTo(x,fondo0(x)+10);g.stroke();g.setLineDash([])}g.restore();
 for(i=0;i<24;i++){x=-300+i*110;g.fillStyle='rgba(122,74,52,.30)';g.beginPath();g.ellipse(x,f(x)+130+(i*67)%180,18,11,i,0,TAU);g.fill()}
 // granelli trattenuti
 if(k>.4)for(i=0;i<8;i++){x=470+i*38;granello(x,f(x)-14+Math.sin(t*3+i)*2,20*clamp((k-.4)*3),t,i,t<tTra+.4)}
 // spiaggia con la gente
 [[-150,-88,.8,RO],[60,-90,.86,AZ]].forEach(function(q,i){ombrellone(q[0],q[1],q[2],q[3],Math.sin(t*1.3+i)*.03)});C.attore(B.p[2],-40,-86,270,{b1:PI*.62,b2:PI*.36,l:150});C.attore(B.p[0],190,-86,280,{b1:PI*.62,b2:t>tDal-.2&&t<tLav?-.12:t>tVis-.2?-PI*.3+Math.sin(t*5)*.15:PI*.3,l:150,mano:function(G,m1,m2){}});
 if(t>tDal+.1&&t<tLav){var X=246,Y=-256;T(X,Y,1,0,function(){box(-10,-15,48,30,'#2a2430',6,6);box(40,-19,20,38,'#4a4456',5,5)});g.setLineDash([22,16]);g.strokeStyle=BO;g.lineWidth=8;g.beginPath();g.moveTo(320,-256);g.lineTo(320+E.o(seg(t,tDal+.2,tVed))*700,-240);g.stroke();g.setLineDash([])}
 // gli scogli che scendono e restano sotto
 [[790,0,0],[930,0,1],[860,0,2],[826,-96,3],[912,-100,4]].forEach(function(q,j){var T0=tTra+.05+j*.26,u=seg(t,T0,T0+.55);if(u<=0)return;var by=fondo0(q[0])+(q[1])+16,y=lerp(-900,by,u<1?E.i(u):1),pe=t>tFre-.1&&t<tSen+.4,la=t>tLav-.3&&t<tPe+.2;scoglio(q[0],y,.86,{t:t,i:j,sx:pe?.9:t>tVer&&t<tDal?-.5:la?-.6:.1,b:la?0:j%3===1?'ride':0,casco:t>tDal+.6,sudore:la,braccia:(la||pe)&&j>2,r:u<1?(j%2?.5:-.5)*(1-u):0});polvere(t,T0+.5,q[0],fondo0(q[0]),'#f7e2b0',7,.7)});
 // acqua davanti, leggera
 g.save();g.globalAlpha=.22;g.fillStyle='#2f86b4';g.fill(a);g.restore();
 // l'onda cattiva che passa e si calma
 if(t>tFre-.5){var wx=key([[tFre-.5,1700],[tFre+.45,1180,'o'],[tFre+1.1,820,'io'],[tVis+.4,520,'o'],[DUR,470]],t),ks=key([[tFre+.3,.78],[tFre+1.1,.46,'io'],[tVis+.3,.30,'io'],[DUR,.28]],t);cavallone(wx,10+pelo(wx,t),ks,t,{v:-1,buona:t>tFre+.85})}});
 et(t,'1990 circa',t90-.05,tSos-.75,{z:150,bg:CR,y:470});et(t,'la «spiaggia sospesa»',tSos-.65,tNav+.2,{z:92,bg:GI});et(t,'sabbia dal largo',tVer-.1,tTra-.05,{z:98});et(t,'tutta sommersa',tSom-.3,tDal+.15,{z:112,bg:RO,c:CR});et(t,'non si vede…',tDal+.35,tLav-.15,{z:104});et(t,'…ma lavora!',tLav-.05,tPe-.1,{z:116,bg:GI});et(t,"Perché sott'acqua?",tPe,tPq-.05,{z:104,bg:RO,c:CR});et(t,'trattiene la sabbia',tTr-.05,tFre-.05,{z:96,bg:GI});et(t,'frena le onde',tFre+.05,tSen,{z:110,bg:GI});et(t,'e il mare si vede',tVis-.1,tQ-.05,{z:104})}
function prepara(){B.nuv=C.nuvola();B.pal=[['#e9b36a','#a83a2a'],['#f0c27a','#7a3b2e'],['#d9785a','#5a2f3b'],['#f2d7a0','#a83a2a']].map(function(q,i){return C.palazzo({w:[270,300,260,290][i],h:[330,400,360,300][i],c:q[0],tetto:q[1],n:3+i%2,piani:4,piatto:i%2})});B.pi=[C.pino(),C.pino({c:'#3a7a44'})];B.pio=C.pioppo();B.cab={};[RO,'#24618f',GI,'#2f8a5a'].forEach(function(c){B.cab[c]=C.sprite(200,330,function(x){C.ritaglia(x,[[P('M16 326 L16 100 L184 100 L184 326 Z'),'#fbf1da'],[P('M2 110 L100 18 L198 110 Z'),c]],14);x.fillStyle=c;for(var i=0;i<4;i++)x.fillRect(26+i*42,110,21,216);x.fillStyle='#fbf1da';x.fillRect(66,170,68,156);x.fillStyle=c;x.fillRect(73,177,54,149)},{s:1})});
 B.p=[['canotta',RO,'#24508a','corti','#2a1810',0],['gonna',GI,'#fbf1da','lunghi','#4a2412',1],['canotta','#fffaf0',RO,'ricci','#1c100c',2],['gonna','#2fa39a','#fbf1da','frangia','#8a4a20',3],['canotta','#24508a',GI,'corti','#6b4a2a',1]].map(function(q){return nuovo({tipo:q[0],c1:q[1],c2:q[2],hair:q[3],cap:q[4],pelle:q[5],scalzo:1,occhi:'gioia',bocca:'ride'})})}
function scena(t){g.fillStyle='#1f6a96';g.fillRect(0,0,1080,1920);if(t<T2)s1(t);else if(t<T3)s2(t);else if(t<T4)s3(t);else s4(t);tenda(t,T2,['#58b2d8','#3f9cc8','#2f86b4']);foglio(t,T3,SA);tenda(t,T4,['#f7d584','#f3c763','#eab54f']);
 fine(t,tQ,'Dove fai il bagno a Ostia:','Ponente o Levante?',DUR,{s1:78,s2:96});S.anello(t,DUR)}
C.avvia(DUR,function(){g=C.K.g;prepara();S.scatto(scena)},scena,{segui:SEGUI,max:21});
})();
