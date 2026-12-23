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
var DUR=41.3;
/* Scritto qui · La Storia: lo stanzone degli sfollati, con la gatta Rossella che fa da guida */
var tBo=W('bomba'),tDi=W('distrutto'),tCa=W('casa:'),tId=W('Ida'),tUs=W('Useppe'),tSt=W('stanzone'),tSf=W('sfollati.'),tFam=W('famiglia'),tNu=W('numerosa'),tMi=W('I'),tMil=W('Mille.'),tE=W('E'),tVe=W('vecchio'),tCo=W('comunista,'),tUs2=W('Useppe',1),tEp=W('Eppetondo.'),tHa=W('Ha'),tGa=W('gatta,'),tRo=W('Rossella:'),tDo=W('doveva'),tRu=W('Russia.'),tPo=W('Poi'),tRa=W('ragazzo.'),tDic=W('Dice'),tCar=W('Carlo,'),tStu=W('studente'),tBol=W('Bologna.'),tMa=W('Ma'),tNo=W('notte'),tIn=W('incubi.'),tE2=W('E',1),tNon=W('non'),tCar2=W('Carlo.'),tQue=W('Questa'),tLa=W('Storia,'),tEl=W('Elsa'),tEt=W('E',2),tPi=W('Pietralata,',1),tChi=W('chi'),tRac=W('raccontato'),tGu=W('guerra?');
var P2=1.62,P3=tId-.2,P4=tE-.2,P5=tPo-.2,P6=tMa-.2,T6=tQue-.2,T7=tEt-.06;
function prepara(){g=C.K.g;
 function p(o){return C.persona(o)}
 var id={tipo:'gonna',c1:'#5b6b8a',c2:'#c9b48a',hair:'lunghi',cap:'#4a3a34',pelle:0},us={tipo:'canotta',c1:'#f4efe2',c2:'#7a5a3a',hair:'ricci',cap:'#5a3a20',pelle:0};
 B.ida=p(Object.assign({occhi:'aperti'},id));B.idaO=p(Object.assign({occhi:'aperti',bocca:'o'},id));B.us=p(Object.assign({occhi:'aperti'},us));B.usG=p(Object.assign({occhi:'gioia',bocca:'ride'},us));
 B.ep=p({tipo:'giacca',c1:'#6b5a4a',c2:'#4a4038',c3:'#f0e2c2',crav:RO,hair:'corti',cap:'#d8d2c8',barba:'#d8d2c8',pelle:1,hat:'coppola',hatc:'#4c4a52',hatc2:'#34323a',occhi:'gioia'});
 var ca={tipo:'giacca',c1:'#3f4a5e',c2:'#2f2a34',c3:'#e9dcc4',crav:0,hair:'ricci',cap:'#1d1722',pelle:0};B.ca=p(Object.assign({occhi:'aperti'},ca));B.caS=p(Object.assign({bocca:'giu',sop:1},ca));
 B.mi=[['gonna','#c2503a','#f3b73b','velo','#2f6b5a',1],['giacca','#7a8a5a','#4a4038','corti','#2a1712',2],['canotta','#f4efe2','#24618f','ricci','#2a1712',1],['gonna','#7a3f6a','#fff3da','lunghi','#2a1712',0],['canotta','#e8b23a','#5b6b78','corti','#5a3a20',1],['giacca','#a8583a','#3a3040','corti','#8b8078',1],['gonna','#2f8a7a','#f3d9a0','frangia','#5a2413',0],['canotta','#c9694a','#3a5240','ricci','#c8741c',3]].map(function(q,i){return p({tipo:q[0],c1:q[1],c2:q[2],c3:'#fffaf0',crav:0,hair:q[3],cap:q[4],pelle:q[5],occhi:i%3?'gioia':'aperti',bocca:i%2?'ride':undefined,barba:i===5?'#8b8078':null})});
 B.nuv=C.nuvola();
 B.cas=C.palazzo({w:520,h:800,c:'#e0b06a',tetto:'#a8432e',n:4,piani:5,pers:'#6b4326'});B.v=[C.palazzo({w:330,h:640,c:'#c98a6a',tetto:'#7a3b2e',n:3,piani:5,piatto:1}),C.palazzo({w:320,h:700,c:'#b9a07a',tetto:'#5a3a34',n:3,piani:5})];
 B.not=[['#4f5a7a','#1d2140'],['#5a4a6e','#2a1a3c']].map(function(q,i){return C.palazzo({w:300,h:520,c:q[0],tetto:q[1],n:3,piani:4,piatto:i,luce:function(a,b){return(a+b+i)%4===0}})});
 S.scatto(scena)}
// la gatta: x,y = zampe; s=1 circa 260 px
function gatta(x,y,s,t,o){o=o||{};var w=o.cam?Math.sin(t*11):0;T(function(){g.translate(x,y);g.scale(o.mir?-s:s,s);var c='#d9772a',c2='#b85a1a';
 if(o.siede){g.strokeStyle=BO;g.lineCap='round';g.lineWidth=34;g.beginPath();g.moveTo(50,-14);g.quadraticCurveTo(130,-10,118,-70+Math.sin(t*3)*14);g.stroke();g.strokeStyle=c2;g.lineWidth=20;g.stroke();sag(P('M-58 0 C-72 -80 -46 -150 0 -154 C46 -150 78 -70 64 0 Z'),c,12);[[-26,0],[20,0]].forEach(function(q){sag(P('M'+(q[0]-16)+' 4 L'+(q[0]-14)+' -40 L'+(q[0]+18)+' -40 L'+(q[0]+20)+' 4 Z'),c,7)});g.fillStyle='#f6e2c4';g.beginPath();g.ellipse(-2,-78,26,46,0,0,TAU);g.fill();testaG(-2,-196,t,o)}
 else{g.strokeStyle=BO;g.lineCap='round';g.lineWidth=34;g.beginPath();g.moveTo(104,-104);g.quadraticCurveTo(170,-130,158,-206+Math.sin(t*4)*14);g.stroke();g.strokeStyle=c2;g.lineWidth=20;g.stroke();[[-74,w],[-48,-w],[62,-w],[88,w]].forEach(function(q){lin([[q[0],-60],[q[0]+q[1]*22,0]],BO,34);lin([[q[0],-60],[q[0]+q[1]*22,0]],c2,21)});sag(P('M-104 -64 C-116 -126 -60 -146 0 -142 C70 -146 124 -132 118 -74 C112 -38 -88 -34 -104 -64 Z'),c,12);[-30,6,42,76].forEach(function(z){lin([[z,-138],[z-8,-104]],c2,10)});testaG(-116,-150,t,o)}})}
function testaG(x,y,t,o){T(function(){g.translate(x,y);g.rotate(Math.sin(t*2.2)*.05+(o.testa||0));var c='#d9772a',c2='#b85a1a';sag(P('M-52 -14 L-54 -72 L-22 -48 C-8 -52 8 -52 22 -48 L54 -72 L52 -14 C52 26 26 44 0 44 C-26 44 -52 26 -52 -14 Z'),c,12);[-14,0,14].forEach(function(z){lin([[z,-46],[z*.8,-26]],c2,7)});var bl=((t*.4)%1)>.95?.12:1;[-1,1].forEach(function(m){T(function(){g.translate(m*22,-6);g.scale(1,bl);circ(0,0,12,'#e9f0a0',0);g.fillStyle=NEG;g.beginPath();g.ellipse(0,0,4.5,10,0,0,TAU);g.fill()});lin([[m*18,18],[m*58,10]],'rgba(255,255,255,.8)',3);lin([[m*18,22],[m*58,26]],'rgba(255,255,255,.8)',3)});sag(P('M-8 8 L8 8 L0 18 Z'),'#f0a5b8',0);if(o.fiocco)T(function(){g.translate(0,52);sag(P('M0 0 L-34 -18 L-34 18 Z M0 0 L34 -18 L34 18 Z'),RO,8);circ(0,0,9,GI,5)})})}
var NEG='#2a1a2c';
/* lo stanzone: muro alto, finestre, lampadine, lenzuola stese */
function stanzone(k,t,o){o=o||{};C.inpiedi(k,1330,function(){g.fillStyle=o.c||'#c4a878';g.fillRect(-900,-600,2900,1950);var R=L.rng(6),i;for(i=0;i<34;i++){g.fillStyle='rgba(90,50,30,'+(.05+R()*.07)+')';g.beginPath();g.ellipse(-700+R()*2500,200+R()*1100,60+R()*150,24+R()*70,R()*3,0,TAU);g.fill()}g.fillStyle=o.z||'#8a6a4a';g.fillRect(-900,1130,2900,220);g.fillStyle=BO;g.fillRect(-900,1122,2900,9);
  [-560,-120,320,760,1200,1640].forEach(function(X,i){box(X,560,210,250,o.v||'#9fc4d0',12);lin([[X+105,560],[X+105,810]],BO,9);lin([[X,680],[X+210,680]],BO,9);if(i%2){lin([[X+20,580],[X+90,660]],'rgba(255,255,255,.8)',5)}});
  for(i=0;i<9;i++){g.fillStyle='#6b4326';g.fillRect(-860+i*320,-600,40,1000)}g.fillStyle='#6b4326';g.fillRect(-900,360,2900,44);g.fillStyle='rgba(28,10,30,.25)';g.fillRect(-900,404,2900,14)})}
function lampada(x,t,on){T(function(){g.translate(x,400);g.rotate(Math.sin(t*1.4+x)*.05);lin([[0,0],[0,190]],INK,5);if(on){g.fillStyle='rgba(255,225,130,.26)';g.beginPath();g.arc(0,230,120,0,TAU);g.fill()}circ(0,220,27,on?'#ffe59a':'#8a8478',7);box(-14,180,28,24,'#4a4a54',4)})}
function lenzuola(k,x0,x1,y,t,cc){T(function(){g.translate(0,y);lin([[x0,0],[(x0+x1)/2,40],[x1,0]],BO,6);var n=cc.length,w=(x1-x0)/n;cc.forEach(function(c,i){var X=x0+w*(i+.08),W_=w*.84,o=Math.sin(t*1.6+i)*8;sag(P('M'+X+' 22 L'+(X+W_)+' 22 L'+(X+W_+o)+' 330 Q'+(X+W_*.5+o)+' 350 '+(X+o)+' 330 Z'),c,9);[X+14,X+W_-14].forEach(function(z){box(z-6,8,12,34,'#b5651d',3)})})})}
function materasso(x,y,s,c){T(function(){g.translate(x,y);g.scale(s,s);box(-220,-60,440,60,'#f4efe2',10,20);for(var i=0;i<9;i++){g.fillStyle=c||'#7aa6c9';g.fillRect(-204+i*48,-60,15,60)}box(-214,-96,110,46,'#fffaf0',8,18)})}
function terra(c1,c2){C.striscia(-900,2200,1340,900,c1||'#a87a50',C.ondina(300,3,1));C.striscia(-900,2200,1560,900,c2||'#94683f',C.ondina(260,4,2))}
/* 1 · titolo */
function s1(t,k){cam(t,{z:[[0,1],[P2+.2,1.05,'sine']]},function(){stanzone(1,t,{c:'#7a6a78',z:'#574a5c',v:'#3a4468'});lampada(200,t,1);lampada(880,t,1);terra('#6b5a66','#5a4a58');
  // un ragazzo di spalle, senza nome
  C.attore(B.caS,540,1720,900,{b1:1.9,b2:1.2,r:Math.sin(t*2)*.012});T(function(){g.translate(540,1330);g.rotate(-.05+Math.sin(t*2)*.02);foglio(0,0,250,130,0,null);txt('???',0,34,104,RO,{f:'Osw',ls:8})});gatta(235,1745,1.15,t,{siede:1,fiocco:1,testa:.06})});
 C.strip('Pietralata, 1943',540,402,92,{r:-.025});C.lettere('CHI È',540,628,150,['#fff6dc',GI],{max:700,st:1.04,t:t,balla:1});C.lettere('CARLO?',540,786,170,[RO,'#fff6dc',GI],{max:860,st:1.03,t:t,balla:1})}
/* 2 · la casa distrutta */
function s2(t,k){var bo=tDi+.05,sh=trema(t,bo,.8,26),u=t-bo,gi=E.i(seg(t,bo+.05,bo+.75));cam(t,{z:[[P2,1],[bo-.02,1.07,'sine'],[bo+.15,1.0,'o'],[P3,1.04,'sine']]},function(){g.translate(sh[0],sh[1]);cielo(k,'#c96a4a','#d57a58',540,780,t);
  C.inpiedi(k,1330,function(){sole(840,620,90,'#f7d28a');[[180,520,.7],[660,440,.6]].forEach(function(n,i){T(function(){g.globalAlpha=.7;C.put(B.nuv,n[0]+Math.sin(t+i)*14,n[1],{k:n[2]})})});
   // gli aerei, lontani
   for(var i=0;i<3;i++)T(function(){g.translate(lerp(1350,-250,seg(t,P2-.2+i*.12,P3+.2+i*.12)),560+i*70);g.scale(.8,.8);sag(P('M-70 0 L-40 -10 L70 -6 L88 -34 L98 -34 L92 6 L-40 12 Z M-10 -4 L30 -70 L52 -70 L26 0 Z M-10 4 L26 62 L48 62 L26 4 Z'),'#3a3a4c',8)})});
  C.inpiedi(k,1390,function(){C.put(B.v[0],110,1390,{k:1});C.put(B.v[1],980,1390,{k:1});C.put(B.cas,545,1400,{k:1,sy:Math.max(.10,1-gi*.88),sk:gi*.12})});
  // la bomba che cade
  if(t<bo&&t>tBo-.25)T(function(){var p=E.i(seg(t,tBo-.25,bo));g.translate(lerp(640,545,p),lerp(300,820,p));g.rotate(.15);sag(P('M-30 -50 C-34 10 -16 60 0 76 C16 60 34 10 30 -50 Z'),'#3a3a4c',9);sag(P('M-34 -50 L-44 -96 L44 -96 L34 -50 Z'),'#5a5a6c',8)});
  if(u>0&&u<1){var s=E.o(clamp(u/.25))*(1-seg(u,.4,.8));if(s>0)T(function(){g.translate(545,900);g.rotate(u*.4);g.scale(s,s);[[430,BO],[404,'#e2332b'],[290,'#f0932b'],[180,GI]].forEach(function(z,kk){var p=new Path2D(),R=L.rng(kk+3);for(var i=0;i<26;i++){var a=i*TAU/26,r=z[0]*(i%2?.62:1)*(.9+R()*.2);p[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}p.closePath();g.fillStyle=z[1];g.fill(p)})})}
  if(u>.1)for(i=0;i<14;i++){var R=L.rng(i+2),v=clamp((u-.1-R()*.3)/1.3);if(v>0&&v<1)circ(220+R()*660,1400-v*(120+R()*260),(30+R()*50)*(.4+v),'rgba(235,220,196,'+(.85*(1-v))+')',0)}
  terra('#a87a5a','#946a4c');
  if(u>.3){for(i=0;i<9;i++){var RR_=L.rng(i+9);box(330+i*50+RR_()*20,1420+RR_()*46,44+RR_()*30,28,['#e0b06a','#c98a5a','#a8432e'][i%3],6)}}
  C.attore(t>bo?B.idaO:B.ida,235,1760,860,{sy:su(t,P2+.25),b1:t>bo?2.7:2.0,b2:t>bo?-.4:1.1});C.attore(B.us,420,1780,500,{sy:su(t,P2+.35),corta:true,b1:2.2,b2:t>bo?-2.6:1.0});
  valigia(860,1780,1.5,-.04,'#8a4a2f')});
 targh(t,'una bomba',480,450,124,tBo,P3-.02,{r:-.025});targh(t,'sulla casa',600,575,124,tDi+.12,P3-.02,{bg:RO,c:'#fff6dc',r:.02})}
/* 3 · lo stanzone, e i Mille */
function s3(t,k){var mill=t>tFam-.4,x=key([[P3,520],[tFam-.35,540],[tNu,1400,'io'],[P4,1420]],t);
 cam(t,{x:x,z:[[P3,1.02],[tSf,1.05,'sine'],[tNu,.98,'io'],[tMi,.94,'sine'],[tMil+.2,1.06,'o'],[P4,1.08]]},function(){stanzone(k,t);[80,540,1000,1460,1900].forEach(function(X){lampada(X,t,1)});
  C.inpiedi(k,1330,function(){lenzuola(k,-160,620,880,t,['#fffaf0','#c9d8e0','#f0d9b8'])});terra();
  materasso(860,1520,.95,'#c96a5a');
  C.attore(B.ida,330,1760,880,{sy:su(t,P3+.25),b1:2.1,b2:.9});C.attore(B.us,560,1785,520,{sy:su(t,tUs-.35),corta:true,b1:2.4+Math.sin(t*5)*.2,b2:-.5+Math.sin(t*5)*.2});C.put&&valigia(150,1790,1.3,.03,'#8a4a2f');
  gatta(key([[tSt-.3,1250],[tSf+.5,780,'sine'],[tFam,800],[tNu+.2,1020,'io']],t),1800,.95,t,{cam:t<tSf+.4||t>tFam,mir:t>tFam-.1,fiocco:1});
  // I Mille: sempre di più
  if(mill){var R=L.rng(3),n=0,r,i;for(r=0;r<5;r++){var y=[1370,1450,1540,1650,1800][r],h=[330,390,470,570,690][r],m=[9,8,7,6,5][r];for(i=0;i<m;i++){n++;var X=1400+(i-(m-1)/2)*[118,132,150,178,214][r]+(r%2)*20,t0=tFam-.1+((n*37)%35)/35*(tMil-tFam-.05),q=B.mi[(i*3+r*5)%8],gi=(i*3+r*5)%8;var s=su(t,t0,undefined,.35);if(s>0)C.attore(q,X,y,h*(gi===2||gi===4||gi===7?.74:1),{sy:s,b1:t>tMil?2.6+Math.sin(t*10+n)*.3:1.95,b2:t>tMil?-.5+Math.sin(t*10+n)*.3:1.2,corta:gi===2||gi===4||gi===7})}}}
 });
 targh(t,'Ida e Useppe',540,450,112,tId,tSt-.12,{f:'Fel',it:1,r:-.02});targh(t,'uno stanzone',500,445,116,tSt,tFam-.35,{r:-.025});targh(t,'di sfollati',600,565,110,tSf-.15,tFam-.35,{bg:GI,r:.02});
 targh(t,'una famiglia',480,445,110,tFam,tMi-.12,{r:-.02});targh(t,'così numerosa…',580,562,92,tNu-.1,tMi-.12,{f:'Fel',it:1,r:.015});targh(t,'I MILLE!',540,490,190,tMi+.1,P4-.02,{bg:RO,c:'#fff6dc',r:-.03})}
/* 4 · Eppetondo e la gatta */
function s4(t,k){var ga=t>tHa-.15;cam(t,{x:[[P4,540],[tHa-.15,540],[tGa,470,'io'],[P5,460]],y:[[P4,960],[tHa-.15,960],[tGa,1230,'io'],[P5,1240]],z:[[P4,1.0],[tEp,1.06,'sine'],[tHa-.15,1.06],[tGa,1.42,'io'],[P5,1.5,'sine']]},function(){stanzone(k,t,{c:'#b9a27a'});lampada(270,t,1);lampada(860,t,1);C.inpiedi(k,1330,function(){lenzuola(k,-40,420,900,t,['#c96a5a','#fffaf0'])});terra();
  // il banchetto da marmista: martello e scalpello
  T(function(){g.translate(850,1640);g.scale(1,su(t,tVe-.2));box(-170,-150,340,26,'#8a5a34',9);box(-150,-124,24,126,'#6b4326',6);box(126,-124,24,126,'#6b4326',6);box(-60,-216,120,64,'#f1ece2',9,4);lin([[90,-160],[140,-220]],'#6b3a24',14);box(120,-248,54,30,'#7b7f8c',7,4)});
  C.attore(B.ep,690,1770,900,{sy:su(t,P4+.25),b1:t>tEp-.1&&!ga?-2.4+Math.sin(t*6)*.14:2.1,b2:1.0,r:Math.sin(t*1.8)*.014});C.attore(t>tUs2-.2?B.usG:B.us,250,1780,560,{sy:su(t,tUs2-.45),corta:true,b1:2.4,b2:-.55+Math.sin(t*8)*.18});
  gatta(key([[tE,1250],[tCo,1000,'sine'],[tHa-.2,960],[tGa,440,'io']],t),1795,ga?1.25:.95,t,{cam:t<tCo||(t>tHa-.2&&t<tGa),siede:t>=tGa,fiocco:1})
 });
 targh(t,'un vecchio',480,540,112,tVe,tUs2-.15,{r:-.02});targh(t,'comunista',590,658,112,tCo,tUs2-.15,{bg:RO,c:'#fff6dc',r:.02});targh(t,'«Eppetondo!»',500,560,136,tEp,tHa-.1,{f:'Fel',it:1,r:-.04});
 // il cartellino della gatta
 if(ga){var a=E.back(seg(t,tRo-.15,tRo+.2)),fl=seg(t,tDo-.05,tRu-.05),q=E.io(fl);if(a>0)T(function(){g.translate(540,520);g.scale(a,a);g.rotate(-.03+Math.sin(t*3)*.02);lin([[-330,-10],[-440,-90]],'#c98a3a',8);T(function(){g.scale(1,Math.max(.03,Math.abs(1-2*q)));g.fillStyle='rgba(28,10,30,.3)';g.fillRect(-340+9,-86+14,680,176);box(-340,-86,680,176,q<.5?'#f6e4b8':RO,11,22);circ(-300,2,15,'#5a3a2a',5);txt(q<.5?'Rossella':'Russia',20,46,140,q<.5?INK:'#fff6dc',{max:560,f:q<.5?'Fel':'Abr',it:q<.5?1:0})})});targh(t,'doveva chiamarsi',540,392,70,tDo,P5-.02,{r:-.012})}}
/* 5 · arriva un ragazzo */
function s5(t,k){var ap=E.o(seg(t,tPo+.1,tPo+.7)),ex=key([[tPo+.3,860],[tDic,560,'sine']],t);cam(t,{x:[[P5,640],[tDic,540,'io'],[P6,540]],z:[[P5,1.02],[tDic+.2,1.08,'io'],[P6,1.12,'sine']]},function(){stanzone(k,t,{c:'#a8947a'});lampada(180,t,1);terra();
  // la porta che si apre
  T(function(){g.translate(860,1400);g.scale(1,k);box(-150,-640,300,640,'#ffe9a8',14);g.fillStyle='rgba(255,233,168,.30)';g.beginPath();g.moveTo(-150,0);g.lineTo(150,0);g.lineTo(60,520);g.lineTo(-560,520);g.fill();T(function(){g.translate(150,0);g.scale(Math.max(.10,1-ap*.86),1);box(-300,-640,300,640,'#6b4326',12);box(-262,-590,224,240,'#5a3620',0,8);box(-262,-300,224,250,'#5a3620',0,8);circ(-258,-320,13,GI,5)})});
  materasso(170,1560,.8,'#7aa6c9');
  C.attore(B.ca,ex,1770,900,{sy:su(t,tPo+.25,undefined,.4),passo:t<tDic?t*8:0,b1:2.0,b2:t>tDic?-.55+Math.sin(t*4)*.06:1.1,mano:t>tStu-.2?function(gg,m1,m2){if(m1)T(function(){g.translate(m1[0]-6,m1[1]+26);g.rotate(-.08);[['#c2503a',0],['#24618f',-34],[GI,-66]].forEach(function(q){box(-66,q[1]-28,132,32,q[0],7,4)})})}:null});
  gatta(230,1790,1.1,t,{siede:1,fiocco:1,testa:-.05});C.attore(B.usG,960,1790,500,{sy:su(t,tCar-.3),corta:true,b1:-2.6+Math.sin(t*8)*.15,b2:1.0})});
 targh(t,'un ragazzo',540,450,124,tRa-.1,tDic-.05,{f:'Fel',it:1,r:-.02});
 var a=E.back(seg(t,tDic+.05,tDic+.4))*(1-E.i(seg(t,P6-.15,P6+.1)));if(a>0)T(function(){g.translate(540,540);g.scale(a,a);g.rotate(.015);foglio(0,0,760,290,0,null,{c:'#f4ead0'});g.fillStyle='#24618f';g.fillRect(-380,-145,760,56);txt('DICE DI CHIAMARSI',0,-103,40,'#fff6dc',{f:'Osw',ls:6});if(t>tCar-.06)txt('Carlo',0,20,130,INK,{f:'Fel',it:1});if(t>tStu-.06)txt('studente'+(t>tBol-.4?' di Bologna':''),0,104,66,'#8a4a2f',{f:'Fel',it:1,max:660})})}
/* 6 · la notte */
function s6(t,k){var st=t>tNon-.05;cam(t,{z:[[P6,1.02],[tIn,1.10,'sine'],[tE2,1.10],[tCar2,1.18,'io'],[T6,1.2]],y:[[P6,960],[T6,985]]},function(){stanzone(k,t,{c:'#3d3a5c',z:'#2f2c48',v:'#22284a'});C.inpiedi(k,1330,function(){circ(870,680,54,'#fbe3b4',0);circ(894,664,48,'#22284a',0)});lampada(180,t,0);lampada(900,t,0);terra('#38344f','#2f2b44');
  // l'incubo: una nuvola nera con gli occhi
  var a=su(t,tNo-.1,undefined,.6);if(a>0)T(function(){g.translate(560,880+Math.sin(t*3)*12);g.scale(a*1.05,a*1.05);sag(P('M-330 120 C-430 110 -420 -30 -320 -40 C-330 -160 -180 -200 -110 -130 C-60 -230 120 -230 160 -120 C250 -190 380 -110 340 0 C430 30 410 140 300 130 C200 170 60 150 0 140 C-120 170 -240 160 -330 120 Z'),'#17131f',14);[[-190,-20,.9],[60,-60,1.15],[230,30,.75],[-40,60,.7]].forEach(function(q,i){var b=((t*.8+i*.31)%1)>.9?.1:1;T(function(){g.translate(q[0],q[1]);g.scale(q[2],q[2]);[-1,1].forEach(function(m){T(function(){g.translate(m*36,0);g.rotate(m*.35);g.scale(1,b);g.fillStyle='#f0c83a';g.beginPath();g.ellipse(0,0,25,14,0,0,TAU);g.fill();circ(Math.sin(t*3+i)*7,0,7,'#17131f',0)})})})});[[-120,190,28],[-160,250,18]].forEach(function(q){circ(q[0],q[1],q[2],'#17131f',8)})});
  // lui dorme, agitato
  materasso(500,1700,1.55,'#5a6a94');var ag=Math.sin(t*15)*.02*seg(t,tNo,tIn);T(function(){g.translate(330,1590);g.rotate(-PI/2+.02+ag);g.translate(0,0);g.scale(-1,1);T(function(){g.beginPath();g.rect(-400,-900,800,900);C.attore(B.caS,0,480,720,{b1:1.9,b2:1.2})})});sag(P('M380 1640 C470 1500 900 1500 900 1600 L900 1680 L380 1680 Z'),'#6b7aa8',11);for(var i=0;i<4;i++)lin([[470+i*110,1560-Math.sin(i)*10],[480+i*110,1670]],'rgba(255,255,255,.25)',7);
  gatta(935,1810,1.15,t,{siede:1,mir:1,fiocco:1,testa:.08})});
 targh(t,'di notte…',480,440,112,tNo,tE2-.1,{f:'Fel',it:1,r:-.03});targh(t,'gli incubi',600,562,120,tIn-.1,tE2-.1,{bg:INK,c:'#fff6dc',r:.02});
 // il nome si strappa
 var b=E.back(seg(t,tE2,tE2+.3))*(1-E.i(seg(t,T6-.1,T6+.1))),r=E.i(seg(t,tCar2-.02,tCar2+.7));if(b>0){[0,1].forEach(function(m){T(function(){g.translate(540+(m?1:-1)*r*260,500+r*r*360);g.rotate((m?1:-1)*r*.6);g.scale(b,b);g.beginPath();var z=[[0,-110],[24,-60],[-18,-20],[20,24],[-14,64],[8,110]];if(m){g.moveTo(500,-140);g.lineTo(0,-140);z.forEach(function(q){g.lineTo(q[0],q[1])});g.lineTo(0,140);g.lineTo(500,140)}else{g.moveTo(-500,-140);g.lineTo(0,-140);z.forEach(function(q){g.lineTo(q[0],q[1])});g.lineTo(0,140);g.lineTo(-500,140)}g.closePath();g.clip();foglio(0,0,640,200,0,null,{c:'#f4ead0'});txt('Carlo',0,54,170,INK,{f:'Fel',it:1})})});if(t>tNon-.05&&r<=0){var c=seg(t,tNon-.05,tNon+.15);lin([[250,560],[lerp(250,830,c),lerp(560,440,c)]],RO,22)}if(r>.35)C.strip('chi è, allora?',540,500,120,{a:seg(r,.35,.7),bg:RO,c:'#fff6dc',r:-.02})}}
/* 7 · il libro e la domanda */
function s7(t){C.raggi('#5a4a6e','#66557b',540,820,t*.05,20);
 if(t>T7-.15){var gr=E.o(seg(t,T7,T7+.45));C.striscia(-200,1300,lerp(2300,1400,gr),900,'#a87a50',C.ondina(300,3,1));C.striscia(-200,1300,lerp(2400,1580,gr),900,'#94683f',C.ondina(260,4,2));
  // la nonna racconta, i bambini ascoltano, la radio, la gatta
  T(function(){var a=su(t,T7+.3);g.translate(330,1700);g.scale(1,a);box(-170,-420,340,300,'#7a3f5a',12,50);box(-190,-190,380,130,'#8f4f6a',11,26);[-150,150].forEach(function(X){box(X-15,-66,30,70,'#5a3322',6)})});C.attore(B.mi[0],330,1720,720,{sy:su(t,T7+.4),b1:-2.5+Math.sin(t*4)*.18,b2:-.6+Math.sin(t*4+1)*.18});
  [[640,2,430],[800,7,470],[955,4,420]].forEach(function(q,i){C.attore(B.mi[q[1]],q[0],1760+i%2*20,q[2],{sy:su(t,T7+.5+i*.1),corta:true,b1:2.0,b2:1.1,r:-.05+Math.sin(t*2+i)*.02})});gatta(560,1850,1.0,t,{siede:1,fiocco:1,mir:0})}
 cop(t,T6,T7,{c1:'#c2503a',titolo:'La Storia',ty:150,sz:128,autore:'Elsa Morante',anno:'Einaudi, 1974',ta:tEl,disegno:function(gg,w,h,t){g.fillStyle='#e9d3a0';g.fillRect(-190,-130,380,330);[[-170,-110],[10,-110]].forEach(function(q){box(q[0],q[1],160,290,'#7cc3d8',9);C.put(B.nuv,q[0]+80,q[1]+110+Math.sin(t+q[0])*6,{k:.24})});box(-220,190,440,30,'#8a5a34',8);gatta(120,196,.72,t,{siede:1,fiocco:1,mir:1});C.striscia(-w/2-20,w/2+20,300,400,'#8f3a2a',C.ondina(200,3,1),{st:12,bordo:7});C.attore(B.us,-60,360,330,{corta:true,b1:2.0,b2:-.9})}});
 if(t>T7)domanda(t,[['A Pietralata,',tPi],['chi ti ha raccontato',tRac-.05],['la guerra?',tGu-.08]],tGu+.8,440,98)}
function scena(t){libro(t,[[0,s1],[P2,s2],[P3,s3],[P4,s4],[P5,s5],[P6,s6]],T6,s7,'#4a3444');S.anello(t,DUR)}
C.avvia(DUR,prepara,scena,{segui:tE+.1,max:22,muti:function(w){return w[1]>=tQue+1.5}});
})();
