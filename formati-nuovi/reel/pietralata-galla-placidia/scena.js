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
function sole(x,y,r,c){g.fillStyle=c||'#fff3c8';g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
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
function fiocchi(t,n,y0,y1,f,s){var R=L.rng(s||5);for(var i=0;i<n;i++){var x=R()*1500-200,v=(t*(.25+R()*.3)+R())%1;T(function(){g.translate(x+Math.sin(t*2+i)*30,lerp(y0,y1,v));g.rotate(t*2+i);f(i)})}}
function coriandoli(t,t0,x,y,n,o){o=o||{};var u=t-t0;if(u<0||u>(o.d||1.8))return;var R=L.rng(o.s||9);for(var i=0;i<n;i++){var a=-PI*(.08+.84*R()),v=700+R()*900,px=x+Math.cos(a)*v*u*(1-u*.22),py=y+Math.sin(a)*v*u+980*u*u;T(function(){g.globalAlpha*=1-seg(u,(o.d||1.8)-.4,o.d||1.8);g.translate(px,py);g.rotate(u*8+i);g.fillStyle=[RO,GI,'#24618f','#2f8a5a','#fff6dc'][i%5];g.fillRect(-11,-7*Math.abs(Math.cos(u*9+i))-2,22,14*Math.abs(Math.cos(u*9+i))+4)})}}
function schizzi(t,t0,x,y,n,o){o=o||{};var u=t-t0;if(u<0||u>.9)return;var R=L.rng(o.s||4);for(var i=0;i<n;i++){var a=-PI*(.02+.96*R()),v=280+R()*620,px=x+Math.cos(a)*v*u,py=y+Math.sin(a)*v*u+1300*u*u;goccia(px,py,(8+R()*16)*(1-u*.7),i%3?'#5fb0d6':'#a9dcee',Math.atan2(Math.sin(a)*v+2600*u,Math.cos(a)*v)-PI/2+PI)}}
function foglio(x,y,w,h,r,righe,o){o=o||{};T(function(){g.translate(x,y);g.rotate(r||0);if(o.k)g.scale(o.k,o.k);g.fillStyle='rgba(28,10,30,.28)';g.fillRect(-w/2+7,-h/2+11,w,h);box(-w/2,-h/2,w,h,o.c||'#fffaf0',6);if(righe)righe(w,h)})}
function acqua(x0,x1,y,h,t,o){o=o||{};[['#4fa3b8',0,120,26],['#3b8ca6',46,150,-34],['#2d7690',100,180,42]].forEach(function(q,i){C.striscia(x0,x1,y+q[1]*(o.k||1),h,(o.c||[])[i]||q[0],C.festone(q[2],13+i*3,t*q[3]),{st:14,om:.18,bordo:8})})}
function chiave(x,y,s,r){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.lineJoin='round';var p=P('M-8 0 L8 0 L8 150 L44 150 L44 176 L8 176 L8 190 L52 190 L52 216 L-8 216 Z');g.strokeStyle=BO;g.lineWidth=18;g.stroke(p);g.beginPath();g.arc(0,-44,48,0,TAU);g.stroke();g.lineWidth=40;g.stroke();g.fillStyle='#f0b32e';g.fill(p);g.strokeStyle='#f0b32e';g.lineWidth=22;g.stroke();g.strokeStyle='rgba(120,70,10,.35)';g.lineWidth=5;g.beginPath();g.arc(0,-44,36,0,TAU);g.stroke()})}
function valigia(x,y,s,r,c){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.strokeStyle=INK;g.lineWidth=10;g.beginPath();g.arc(0,-92,22,PI,0);g.stroke();box(-72,-92,144,92,c||'#8a4a2f',8,10);g.fillStyle='rgba(255,240,200,.55)';g.fillRect(-46,-92,12,92);g.fillRect(34,-92,12,92)})}
function targh(t,s,x,y,z,t0,t1,o){C.strip(s,x,y,z,Object.assign({a:seg(t,t0-.08,t0+.16)*(1-seg(t,t1-.2,t1))},o||{}))}
// ondata: l'acqua passa da destra a sinistra e copre tutto a T
function ondata(t,T,d,cc){d=d||.42;var u=(t-T)/d;if(u<=-1||u>=1)return;cc=cc||['#a9dcee','#4fa3b8','#3b8ca6','#2d7690'];var X=lerp(1700,-1980,(u+1)/2),i,y;cc.forEach(function(c,k){var p=new Path2D(),a=X+k*74,b=X+1900-k*60;p.moveTo(a,-140);for(y=-140;y<=2080;y+=40)p.lineTo(a+Math.abs(Math.sin((y+k*70+t*300)/110))*-62+Math.sin(y/420+k)*70,y);for(y=2080;y>=-140;y-=40)p.lineTo(b+Math.abs(Math.sin((y+k*50-t*300)/120))*58+Math.sin(y/380+k)*60,y);p.closePath();g.fillStyle='rgba(20,30,60,.22)';T_off(p);g.strokeStyle=BO;g.lineWidth=k?9:14;g.stroke(p);g.fillStyle=c;g.fill(p)});var R=L.rng(3);for(i=0;i<40;i++)circ(X-70+R()*150,R()*1920,6+R()*18,i%2?'#fff':'#d8f0f6',0)}
function T_off(p){g.save();g.translate(-14,10);g.fill(p);g.restore()}
// le aggiunte dei burattini (cappelli, elmi) si disegnano con gli stessi attrezzi, sul foglio del burattino
(function(){var q=C.persona;C.persona=function(o){if(o&&o.extra){var e=o.extra;o=Object.assign({},o,{extra:function(x){var G=g,K_=C.K.g;g=x;C.K.g=x;x.save();e(x);x.restore();g=G;C.K.g=K_}})}return q(o)}})();
var DUR=47.8;
/* Chi era? · via Galla Placidia: una bambola di carta che cambia vestito a ogni colpo di scena */
var tPri=W('principessa'),tRap=W('rapita'),tReg=W('regina.'),tVia=W('È'),tMa=W('Ma'),tFig=W('Figlia'),tTeo=W('Teodosio,'),tCos=W('Costantinopoli'),tNel=W('Nel'),t410=W('410'),tVis=W('Visigoti'),tSac=W('saccheggiano'),tPor=W('portano'),tOst=W('ostaggio.'),tPoi=W('Poi'),tAta=W('Ataulfo'),tSp=W('sposa.'),tSi=W('Si'),tRom=W('romana,'),tDono=W('dono'),tBot=W('bottino'),tRim=W('Rimasta'),tVed=W('vedova,'),tGo=W('Goti'),tRic=W('riconsegnano'),tGra=W('grano.'),tSpo=W('Sposa'),tCst=W('Costanzo,'),tDiv=W('diventa'),tAug=W('Augusta.'),tEq=W('E'),tTro=W('trono'),tBam=W('bambino,'),tLei=W('lei'),tGov=W('governare'),tOcc=W("d'Occidente."),tE=W('E',1),tVi2=W('via',2),tAlt=W("all'altezza"),tImp=W("un'imperatrice?");
var Q1=tFig-.32,Q2=tNel-.36,Q3=tPoi-.36,Q4=tRim-.36,Q5=tSpo-.34,Q6=tEq-.34,Q7=tE-.3;
var CAPO={
 dia:function(){sag(P('M140 122 C170 92 272 92 302 122 L298 140 C262 118 180 118 144 140 Z'),GI,9);circ(221,104,13,'#5fb0d6',6)},
 got:function(){sag(P('M138 126 L128 66 L166 92 L190 46 L221 84 L252 46 L276 92 L314 66 L304 126 C262 104 180 104 138 126 Z'),'#c98a3a',11);circ(221,104,11,RO,5);circ(170,112,8,'#2f8a5a',4);circ(272,112,8,'#2f8a5a',4)},
 vel:function(c){velo(c||'#fffaf0');circ(170,86,13,'#f0a5b8',5);circ(200,70,13,'#fff',5);circ(232,68,13,'#f0a5b8',5);circ(264,80,13,'#fff',5)},
 ner:function(){velo('#2a2433')},
 aug:function(){sag(P('M134 132 L124 36 L172 76 L221 14 L270 76 L318 36 L308 132 C264 106 178 106 134 132 Z'),GI,13);circ(221,74,15,RO,6);circ(160,98,10,'#2f6bb0',5);circ(282,98,10,'#2f6bb0',5);[[134,140],[308,140]].forEach(function(q){lin([[q[0],q[1]],[q[0],q[1]+78]],GI,7);[26,52,80].forEach(function(z){circ(q[0],q[1]+z,8,'#fffaf0',3)})})},
 no:function(){}};
function velo(c){sag(P('M122 200 C108 70 176 38 222 38 C268 38 334 70 320 200 C308 128 276 104 222 104 C168 104 134 128 122 200 Z'),c,12);[0,1].forEach(function(m){T(function(){if(m){g.translate(442,0);g.scale(-1,1)}sag(P('M124 176 C96 290 92 430 74 560 C100 566 126 556 142 540 C138 420 134 300 138 210 Z'),c,10)})})}
// Galla: sprite + quello che ha in testa
function figura(x,y,h,Sp,cap,o){o=o||{};C.attore(Sp,x,y,h,o);var k=h/900;T(function(){g.translate(x,y);g.rotate(o.r||0);g.scale(k,k*(o.sy===undefined?1:o.sy));g.translate(-220,-880);CAPO[cap]()})}
function vestito(x,y,h,Sp,r,al){var k=h/900;T(function(){g.translate(x,y-h*.40);g.rotate(r);g.translate(0,h*.40);g.scale(k,k);if(al!==undefined)g.globalAlpha*=al;
  g.fillStyle='#fffdf6';[[-104,-618,52,40],[52,-618,52,40],[-152,-440,40,52],[112,-440,40,52],[-172,-190,40,56],[132,-190,40,56]].forEach(function(q){g.fillStyle='rgba(28,10,30,.22)';g.fillRect(q[0]+5,q[1]+8,q[2],q[3]);g.fillStyle='#fffdf6';g.beginPath();g.roundRect(q[0],q[1],q[2],q[3],7);g.fill()});
  g.save();g.beginPath();g.rect(-300,-582,600,570);g.clip();g.drawImage(Sp.c,-220-Sp.m,-880-Sp.m,440+2*Sp.m,900+2*Sp.m);g.restore()})}
function prepara(){g=C.K.g;function ga(o){return C.persona(Object.assign({tipo:'veste',hair:'lunghi',cap:'#5a2413',pelle:3,occhi:'aperti'},o))}
 var ab={base:{tipo:'gonna',c1:'#fdf6e6',c2:'#e6d3ba'},pri:{c1:'#2f8a7a',c2:'#f3d9a0',c3:GI},ost:{tipo:'tunica',c1:'#94836c',c2:'#75644f',c3:'#5a4a3a'},spo:{c1:'#fffaf0',c2:'#f0a5b8',c3:'#f3d9a0'},ved:{c1:'#2a2433',c2:'#4d4362',c3:'#6b5f86'},sp2:{c1:'#f6e4b8',c2:'#d98a5a',c3:GI},aug:{c1:'#6a2a86',c2:GI,c3:'#c2313a'}};
 B.g={};Object.keys(ab).forEach(function(k){B.g[k]=ga(ab[k])});B.gG={};['base','pri','spo','aug'].forEach(function(k){B.gG[k]=ga(Object.assign({},ab[k],{occhi:'gioia'}))});B.gO=ga(Object.assign({},ab.ost,{bocca:'o'}));
 function pel(x){for(var i=0;i<9;i++)circ(130+i*23,326+Math.sin(i/8*PI)*26,21,i%2?'#8a7058':'#a88a6c',0)}
 function elm(c){return function(x){pel(x);sag(P('M126 124 C124 30 318 30 316 124 C280 98 162 98 126 124 Z'),c,12);sag(P('M204 34 L238 34 L240 122 L202 122 Z'),'#c9a13a',7)}}
 B.go=[C.persona({tipo:'tunica',c1:'#5a4a3a',c2:'#8a3a2a',c3:'#3a2a20',hair:'lunghi',cap:'#c8741c',barba:'#c8741c',pelle:0,bocca:'o',extra:elm('#8f9bab')}),C.persona({tipo:'tunica',c1:'#4a5a4a',c2:'#7a6a3a',c3:'#2f3a2f',hair:'lunghi',cap:'#e0b04a',barba:'#e0b04a',pelle:0,occhi:'gioia',bocca:'ride',extra:elm('#a8896a')}),C.persona({tipo:'tunica',c1:'#6b4a5a',c2:'#4a3a4a',c3:'#3a2a30',hair:'lunghi',cap:'#5a3a20',barba:'#5a3a20',pelle:1,extra:elm('#8f9bab')})];
 function re(x){sag(P('M142 112 L134 60 L170 86 L221 40 L272 86 L308 60 L300 112 C262 92 180 92 142 112 Z'),'#c98a3a',11);circ(221,82,10,RO,5)}
 B.ata=C.persona({tipo:'tunica',c1:'#6b4a2c',c2:'#8a9a5a',c3:'#4a2c1c',hair:'lunghi',cap:'#c8741c',barba:'#c8741c',pelle:0,occhi:'aperti',extra:function(x){pel(x);re(x)}});B.atT=C.persona({tipo:'tunica',c1:'#fffaf0',c2:'#a83a5a',c3:GI,hair:'lunghi',cap:'#c8741c',barba:'#c8741c',pelle:0,occhi:'gioia',extra:re});
 B.teo=C.persona({tipo:'veste',c1:'#7a2f5a',c2:GI,c3:'#c2313a',hair:'corti',cap:'#8b8078',barba:'#8b8078',pelle:1,extra:function(x){sag(P('M136 124 C150 84 292 84 306 124 L302 142 C262 122 180 122 140 142 Z'),GI,10);circ(221,104,13,RO,5)}});
 function sol(o){return C.persona(Object.assign({tipo:'tunica',c1:'#a8282a',c2:'#d9a53a',c3:'#7a1a1a',hair:'corti',cap:'#3a241c',pelle:1,extra:function(x){sag(P('M128 130 C126 44 316 44 314 130 C274 106 168 106 128 130 Z'),'#d9a53a',12);sag(P('M150 60 C160 -6 282 -6 292 60 C262 34 180 34 150 60 Z'),RO,9)}},o))}
 B.cst=sol({occhi:'aperti',barba:'#5a3a20'});B.rom=sol({c1:'#c2503a',occhi:'gioia'});
 B.bim=C.persona({tipo:'tunica',c1:'#6a2a86',c2:GI,c3:'#c2313a',hair:'ricci',cap:'#5a2413',pelle:3,occhi:'aperti',bocca:'o',extra:function(x){sag(P('M96 150 L80 40 L144 92 L221 14 L298 92 L362 40 L346 150 C290 116 152 116 96 150 Z'),GI,14);circ(221,92,16,RO,6);circ(142,122,11,'#2f8a5a',5);circ(300,122,11,'#2f8a5a',5)}});
 B.nuv=C.nuvola();B.pio=C.pioppo();B.targa=targa('VIA','GALLA PLACIDIA');
 B.pal=[['#e8a05a','#a83a2a',320,760],['#d9785a','#5a2f3b',340,860],['#ecc479','#a83a2a',330,800],['#c9694a','#5a2f3b',330,880]].map(function(q,i){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:3,piani:6,piatto:i%2,pers:'#2f6b5a'})});
 // fondo di tessere d'oro
 B.oro=C.mk(1300,1700);var x=B.oro.getContext('2d'),R=L.rng(5);x.fillStyle='#8a5a1a';x.fillRect(0,0,1300,1700);for(var j=0;j<62;j++)for(var i=0;i<48;i++){x.fillStyle=['#e8b23a','#f3c85a','#d99a24','#f7d680','#e0a52e'][Math.floor(R()*5)];x.save();x.translate(i*28+14,j*28+14);x.rotate((R()-.5)*.22);x.fillRect(-11.5,-11.5,23,23);x.restore()}
 S.scatto(scena)}
/* il palco: assi e tende */
function palco(){C.striscia(-300,1400,1500,900,'#b5743e',function(){return 0},{bordo:9});g.fillStyle='rgba(60,25,10,.28)';for(var i=0;i<5;i++)g.fillRect(-300,[1540,1592,1660,1750,1862][i],1700,5);for(i=0;i<11;i++){g.beginPath();g.moveTo(540+(i-5)*110,1500);g.lineTo(540+(i-5)*215,1920);g.lineTo(546+(i-5)*215,1920);g.lineTo(543+(i-5)*110,1500);g.fill()}}
function tende(t){[0,1].forEach(function(m){T(function(){if(m){g.translate(1080,0);g.scale(-1,1)}for(var i=0;i<3;i++){var X=-60+i*34,w=62-i*6,o=Math.sin(t*1.1+i)*5;sag(P('M'+(X-20)+' -40 L'+(X+w)+' -40 C'+(X+w+14+o)+' 500 '+(X+w-18+o)+' 1000 '+(X+w-4)+' 1560 L'+(X-20)+' 1560 Z'),['#a81f2a','#c2313a','#8f1a24'][i],7)}})});T(function(){for(var i=0;i<9;i++)sag(P('M'+(-60+i*134)+' -60 L'+(74+i*134)+' -60 L'+(74+i*134)+' 110 C'+(50+i*134)+' '+(176+Math.sin(t+i)*4)+' '+(-36+i*134)+' '+(176+Math.sin(t+i)*4)+' '+(-60+i*134)+' 110 Z'),i%2?'#c2313a':'#a81f2a',8);g.fillStyle=GI;g.fillRect(-100,70,1300,14)})}
// fondale che cala dall'alto davanti a quello di prima
function quinta(t,T_,f){if(t<T_-.02)return;var p=seg(t,T_,T_+.55),y=T_<=0?0:lerp(-1720,0,E.back(p));T(function(){g.translate(0,y);if(p<1){lin([[200,-1200],[200,-200]],'#6b5a4a',9);lin([[880,-1200],[880,-200]],'#6b5a4a',9)}g.fillStyle='rgba(28,10,30,.35)';g.fillRect(-40,-180,1160,1712);g.beginPath();g.rect(-40,-200,1160,1710);g.clip();f(t-T_);g.fillStyle='#8a5a34';g.fillRect(-40,1494,1160,22)})}
function q0(){g.fillStyle='#2f7a74';g.fillRect(-40,-200,1160,1720);g.strokeStyle='rgba(255,255,255,.20)';g.lineWidth=3;for(var i=0;i<22;i++){g.beginPath();g.moveTo(-40+i*60,-200);g.lineTo(-40+i*60,1520);g.stroke();g.beginPath();g.moveTo(-40,-200+i*84);g.lineTo(1120,-200+i*84);g.stroke()}}
function q1(){C.raggi('#7cc3d8','#90d0e2',540,760,0,18,-60,-220,1200,1760);sole(850,560,86);[[250,520,.7],[640,440,.5]].forEach(function(n){C.put(B.nuv,n[0],n[1],{k:n[2]})});C.striscia(-60,1140,1330,300,'#3b8ca6',C.festone(120,14,20),{st:14});
 // le mura della citta': torri e merli
 box(-60,1010,1240,400,'#d9b487',12);for(var j=0;j<5;j++){g.fillStyle='rgba(168,72,44,.75)';g.fillRect(-60,1040+j*72,1240,18)}for(var i=0;i<20;i++)box(-50+i*62,972,38,42,'#d9b487',6);[[110,300],[400,250],[690,250],[970,300]].forEach(function(q){box(q[0]-70,1010-q[1],140,q[1]+400,'#e3c39a',12);for(var j=0;j<6;j++){g.fillStyle='rgba(168,72,44,.75)';g.fillRect(q[0]-70,1040-q[1]+j*90,140,16)}for(var i=0;i<3;i++)box(q[0]-72+i*54,972-q[1],36,42,'#e3c39a',6);box(q[0]-17,1080-q[1],34,64,'#4a2f3a',6,17)});C.striscia(-60,1140,1400,300,'#2d7690',C.festone(140,14,70),{st:14})}
function colonna(x,y,h,r){T(function(){g.translate(x,y);g.rotate(r);box(-44,-h,88,h,'#f1e6d2',10);for(var i=0;i<4;i++){g.fillStyle='rgba(120,90,70,.22)';g.fillRect(-32+i*18,-h+30,8,h-40)}box(-62,-h-26,124,34,'#fbf1da',9);box(-62,-18,124,30,'#fbf1da',9)})}
function fiamma(x,y,s,t,i){var f=1+.16*Math.sin(t*13+i*2);T(function(){g.translate(x,y);g.scale(s,s*f);sag(P('M-60 0 C-96 -70 -40 -110 -34 -190 C10 -150 6 -110 26 -96 C34 -120 40 -140 38 -160 C92 -100 88 -40 60 0 Z'),i%2?'#f0632a':'#e2332b',10);g.fillStyle=GI;g.fill(P('M-34 0 C-52 -44 -14 -66 -8 -110 C26 -76 48 -40 32 0 Z'))})}
function q2(u){var t=u+Q2;C.raggi('#7a2a34','#8c3340',540,900,t*.1,18,-60,-220,1200,1760);sole(210,520,90,'#f2a25a');var c=t-tSac;
 T(function(){g.translate(540,1420);var ca=E.i(seg(c,.15,.75));sag(P('M-430 -640 L0 -830 L430 -640 Z'),'#e9d9bc',12);if(ca<1||1)box(-430,-650,860,64,'#f1e6d2',10);[-360,-180,0,180,360].forEach(function(X,i){colonna(X,0,590,[0,ca*1.35,0,-ca*1.42,0][i])})});for(var i=0;i<6;i++)if(c>0)fiamma([90,300,470,680,850,1010][i],1500,E.back(seg(c,i*.07,.35+i*.07))*(1+.3*(i%2)),t,i)}
function q3(){C.raggi('#e8967a','#efa88e',540,820,0,18,-60,-220,1200,1760);sole(540,700,130,'#fff0c4');[0,1].forEach(function(m){T(function(){if(m){g.translate(1080,0);g.scale(-1,1)}box(60,640,90,900,'#fbf1da',10);for(var i=0;i<12;i++)circ(105+Math.sin(i*1.1)*34,670+i*70,24,i%3?'#5d8a3a':'#f0a5b8',6)})});g.strokeStyle=BO;g.lineWidth=92;g.beginPath();g.arc(540,660,436,PI,0);g.stroke();g.strokeStyle='#fbf1da';g.lineWidth=74;g.stroke();for(var i=0;i<17;i++){var a=PI+i*PI/16;circ(540+Math.cos(a)*436,660+Math.sin(a)*436,i%2?26:20,['#5d8a3a','#f0a5b8','#7aa845','#c2313a'][i%4],6)}C.striscia(-60,1140,1300,300,'#c96a5a',C.ondina(180,24,1))}
function q4(){C.raggi('#4a5a78','#54668a',540,760,0,18,-60,-220,1200,1760);[[200,520,.9],[820,600,1.0],[480,430,.7]].forEach(function(n){T(function(){g.globalAlpha=.55;C.put(B.nuv,n[0],n[1],{k:n[2]})})});C.striscia(-60,1140,1280,400,'#3d4c40',C.ondina(200,30,1))}
function q5(){g.drawImage(B.oro,-60,-200)}
function q6(){C.raggi('#4a2260','#58306f',540,760,0,20,-60,-220,1200,1760);[70,1010].forEach(function(X){colonna(X,1500,900,0)});g.fillStyle='#8f1a24';for(var i=0;i<7;i++){g.beginPath();g.moveTo(200+i*98,420);g.lineTo(298+i*98,420);g.lineTo(298+i*98,1500);g.lineTo(200+i*98,1500);g.fillStyle=i%2?'#8f1a24':'#a81f2a';g.fill()}sag(P('M170 430 C300 560 420 470 540 560 C660 470 780 560 910 430 L910 370 L170 370 Z'),GI,10)}
function q7(){C.raggi('#8fcadb','#a0d5e3',540,760,0,18,-60,-220,1200,1760);sole(210,560,96);[[760,470,.6]].forEach(function(n){C.put(B.nuv,n[0],n[1],{k:n[2]})});[[90,0],[370,1],[720,2],[1000,3]].forEach(function(q){C.put(B.pal[q[1]],q[0],1510,{k:.98})})}
/* il guardaroba: istante, vestito, testa, da dove arriva */
var GUA=[[-9,'base','no',0],[tPri-.05,'pri','dia',-1],[tRap+.15,'ost','no',1],[tReg-.35,'spo','got',-1],[tMa-.1,'base','no',1],[tCos-.1,'pri','dia',-1],[tOst-.15,'ost','no',1],[tSp-.1,'spo','vel',-1],[tVed-.05,'ved','ner',1],[tCst-.35,'sp2','no',-1],[tAug-.1,'aug','aug',1]];
function scena(t){
 quinta(t,0,q0);[[Q1,q1],[Q2,q2],[Q3,q3],[Q4,q4],[Q5,q5],[Q6,q6],[Q7,q7]].forEach(function(q,i,A_){if(!(A_[i+1]&&t>A_[i+1][0]+.6))quinta(t,q[0],q[1])});
 var sh=trema(t,tSac+.1,.7,16);T(function(){g.translate(sh[0],sh[1]);palco();
 // guardaroba appeso all'inizio
 if(t<Q1+.4){var a0=1-E.i(seg(t,Q1-.1,Q1+.3));[[150,1180,'pri',-.10],[935,1180,'ved',.10],[150,1750,'spo',.08],[935,1750,'aug',-.08]].forEach(function(q,i){vestito(q[0]+(i%2?1:-1)*(1-a0)*500,q[1]+Math.sin(t*2+i)*6,600,B.g[q[2]],q[3]+Math.sin(t*1.6+i)*.02)})}
 var i,gi=0;for(i=0;i<GUA.length;i++)if(t>=GUA[i][0])gi=i;var G_=GUA[gi],nx=GUA[gi+1],
  x=key([[0,540],[Q3,540],[Q3+.5,320,'io'],[Q4,320],[Q4+.5,270,'io'],[Q5,270],[Q5+.5,330,'io'],[tDiv-.05,330],[tAug,540,'io'],[Q6,540],[Q6+.5,815,'io'],[Q7,815],[Q7+.5,540,'io']],t),y=1775,h=920;
 var tra=t>tPor-.1&&t<Q3+.1,la=Math.exp(-Math.max(0,t-G_[0])*7),sy=1+.07*la*Math.cos((t-G_[0])*26),Sp=B.g[G_[1]];
 if(G_[1]==='ost'&&t>tPor-.2&&t<Q3)Sp=B.gO;if((t>tSp&&t<tRim-.3)||(t>tReg&&t<tMa-.1))Sp=B.gG.spo;if(t>tAug+.1&&t<Q6||t>tImp-.2)Sp=B.gG.aug;
 var o={b1:1.9,b2:1.2,sy:sy,r:Math.sin(t*1.8)*.012};if(gi===0||t<tPri)o.b1=2.3,o.b2=.85;
 /* 1 · Costantinopoli */
 var te=su(t,tTeo-.35,Q2+.2);if(te>0)C.attore(B.teo,205,1760,900,{sy:te,b1:2.1,b2:.35+Math.sin(t*3)*.06});
 /* 2 · i Visigoti */
 if(t>Q2){[[150,0,tVis-.25,840],[945,1,tVis-.1,820],[1010,2,tSac,760]].forEach(function(q,i){var s=su(t,q[2],Q3+.2);if(s>0&&!(tra&&i===0))C.attore(B.go[q[1]],q[0],1770+i*14,q[3],{sy:s,passo:t*7+i,b1:t>tPor?2.2:2.6+Math.sin(t*11+i)*.3,b2:t>tPor?1.0:-.5+Math.sin(t*11+i)*.3})});if(t>tSac&&t<Q3)valigiaOro(300,1800,su(t,tSac+.3,tPor+.1),t)}
 if(tra){o.r=.05+Math.sin(t*14)*.03;x+=Math.min(1,(t-tPor+.1))*70;o.b1=2.7;o.b2=-.25}
 /* 4 · la bilancia: Galla da una parte, il grano dall'altra */
 var bi=su(t,Q4+.35,Q5+.15,.55),ti=key([[Q4,.0],[tRic-.2,-.06],[tGra-.25,-.12,'sine'],[tGra+.05,.13,'o'],[tGra+.4,.10,'sine'],[Q5,.10]],t),yG=0;
 if(bi>0){T(function(){g.translate(540,1500);g.scale(1,bi);box(-20,-900,40,900,'#8a5a34',11);sag(P('M-150 16 L-90 -40 L90 -40 L150 16 Z'),'#6b4326',11);T(function(){g.translate(0,-880);g.rotate(ti);box(-330,-15,660,30,GI,11,10);circ(0,0,34,'#8a5a34',9);circ(0,0,13,GI,0)});
   [[-1,-ti],[1,ti]].forEach(function(q){var X=q[0]*310,Y=-880+Math.sin(ti)*q[0]*310;lin([[X,Y],[X-150,-10+(Y+880)]],'#c98a1e',7);lin([[X,Y],[X+150,-10+(Y+880)]],'#c98a1e',7);sag(P('M'+(X-172)+' '+(-14+Y+880)+' L'+(X+172)+' '+(-14+Y+880)+' C'+(X+120)+' '+(52+Y+880)+' '+(X-120)+' '+(52+Y+880)+' '+(X-172)+' '+(-14+Y+880)+' Z'),GI,11)})});
  if(bi>.9){y=lerp(1775,1486-Math.sin(ti)*310,E.o(seg(t,Q4+.5,Q4+.85)));h=lerp(920,760,E.o(seg(t,Q4+.5,Q4+.85)));x=230}
  var sa=su(t,tGra-.45,Q5+.1);[[0,0],[-86,0],[84,0],[-42,-104],[44,-104]].forEach(function(q,i){var s=su(t,tGra-.5+i*.07,Q5+.1,.35);if(s>0)sacco(850+q[0],1484+Math.sin(ti)*310+q[1],s,i)});
  C.attore(B.go[1],40,1790,760,{sy:su(t,tGo-.3,Q5+.1),b1:2.4,b2:-.3+Math.sin(t*6)*.12});C.attore(B.rom,1035,1790,760,{sy:su(t,tRic+.35,Q5+.1),b1:-2.9+Math.sin(t*6)*.12,b2:.8})}
 /* 6 · il trono del bambino, davanti a lei */
 var tr=su(t,tTro-.45,Q7+.1,.55);
 if(tr>0){T(function(){g.translate(430,1680);g.scale(1,tr);box(-190,-820,380,820,'#c98a1e',13,60);box(-150,-770,300,520,'#8f1a24',0,40);box(-210,-300,420,90,'#e0a33a',11,14);box(-210,-220,420,240,'#c98a1e',11);[-190,190].forEach(function(X){circ(X,-820,34,GI,9)});for(var i=0;i<4;i++)circ(-120+i*80,-90,22,i%2?RO:'#2f6bb0',7)});C.attore(B.bim,430,1500,520,{sy:su(t,tBam-.35,Q7+.1),corta:true,b1:2.5+Math.sin(t*5)*.28,b2:-.65+Math.sin(t*5)*.28})}
 if(t>tEq&&t<Q7){o.b1=t>tLei-.15?-2.72+Math.sin(t*5)*.16:2.0;o.b2=t>tLei-.15?-.7:1.2}
 if(t>tE)o.b1=2.35,o.b2=t>tAlt-.2?-.75+Math.sin(t*6)*.14:.80;
 // lo strappo dei fili: lei muove le braccia del bambino
 if(t>tLei-.05&&t<Q7){var f=E.o(seg(t,tLei-.05,tLei+.35)),hx=x-76*h/900+Math.cos(o.b1)*210,hy=y-556*h/900+Math.sin(o.b1)*210;[[300,1080],[560,1080]].forEach(function(q,i){lin([[hx,hy],[lerp(hx,q[0]+Math.sin(t*5)*18,f),lerp(hy,q[1]+(i?-1:1)*Math.sin(t*5)*26,f)]],BO,7)})}
 figura(x,y,h,Sp,G_[2],o);
 if(t>tEq&&t<Q7&&t>tLei-.15)T(function(){var a=E.back(seg(t,tGov-.2,tGov+.15));if(a>0){var hx=x+78*h/900+Math.cos(o.b2)*225,hy=y-556*h/900+Math.sin(o.b2)*225;g.translate(hx,hy);g.scale(a,a);g.rotate(.2);box(-8,-190,16,330,GI,7,8);circ(0,-206,30,GI,8);circ(0,-206,14,RO,0)}});
 // corda dell'ostaggio
 if(tra){var cx=x,cy=y-400;[[BO,24],['#c98a3a',14]].forEach(function(q){g.strokeStyle=q[0];g.lineWidth=q[1];g.lineCap='round';g.beginPath();g.moveTo(cx+60,cy);g.quadraticCurveTo(800,cy+60+Math.sin(t*9)*18,960,1370);g.stroke()});box(cx-98,cy-15,196,32,'#c98a3a',8,14);for(i=0;i<8;i++){g.fillStyle='rgba(90,50,20,.35)';g.fillRect(cx-86+i*24,cy-15,6,32)}}
 // il vestito che arriva in volo
 if(nx&&t>nx[0]-.42){var p=E.i(seg(t,nx[0]-.42,nx[0])),d=nx[3];vestito(lerp(540+d*820,x,p),lerp(1100,y,p)-Math.sin(p*PI)*160,h,B.g[nx[1]],lerp(d*1.1,0,p))}
 if(t-G_[0]<.5&&gi>0){var u=(t-G_[0])/.5;for(i=0;i<10;i++){var an=i*TAU/10;T(function(){g.globalAlpha*=1-u;g.translate(x+Math.cos(an)*(170+u*170),y-h*.45+Math.sin(an)*(230+u*170));g.rotate(an+PI/2);box(-7,-30,14,46*(1-u*.4),i%2?GI:'#fffaf0',0,6)})}}
 /* 3 · le nozze */
 if(t>Q3&&t<Q4+.4){var at=su(t,tAta-.35,tVed-.1,.45,.35),tog=t>tRom-.2;if(at>0&&t<tVed)C.attore(tog?B.atT:B.ata,765,1780,940,{sy:at,b1:-2.9+Math.sin(t*3)*.05,b2:t>tDono-.2?-.5:.9,r:Math.sin(t*1.7)*.012});if(t>tRom-.62&&t<tRom-.2){p=E.i(seg(t,tRom-.62,tRom-.2));vestito(lerp(1500,765,p),lerp(1000,1780,p)-Math.sin(p*PI)*150,940,B.atT,lerp(1.1,0,p))}
  if(t>tSp-.05&&t<tSi+.2)for(i=0;i<9;i++){var w=((t*.7+i*.23)%1),X=360+((i*157)%420);T(function(){g.translate(X+Math.sin(t*3+i)*20,1120-w*620);g.scale(.8+.3*(i%3),.8+.3*(i%3));g.globalAlpha*=Math.sin(w*PI);sag(P('M0 26 C-46 -8 -34 -44 -14 -42 C-4 -42 0 -32 0 -28 C0 -32 4 -42 14 -42 C34 -44 46 -8 0 26 Z'),i%2?RO:'#f0a5b8',8)})}
  var bo=su(t,tBot-.6,Q4+.2,.5);if(bo>0)tesoro(545,1850,bo,t)}
 /* 5 · Costanzo */
 var cs=su(t,tCst-.4,tAug+.1,.45,.3);if(cs>0)C.attore(B.cst,770,1780,940,{sy:cs,b1:-2.9,b2:-.6+Math.sin(t*5)*.08});
 if(t>tAug-.05&&t<Q6)coriandoli(t,tAug,540,1100,46,{d:1.3});
 });
 tende(t);
 /* scritte */
 var v=E.i(seg(t,tPri-.35,tPri));if(v<1)T(function(){g.translate(0,-v*900);C.strip('Pietralata, a Casal Bruciato',540,408,74,{r:-.02});C.lettere('CHI ERA',540,590,146,['#fff6dc',GI,'#f0a5b8'],{max:800,st:1.04,t:t,balla:1});C.lettere('GALLA?',540,740,166,[GI,'#fff6dc','#f0a5b8'],{max:860,st:1.04,t:t,balla:1})});
 targh(t,'principessa',540,450,116,tPri+.05,tRap+.05,{f:'Fel',it:1,r:-.02});targh(t,'rapita',540,450,140,tRap+.2,tReg-.4,{bg:RO,c:'#fff6dc',r:-.03});targh(t,'regina dei Goti!',540,450,116,tReg-.1,tVia-.1,{bg:GI,r:.02});
 var a=E.back(seg(t,tVia-.1,tVia+.4)),b=E.i(seg(t,Q1-.15,Q1+.2));if(t>tVia-.1&&b<1)T(function(){g.translate(540,lerp(-400,430,a)-b*900);g.rotate(Math.sin((t-tVia)*5)*.05*Math.exp(-(t-tVia)*1.2));C.put(B.targa,0,170,{k:.86})});
 targh(t,"figlia dell'imperatore",540,540,92,W("dell'imperatore"),Q2-.05,{r:-.02});targh(t,'Teodosio',540,662,120,tTeo,Q2-.05,{f:'Fel',it:1,bg:GI,r:.015});
 targh(t,'410',540,500,250,t410,tPor-.1,{bg:RO,c:'#fff6dc',r:-.03});targh(t,'Roma saccheggiata',540,665,84,tSac,tPor-.1,{r:.015});targh(t,'Ostaggio!',540,470,150,tOst-.1,Q3-.02,{bg:INK,c:'#fff6dc',r:-.03});
 targh(t,'Il re Ataulfo',540,440,110,tAta-.1,tSi-.1,{f:'Fel',it:1,r:-.02});targh(t,'la sposa',560,560,120,tSp-.1,tSi-.1,{bg:RO,c:'#fff6dc',r:.02});targh(t,'si veste alla romana',540,440,94,tRom-.25,tDono-.1,{r:-.02});targh(t,'Il dono di nozze:',500,440,94,tDono,Q4-.02,{r:-.02});targh(t,'il bottino di Roma',560,555,98,tBot-.1,Q4-.02,{bg:GI,r:.02});
 targh(t,'vedova',540,450,130,tVed,tRic-.1,{bg:INK,c:'#fff6dc',f:'Fel',it:1,r:-.02});targh(t,'restituita ai Romani',540,440,92,tRic,Q5-.02,{r:-.02});targh(t,'in cambio di grano',560,552,96,W('cambio'),Q5-.02,{bg:GI,r:.02});
 targh(t,'il generale Costanzo',540,440,92,tCst-.1,tDiv-.12,{f:'Fel',it:1,r:-.02});targh(t,'AUGUSTA!',540,480,170,tAug-.05,Q6-.02,{bg:'#6a2a86',c:GI,r:-.03});
 targh(t,'il figlio, bambino',540,440,98,tTro,tLei-.12,{r:-.02});targh(t,'ma governa lei',540,440,120,tLei,Q7-.02,{bg:RO,c:'#fff6dc',r:-.02});targh(t,"l'Impero d'Occidente",560,560,84,tOcc-.3,Q7-.02,{bg:GI,r:.02});
 if(t>tE)domanda(t,[['Via Galla Placidia:',tVi2],["è all'altezza",tAlt],["di un'imperatrice?",tImp-.05]],tImp+.95,440,96);
 S.anello(t,DUR)}
function sacco(x,y,s,i){T(function(){g.translate(x,y);g.scale(s,s);sag(P('M-54 0 C-66 -40 -54 -90 -26 -100 L26 -100 C54 -90 66 -40 54 0 Z'),i%2?'#d9b27a':'#c99a5a',9);box(-28,-112,56,16,'#8a5a34',5,6);[-14,0,14].forEach(function(z,k){T(function(){g.translate(z,-112);g.rotate(z*.02);lin([[0,0],[0,-44]],'#c98a1e',5);for(var j=0;j<3;j++){g.fillStyle=GI;[-1,1].forEach(function(m){g.beginPath();g.ellipse(m*7,-22-j*13,5,9,m*.5,0,TAU);g.fill()})}})})})}
function valigiaOro(x,y,s,t){if(s>0)T(function(){g.translate(x,y);g.scale(s,s);sag(P('M-110 0 C-130 -70 -100 -140 -50 -156 L50 -156 C100 -140 130 -70 110 0 Z'),'#a87a4a',10);box(-46,-172,92,22,'#6b4326',6,8);circ(-30,-186,24,GI,6);circ(20,-196,28,'#f6cb58',6);sag(P('M40 -180 L56 -236 L84 -236 L70 -176 Z'),GI,6)})}
function tesoro(x,y,s,t){T(function(){g.translate(x,y);g.scale(s,s);[[-150,-70,46],[-60,-96,54],[50,-90,50],[140,-66,44],[0,-150,50],[-90,-160,38],[100,-150,40]].forEach(function(q,i){circ(q[0],q[1],q[2],i%2?GI:'#e0a02c',8);g.strokeStyle='rgba(120,70,10,.45)';g.lineWidth=5;g.beginPath();g.arc(q[0],q[1],q[2]*.66,0,TAU);g.stroke()});sag(P('M-36 -190 C-70 -250 -40 -290 -30 -320 L30 -320 C40 -290 70 -250 36 -190 Z'),'#f6cb58',9);box(-190,-70,380,110,'#8a4a2f',11,10);g.fillStyle=GI;[-150,130].forEach(function(X){g.fillRect(X,-70,20,110)});C.strip('ROMA',0,-12,82,{bg:RO,c:'#fff6dc',f:'Osw'});for(var i=0;i<6;i++){var u=(t*1.4+i*.17)%1;T(function(){g.translate(-160+i*64,-190-(i%3)*60);g.scale(1-u,1-u);sag(P('M0 -28 L7 -7 L28 0 L7 7 L0 28 L-7 7 L-28 0 L-7 -7 Z'),'#fff3b0',4)})}})}
C.avvia(DUR,prepara,scena,{segui:tCos-.5,max:22,muti:function(w){return w[1]>=tE-.05}});
})();
