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
var DUR=52.8;
/* Chi era? · via di Ponte Mammolo: il ponte è il protagonista, l'Aniene cambia le scene */
var tVic=W('Vicino'),tPo=W('ponte.'),tE=W('E'),tPo2=W('ponte,'),tImp=W("un'imperatrice."),tVia=W('È'),tMa=W('Ma'),tMam=W('Mammolo?'),tNe=W('nessuno.'),tIl=W('Il'),tPons=W('Pons'),tSec=W('Secondo'),tGiu=W('Giulia'),tMad=W('madre'),tAle=W('Alessandro'),tRes=W('restaurare.'),tSec2=W('Secondo',1),tMar=W('marmoreus,'),tCop=W('coperto'),tTrav=W('travertino.'),tDi=W('Di'),tVis=W('viste'),tLo=W('Lo'),tTot=W('Totila,'),tNar=W('ricostruisce'),tNa2=W('Narsete.'),tNel=W('Nel'),t49=W('1849,'),tAss=W("l'assedio"),tRep=W('Repubblica'),tSal=W('saltare.'),tDel=W('Del'),tRud=W('ruderi,'),tAlb=W('via',2),tPil=W('piloni'),tAcq=W("l'acquedotto"),tEtu=W('E',1),tVi=W('visti,'),tRes2=W('resti'),tFin=W('Mammolo?',1);
var OA=tMa-.28,OB=tIl-.26,OC=tNel-.42,OD=tDel-.30,TE=tEtu-.1;
var PW=1040,PH=680,TS=[];
function archi(x){x.rect(-60,-60,PW+120,PH+120);x.moveTo(690,700);x.lineTo(690,430);x.arc(520,430,170,0,PI,true);x.lineTo(350,700);x.closePath();[[165,470,92],[875,470,92]].forEach(function(q){x.moveTo(q[0]+q[2],700);x.lineTo(q[0]+q[2],q[1]);x.arc(q[0],q[1],q[2],0,PI,true);x.lineTo(q[0]-q[2],700);x.closePath()})}
var FUO='M0 150 L300 96 L410 60 L630 60 L740 96 L1040 150 L1040 680 L0 680 Z';
function sprPonte(cc,cor){return spr(PW,PH,function(x){var c=C.mk(PW+120,PH+120),y=c.getContext('2d'),R=L.rng(7),i,j,a;y.translate(60,60);y.fillStyle=cc[0];y.fill(P(FUO));y.save();y.clip(P(FUO));for(j=0;j<18;j++)for(i=-1;i<17;i++){y.fillStyle=cc[Math.floor(R()*cc.length)];y.beginPath();y.roundRect(i*66+(j%2)*33+3,60+j*36+3,60,30,5);y.fill()}y.restore();
  [[520,430,170,15],[165,470,92,9],[875,470,92,9]].forEach(function(q){for(i=0;i<q[3];i++){a=PI+(i+.5)*PI/q[3];y.save();y.translate(q[0]+Math.cos(a)*(q[2]+24),q[1]+Math.sin(a)*(q[2]+24));y.rotate(a);y.fillStyle=i%2?cor[0]:cor[1];y.fillRect(-26,-(q[2]+24)*PI/q[3]/2+1,52,(q[2]+24)*PI/q[3]-2);y.restore()}});
  y.fillStyle=cor[0];y.fill(P('M-6 168 L300 114 L410 78 L630 78 L740 114 L1046 168 L1046 140 L740 84 L630 46 L410 46 L300 84 L-6 140 Z'));
  y.globalCompositeOperation='destination-out';[[520,430,170],[165,470,92],[875,470,92]].forEach(function(q){y.beginPath();y.moveTo(q[0]-q[2],760);y.lineTo(q[0]-q[2],q[1]);y.arc(q[0],q[1],q[2],PI,0);y.lineTo(q[0]+q[2],760);y.fill()});
  // bordo di carta
  for(i=0;i<20;i++){a=i*TAU/20;x.drawImage(tinta(c,BO),-60+Math.cos(a)*10,-60+Math.sin(a)*10)}x.drawImage(c,-60,-60)},{m:60,ombra:.3})}
var TI={};function tinta(c,col){if(TI.c===c)return TI.o;var o=C.mk(c.width,c.height),x=o.getContext('2d');x.drawImage(c,0,0);x.globalCompositeOperation='source-in';x.fillStyle=col;x.fillRect(0,0,o.width,o.height);TI={c:c,o:o};return o}
// tessere irregolari per rompere e ricomporre il ponte
(function(){var R=L.rng(21),nx=8,ny=5,pt=[],i,j;for(j=0;j<=ny;j++){pt[j]=[];for(i=0;i<=nx;i++)pt[j][i]=[(i===0?-60:i===nx?PW+60:i*PW/nx+(R()-.5)*70),(j===0?-60:j===ny?PH+60:30+j*PH/ny+(R()-.5)*60)]}for(j=0;j<ny;j++)for(i=0;i<nx;i++){var q=[pt[j][i],pt[j][i+1],pt[j+1][i+1],pt[j+1][i]];TS.push({q:q,x:(q[0][0]+q[1][0]+q[2][0]+q[3][0])/4,y:(q[0][1]+q[1][1]+q[2][1]+q[3][1])/4,r:R(),s:R()})}})();
var PX=20,PY=760;
// f(tessera) -> {x,y,r,a,m}  m: sprite (0 tufo, 1 travertino), k: scala orizzontale
function ponte(f){TS.forEach(function(s){var o=f(s);if(!o||o.a===0)return;T(function(){if(o.a!==undefined)g.globalAlpha*=o.a;g.translate(PX+s.x+(o.x||0),PY+s.y+(o.y||0));g.rotate(o.r||0);g.scale(o.k===undefined?1:o.k,1);g.translate(-s.x,-s.y);g.beginPath();s.q.forEach(function(p,i){g[i?'lineTo':'moveTo'](p[0],p[1])});g.closePath();if(o.x||o.y){g.save();g.clip();}else{g.save();g.clip()}var S_=B.pon[o.m||0];g.drawImage(S_.c,-S_.m,-S_.m,S_.w+2*S_.m,S_.h+2*S_.m);g.restore()})})}
function intero(m){var S_=B.pon[m||0];g.drawImage(S_.c,PX-S_.m,PY-S_.m,S_.w+2*S_.m,S_.h+2*S_.m)}
function faccia(t,o){o=o||{};T(function(){g.translate(o.x===undefined?540:o.x,o.y===undefined?PY+168:o.y);if(o.r)g.rotate(o.r);if(o.k)g.scale(o.k,o.k);occhi(0,0,62,o.R||42,Object.assign({t:t},o));if(!o.nog){[-1,1].forEach(function(z){g.fillStyle='rgba(220,90,70,.35)';g.beginPath();g.ellipse(z*140,38,30,18,0,0,TAU);g.fill()})}})}
function lingua(t,k){/* il fiume nell'arco fa da bocca */if(k<=0)return;T(function(){g.fillStyle='#c2503a';g.beginPath();g.ellipse(540,PY+640,96,60*k,0,0,TAU);g.fill()})}
function fiume(t,y,o){o=o||{};acqua(-300,1400,y,900,t,o);var R=L.rng(9);for(var i=0;i<9;i++){var x=((R()*1500+t*(40+i*9))%1500)-200;g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.roundRect(x,y+60+R()*330,60+R()*70,9,5);g.fill()}}
function riva(y,c1,c2){C.striscia(-300,560,y,900,c1,function(x){return Math.pow(Math.max(0,x+20)/430,2)*330+Math.sin(x/90)*8});C.striscia(520,1500,y+14,900,c2,function(x){return Math.pow(Math.max(0,1100-x)/430,2)*330+Math.sin(x/80)*8})}
function sfo(t,c1,c2,col,o){o=o||{};C.raggi(c1,c2,540,o.cy||760,t*.03,18,-700,-900,2500,3200);sole(o.sx||860,o.sy||560,o.sr||104,o.sc||'#fff3c8');if(!o.nonuv)[[170,560,.75],[820,430,.6],[480,660,.45]].forEach(function(n,i){C.put(B.nuv,n[0]+Math.sin(t*.4+i*2)*34,n[1],{k:n[2]})});C.striscia(-300,1400,1130,700,col[0],C.ondina(190,36,.5));C.striscia(-300,1400,1210,700,col[1],C.ondina(150,22,2));if(o.alb!==0)[[60,1180,.55,0],[1010,1190,.6,0],[-20,1230,.5,1],[1085,1230,.45,1]].forEach(function(q){C.put(q[3]?B.pin:B.pio,q[0],q[1],{k:q[2]})})}
function pers(o){return C.persona(o)}
function prepara(){g=C.K.g;B.nuv=C.nuvola();B.pin=C.pino();B.pio=C.pioppo();
 B.pon=[sprPonte(['#b98a5e','#a87a50','#c99a6c','#bf9064'],['#d9b487','#c79f70']),0];TI={};B.pon[1]=sprPonte(['#efe6d2','#e3d6bb','#f7f0e2','#e9dcc4'],['#fffaf0','#e0cda6']);
 B.targa=targa('VIA DI','PONTE MAMMOLO');
 var im={tipo:'veste',c1:'#7a3f9a',c2:'#f3d9a0',c3:GI,hair:'lunghi',cap:'#5a2413',pelle:3,extra:function(x){sag(P('M152 92 L142 30 L178 62 L221 14 L264 62 L300 30 L290 92 C250 74 192 74 152 92 Z'),GI,12);circ(221,52,9,RO,0);circ(140,226,9,GI,4);circ(304,226,9,GI,4)}};
 B.imp=pers(im);B.impG=pers(Object.assign({},im,{occhi:'gioia'}));B.ale=pers({tipo:'tunica',c1:'#f6eee0',c2:'#a83a5a',c3:GI,hair:'ricci',cap:'#3a241c',hat:'alloro',pelle:0,occhi:'gioia'});
 B.tot=pers({tipo:'tunica',c1:'#5a4a3a',c2:'#8a3a2a',c3:'#3a2a20',hair:'lunghi',cap:'#c8741c',barba:'#c8741c',pelle:0,bocca:'o',extra:function(x){sag(P('M126 120 C124 30 318 30 316 120 C280 96 162 96 126 120 Z'),'#8f9bab',13);sag(P('M204 34 L238 34 L240 122 L202 122 Z'),'#c9a13a',8);for(var i=0;i<9;i++)circ(136+i*21,318+Math.sin(i/8*PI)*20,19,i%2?'#8a7058':'#a88a6c',0)}});
 B.nar=pers({tipo:'tunica',c1:'#c2313a',c2:'#f3b73b',c3:'#8a1f2a',hair:'corti',cap:'#8b8078',pelle:1,occhi:'gioia',extra:function(x){box(140,322,164,12,GI,0);sag(P('M132 128 C130 46 312 46 310 128 C270 106 172 106 132 128 Z'),'#d9a53a',12);sag(P('M206 58 C206 4 236 4 236 58 Z'),RO,9)}});
 B.garG=pers({tipo:'giacca',c1:'#c2313a',c2:'#3d4a5e',c3:'#fffaf0',crav:0,hair:'corti',cap:'#5a3a20',barba:'#5a3a20',pelle:1,occhi:'aperti'});
 B.bim=[pers({tipo:'canotta',c1:GI,c2:'#24618f',hair:'ricci',cap:'#2a1712',pelle:1,occhi:'gioia',bocca:'ride'}),pers({tipo:'gonna',c1:'#c2503a',c2:'#fff3da',hair:'frangia',cap:'#5a2413',pelle:0,occhi:'gioia',bocca:'ride'})];
 // i ruderi: due piloni con le erbe
 B.rud=spr(900,560,function(x){var R=L.rng(6);function pil(X,w,h,d){var p=P('M'+X+' 560 L'+(X-6)+' '+(560-h)+' L'+(X+w*.28)+' '+(560-h-26)+' L'+(X+w*.55)+' '+(560-h+14)+' L'+(X+w*.8)+' '+(560-h-34)+' L'+(X+w+d)+' '+(560-h+6)+' L'+(X+w+d*.4)+' '+(560-h+90)+' L'+(X+w)+' 560 Z');sag(p,'#b98a5e',13);x.save();x.clip(p);for(var j=0;j<18;j++)for(var i=-1;i<6;i++){x.fillStyle=['#b98a5e','#a87a50','#c99a6c','#bf9064'][Math.floor(R()*4)];x.beginPath();x.roundRect(X-20+i*62+(j%2)*31,90+j*34,56,28,5);x.fill()}x.fillStyle='rgba(60,30,30,.18)';x.fillRect(X+w*.7,0,w,600);x.restore();for(j=0;j<26;j++){x.fillStyle=['#5d7f35','#47692b','#7a9a45'][j%3];x.beginPath();x.ellipse(X+R()*w,560-h-14+R()*70*(j%3===0?2.4:.5),16,9,R()*3,0,TAU);x.fill()}}pil(70,230,390,60);pil(600,230,410,-40)},{m:40})}
/* A · oggi: la via e il ponte */
function sA(t){cam(t,{z:[[0,1],[tE-.1,1.05,'sine'],[tImp-.2,1.14,'io'],[tVia-.15,1.14],[tVia+.35,1.0,'io'],[OA+.4,1.03,'sine']],y:[[0,960],[tE,960],[tImp-.2,900,'io'],[tVia-.15,900],[tVia+.35,960,'io']]},function(){sfo(t,'#8fcadb','#a0d5e3',['#8fb27a','#7fa368']);
  var k=t<.6?1:1;intero(0);var cor=seg(t,tImp-.35,tImp+.05);
  faccia(t,{sx:Math.sin(t*1.1)*.7,sy:t<tE?-.4+.2*Math.sin(t):t>tImp?-.75:.1});
  if(cor>0){var q=E.back(cor);T(function(){g.translate(540,lerp(-260,PY+52,E.i(cor)<1?E.o(cor):1)+(cor>=1?Math.sin(t*3)*3:0));g.rotate(Math.sin(t*2.2)*.03);sag(P('M-120 10 L-142 -96 L-74 -46 L0 -132 L74 -46 L142 -96 L120 10 C60 -8 -60 -8 -120 10 Z'),GI,16);circ(0,-38,17,RO,7);circ(-70,-22,11,'#2f8a5a',6);circ(70,-22,11,'#2f8a5a',6)})}
  fiume(t,1400);riva(1450,'#7f9a55','#8fa646');[[120,1640,250],[960,1660,250]].forEach(function(q,i){C.attore(B.bim[i],q[0],1770,520,{b1:2.4+Math.sin(t*4+i)*.2,b2:-.7+Math.sin(t*4+i)*.2,corta:!i})})});
 var v=E.i(seg(t,tPo+.1,tPo+.45));if(v<1)T(function(){g.translate(0,-v*900);C.strip('Vicino a Pietralata',540,408,92,{r:-.025});C.lettere('CHI ERA',540,606,150,[RO,BL,'#2f8a5a'],{max:800,st:1.04,t:t,balla:1});C.lettere('MAMMOLO?',540,748,158,[BL,RO,'#2f8a5a'],{max:900,st:1.02,t:t,balla:1})});
 targh(t,"un'imperatrice?",540,470,120,tImp,tVia-.08,{f:'Fel',it:1,r:-.02,bg:'#7a3f9a',c:'#fff6dc'});
 var a=E.back(seg(t,tVia-.12,tVia+.4));if(t>tVia-.12)T(function(){g.translate(540,lerp(-400,430,a));g.rotate(Math.sin((t-tVia)*5)*.05*Math.exp(-(t-tVia)*1.2));lin([[-250,-500],[-250,-100]],'#4a4a54',10);lin([[250,-500],[250,-100]],'#4a4a54',10);C.put(B.targa,0,170,{k:.86})})}
/* B · la carta d'identità di Mammolo */
function sB(t){C.raggi('#e8b23a','#f0be4c',540,900,t*.05,16);var no=t>tNe-.05,vola=E.i(seg(t,tNe+.42,tNe+1.05)),sh=trema(t,tNe,.35,14);cam(t,{z:[[OA,1.02],[tNe-.1,1.10,'sine'],[tNe+.2,1.05,'io']]},function(){T(function(){g.translate(540+sh[0],930+sh[1]);g.rotate(-.03+Math.sin(t*2)*.008);foglio(0,0,880,620,0,null,{c:'#f6ecd4'});g.fillStyle='#c9b98a';g.fillRect(-420,-290,840,90);txt("CARTA D'IDENTITÀ",0,-226,62,INK,{f:'Osw',ls:4,max:760});
   // la foto: solo una sagoma
   T(function(){g.translate(-250+vola*200,60-vola*1500);g.rotate(-.03+vola*1.4);box(-140,-180,280,360,'#bcd3da',12);T(function(){g.beginPath();g.rect(-140,-180,280,360);g.clip();g.fillStyle=INK;g.beginPath();g.arc(0,-34,78,0,TAU);g.fill();g.beginPath();g.ellipse(0,170,130,120,0,0,TAU);g.fill();txt('?',0,14,150,GI,{})})});
   if(vola>0){g.globalAlpha=vola;g.strokeStyle='rgba(60,40,40,.45)';g.setLineDash([16,12]);g.lineWidth=5;g.strokeRect(-390,-120,280,360);g.setLineDash([]);g.globalAlpha=1}
   [['NOME','Mammolo'],['CHI ERA','…'],['PONTE','sull’Aniene']].forEach(function(q,i){txt(q[0],-70,-110+i*124,38,'#8a5a3a',{f:'Osw',al:'left',ls:3});txt(q[1],-70,-52+i*124,66,INK,{f:'Fel',it:1,al:'left',max:440});g.fillStyle='rgba(60,30,30,.3)';g.fillRect(-70,-36+i*124,440,4)});
   if(no){var q=seg(t,tNe-.05,tNe+.12);T(function(){g.translate(110,70);g.rotate(-.22);g.scale(lerp(2.2,1,E.o(q)),lerp(2.2,1,E.o(q)));g.globalAlpha*=q;g.strokeStyle=RO;g.lineWidth=14;g.beginPath();g.roundRect(-290,-86,580,172,22);g.stroke();txt('NESSUNO?',0,44,126,RO,{f:'Osw',ls:6,max:520})})}})})}
/* C-E · il ponte antico, le due ipotesi, Totila e Narsete */
function sC(t){var ma=seg(t,tCop-.3,tTrav+.55),rot=t>tTot-.05,sh=trema(t,tTot+.14,.6,22),notte=0;
 cam(t,{z:[[OB,1],[tPons,1.10,'sine'],[tSec-.05,1.12],[tGiu,1.0,'io'],[tSec2-.1,1.03,'sine'],[tMar+.2,1.12,'io'],[tDi-.1,1.14],[tDi+.5,1.0,'io'],[OC+.4,1.03,'sine']],y:[[OB,960],[tPons,940,'sine'],[tSec,940],[tGiu,960,'io'],[tSec2,960],[tMar,930,'io'],[tDi-.1,930],[tDi+.5,960,'io']]},function(){g.translate(sh[0],sh[1]);sfo(t,'#f0c06a','#f4cb80',['#c9a45a','#b8923f'],{sc:'#fff0c0'});
  function cad(s){var d=.10+Math.abs(s.x-520)/2600+s.r*.12,u=(t-tTot-d)/1,x=0,y=0,r=0;if(u>0){var y2=Math.min(900,1500*u*u-160*u),lim=PH-s.y+190;x=(s.s-.5)*520*Math.min(u,.8)+(s.x-520)*.35*Math.min(u,.8);y=Math.min(y2,lim+40);r=(s.r-.5)*5*Math.min(u,.8)}
   var v=E.io(seg(t,tNar-.05+s.r*.35+(PH-s.y)/1600,tNar+.45+s.r*.35+(PH-s.y)/1600));return{x:x*(1-v),y:y*(1-v)-Math.sin(v*PI)*120*(y>5?1:0),r:r*(1-v),m:1}}
  if(rot&&t<tNa2+.75)ponte(cad);else if(ma>0&&ma<1)ponte(function(s){var p=seg(t,tCop-.3+(s.x+s.y*.6)/1900,tCop+.05+(s.x+s.y*.6)/1900);return{m:p>.5?1:0,k:Math.max(.04,Math.abs(1-2*p)),y:-Math.sin(p*PI)*26}});else intero(ma>=1?1:0);
  // iscrizione
  var is=1-seg(t,tSec+.2,tSec+.5);if(t>tPons-.15&&is>0)T(function(){g.globalAlpha*=is;var a=E.back(seg(t,tPons-.1,tPons+.25)),n='PONS MAMMEVS',m=t<W('Mammeus.')-.05?4:12;g.translate(540,PY+30);g.scale(a,a);box(-330,-66,660,120,'#f1e3c4',12);txt(n.slice(0,m),0,26,96,'#7a3b2e',{f:'Osw',ls:10,max:600})});
  var giu=t>tTot+.1&&t<tNar+.55;if(!giu){var stor=t>tDi-.1&&t<tLo;faccia(t,{sx:t<tSec?0:t<tMad?-.8:t<tSec2?.8:Math.sin(t*1.3)*.6,sy:t<tSec?-.8:t>tCop-.2&&t<tDi?.6:.1,chiusi:stor&&t>tVis-.1&&t<tVis+.5,sop:t>tLo-.1&&t<tTot+.1?1:0})}
  // l'imperatrice restaura
  var ii=su(t,tGiu-.25,tSec2-.1),aa=su(t,tAle-.35,tSec2-.05);
  fiume(t,1400);riva(1450,'#b98a4a','#c4955a');
  if(ii>0)C.attore(t>tRes-.3?B.impG:B.imp,180,1730,780,{sy:ii,b1:2.2,b2:t>tRes-.9?-.75+Math.sin(t*14)*.18:-.5,mano:function(gg,m1,m2){if(m2&&t>tMad)T(function(){g.translate(m2[0],m2[1]);g.rotate(-.4);box(-8,-60,16,60,'#7a4a2a',5);sag(P('M-40 -60 L40 -60 L0 -160 Z'),'#c9ced6',9)})}});
  if(aa>0)C.attore(B.ale,920,1740,600,{sy:aa,b1:2.5+Math.sin(t*6)*.2,b2:-.7+Math.sin(t*6)*.2});
  if(t>tRes-.8&&t<tSec2){var R=L.rng(5);for(var i=0;i<9;i++){var u=((t*1.6+R())%1);T(function(){g.translate(300+R()*460,820+R()*200);g.scale((1-u)*1.1,(1-u)*1.1);g.rotate(u*2);sag(P('M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z'),'#fff3b0',4)})}}
  // Totila col martello
  var tt=su(t,tLo-.3,tNar+.1,.45,.3);if(tt>0){var cg=t<tTot-.05?lerp(-1.2,-2.3,E.o(seg(t,tLo,tTot-.15))):lerp(-2.3,-.1,E.i(seg(t,tTot-.08,tTot+.12)));C.attore(B.tot,175,1740,850,{sy:tt,b1:2.2,b2:cg,mano:function(gg,m1,m2){if(m2)T(function(){g.translate(m2[0],m2[1]);g.rotate(cg+PI/2);box(-11,-250,22,270,'#6b3a24',7);box(-84,-340,168,104,'#7b7f8c',11,12)})}})}
  if(t>tTot+.35&&t<tNar)for(i=0;i<5;i++)schizzi(t,tTot+.42+i*.11,200+i*170,1430,9,{s:i+2});
  var nn=su(t,tNar-.35,OC+.3,.45);if(nn>0)C.attore(B.nar,905,1740,830,{sy:nn,b1:t<tNa2+.5?-2.3+Math.sin(t*8)*.25:2.4,b2:t<tNa2+.5?-.7:-.8+Math.sin(t*6)*.2})});
 targh(t,'Ipotesi 1',300,420,84,tSec,tSec2-.08,{bg:RO,c:'#fff6dc',r:-.03});targh(t,'Giulia Mamea',560,540,116,tGiu,tSec2-.08,{f:'Fel',it:1,r:.015});targh(t,"mamma dell'imperatore",560,655,76,tMad,tSec2-.08,{bg:GI,r:-.012});
 targh(t,'Ipotesi 2',300,420,84,tSec2,tDi-.12,{bg:RO,c:'#fff6dc',r:-.03});targh(t,'marmoreus',540,545,136,tMar,tDi-.12,{f:'Fel',it:1,r:.015});targh(t,'tutto di travertino',560,665,80,tCop,tDi-.12,{bg:GI,r:-.012});
 targh(t,'Totila',330,440,140,tTot,tNar-.05,{bg:INK,c:'#fff6dc',r:-.04});targh(t,'Narsete',700,440,140,tNa2,OC+.3,{bg:RO,c:'#fff6dc',r:.03})}
/* F · 1849 */
function sF(t){var bo=tSal+.02,sh=trema(t,bo,.8,34),es=t>bo;cam(t,{z:[[OC,1],[tRep,1.06,'sine'],[bo-.05,1.14,'sine'],[bo+.12,.98,'o'],[OD+.4,1.0]]},function(){g.translate(sh[0],sh[1]);sfo(t,'#5a4a6e','#66557b',['#4f5a3a','#434c30'],{sc:'#f2a25a',sx:200,sy:640});
  // Roma lontana e la bandiera
  C.attore(B.garG,120,1130,0.1,{});
  if(!es)intero(1);else{C.put(B.rud,540,1440,{k:1.0});var u=t-bo;if(u<1.6)ponte(function(s){var dx=s.x-520,dy=s.y-480,d=Math.hypot(dx,dy)+60,v=1700*(.6+s.r*.7);return{x:dx/d*v*u*(1-.25*u),y:dy/d*v*u-420*u*(.6+s.s)+1700*u*u,r:(s.r-.5)*12*u,m:1}})}
  faccia(t,es?{y:PY+330,x:820,k:.62,chiusi:t<bo+.7,sop:1,sx:-.4,nog:1}:{sx:t>tAss?0:.6,sy:t>tAss+.3?.85:.2,sop:t>tAss+.2?1:0});
  // barili e miccia sotto l'arco
  if(!es){[[470,1392],[560,1392],[514,1310]].forEach(function(q,i){var a=su(t,tAss-.3+i*.12);if(a>0)T(function(){g.translate(q[0]+20,q[1]+30);g.scale(1.25,1.25*a);box(-38,-86,76,86,'#7a4326',8,14);g.fillStyle='#4a4a54';g.fillRect(-38,-72,76,9);g.fillRect(-38,-24,76,9);g.fillStyle=GI;g.beginPath();g.arc(0,-43,15,0,TAU);g.fill()})});
   var mi=[[900,1500],[800,1440],[720,1490],[640,1420],[580,1400]],f=seg(t,tRep,bo-.02),pp=parte(mi.slice().reverse(),1-f);if(t>tAss){lin(pp,BO,15);lin(pp,INK,7)}if(f>0&&f<1){var e=pp[pp.length-1];T(function(){g.translate(e[0],e[1]);g.rotate(t*13);sag(P('M0 -40 L10 -12 L40 0 L10 12 L0 40 L-10 12 L-40 0 L-10 -12 Z'),GI,7);circ(0,0,10,'#fff',0)})}}
  fiume(t,1430,{c:['#5a7f96','#4a6c84','#3b5a72']});riva(1480,'#5d6a40','#54603a');
  if(!es||t>bo+.5){var g1=su(t,tRep-.35,OD+.3);if(g1>0)C.attore(B.garG,930,1750,760,{sy:g1,b1:t>bo-.6&&t<bo+.1?-2.0:2.2,b2:t<bo-.6?-1.05:-1.2,mano:function(gg,m1,m2){if(m2)T(function(){g.translate(m2[0],m2[1]);g.rotate(.12);box(-7,-300,14,360,'#6b3a24',5);var w=Math.sin(t*7)*10;['#2f8a4a','#fffaf0','#d42a1e'].forEach(function(c,i){sag(P('M'+(10+i*58)+' -296 Q'+(40+i*58)+' '+(-300+w)+' '+(68+i*58)+' -296 L'+(68+i*58)+' -166 Q'+(40+i*58)+' '+(-170+w)+' '+(10+i*58)+' -166 Z'),c,i?0:9)})})}})}
  if(es){var q=t-bo,s=E.o(clamp(q/.28))*(1-seg(q,.45,.85));if(s>0)T(function(){g.translate(540,1130);g.rotate(q*.5);g.scale(s,s);[[620,'#fdf6e6'],[590,RO],[430,'#f0932b'],[280,GI],[140,'#fff6dc']].forEach(function(z,k){var p=new Path2D(),R=L.rng(k+3);for(var i=0;i<28;i++){var a=i*TAU/28,r=z[0]*(i%2?.62:1)*(.9+R()*.2);p[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}p.closePath();g.fillStyle=z[1];g.fill(p)})});if(q>.15)for(var i=0;i<4;i++)schizzi(t,bo+.2+i*.08,250+i*200,1450,12,{s:i+3})}});
 targh(t,'1849',540,490,250,t49,bo-.02,{bg:RO,c:'#fff6dc',r:-.03});targh(t,"l'assedio di Roma",560,660,92,tAss,bo-.02,{f:'Fel',it:1,r:.015});
 if(t>bo+.3)targh(t,'BUM!',540,470,240,bo+.32,OD+.3,{bg:INK,c:GI,r:-.05})}
/* G-H · oggi: i ruderi, l'acquedotto, la domanda */
function sG(t){var pa=E.io(seg(t,tPil+.1,tAcq+.35)),f=t>TE;cam(t,{z:[[OD,1.08],[tRud,1.0,'io'],[tPil,1.04,'sine'],[TE,1.0,'io'],[DUR,1.03,'sine']]},function(){sfo(t,'#8fcadb','#a0d5e3',['#8fb27a','#7fa368']);
  C.put(B.rud,540,1440,{k:1.0});[[250,.62],[820,.62]].forEach(function(q,i){});
  faccia(t,{x:250,y:PY+400,k:.66,R:42,chiusi:t<tRud,sx:t>tPil?-.2:.5,sy:t>tPil?-.9:.2,nog:0});
  // il tubo dell'acqua marcia
  if(pa>0){var X=lerp(-1500,-120,pa),y=1000;T(function(){g.fillStyle='rgba(28,10,30,.28)';g.fillRect(X,y+14,1400,96);box(X,y,1400,92,'#5f8f8a',9);g.fillStyle='rgba(255,255,255,.28)';g.fillRect(X,y+12,1400,13);g.fillStyle='rgba(20,30,40,.2)';g.fillRect(X,y+68,1400,24);for(var i=0;i<7;i++)box(X+40+i*230,y-13,34,118,'#4a726e',7,6);
    if(pa>=1)for(i=0;i<3;i++){var u=((t*.55+i/3)%1);T(function(){g.beginPath();g.rect(X,y-60,1400,220);g.clip();var bx=X+u*1400;g.fillStyle=BO;g.beginPath();g.ellipse(bx,y+46,88,74,0,0,TAU);g.fill();g.fillStyle='#6aa09a';g.beginPath();g.ellipse(bx,y+46,80,66,0,0,TAU);g.fill();g.fillStyle='rgba(255,255,255,.3)';g.beginPath();g.ellipse(bx,y+16,46,10,0,0,TAU);g.fill();goccia(bx,y+58,20,'#8fd0ea')})}})}
  fiume(t,1430);riva(1470,'#7f9a55','#8fa646');
  T(function(){var a=su(t,tAlb-.2,TE-.05);if(a<=0)return;g.translate(870,1700);g.scale(1,a);box(-10,-330,20,330,'#8a8f98',7);C.strip('via degli Alberini',-60,-360,66,{bg:'#f4f1ea',r:-.02,f:'Osw'})});
  if(f)[[150,0,.3],[945,1,.42]].forEach(function(q){C.attore(B.bim[q[1]],q[0],1770,560,{sy:su(t,TE+q[2]),b1:2.5+Math.sin(t*6+q[1])*.22,b2:-.7+Math.sin(t*6+q[1])*.22,corta:!q[1]})})});
 targh(t,'i ruderi',430,440,130,tRud,TE-.02,{f:'Fel',it:1,r:-.03});targh(t,'e il tubo dell’Acqua Marcia',540,575,74,tAcq,TE-.02,{bg:'#2d7690',c:'#fff6dc',r:.015});
 if(f)domanda(t,[['I resti di',tVi],['Ponte Mammolo:',tRes2+.2],['li hai visti?',tFin-.05]],tFin+.75,440,112)}
function scena(t){if(t<OA)sA(t);else if(t<OB)sB(t);else if(t<OC)sC(t);else if(t<OD)sF(t);else sG(t);[OA,OB,OC,OD].forEach(function(T_,i){ondata(t,T_,.42,i===3?['#c4d4dc','#5a7f96','#4a6c84','#3b5a72']:0)});S.anello(t,DUR)}
C.avvia(DUR,prepara,scena,{segui:tE+.2,max:22,muti:function(w){return w[1]>=TE}});
})();
