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
var DUR=44.4;SEGUI=A('regia')-.1;
var tCol=A('col'),tMic=A('micaela'),tAxa=A("l'axa"),tNat=A('nata'),tSpi=A('la',0),tOst=A('ostia'),tPas=A('passi'),t13=A('13'),tMan=A('manda'),tFot=A('foto'),tCio=A('cioè'),tPre=A('prendono'),tSub=A('subito'),tDiv=A('diventa'),tRom=A('fotoromanzi'),tSet=A('set'),tPap=A('papà'),t18=A('18'),tLas=A('lascia'),tCin=A('cinema'),tIni=A("all'inizio"),tSca=A('scartano'),tRoc=A('roca'),tPoi=A('poi'),tZor=A('zora'),tVer=A('verdone'),tVir=A('virzì'),tCon=A('con',1),tPri=A('prima'),t10=A('2010'),tVin=A('vince'),tDav=A('david'),tMig=A('miglior'),t23=A('2023'),tReg=A('regia'),tFel=A('felicità'),tPrm=A('premio'),tVen=A('venezia'),tGir=A('gira'),tQui=A('qui'),tPop=A('popolari'),tFiu=A('fiumicino'),tOs2=A('ostia',1),tSon=A('«sono'),tBel=A('bellezza'),tDol=A('dolore'),tQ=DUR-2.95;
var W=1080,H=1590;
// ordine delle vignette sulla pagina: [colonna, riga, quando si arriva]
var VI=[[0,0,-1],[1,0,t13-.5],[1,1,tDiv-.4],[0,1,t18-.5],[0,2,tIni-.42],[1,2,tPoi-.42],[1,3,tCon-.5],[0,3,A('nel',1)-.5]];
function fumetto(x,y,w,h,r,tx,ty,k,o){if(k<=0)return;o=o||{};T(x,y,k,0,function(){var p=P('M'+(-w/2+40)+' '+(-h/2)+' L'+(w/2-40)+' '+(-h/2)+' Q'+w/2+' '+(-h/2)+' '+w/2+' '+(-h/2+40)+' L'+w/2+' '+(h/2-40)+' Q'+w/2+' '+h/2+' '+(w/2-40)+' '+h/2+' L'+(tx*.4+34)+' '+h/2+' L'+tx+' '+ty+' L'+(tx*.4-30)+' '+h/2+' L'+(-w/2+40)+' '+h/2+' Q'+(-w/2)+' '+h/2+' '+(-w/2)+' '+(h/2-40)+' L'+(-w/2)+' '+(-h/2+40)+' Q'+(-w/2)+' '+(-h/2)+' '+(-w/2+40)+' '+(-h/2)+' Z');g.lineJoin='round';g.fillStyle='rgba(20,8,26,.25)';g.save();g.translate(7,11);g.fill(p);g.restore();g.fillStyle='#fffdf6';g.fill(p);g.strokeStyle=INK;g.lineWidth=7;g.stroke(p);if(r.call)r();else{g.fillStyle=o.c||INK;g.textAlign='center';g.font='italic '+(o.z||76)+'px Fel';r.forEach(function(q,i){g.fillText(q,0,(o.z||76)*(.34+i-(r.length-1)/2))})}})}
/* ---- 1: le case tutte uguali, poi il mare a pochi passi ---- */
function casetta(x,y,k,t,i){T(x,y,k,0,function(){sag(P('M-150 0 L-150 -230 L150 -230 L150 0 Z'),'#f2c98a',16);sag(P('M-178 -222 L0 -360 L178 -222 Z'),'#c2523a',16);g.fillStyle=BO;g.fillRect(-34,-138,68,138);g.fillStyle='#2f6b52';g.fillRect(-26,-130,52,130);[-96,96].forEach(function(q){g.fillStyle=BO;g.fillRect(q-38,-176,76,80);g.fillStyle='#8fcadb';g.fillRect(q-30,-168,60,64);g.fillStyle=BO;g.fillRect(q-3,-168,6,64)});disco(0,-282,20,'#8fcadb',6)})}
function mica(x,y,h,o){C.attore(B.m[o.e||0][o.f||'g'],x,y,h,o)}
function v1(t){var u=E.io(seg(t,tSpi-.35,tPas+.25)),ox=u*1500+Math.min(t,tSpi)*14,i;sfumo('#7cc4dd','#fdeec2');sole(850,470,76);nubi(t,[[180-ox*.1,520,.8],[640-ox*.1,430,.65]]);terra(880,'#a9c98a',14,200,1);
 g.save();g.translate(-ox,0);g.save();g.beginPath();g.rect(1500,0,2000,1920);g.clip();mare(t,900,{x0:1300,x1:3000,p:46});g.restore();
 for(i=0;i<9;i++)casetta(130+i*330-(i>5?9000:0),960,.88,t,i);terra(958,'#8cc152',6,150,2,-300,1980);
 for(i=0;i<6;i++){var X=130+i*330;g.fillStyle='#f3c763';g.fillRect(X-28,960,56,150);for(var j=0;j<6;j++){g.fillStyle=BO;g.fillRect(X-150+j*22,1000,12,70);g.fillRect(X+40+j*22,1000,12,70)}g.fillStyle=BO;g.fillRect(X-156,1022,124,9);g.fillRect(X+34,1022,124,9)}
 C.striscia(1880,3600,1000,900,'#f1d08c',function(x){return Math.sin(x/120)*8-seg(x,1880,2060)*20+20},{om:.12});[[2150,1010,.62,RO],[2420,1004,.6,AZ]].forEach(function(q,i){ombrellone(q[0],q[1],q[2],q[3],Math.sin(t*1.4+i)*.03)});g.restore();
 terra(1108,'#c9a46a',8,190,3,-300,1400);g.save();g.translate(-ox,0);C.striscia(-300,1950,1240,700,'#6da347',C.ondina(150,10,5),{om:.12});C.striscia(1900,3700,1240,700,'#ecc47c',C.ondina(150,10,5),{om:.12});g.restore();
 // la bambina
 var en=su(t,tMic-.5,.4),pas=t>tSpi-.35&&t<tPas+.25;if(t<tMic-.4)en=t<.01?1:1;mica(lerp(540,470,u),1180,520,{e:0,passo:pas?t*11:0,b1:PI*.62,b2:pas?PI*.3:-PI*.22+Math.sin(t*5)*.16,l:150});if(t>tSpi){T(lerp(540,470,u),880+Math.abs(Math.sin(t*11))*(pas?-12:0),1,0,function(){g.strokeStyle=BO;g.lineWidth=62;g.beginPath();g.ellipse(0,80,118,40,0,0,TAU);g.stroke();g.strokeStyle=RO;g.lineWidth=46;g.stroke();g.strokeStyle='#fff';g.setLineDash([54,76]);g.stroke();g.setLineDash([])})}
 for(i=0;i<5;i++)if(pas||t>tPas){var T0=tSpi+.2+i*.27;if(t>T0)C.strip(String(i+1),lerp(470,470,0)-160+i*76,1296,54,{a:seg(t,T0,T0+.15),f:'Abr',bg:[GI,CR][i%2],r:(i%2?.08:-.08)})}}
/* ---- 2: la foto a Cioè ---- */
function polaroid(x,y,k,r,e){T(x,y,k,r,function(){g.fillStyle='rgba(20,8,26,.3)';g.fillRect(-140,-160,300,350);g.fillStyle='#fffdf6';g.fillRect(-150,-172,300,350);g.fillStyle='#8fcadb';g.fillRect(-128,-150,256,250);g.save();g.beginPath();g.rect(-128,-150,256,250);g.clip();mica(0,470,760,{e:e});g.restore()})}
function v2(t){C.raggi('#e0447c','#e95a8c',540,820,t*.06,20);var u=E.io(seg(t,tFot+.15,tCio-.05)),i;
 // cassetta della posta
 T(190,1200,1,0,function(){box(-16,-60,32,200,'#5a5462',7);sag(P('M-120 -60 L-120 -330 C-120 -400 120 -400 120 -330 L120 -60 Z'),'#c2221e',16);g.fillStyle=INK;g.fillRect(-78,-300,156,22);g.fillStyle='#fffdf6';g.font='54px Abr';g.textAlign='center';g.fillText('POSTE',0,-190)});
 mica(lerp(430,400,u),1210,600,{e:1,b1:PI*.62,b2:t<tCio?-PI*.1:PI*.3,l:190});
 // rivista
 var k=su(t,tCio-.12,.4);if(k>0)T(710,800,k,.05+Math.sin(t*2)*.012,function(){g.fillStyle='rgba(20,8,26,.32)';g.fillRect(-250,-330,530,690);box(-262,-346,524,690,'#ffd23f',12,6);g.fillStyle='#1f86c9';g.fillRect(-262,-346,524,150);g.textAlign='center';g.fillStyle='#fff';g.font='150px Abr';g.fillText('Cioè',0,-218);g.save();g.beginPath();g.rect(-262,-196,524,540);g.clip();for(i=0;i<14;i++){g.save();g.translate(0,120);g.rotate(i*TAU/14+t*.15);g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.moveTo(0,0);g.lineTo(-70,-900);g.lineTo(70,-900);g.fill();g.restore()}if(t>tPre-.1)mica(0,560*lerp(1.8,1,E.back(seg(t,tPre-.1,tPre+.25))),820,{e:1,b1:-PI*.75,b2:-PI*.25,l:190});g.restore();C.strip('PRESA!',30,250,130,{a:seg(t,tSub-.1,tSub+.1),r:-.12,bg:RO,c:'#fff'})});
 if(t<tCio+.1&&t>tMan-.2){var X=lerp(560,710,u),Y=lerp(800,700,u)-Math.sin(u*PI)*260;polaroid(X,Y,su(t,tMan-.2,.35)*lerp(.9,.7,u),-.1+u*TAU,1)}
 et(t,'a 13 anni',t13-.05,tMan+.1,{z:120,y:460,bg:GI});if(t>tCio-.1)raggiera(t,tSub-.05,710,1040,250,12,['#fff',GI,'#1f86c9'])}
/* ---- 3: il fotoromanzo, con il papa' sul set ---- */
function v3(t){sfumo('#f3a468','#fbe3b4',200,1200);sole(300,760,130,'#fff3c8');g.save();g.globalAlpha=.9;mare(t,880,{c:['#d9785a','#c2604f','#a84d4a','#8a3f45'],p:50});g.restore();terra(1080,'#e9b878',10,190,2);terra(1290,'#c98a5a',12,160,4);
 // cuori
 for(var i=0;i<7;i++){var u=(t*.32+i/7)%1;T(430+Math.sin(i*4+t)*150,860-u*420,(.4+.5*Math.sin(u*PI))*.8,Math.sin(t*2+i)*.2,function(){g.globalAlpha=1-u;sag(P('M0 40 C-70 -10 -50 -70 -12 -56 C0 -52 0 -40 0 -36 C0 -40 0 -52 12 -56 C50 -70 70 -10 0 40 Z'),RO,8,0);g.globalAlpha=1})}
 C.attore(B.ra,330,1230,640,{b1:PI*.62,b2:-PI*.05,l:180});mica(560,1230,600,{e:1,b1:PI*1.05,b2:PI*.35,l:180});
 fumetto(390,520,330,170,['Ti amo!'],-60,190,su(t,tRom-.6,.3)*giu(t,tSet+.1));
 var k=E.back(seg(t,tSet-.05,tSet+.4));if(k>0){C.attore(t>tPap-.1?B.pap2:B.pap,930-(1-k)*-500,1260,790,{b1:PI*.62-PI*.42,b2:PI*1.2-PI*.42,l:130,r:-.04});}
 if(t>tPap-.15)fumetto(610,450,230,160,['…'],170,170,su(t,tPap-.15,.3),{z:130});
 // faretto e giraffa
 T(1010,300,1,.5,function(){linea([[0,0],[-420,120]],'#4a4456',14,10);sag(P('M-470 80 L-400 60 L-380 130 L-450 150 Z'),'#2a2430',10)})}
/* ---- 4: via, verso il cinema ---- */
function v4(t){sfumo('#2b3a6e','#e8805a',200,1150,'#a85a7a');var i,sp=(t-VI[3][2])*330;g.save();g.translate(860,640);for(i=0;i<3;i++){g.fillStyle='rgba(255,240,190,.13)';g.beginPath();g.moveTo(0,0);g.lineTo(-1300,-420+i*60);g.lineTo(-1300,620-i*60);g.fill()}g.restore();
 for(i=0;i<8;i++)casetta(((i*250-sp*.5)%2000+2000)%2000-300,1010,.52,t,i);terra(1000,'#6a5a7a',8,190,2);terra(1070,'#54486a',6,150,4);
 // il cinema in fondo
 var cx=lerp(1500,850,E.o(seg(t,tLas,tCin+.2)));T(cx,1080,1,0,function(){sag(P('M-190 0 L-190 -470 L190 -470 L190 0 Z'),'#c2313a',16);g.fillStyle=INK;g.beginPath();g.roundRect(-90,-200,180,200,[90,90,0,0]);g.fill();g.fillStyle='#ffe9b0';g.fillRect(-60,-120,120,120);box(-230,-420,460,130,'#fff3d6',12,8);g.fillStyle=RO;g.textAlign='center';g.font='104px Abr';g.fillText('CINEMA',0,-318);for(i=0;i<14;i++){var X=-216+i*33;[[X,-420],[X,-290]].forEach(function(q){g.fillStyle=Math.floor(t*6+i)%2?GI:'#fffdf6';g.beginPath();g.arc(q[0],q[1],9,0,TAU);g.fill()})}});
 cartello(170-Math.max(0,t-tLas)*150,1090,'AXA','#24618f',1,{z:76,h:120});
 mica(470,1240,620,{e:2,passo:t*9,b1:-PI*1.25+Math.sin(t*8)*.15,b2:PI*.36,l:170,mano:function(G,m1,m2){var o=g;g=G;T(m2[0]+10,m2[1]+20,1,Math.sin(t*9)*.08,function(){linea([[-28,0],[-28,-26],[28,-26],[28,0]],INK,10,8);box(-100,0,200,140,'#a8663a',10,14);g.fillStyle=GI;g.fillRect(-100,54,200,14);g.fillRect(-60,0,16,140);g.fillRect(44,0,16,140)});g=o}});terra(1360,'#3a3354',12,190,3);et(t,'a 18 anni',t18-.05,tLas+.5,{z:120,y:470,bg:GI})}
/* ---- 5: i provini ---- */
function v5(t){g.fillStyle='#24618f';g.fillRect(-200,0,1500,1920);for(var i=0;i<9;i++){g.fillStyle='#2b6c9c';g.fillRect(-160+i*160,0,80,1920)}g.fillStyle='rgba(255,244,200,.35)';g.beginPath();g.moveTo(470,150);g.lineTo(610,150);g.lineTo(880,1130);g.lineTo(200,1130);g.fill();terra(1070,'#8a5a3a',4,190,2);
 mica(540,1120,640,{e:2,f:t>tSca+.1?'t':'o',b1:PI*.62,b2:PI*.38,l:180});
 // la voce roca: uno scarabocchio
 fumetto(560,470,460,190,function(){g.strokeStyle=INK;g.lineWidth=11;g.lineJoin='round';g.beginPath();for(var i=0;i<26;i++){var X=-180+i*14.4;g.lineTo(X,(i%2?1:-1)*(16+34*Math.abs(Math.sin(i*1.7+Math.floor(t*12)))))}g.stroke()},-20,170,su(t,tIni-.05,.3));
 // la giuria di spalle con le palette
 [[190,0],[540,1],[890,2]].forEach(function(q,i){var k=su(t,tSca-.12+i*.13,.28);if(k>0){T([130,350,910][i],1050,1,(1-k)*1.2,function(){linea([[0,120],[0,-60]],'#a8663a',18,10);disco(0,-130,100,'#fffdf6',12);g.fillStyle=RO;g.font='96px Abr';g.textAlign='center';g.fillText('NO',0,-98)})}
  g.fillStyle=BO;g.beginPath();g.ellipse(q[0],1430,176,220,0,0,TAU);g.fill();g.beginPath();g.arc(q[0],1160,96,0,TAU);g.fill();g.fillStyle=['#2f2a44','#4a2440','#24404a'][i];g.beginPath();g.ellipse(q[0],1430,164,208,0,0,TAU);g.fill();g.fillStyle=['#3a2010','#8a8a92','#1c1420'][i];g.beginPath();g.arc(q[0],1160,85,0,TAU);g.fill()});terra(1400,'#5a3420',0,190,2)}
/* ---- 6: Zora la vampira e i film di Virzi' ---- */
function pipi(x,y,s,t){T(x,y,s,Math.sin(t*3)*.08,function(){var a=.6+.4*Math.sin(t*12);[-1,1].forEach(function(q){g.save();g.scale(q,1);var p=P('M10 0 C50 '+(-60*a)+' 110 '+(-90*a)+' 170 '+(-60*a)+' C150 '+(-30*a)+' 150 -4 160 24 C130 6 110 8 96 30 C80 8 56 8 40 32 Z');sag(p,'#2a1a3c',10,0);g.restore()});disco(0,4,30,'#2a1a3c',6);occhio(-10,0,8,0,0,null,t);occhio(12,0,8,0,0,null,t)})}
function v6(t){sfumo('#171c44','#4a2f6b',200,1200);sole(800,560,120,'#fbe3b4');for(var i=0;i<5;i++)pipi(200+i*190+Math.sin(t*1.4+i*2)*80,520+Math.cos(t*1.8+i)*70+(i%2)*110,.5+(i%3)*.14,t+i);
 terra(1000,'#2a2350',30,170,1);var sc=E.io(seg(t,A('e',4)-.15,tVir-.25))*1080;
 // manifesto 1
 T(540-sc,840,su(t,tZor-.25,.35),-.03,function(){box(-330,-340,660,640,'#8a1b33',14,8);g.fillStyle='#fbf1da';g.textAlign='center';g.font='112px Abr';g.fillText('ZORA',0,-210);g.font='92px Abr';g.fillText('la vampira',0,-110);g.save();g.beginPath();g.rect(-330,-340,660,640);g.clip();mica(0,620,740,{e:3,f:'z',b1:-PI*.86,b2:-PI*.14,l:200});g.restore();g.fillStyle='#8a1b33';g.fillRect(-330,186,660,114);if(t>tVer-.7)C.strip('con Carlo Verdone',0,236,72,{a:seg(t,tVer-.7,tVer-.45),bg:GI})});
 // manifesto 2: la pizza della pellicola
 T(1620-sc,840,1,.03,function(){box(-330,-340,660,640,'#f3b73b',14,8);g.save();g.translate(0,60);g.rotate(t*1.2);disco(0,0,190,'#4a4456',12);for(i=0;i<5;i++){g.save();g.rotate(i*TAU/5);g.fillStyle='#f3b73b';g.beginPath();g.arc(0,-106,48,0,TAU);g.fill();g.restore()}g.fillStyle='#f3b73b';g.beginPath();g.arc(0,0,24,0,TAU);g.fill();g.restore();g.fillStyle=INK;g.textAlign='center';g.font='76px Abr';g.fillText('i film di',0,-240);C.strip('Paolo Virzì',0,250,100,{bg:RO,c:'#fff'})});
 // spettatori
 for(i=0;i<7;i++){var y=1300+(i%2)*50+Math.sin(t*2+i)*4;disco(60+i*160,y,66,['#1c1834','#231c40'][i%2],8);g.fillStyle='#1c1834';g.beginPath();g.ellipse(60+i*160,y+190,112,130,0,0,TAU);g.fill()}terra(1430,'#141026',0,100,0)}
/* ---- 7: il premio ---- */
function statuina(x,y,k){T(x,y,k,0,function(){box(-70,-60,140,60,'#5a2a20',10,6);sag(P('M-34 -62 C-44 -160 -60 -190 -34 -250 C-70 -270 -96 -330 -70 -372 L-52 -362 C-66 -324 -44 -296 -16 -292 C-34 -330 34 -330 16 -292 C44 -296 66 -324 52 -362 L70 -372 C96 -330 70 -270 34 -250 C60 -190 44 -160 34 -62 Z'),GI,14);disco(0,-326,30,GI,8);g.fillStyle='rgba(255,255,255,.5)';g.fillRect(-16,-230,12,130)})}
function v7(t){C.raggi('#7a1b3a','#8c2446',540,900,t*.08,22);[[160,.32],[920,-.32]].forEach(function(q,i){T(q[0],190,1,q[1]+Math.sin(t*1.6+i*2)*.12,function(){var gr=g.createLinearGradient(0,0,0,1100);gr.addColorStop(0,'rgba(255,240,190,.55)');gr.addColorStop(1,'rgba(255,240,190,0)');g.fillStyle=gr;g.beginPath();g.moveTo(-30,0);g.lineTo(30,0);g.lineTo(210,1100);g.lineTo(-210,1100);g.fill()})});
 T(540,1190,1,0,function(){box(-330,0,660,300,'#c2313a',14,10);box(-240,-70,480,80,'#d9463f',12,8)});var k=su(t,tVin-.05,.4);
 mica(540,1130,620,{e:3,f:t>tVin?'g':'o',b1:t>tDav-.1?-PI*.72:PI*.62,b2:t>tDav-.1?-PI*.28:PI*.38,l:190,passo:t>tDav?t*5:0});if(k>0){var y=t<tDav?lerp(-100,700,E.io(seg(t,tVin-.1,tDav))):700;statuina(650+Math.sin(t*5)*4,y+(t>tDav?-Math.abs(Math.sin(t*5))*22:0),.62)}
 var R=L.rng(6);if(t>tDav)for(var i=0;i<46;i++){var u=((t-tDav)*.5+R())%1;g.save();g.translate(R()*1080,200+u*1200);g.rotate(R()*6+t*4);g.fillStyle=[GI,'#fff',RO,'#1f86c9'][i%4];g.fillRect(-13,-8,26,16);g.restore()}
 et(t,'La prima cosa bella',tPri-.1,t10-.1,{z:92,y:450});et(t,'2010',t10-.05,tDav-.1,{z:180,y:480,bg:RO,c:CR});et(t,'David di Donatello',tDav,VI[7][2]+.2,{z:88,y:418,bg:GI})}
/* ---- 8: dietro la macchina da presa, tra le case popolari ---- */
function cinepresa(x,y,s,t){T(x,y,s,0,function(){[[-90,250],[0,264],[90,250]].forEach(function(q){linea([[0,0],q],'#5a4a3a',18,10)});box(-120,-150,220,150,'#2a2a38',12,14);box(100,-116,64,82,'#4a4a5c',9,6);[-70,48].forEach(function(q,i){g.save();g.translate(q,-210);g.rotate(t*3);disco(0,0,64,'#4a4a5c',10);for(var j=0;j<4;j++){g.rotate(PI/2);g.fillStyle='#fbf1da';g.beginPath();g.arc(0,-34,15,0,TAU);g.fill()}g.restore()});g.fillStyle=RO;g.beginPath();g.arc(-84,-116,12,0,TAU);g.fill()})}
function v8(t){var gr=E.io(seg(t,tBel+.5,tDol+.2)),i,ve=t<tGir-.15;sfumo('#5fb7dc','#fdeec2');if(gr>0){g.save();g.globalAlpha=gr;sfumo('#55637f','#a9a5b8');g.restore()}sole(250,500,84);nubi(t,[[820,520,.9],[540,430,.6]]);
 var kv=1-E.i(seg(t,tGir-.4,tGir-.1)),kc=su(t,tGir-.1,.5);
 // il mare, dietro
 mare(t,930,{p:44});
 if(kc>0){ // le case popolari
  [[150,0,.98],[430,1,1.12],[720,2,1.0],[985,3,1.08]].forEach(function(q){C.put(gr>.5?B.cpb[q[1]]:B.cp[q[1]],q[0],1090,{k:q[2],sy:C.alza(t,tGir-.1+q[1]*.1,.45)})});
  // panni stesi
  if(t>tQui){linea([[160,700],[430,740],[700,690]],'#fffdf6',5,0);for(i=0;i<8;i++){var X=196+i*64,Y=708+Math.sin(i/7*PI)*26;g.fillStyle=['#fffdf6',RO,GI,'#1f86c9'][i%4];g.save();g.translate(X,Y);g.transform(1,0,Math.sin(t*3+i)*.14,1,0,0);g.fillRect(-22,0,44,62);g.restore()}}}
 if(ve){ // Venezia: palazzo e gondola
  T(0,(1-kv)*500,1,0,function(){for(i=0;i<5;i++){var X=100+i*220;T(X,960,[1,C.alza(t,tPrm-.25+i*.06,.4)],0,function(){sag(P('M-90 0 L-90 -300 L90 -300 L90 0 Z'),['#e8a07a','#f0c89a','#d98a8a','#e9b878','#e0a0a8'][i],14);g.fillStyle='#4a2a4a';for(var j=0;j<3;j++)for(var k=0;k<2;k++){g.beginPath();g.moveTo(-70+j*52,-30-k*130);g.lineTo(-70+j*52,-90-k*130);g.quadraticCurveTo(-54+j*52,-126-k*130,-38+j*52,-90-k*130);g.lineTo(-38+j*52,-30-k*130);g.fill()}})}});
  var gx=lerp(1400,300,seg(t,tPrm-.2,tGir+.2));T(gx,1010+Math.sin(t*2)*5,1.0,0,function(){sag(P('M-260 -60 C-200 20 180 20 236 -40 L262 -130 L238 -132 C226 -60 190 -40 140 -40 L-180 -40 C-220 -44 -240 -60 -260 -60 Z'),'#1c1624',12)})}
 terra(1086,'#d8b98a',6,190,2);terra(1300,'#b98f5e',10,160,4);
 // lei alla regia
 var ka=su(t,tReg-.35,.4);cinepresa(690,1010,.86,t);T(900,1300,ka,0,function(){linea([[-110,0],[70,-250]],'#6b3a2a',18,10);linea([[70,0],[-110,-250]],'#6b3a2a',18,10);box(-130,-190,220,34,'#24365e',8,4)});mica(lerp(300,420,E.io(seg(t,tGir-.3,tGir+.2))),1240,650,{e:3,f:gr>.5?'n':'g',b1:t>tDol-.6?PI*.62:PI*.62,b2:t<tPrm?-PI*.16+Math.sin(t*6)*.05:-.06,l:180});
 // megafono
 if(t<tGir)T(500,900,su(t,tReg-.1,.3)*(t<tFel-.2?1:0),-.35,function(){sag(P('M-90 -22 L40 -70 L40 70 L-90 22 Z'),RO,14);box(-130,-24,40,48,'#fffdf6',8,6)});
 // ciak
 var kk=su(t,tFel-.35,.35)*(1-E.i(seg(t,tPrm+1.5,tPrm+1.8)));if(kk>0)T(650,600,kk*.8,-.05,function(){box(-270,-90,540,240,'#24202e',14,8);g.fillStyle='#fff';g.textAlign='center';g.font='110px Abr';g.fillText('Felicità',0,62);g.save();g.translate(-270,-96);g.rotate(-.34*(1-E.i(seg(t,tFel-.05,tFel+.1))));box(0,-62,540,58,'#fffdf6',14,4);for(i=0;i<6;i++){g.fillStyle='#24202e';g.beginPath();g.moveTo(20+i*92,-4);g.lineTo(60+i*92,-62);g.lineTo(104+i*92,-62);g.lineTo(64+i*92,-4);g.fill()}g.restore()});
 if(t<tPrm+.1&&t>t23-.1)et(t,'2023',t23-.05,tFel-.35,{z:170,y:500,bg:RO,c:CR});et(t,'premio del pubblico',tPrm-.05,tVen-.1,{z:64,x:680,y:740,bg:GI});et(t,'a Venezia',tVen-.08,tGir-.1,{z:92,x:680,y:745,bg:GI});
 if(t>tFiu-.1){cartello(220,1090,'FIUMICINO','#24618f',su(t,tFiu-.1)*giu(t,tSon),{z:56,h:80});cartello(860,1090,'OSTIA','#c8741c',su(t,tOs2-.1)*giu(t,tSon),{z:70,h:80})}
 et(t,'«tanta bellezza,',A('tanta')-.05,tQ-.1,{z:104,y:450,bg:GI,f:'Fel',it:1});et(t,'anche tanto dolore»',A('anche',1)-.05,tQ-.1,{z:96,y:566,bg:'#24365e',c:CR,f:'Fel',it:1});if(gr>.4){g.save();g.globalAlpha=(gr-.4)*1.3;pioggia(t,46,{l:46});g.restore()}}
var F=[v1,v2,v3,v4,v5,v6,v7,v8],TM=[tNat,tSub+.6,tPap+.5,tCin,tRoc,tVer,tMig+.5,tBel];
function cornice(i,f){var q=VI[i],X=q[0]*W,Y=q[1]*H;g.save();g.translate(X,Y);g.fillStyle='rgba(20,8,26,.25)';g.fillRect(40,182,1020,1510);g.fillStyle=BO;g.fillRect(16,156,1048,1534);g.save();g.beginPath();g.rect(36,176,1008,1494);g.clip();f();g.restore();g.strokeStyle=INK;g.lineWidth=7;g.strokeRect(36,176,1008,1494);g.restore()}
function dove(t){var i=0,k;for(k=0;k<8;k++)if(t>=VI[k][2])i=k;var q=VI[i],r=VI[Math.max(0,i-1)],u=E.io(seg(t,q[2],q[2]+.42));return{i:i,x:lerp(r[0],q[0],u)*W,y:lerp(r[1],q[1],u)*H,u:u}}
function scena(t){var d=dove(t),zo=E.io(seg(t,tQ-.45,tQ+.35)),z=lerp(1-.05*Math.sin(d.u*PI),.19,zo),cx=lerp(d.x+540,W+4,zo),cy=lerp(d.y+900,H*2+130,zo);g.fillStyle='#e9d9b6';g.fillRect(0,0,1080,1920);g.fillStyle='rgba(212,42,30,.16)';for(var y=0;y<44;y++)for(var x=0;x<25;x++){g.beginPath();g.arc(x*46+(y%2)*23,y*46,8+5*Math.sin(x*.4+y*.3),0,TAU);g.fill()}
 g.save();g.translate(540,900+lerp(0,385,zo));g.scale(z,z);g.rotate(zo*-.03);g.translate(-cx,-cy);if(zo>0){g.fillStyle='rgba(20,8,26,.35)';g.fillRect(-30,60,2220,6560);g.fillStyle=CR;g.fillRect(-60,20,2280,6560)}
 for(var i=0;i<8;i++){var viva=i===d.i||(d.u<1&&i===d.i-1);if(viva)cornice(i,function(){F[i](t)});else if(zo>0||(Math.abs(VI[i][0]*W+540-cx)<1090&&Math.abs(VI[i][1]*H+900-cy)<1750))(function(i){cornice(i,function(){g.drawImage(B.sn[i],0,0,1080,1920)})})(i)}
 g.restore();
 var u=E.i(seg(t,tMic-.5,tMic-.12));if(u<1){g.save();g.translate(0,-820*u);C.strip("Ostia e dintorni: l'Axa",540,392,66,{r:-.015,bg:GI});C.lettere('MICAELA',540,552,150,[RO,'#24618f'],{max:860,t:t,balla:1});C.lettere('RAMAZZOTTI',540,700,150,['#24618f',RO],{max:900,t:t,balla:1});g.restore()}
 fine(t,tQ,'Il suo film','che ami di più?',DUR,{s1:92,s2:104});S.anello(t,DUR)}
function prepara(){B.nuv=C.nuvola();var h='#d9a441';function M(o){return nuovo(Object.assign({hair:'lunghi',cap:h,pelle:0},o))}function set(o,x){var r={};[['g',{occhi:'gioia',bocca:'ride'}],['o',{bocca:'o'}],['t',{occhi:'giu',bocca:'giu'}],['n',{}],['z',Object.assign({occhi:'gioia',bocca:'ride'},x||{})]].forEach(function(q){r[q[0]]=M(Object.assign({},o,q[1]))});return r}
 B.m=[set({tipo:'canotta',c1:RO,c2:'#24508a',scalzo:1}),set({tipo:'gonna',c1:'#24618f',c2:'#ffd23f'}),set({tipo:'giacca',c1:'#c2313a',c2:'#24365e',c3:'#fffaf0',crav:0}),set({tipo:'gonna',c1:'#2a1a3c',c2:'#c2313a'},{extra:function(x){x.fillStyle='#fff';x.beginPath();x.moveTo(204,242);x.lineTo(212,262);x.lineTo(220,242);x.moveTo(228,242);x.lineTo(236,262);x.lineTo(244,242);x.fill()}})];
 B.ra=nuovo({tipo:'giacca',c1:'#2f2a44',c2:'#24508a',c3:'#fffaf0',crav:0,hair:'corti',cap:'#1c1420',pelle:1,occhi:'gioia',bocca:'ride'});B.pap=nuovo({tipo:'giacca',c1:'#6b5a3a',c2:'#4a4038',c3:'#e9dcc0',crav:0,hair:'corti',cap:'#8a6a3a',barba:'#8a6a3a',pelle:0});B.pap2=nuovo({tipo:'giacca',c1:'#6b5a3a',c2:'#4a4038',c3:'#e9dcc0',crav:0,hair:'corti',cap:'#8a6a3a',barba:'#8a6a3a',pelle:0,sop:-1,bocca:'giu'});
 function cp(b){return [['#e2a45c','#8a3f2c',300,440],['#d9785a','#5a2f3b',280,520],['#e9c07a','#7a3b2e',300,470],['#c98a6a','#5a2f3b',290,540]].map(function(q,i){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:3+i%2,piani:5,piatto:1,luce:b?function(a,c){return (a*3+c*5+i)%3!==0}:null})})}B.cp=cp(0);B.cpb=cp(1);
 // istantanee delle vignette per la pagina intera
 var og=g;B.sn=F.map(function(f,i){var c=C.mk(540,960),x=c.getContext('2d');x.scale(.5,.5);g=x;C.K.g=x;f(TM[i]);return c});g=og;C.K.g=og}
C.avvia(DUR,function(){g=C.K.g;prepara();S.scatto(scena)},scena,{segui:SEGUI,max:21});
})();
