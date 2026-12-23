(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,TAU=Math.PI*2,PI=Math.PI,DUR=38.7,g,S={};
var tBar=A('bar'),tPor=A('porcacci'),tOgni=A('ogni'),tSie=A('siede'),tUomo=A('uomo'),tGua=A('guarda'),tLe=A('le'),tSca=A('scale'),tMet=A('metro'),tFer=A('ferme'),tMesi=A('mesi'),tMa=A('ma'),tLun=A('lunga'),tDaQ=A('da',1),tArg=A("d'argilla"),tSec=A('secoli'),tUsc=A('usciti'),tMat=A('mattoni'),tRom=A('roma'),tDel=A('delle'),tRes=A('resta'),tCim=A('ciminiera'),tLeg=A('leggenda'),t08=A('1908'),tLen=A('lenin'),tPas=A('passato'),tQui=A('qui'),tVal=A('valle'),tInf=A("dell'inferno"),tSar=A('sarà'),tVero=A('vero'),tQue=A('questa'),tTit=A('stradone',1),tFra=A('francesco'),tEtu=A('tu'),tQual=A('quale'),tGuar=A('guardi'),tQuar=A('quartiere?');
var P2=tMa-.42,P3=A('e',1)-.38,P4=tQue-.3,T5=A('e',2)-.32;
function mattone(x,X,Y,w,h,c){x.fillStyle=c;x.fillRect(X,Y,w,h)}
var ROSSI=['#c4532f','#b5472a','#d0643a','#a83f26','#c95a38'];
function muro(x,clip,x0,y0,w,h,seme){var R=L.rng(seme||3);x.save();x.clip(clip);x.fillStyle='#8f3622';x.fillRect(x0,y0,w,h);for(var j=0;j*19<h;j++)for(var i=-1;i*44<w;i++)mattone(x,x0+i*44+(j%2)*22,y0+j*19,41,16,ROSSI[Math.floor(R()*5)]);x.restore()}
/* ---- disegni ---- */
function bar(){return C.sprite(820,900,function(x){var c=P('M20 896 L20 60 L800 60 L800 896 Z');C.ritaglia(x,[[c,'#e9b05a'],[P('M0 70 L30 10 L790 10 L820 70 Z'),'#a83a2a']],18);
  x.fillStyle='rgba(255,255,255,.14)';x.fillRect(20,70,250,826);x.strokeStyle='rgba(60,16,20,.35)';x.lineWidth=5;for(var i=0;i<16;i++){x.beginPath();x.moveTo(50+i*48,14);x.lineTo(30+i*51,66);x.stroke()}
  // finestre del primo piano
  [130,340,480,690].forEach(function(X,i){if(i===1||i===2)X+=0;x.fillStyle=C.BO;x.fillRect(X-44,112,88,136);x.fillStyle='#5a7f8c';x.fillRect(X-34,122,68,118);x.fillStyle=C.BO;x.fillRect(X-3,122,6,118);x.fillStyle='#2f6b3a';x.fillRect(X-80,112,36,136);x.fillRect(X+44,112,36,136);x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=4;for(var j=0;j<8;j++){x.beginPath();x.moveTo(X-76,124+j*16);x.lineTo(X-48,124+j*16);x.moveTo(X+48,124+j*16);x.lineTo(X+76,124+j*16);x.stroke()}});
  // insegna
  x.fillStyle=C.BO;x.fillRect(60,280,700,124);x.fillStyle='#2a1a2c';x.fillRect(70,290,680,104);
  // vetrina
  x.fillStyle=C.BO;x.fillRect(52,520,716,376);x.fillStyle='#6b3324';x.fillRect(62,530,696,366);x.fillStyle='#f6d58e';x.fillRect(80,548,250,250);x.fillRect(490,548,250,250);x.fillStyle='#fbe6b4';x.fillRect(352,548,116,348);x.fillStyle='#8a4a2a';[[84,700,240],[494,700,240]].forEach(function(q){x.fillRect(q[0],q[1],q[2],10)});
  // bottiglie e macchina del caffe'
  ['#2f6b3a','#d42a1e','#24365e','#f3b73b','#8a4a2a','#2f6b3a'].forEach(function(c,i){x.fillStyle=c;x.fillRect(100+i*36,640,20,60);x.fillRect(106+i*36,618,8,26)});x.fillStyle='#c9ccd2';x.beginPath();x.roundRect(520,612,190,88,14);x.fill();x.fillStyle='#2a1a2c';x.fillRect(536,660,158,10);[560,612,664].forEach(function(X){x.fillRect(X,670,16,16)});x.fillStyle='#d42a1e';x.beginPath();x.arc(690,632,8,0,TAU);x.fill();x.fillStyle='#8a4a2a';x.beginPath();x.arc(452,726,8,0,TAU);x.fill();
  // tenda a festoni
  for(i=0;i<9;i++){x.fillStyle=i%2?'#fff6dc':'#d42a1e';x.beginPath();x.moveTo(66+i*76.4,414);x.lineTo(66+(i+1)*76.4,414);x.lineTo(40+(i+1)*82.2,520);x.arc(40+i*82.2+41.1,520,41.1,0,PI);x.lineTo(40+i*82.2,520);x.fill()}x.fillStyle='rgba(30,10,20,.16)';x.fillRect(40,500,740,20)},{s:1,m:30})}
function tavolo(){return C.sprite(430,300,function(x){C.ritaglia(x,[[P('M196 296 L200 120 L230 120 L234 296 Z'),'#5a4a4a'],[P('M110 296 C120 268 310 268 320 296 Z'),'#5a4a4a'],[P('M20 60 L46 214 C90 238 130 206 172 226 C214 244 250 208 296 226 C330 238 362 226 384 210 L410 60 Z'),'#fff6dc'],[P('M8 52 C8 20 422 20 422 52 C422 84 8 84 8 52 Z'),'#fff6dc']],14);
  x.save();x.clip(P('M20 60 L46 214 C90 238 130 206 172 226 C214 244 250 208 296 226 C330 238 362 226 384 210 L410 60 Z'));x.fillStyle='rgba(212,42,30,.78)';for(var i=0;i<11;i+=1)if(i%2)x.fillRect(i*40-4,60,40,200);x.fillStyle='rgba(212,42,30,.35)';[100,176].forEach(function(Y){x.fillRect(0,Y,430,38)});x.restore();x.save();x.clip(P('M8 52 C8 20 422 20 422 52 C422 84 8 84 8 52 Z'));x.fillStyle='rgba(212,42,30,.6)';for(i=0;i<11;i++)if(i%2)x.fillRect(i*40-4,20,40,70);x.restore()},{s:1})}
function tazza(){return C.sprite(84,60,function(x){C.ritaglia(x,[[P('M4 46 C4 60 72 60 72 46 Z'),'#fffdf6'],[P('M14 10 L62 10 C62 40 54 50 38 50 C22 50 14 40 14 10 Z'),'#fffdf6'],[P('M60 16 C82 14 82 38 56 38 L56 32 C72 32 72 20 60 22 Z'),'#fffdf6']],8);x.fillStyle='#d42a1e';x.fillRect(16,20,45,6);x.fillStyle='#4a2418';x.beginPath();x.ellipse(38,11,22,5,0,0,TAU);x.fill()},{s:1.2,m:14,b:6,dx:3,dy:4})}
function ciminiera(){return C.sprite(190,900,function(x){var f=P('M46 896 L68 70 L122 70 L144 896 Z'),t=P('M56 74 L50 18 L140 18 L134 74 Z');C.ritaglia(x,[[f,'#c4532f'],[t,'#a83f26']],16);muro(x,f,20,60,150,840,7);muro(x,t,40,10,120,70,9);x.fillStyle='rgba(255,255,255,.14)';x.save();x.clip(f);x.fillRect(40,60,38,840);x.fillStyle='rgba(30,8,20,.22)';x.fillRect(108,60,50,840);x.restore();x.fillStyle='#e9cfa0';x.fillRect(64,122,62,12);x.fillRect(56,430,78,10);x.fillStyle='#2a1a2c';x.beginPath();x.ellipse(95,20,38,7,0,0,TAU);x.fill()},{s:1,m:26})}
function fornace(){return C.sprite(640,480,function(x){var c=P('M24 476 L24 190 L616 190 L616 476 Z'),t=P('M-4 200 L70 70 L570 70 L644 200 Z');C.ritaglia(x,[[c,'#c4532f'],[t,'#8a3a26']],18);muro(x,c,20,186,600,300,5);x.strokeStyle='rgba(40,10,16,.35)';x.lineWidth=5;for(var i=0;i<18;i++){x.beginPath();x.moveTo(82+i*28,74);x.lineTo(14+i*36,196);x.stroke()}
  [112,320,528].forEach(function(X){x.fillStyle='#e9cfa0';x.beginPath();x.arc(X,370,82,PI,TAU);x.lineTo(X+82,476);x.lineTo(X-82,476);x.fill();x.fillStyle='#2a1218';x.beginPath();x.arc(X,370,64,PI,TAU);x.lineTo(X+64,476);x.lineTo(X-64,476);x.fill()});x.fillStyle='#2a1218';for(i=0;i<5;i++){x.beginPath();x.arc(110+i*105,240,15,0,TAU);x.fill()}},{s:1})}
function cava(){return C.sprite(1500,760,function(x){var F=[[P('M0 756 L0 330 L70 210 L230 150 L250 96 L470 40 L640 60 L660 120 L880 100 L900 210 L1130 220 L1150 340 L1330 350 L1350 480 L1500 500 L1500 756 Z'),'#e0a15a'],[P('M0 756 L0 440 L210 360 L230 300 L520 250 L540 330 L800 310 L820 420 L1080 430 L1100 540 L1330 560 L1500 640 L1500 756 Z'),'#cf7f45'],[P('M0 756 L0 580 L260 520 L280 470 L600 460 L620 540 L900 550 L920 640 L1500 720 L1500 756 Z'),'#b9623a']];C.ritaglia(x,F,18);x.lineWidth=7;x.strokeStyle='rgba(255,246,220,.35)';[['M20 300 L240 210 L640 170 L870 180',0],['M10 520 L220 440 L520 400 L790 410',1],['M20 660 L270 600 L600 590 L890 620',2]].forEach(function(q){x.stroke(P(q[0]))});x.fillStyle='rgba(90,30,20,.20)';for(var i=0,R=L.rng(8);i<90;i++){x.beginPath();x.ellipse(40+R()*1300,360+R()*370,5+R()*12,3+R()*5,0,0,TAU);x.fill()}
  // ciuffi d'erba in cima
  x.fillStyle='#6f9a4a';[[250,100],[330,74],[420,50],[520,50],[600,60],[720,116],[820,106]].forEach(function(q){x.beginPath();x.moveTo(q[0]-26,q[1]+4);x.lineTo(q[0]-14,q[1]-24);x.lineTo(q[0]-4,q[1]);x.lineTo(q[0]+8,q[1]-34);x.lineTo(q[0]+14,q[1]);x.lineTo(q[0]+28,q[1]-16);x.lineTo(q[0]+30,q[1]+6);x.fill()})},{s:.9})}
function scala(){return C.sprite(980,820,function(x){
  // parete e vano
  var F=[[P('M10 816 L10 640 L560 110 L970 110 L970 816 Z'),'#8d99a6']];C.ritaglia(x,F,18);x.save();x.clip(F[0][0]);x.fillStyle='rgba(255,255,255,.14)';for(var i=0;i<14;i++)x.fillRect(i*76,0,5,820);x.fillStyle='rgba(20,10,30,.14)';x.fillRect(0,700,980,120);x.restore();
  // gradini
  x.fillStyle='#4b5563';x.beginPath();x.moveTo(70,700);for(i=0;i<13;i++){x.lineTo(110+i*42,700-i*42);x.lineTo(110+i*42,658-i*42);}x.lineTo(700,154);x.lineTo(700,240);x.lineTo(150,790);x.lineTo(70,790);x.fill();x.strokeStyle='#f3b73b';x.lineWidth=6;for(i=0;i<13;i++){x.beginPath();x.moveTo(110+i*42,658-i*42);x.lineTo(150+i*42,658-i*42);x.stroke()}},{s:1})}
function corrimano(){return C.sprite(980,820,function(x){x.lineCap='round';x.lineJoin='round';var p=P('M40 706 C40 660 96 640 128 610 L600 138 C626 112 650 104 700 104');x.strokeStyle=C.BO;x.lineWidth=52;x.stroke(p);x.strokeStyle='#24202e';x.lineWidth=34;x.stroke(p);x.strokeStyle='rgba(255,255,255,.22)';x.lineWidth=7;x.translate(-6,-7);x.stroke(p)},{s:1})}
function ragno(){return C.sprite(120,90,function(x){x.strokeStyle='#2a1a2c';x.lineWidth=6;x.lineCap='round';[-1,1].forEach(function(d){[[-26,-20],[-6,-4],[10,14],[24,30]].forEach(function(q){x.beginPath();x.moveTo(60,46);x.quadraticCurveTo(60+d*34,46+q[0]-10,60+d*50,46+q[1]+8);x.stroke()})});x.fillStyle='#2a1a2c';x.beginPath();x.ellipse(60,48,23,20,0,0,TAU);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(52,44,7,0,TAU);x.arc(68,44,7,0,TAU);x.fill();x.fillStyle='#2a1a2c';x.beginPath();x.arc(53,46,3.4,0,TAU);x.arc(67,46,3.4,0,TAU);x.fill()},{s:1.2,m:12,b:5,dx:3,dy:4})}
function auto(c){return C.sprite(300,130,function(x){C.ritaglia(x,[[P('M14 104 C10 70 30 60 70 56 C96 20 120 14 160 14 C200 14 222 30 238 56 C278 60 292 74 286 104 Z'),c]],12);x.fillStyle='#bfe0e6';x.beginPath();x.moveTo(92,56);x.quadraticCurveTo(112,28,150,28);x.lineTo(150,56);x.fill();x.beginPath();x.moveTo(162,56);x.lineTo(162,28);x.quadraticCurveTo(196,28,216,56);x.fill();x.fillStyle='#2a1a2c';[80,222].forEach(function(X){x.beginPath();x.arc(X,104,24,0,TAU);x.fill()});x.fillStyle='#8a7f78';[80,222].forEach(function(X){x.beginPath();x.arc(X,104,9,0,TAU);x.fill()})},{s:1})}
function fiamma(){return C.sprite(150,240,function(x){C.ritaglia(x,[[P('M75 236 C10 236 -4 170 26 122 C36 106 44 96 42 70 C66 84 72 104 72 122 C92 92 92 48 74 6 C124 44 150 112 142 168 C136 214 112 236 75 236 Z'),'#d42a1e']],12);x.fillStyle='#f3b73b';x.beginPath();x.moveTo(76,232);x.bezierCurveTo(30,232,30,186,52,156);x.bezierCurveTo(60,174,70,170,76,150);x.bezierCurveTo(80,130,86,120,84,96);x.bezierCurveTo(112,130,122,160,116,192);x.bezierCurveTo(112,220,100,232,76,232);x.fill()},{s:1,m:18})}
function piccione(){return C.sprite(150,120,function(x){C.ritaglia(x,[[P('M10 78 L48 58 C60 34 92 34 104 44 C104 20 134 18 138 38 L148 46 L136 50 C132 84 108 100 78 98 C52 98 40 84 10 78 Z'),'#7f8ba0']],10);x.fillStyle='#5e6a80';x.beginPath();x.moveTo(44,64);x.quadraticCurveTo(76,50,98,72);x.quadraticCurveTo(74,92,48,80);x.fill();x.fillStyle='#f3b73b';x.beginPath();x.moveTo(138,40);x.lineTo(150,46);x.lineTo(137,49);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(124,36,6,0,TAU);x.fill();x.fillStyle='#2a1a2c';x.beginPath();x.arc(126,36,3,0,TAU);x.fill();x.strokeStyle='#d9785a';x.lineWidth=5;[72,90].forEach(function(X){x.beginPath();x.moveTo(X,96);x.lineTo(X,114);x.stroke()})},{s:1,m:14,b:6,dx:3,dy:4})}
// Roma fatta di mattoni: palazzo, cupola, archi. ogni mattone ha il suo volo
var ROMA=(function(){var o=[],R=L.rng(21),bw=30,bh=15;function den(X,Y){ // X verso destra, Y verso l'alto
   if(X>0&&X<176&&Y<405){var c=(X-13)%52,r=(Y-90)%78;return !(X>13&&X<166&&c>8&&c<42&&r>16&&r<60&&Y>90)&&!(X>62&&X<116&&Y<70)}
   if(X>198&&X<566&&Y<285){var d=Math.abs(X-382);return !(d<40&&Y<110)&&!((X-382)*(X-382)+(Y-110)*(Y-110)<1600)&&!(d>88&&d<136&&Y>30&&Y<120)&&!(d>88&&d<136&&Y>165&&Y<235)}
   if(X>250&&X<514&&Y>=285&&Y<390){var u=(X-250)%53;return !(u>14&&u<40&&Y>305&&Y<370)}
   if(X>236&&X<528&&Y>=390&&Y<410)return true;
   if(Y>=410&&Y<610&&Math.pow((X-382)/134,2)+Math.pow((Y-405)/205,2)<1)return true;
   if(Math.abs(X-382)<30&&Y>=590&&Y<655)return true;
   if(X>588&&X<966&&Y<435){var w=(X-588)%126-63,v=Y%217;return !(Math.abs(w)<38&&v<112)&&!(w*w+(v-112)*(v-112)<1444)}
   return false}
  for(var j=0;j*bh<690;j++)for(var i=0;i*bw<980;i++){var X=i*bw+(j%2)*bw/2,Y=j*bh+7;if(den(X+bw/2,Y))o.push({x:X,y:j*bh,c:ROSSI[Math.floor(R()*5)],d:R(),s:R()})}
  return o})();
function prepara(){g=C.K.g;
 function occhiali(d,col){return function(x){[182,260].forEach(function(X){x.fillStyle='#fffdf6';x.beginPath();x.arc(X,184,27,0,TAU);x.fill();x.strokeStyle=col||'#3a241c';x.lineWidth=7;x.stroke();x.fillStyle=C.INK;x.beginPath();x.arc(X+d,186,9,0,TAU);x.fill()});x.strokeStyle=col||'#3a241c';x.beginPath();x.moveTo(209,180);x.lineTo(233,180);x.stroke();x.fillStyle='#e6e2da';x.beginPath();x.moveTo(180,236);x.quadraticCurveTo(200,218,221,226);x.quadraticCurveTo(242,218,262,236);x.quadraticCurveTo(242,246,221,238);x.quadraticCurveTo(200,246,180,236);x.fill()}}
 function pen(d,b){return C.persona({tipo:'giacca',c1:'#5f7d4c',c2:'#5b5048',c3:'#cfe0ea',crav:0,hair:'tonsura',cap:'#dcd8d0',pelle:0,bocca:b||'',extra:occhiali(d)})}
 S.p0=pen(0);S.pS=pen(-13);S.pD=pen(13);
 var len={tipo:'giacca',c1:'#3a3f52',c2:'#2c2f3d',c3:'#fbf1da',crav:'#8a2a24',hair:'corti',cap:'#8a4a2a',hat:'coppola',hatc:'#2f3446',hatc2:'#20242f',pelle:3,extra:function(x){x.fillStyle='#8a4a2a';x.beginPath();x.moveTo(186,234);x.quadraticCurveTo(204,216,221,226);x.quadraticCurveTo(240,216,258,234);x.quadraticCurveTo(240,242,221,235);x.quadraticCurveTo(204,242,186,234);x.fill();x.beginPath();x.moveTo(196,262);x.quadraticCurveTo(221,254,248,262);x.quadraticCurveTo(246,300,221,322);x.quadraticCurveTo(198,300,196,262);x.fill()}};
 S.len=C.persona(len);
 // la sagoma vuota di Lenin
 S.vuoto=(function(o){var c=C.mk(o.c.width,o.c.height),x=c.getContext('2d');x.drawImage(o.c,0,0);var d=x.getImageData(0,0,c.width,c.height);for(var i=3;i<d.data.length;i+=4)d.data[i]=Math.max(0,Math.min(255,(d.data[i]-112)*1.9));x.putImageData(d,0,0);x.globalCompositeOperation='source-in';x.fillStyle='#fbf1da';x.fillRect(0,0,c.width,c.height);return{c:c,w:o.w,h:o.h,m:o.m,s:o.s,pelle:'#fbf1da',manica:'#fbf1da'}})(C.persona(Object.assign({ombra:0},len)));
 S.op=[C.persona({tipo:'giacca',c1:'#f1e3bf',c2:'#4f6070',c3:'#d9785a',crav:0,hair:'corti',cap:'#2a1712',barba:'#2a1712',pelle:2,occhi:'gioia'}),C.persona({tipo:'giacca',c1:'#b9824a',c2:'#5a4a3a',c3:'#fff6dc',crav:0,hat:'coppola',hatc:'#7a6a52',hatc2:'#5a4c3a',pelle:1}),C.persona({tipo:'giacca',c1:'#d9684a',c2:'#4a3a34',c3:'#fff6dc',crav:0,hair:'corti',cap:'#8a5a3a',barba:'#8a5a3a',hat:'feltro',hatc:'#e8c46a',pelle:1})];
 S.opO=[C.persona({tipo:'giacca',c1:'#f1e3bf',c2:'#4f6070',c3:'#d9785a',crav:0,hair:'corti',cap:'#2a1712',barba:'#2a1712',pelle:2,bocca:'o'}),C.persona({tipo:'giacca',c1:'#b9824a',c2:'#5a4a3a',c3:'#fff6dc',crav:0,hat:'coppola',hatc:'#7a6a52',hatc2:'#5a4c3a',pelle:1,bocca:'o'})];
 S.donna=C.persona({tipo:'gonna',c1:'#2f8a9a',c2:'#f3b73b',c3:'#fff',hair:'lunghi',cap:'#3a241c',pelle:0,bocca:'giu',sop:-1});S.donnaG=C.persona({tipo:'gonna',c1:'#2f8a9a',c2:'#f3b73b',c3:'#fff',hair:'lunghi',cap:'#3a241c',pelle:0,bocca:'ride',occhi:'gioia'});S.rag=C.persona({tipo:'giacca',c1:'#d9785a',c2:'#24365e',c3:'#fff6dc',crav:0,hair:'ricci',cap:'#2a1712',pelle:2,bocca:'ride'});
 S.bar=bar();S.tav=tavolo();S.taz=tazza();S.cim=ciminiera();S.for=fornace();S.cava=cava();S.sca=scala();S.cor=corrimano();S.rgn=ragno();S.fia=fiamma();S.pic=piccione();S.nuv=C.nuvola();S.fumo=C.nuvola({c:'#8f8291'});S.pin=C.pino();S.pio=C.pioppo();
 S.auto=['#24618f','#f3b73b','#d42a1e'].map(auto);
 S.pal=[['#e8a05a','#a83a2a',300,520],['#f0c27a','#7a3b2e',280,620],['#d9785a','#5a2f3b',320,560],['#efd09a','#a83a2a',300,700]].map(function(q,i){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:4,piani:6,piatto:i%2})});
 S.notte=[['#4a4a78','#1d2140',300,420],['#5a4470','#1d2140',280,360]].map(function(q,i){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:3,piani:4,luce:function(a,b){return (a+b*2+i)%4===1},pers:'rgba(20,10,40,.3)'})});
 S.panc=C.sprite(230,190,function(x){C.ritaglia(x,[[P('M10 184 L10 20 L190 20 L190 184 Z'),'#fffdf6'],[P('M10 60 L10 10 L190 10 L190 60 Z'),'#d42a1e']],10);x.strokeStyle='#cbb98e';x.lineWidth=4;for(var i=0;i<4;i++)for(var j=0;j<3;j++){x.strokeRect(26+i*39,74+j*34,31,26);x.save();x.strokeStyle='#d42a1e';x.beginPath();x.moveTo(30+i*39,78+j*34);x.lineTo(53+i*39,96+j*34);x.moveTo(53+i*39,78+j*34);x.lineTo(30+i*39,96+j*34);x.stroke();x.restore()}x.fillStyle='#2a1a2c';x.fillRect(48,2,10,22);x.fillRect(142,2,10,22)},{s:1.2});
}
/* 1 · il bar, il pensionato, la scala mobile ferma */
function s1(t){var k=C.apertura(t,-1,P2+.2),cx=key([[0,540],[tLe-.35,540],[tSca+.55,1840,'io'],[P2+.2,1870]],t),z=key([[0,1.0],[tOgni-.2,1.0],[tGua+.1,1.13,'sine'],[tLe-.35,1.15,'sine'],[tSca+.55,1,'io'],[P2,1.03,'sine']],t);
 var giorni=seg(t,tOgni-.05,tOgni+2.0)*3,u=t<tOgni-.05?.42:giorni>=3?.46:giorni%1,notte=t>tOgni-.05&&giorni<3?Math.max(0,1-Math.min(u,1-u)/.16)*.62:0;
 g.save();g.translate(540,1000);g.scale(z,z);g.translate(-540,-1000);C.fondale(k,'#8fcadb','#a0d5e3',540,820,t*.03);if(notte>.01){g.save();g.globalAlpha=notte;C.fondale(k,'#2b2d5e','#33366c',540,820,t*.03);g.restore()}
 C.inpiedi(k,1330,function(){var sx=lerp(-160,1240,u),sy=1000-Math.sin(u*PI)*520;g.fillStyle='#fff3c8';g.beginPath();g.arc(sx-(cx-540)*.05,sy,112,0,TAU);g.fill();[[120,560,.8],[960,470,.7],[640,720,.5]].forEach(function(n,i){C.put(S.nuv,n[0]+Math.sin(t*.5+i)*26-(cx-540)*.12+(i<2?0:300),n[1],{k:n[2]})})});
 g.save();g.translate(-(cx-540)*.55,0);C.inpiedi(k,1330,function(){C.striscia(-500,2600,960,600,'#8fb27a',C.ondina(210,70,.9));C.striscia(-500,2600,1080,600,'#7fa368',C.ondina(150,40,2.2));for(var i=0;i<7;i++)C.put(i%3?S.pin:S.pio,-120+i*300,1150,{k:.42+.06*(i%2)});C.put(S.cim,930,1240,{k:.92})});
 // Lenin fa capolino dietro la ciminiera, solo nel titolo
 g.restore();
 g.save();g.translate(540-cx,0);
 var tit=1-E.i(seg(t,tBar-.32,tBar+.02));
 var kb=C.alza(t,tBar-.12,.5);C.inpiedi(k,1345,function(){C.put(S.pal[2],-60,1345,{k:1.0});C.put(S.pal[3],1130,1345,{k:.9});if(kb>0){g.save();g.translate(540,1345);g.scale(1,kb);C.put(S.bar,0,0,{k:1.0});
   // insegna al neon
   var on=t>tPor-.05?(t<tPor+.42?(Math.sin(t*70)>-.2?1:.25):1):.0;g.textAlign='center';g.font='96px Abr';if(g.letterSpacing!==undefined)g.letterSpacing='8px';g.save();g.globalAlpha=.24;g.fillStyle='#fff6dc';g.fillText('PORCACCI',0,-523);g.restore();if(on){g.save();g.globalAlpha=on;g.shadowColor='#ff6a3a';g.shadowBlur=34;g.fillStyle='#ffd9a0';g.fillText('PORCACCI',0,-523);g.shadowBlur=12;g.fillText('PORCACCI',0,-523);g.restore()}g.restore()}});
 // strada
 C.striscia(-900,2900,1340,700,'#d9b98a',C.ondina(190,6,1));C.striscia(-900,2900,1700,500,'#6b6470',function(){return 0});g.fillStyle='rgba(251,241,218,.75)';for(var i=0;i<26;i++)g.fillRect(-880+i*150,1800,86,14);
 // stazione, scala mobile
 var ks=C.alza(t,tLe-.2,.55);if(ks>0){C.inpiedi(k,1345,function(){C.put(S.pal[1],1440,1345,{k:1.0,sy:ks});C.put(S.pal[3],2370,1345,{k:1.1,sy:ks});g.save();g.translate(1840,1420);g.scale(1,ks);
    C.put(S.sca,0,0,{k:1.0});
    // chi aspetta, ferma sul gradino
    C.attore(S.donna,-205,-196,520,{b1:t>tFer-.1?2.6:1.9,b2:t>tFer-.1?.35+Math.sin(t*6)*.12:1.2,l:150,r:Math.sin(t*1.5)*.012});C.put(S.cor,0,0,{k:1.0});
    // ragnatela
    var rw=seg(t,tFer-.2,tMesi+.2);if(rw>0){g.save();g.translate(-362,-690);g.strokeStyle='rgba(255,253,246,.95)';g.lineWidth=5;g.lineCap='round';for(var r=0;r<6;r++){var a=-.16-r*.25;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*230*rw,Math.sin(a)*-230*rw);g.stroke()}for(var q=1;q<5;q++){if(rw<q/5)break;g.beginPath();for(r=0;r<6;r++){a=-.16-r*.25;var R0=q*46,X=Math.cos(a)*R0,Y=-Math.sin(a)*R0;if(!r)g.moveTo(X,Y);else{var am=a+.125;g.quadraticCurveTo(Math.cos(am)*R0*.86,-Math.sin(am)*R0*.86,X,Y)}}g.stroke()}g.restore()}
    g.restore()});
   // palina della metro
   g.save();g.translate(1470,1430);g.scale(1,ks);g.fillStyle=C.BO;g.fillRect(-15,-760,30,760);g.fillStyle='#2a1a2c';g.fillRect(-9,-754,18,750);g.fillStyle='rgba(28,10,30,.3)';g.beginPath();g.roundRect(-86,-888,190,190,24);g.fill();g.fillStyle=C.BO;g.beginPath();g.roundRect(-97,-902,194,194,26);g.fill();g.fillStyle='#d42a1e';g.beginPath();g.roundRect(-86,-891,172,172,18);g.fill();g.fillStyle='#fffdf6';g.textAlign='center';g.font='150px Abr';g.fillText('M',0,-752);g.restore();
   C.strip('Valle Aurelia',1960,452,92,{a:seg(t,tMet-.35,tMet-.1),r:-.02});
   // il ragno scende dal cartello
   var gi=E.o(seg(t,tFer+.1,tMesi+.35));if(gi>0){var ry=lerp(500,760,gi)+Math.sin(t*4)*16;g.strokeStyle='#fffdf6';g.lineWidth=4;g.beginPath();g.moveTo(1800,480);g.lineTo(1800,ry-60);g.stroke();C.put(S.rgn,1800,ry+20,{k:1.15,r:Math.sin(t*3)*.12})}
   // cartello guasto
   var kc=seg(t,tFer-.12,tFer+.14);if(kc>0){var os=Math.sin((t-tFer)*7)*.10*Math.exp(-(t-tFer)*1.6);g.save();g.translate(1985,470);g.rotate(os);g.strokeStyle=C.BO;g.lineWidth=7;[-190,190].forEach(function(X){g.beginPath();g.moveTo(X,-90);g.lineTo(X,70);g.stroke()});C.strip('FUORI SERVIZIO',0,96,86,{a:kc,bg:C.RO,c:'#fff6dc'});g.restore()}
   // i mesi che passano: fogli di calendario
   if(t>tFer+.1)for(i=0;i<7;i++){var f=(t-(tFer+.15+i*.2))/1.25;if(f>0&&f<1){g.save();g.globalAlpha=1-seg(f,.8,1);C.put(S.panc,2060+f*(330+i*30),850+f*560-Math.sin(f*PI)*(200+i*22),{k:.86,r:f*(2.0+i*.3)+.06,ay:.5});g.restore()}}if(t>tMet)C.put(S.panc,2060,850,{k:1.0*C.alza(t,tMet,.35),r:.05,ay:.5})}
 // il pensionato al tavolino
 var kp=C.alza(t,tUomo-.32,.5),kt=C.alza(t,tBar+.2,.5),gu=t>tGua-.2,dir=gu?Math.sin((t-tGua)*4.2):0,sp=gu?(dir>.25?S.pD:dir<-.25?S.pS:S.p0):S.p0;if(cx<1500){C.attore(sp,440,1600,770,{sy:kp,b1:2.0,b2:t<tGua-.1?-.95+Math.sin(t*2.2)*.12:.62,l:t<tGua-.1?165:190,r:gu?dir*.035:0,mano:t<tGua-.1&&kp>.5?function(g,m1,m2){g.save();g.translate(m2[0],m2[1]-6);g.scale(1.6,1.6);C.put(S.taz,6,16,{k:.8});g.restore()}:null});if(kt>0){g.save();g.translate(500,1690);g.scale(1,kt);C.put(S.tav,0,0,{k:1.2});var n=t<tOgni?1:1+Math.floor(giorni+.35)*2;for(i=0;i<Math.min(n,7);i++)C.put(S.taz,96+(i%2)*4,-296-i*26,{k:1.0,r:(i%2?.05:-.05)+Math.sin(t*5+i)*.008*i});g.restore()}
  C.put(S.pic,860+Math.sin(t*1.3)*30,1668,{k:.95,mir:Math.sin(t*1.3)<0,r:Math.max(0,Math.sin(t*9))*.12})}
 if(tit>0)C.attore(S.len,540,1800,900,{sy:tit*k,b1:1.9,b2:-1.15+Math.sin(t*7)*.22,r:Math.sin(t*2.4)*.02});
 // le auto che guarda
 [[0,2.3,2.4,0,1],[1,tGua-.7,1.7,1,1.05],[2,tGua+.0,1.6,0,1.05],[0,tMet,2.4,1,1]].forEach(function(q){var f=(t-q[1])/q[2];if(f<0||f>1)return;var x0=cx-540-240,x1=cx+540+240,x=q[3]?lerp(x1,x0,f):lerp(x0,x1,f);C.put(S.auto[q[0]],x,q[3]?1795:1880+Math.sin(t*26)*2,{k:1.12*q[4],mir:!q[3]})});
 g.restore();g.restore();
 var v=E.i(seg(t,tBar-.36,tBar+.04));if(v<1){g.save();g.translate(0,-v*1000);C.strip('Quartiere Aurelio',540,432,100,{r:-.025});C.lettere('LENIN',540,668,236,[C.RO,'#24365e'],{max:760,st:1.04,t:t,balla:1});C.lettere('È PASSATO QUI?',540,800,124,['#24365e',C.RO],{max:880,st:1.04,t:t,balla:1});C.strip('se lo chiede un romanzo',540,890,66,{f:'Fel',it:1,bg:C.GI,r:.015});g.restore()}}
/* 2 · argilla, mattoni, ciminiera */
function piccone(g,m,a){g.save();g.translate(m[0],m[1]);g.rotate(a);g.lineCap='round';g.strokeStyle=C.BO;g.lineWidth=34;g.beginPath();g.moveTo(-60,0);g.lineTo(230,0);g.stroke();g.strokeStyle='#8a5a31';g.lineWidth=20;g.stroke();g.strokeStyle=C.BO;g.lineWidth=42;g.beginPath();g.moveTo(214,-110);g.quadraticCurveTo(262,0,214,110);g.stroke();g.strokeStyle='#4b5563';g.lineWidth=26;g.stroke();g.restore()}
var KX=1330,RX=1500,RY=1348,RK=.88;
function s2(t){if(t<P2)return;var k=C.apertura(t,P2+.22,P3+.2),cx=key([[P2,520],[tArg+.2,560,'sine'],[tSec+.35,1760,'io'],[tRom+.55,1790],[tRes+.25,KX,'io'],[P3+.2,KX]],t),z=key([[P2,1],[tArg,1.05,'sine'],[tSec+.3,1,'io'],[tRom+.5,1],[tRes+.25,1.0,'io'],[P3,1.05,'sine']],t),oggi=seg(t,tDel-.1,tRes+.3);
 g.save();g.translate(540,1330);g.scale(z,z);g.translate(-540,-1330);C.fondale(k,'#f4c27a','#f7cd8e',540,820,t*.03);if(oggi>0){g.save();g.globalAlpha=oggi;C.fondale(k,'#8fcadb','#a0d5e3',540,820,t*.03);g.restore()}
 // il sole dei secoli
 C.inpiedi(k,1330,function(){var se=t>tSec-.5&&t<tRom?((t-tSec+.5)*1.5)%1:.55;g.fillStyle='#fff3da';g.beginPath();g.arc(lerp(-140,1220,se),960-Math.sin(se*PI)*440,104,0,TAU);g.fill();[[160,520,.7],[880,460,.6]].forEach(function(n,i){C.put(S.nuv,n[0]+Math.sin(t*.5+i)*26,n[1],{k:n[2]})})});
 g.save();g.translate(540-cx,0);
 C.inpiedi(k,1330,function(){C.striscia(-900,3300,1120,500,oggi>.5?'#8fb27a':'#d9a662',C.ondina(200,40,1.1))});
 // la cava, uno strato dopo l'altro
 var kv=C.alza(t,tMa-.05,.6);if(cx<1500)C.inpiedi(k,1345,function(){C.put(S.cava,500,1360,{k:1.08,sy:kv})});
 // fornace e ciminiera
 var ff=C.alza(t,tArg+.1,.55)*(1-E.i(seg(t,tDel+.15,tDel+.62))),att=t<tDel;C.inpiedi(k,1345,function(){
   // citta' di oggi
   if(t>tRes-.2)[[KX-440,0,1.0],[KX-190,3,.92],[KX+230,1,1.0],[KX+480,2,1.05]].forEach(function(q,i){C.put(S.pal[q[1]],q[0],1345,{k:q[2],sy:C.alza(t,tRes-.15+i*.09,.5)})});
   C.put(S.cim,KX,1350,{k:.9,sy:C.alza(t,tArg+.0,.6)});
   if(att&&t>tArg+.4)for(var i=0;i<7;i++){var f=((t*.42+i/7)%1);g.save();g.globalAlpha=(1-f)*.9*seg(t,tArg+.4,tArg+.9);C.put(S.fumo,KX+f*150+Math.sin(f*7+i)*22,600-f*330,{k:.22+f*.5});g.restore()}
   if(ff>.01){g.save();g.translate(KX,1352);g.scale(1,ff);C.put(S.for,0,0,{k:1.0});if(att)[-208,0,208].forEach(function(X,i){g.save();g.globalAlpha=.75+.25*Math.sin(t*13+i*2);C.put(S.fia,X,-2,{k:.56,sy:.9+.18*Math.sin(t*11+i)});g.restore()});g.restore()}});
 // Roma di mattoni
 var rg=1-E.i(seg(t,tDel+.05,tDel+.55));if(t>tSec-.2&&rg>0&&k>0){g.save();g.translate(RX,RY);g.scale(RK,RK*rg*Math.min(1,k));var T0=tSec+.15,T1=tRom+.12,N=[];ROMA.forEach(function(b){var t0=T0+(b.y/690*.78+b.d*.22)*(T1-T0-.42),p=seg(t,t0,t0+.42);if(p>=1)N.push(b);else if(p>0){b.p=p}else b.p=0;b.v=p});
   g.fillStyle='rgba(28,10,30,.22)';N.forEach(function(b){g.fillRect(b.x+4,-b.y-4,38,16)});g.fillStyle=C.BO;N.forEach(function(b){g.fillRect(b.x-8,-b.y-23,46,31)});g.fillStyle='#8f3622';N.forEach(function(b){g.fillRect(b.x,-b.y-15,30,15)});N.forEach(function(b){g.fillStyle=b.c;g.fillRect(b.x+1,-b.y-14,28,13)});var cr=C.alza(t,tRom-.05,.35);if(cr>0){g.save();g.translate(382,-662);g.scale(cr,cr);g.fillStyle=C.BO;g.beginPath();g.arc(0,-10,26,0,TAU);g.fill();g.fillRect(-12,-84,24,60);g.fillRect(-32,-66,64,24);g.fillStyle=C.GI;g.beginPath();g.arc(0,-10,18,0,TAU);g.fill();g.fillRect(-5,-78,10,56);g.fillRect(-25,-59,50,10);g.restore()}
   ROMA.forEach(function(b){if(b.v>0&&b.v<1){var q=E.sine(b.v),x0=(KX-RX)/RK+(b.s-.5)*300,y0=-90,X=lerp(x0,b.x+15,q),Y=lerp(y0,-b.y-9,q)-Math.sin(b.v*PI)*(220+b.d*260);g.save();g.translate(X,Y);g.rotate(b.v*(b.s>.5?7:-7)*(1-b.v*.2));g.fillStyle=C.BO;g.fillRect(-24,-14,48,28);g.fillStyle=b.c;g.fillRect(-18,-8,36,16);g.restore()}});g.restore()}
 C.striscia(-900,3300,1346,700,oggi>.5?'#d9b98a':'#c9784a',C.ondina(190,9,1));C.striscia(-900,3300,1600,700,oggi>.5?'#c9a47a':'#a85a3a',C.ondina(170,12,2));
 // i fornaciai
 if(cx<1300)[[130,1560,560,0,tDaQ-.35],[950,1580,580,1,tDaQ-.15],[420,1800,650,2,tDaQ+.0]].forEach(function(q,i){var kq=C.alza(t,q[4],.45),a=Math.sin(t*6.2+i*1.9),su=a>0?a:a*.5;C.attore(S.op[q[3]],q[0],q[1],q[2],{sy:kq*clamp(k),mir:i===1,b1:2.05,b2:-.15-su*.8,l:180,corta:i!==1,r:su*-.06,mano:function(g,m1,m2){piccone(g,m2,-.55-su*.9)}});if(su<-.3&&kq>.9)for(var j=0;j<4;j++){g.fillStyle=ROSSI[j];var fz=((t*2.3+j*.25)%1);g.beginPath();g.arc(q[0]+(i===1?-1:1)*(210+j*22),q[1]-40-Math.sin(fz*PI)*90,7+j*2,0,TAU);g.fill()}});
 // davanti alla fornace
 if(cx>1200&&t<tDel+.7){var fo=1-E.i(seg(t,tDel+.1,tDel+.5));C.attore(S.op[0],1390,1700,640,{sy:fo*C.alza(t,tSec-.2,.4),b1:2.4,b2:-.4+Math.sin(t*7)*.3,corta:1});C.attore(S.op[1],2170,1700,640,{sy:fo*C.alza(t,tUsc-.2,.4),b1:-2.5+Math.sin(t*6)*.2,b2:.9})}
 // il piccione arriva sulla ciminiera
 if(t>tRes){var pv=E.o(seg(t,tRes+.1,tCim+.15));C.put(S.pic,lerp(KX+640,KX+4,pv),lerp(420,560,pv)-Math.sin(pv*PI)*60,{k:.9,mir:pv<1,sy:pv<1?1+.18*Math.sin(t*34):1,r:pv<1?.1:0})}
 g.restore();g.restore();
 C.strip('i mattoni di Roma',540,438,100,{f:'Fel',it:1,a:seg(t,tMat-.12,tMat+.13)*(1-seg(t,tDel-.3,tDel-.1)),r:-.02,bg:C.CR});}
/* 3 · la leggenda */
function s3(t){if(t<P3)return;var k=C.apertura(t,P3+.22,P4+.24),inf=seg(t,tInf-.15,tInf+.35)*(1-seg(t,tSar-.25,tSar-.05)),z=key([[P3,1],[tVal,1.04,'sine'],[tSar-.2,1.06,'sine'],[tVero+.15,1.24,'io'],[P4+.2,1.28]],t);
 g.save();g.translate(380,1120);g.scale(z,z);g.translate(-380,-1120);C.fondale(k,'#2b2d5e','#33366c',540,760,t*.02);if(inf>0){g.save();g.globalAlpha=inf;C.fondale(k,'#8a2a24','#9c3429',540,900,t*.05);g.restore()}
 C.inpiedi(k,1330,function(){var R=L.rng(5);for(var i=0;i<34;i++){g.fillStyle='rgba(251,241,218,'+(.5+.5*Math.sin(t*2+i))+')';g.beginPath();g.arc(R()*1080,310+R()*420,3+R()*4,0,TAU);g.fill()}g.save();g.beginPath();g.rect(0,500,400,300);g.arc(204,622,72,0,TAU);g.clip('evenodd');g.fillStyle='#fbe3b4';g.beginPath();g.arc(170,640,82,0,TAU);g.fill();g.restore();
  C.striscia(-300,1400,930,600,'#3f3a6b',C.ondina(190,64,.9));
  // fiamme dietro le colline
  for(i=0;i<9;i++){var kf=C.alza(t,tInf-.12+i*.035,.4)*(1-seg(t,tSar-.3,tSar-.1));if(kf>0)C.put(S.fia,-30+i*142,1130+(i%2)*20,{k:1.25+.3*(i%3)*.5,sy:kf*(1+.10*Math.sin(t*12+i*2)),sk:Math.sin(t*7+i)*.06})}
  C.striscia(-300,1400,1080,600,'#33305c',C.ondina(150,38,2.4))});
 C.inpiedi(k,1345,function(){C.put(S.notte[0],70,1345,{k:.8});C.put(S.for,860,1352,{k:.78});var ac=t<tSar-.2;[-162,0,162].forEach(function(X,i){if(ac)C.put(S.fia,860+X,1350,{k:.44,sy:.9+.18*Math.sin(t*11+i)})});C.put(S.cim,860,1352,{k:1.0});for(var i=0;i<6;i++){var f=((t*.36+i/6)%1);g.save();g.globalAlpha=(1-f)*.8;C.put(S.fumo,860+f*140+Math.sin(f*7+i)*20,520-f*330,{k:.2+f*.5});g.restore()}});
 C.striscia(-300,1400,1346,700,'#4a4168',C.ondina(190,8,1));C.striscia(-300,1400,1660,700,'#3a3356',C.ondina(170,10,2));
 // chi lo vede passare
 [[0,770,1620,560],[1,980,1670,620]].forEach(function(q,i){var kq=C.apertura(t,tPas-.3+i*.16,P4+.2,.45,.2);if(kq>0)C.attore(t<tSar-.1?S.opO[q[0]]:S.op[q[0]],q[1],q[2],q[3],{sy:kq,mir:true,b1:t<tSar?2.0:-2.5+Math.sin(t*5)*.1,b2:t<tSar&&!i?-.12+Math.sin(t*4)*.05:1.15,corta:!i})});
 // Lenin
 var x=key([[tLen-.55,-240],[tPas+.25,350,'sine']],t),mu=t<tPas+.25,falso=t>tSar-.12,bat=falso&&t<tVero-.02?Math.floor((t-tSar+.12)*9)%2===0:falso;if(t>tLen-.6){var o={b1:mu?1.9+Math.sin(t*8)*.25:1.9,b2:mu?1.2-Math.sin(t*8)*.25:t<tSar-.12?-1.0+Math.sin(t*6)*.12:1.2,passo:mu?t*8.4:0};var s=bat?S.vuoto:S.len;if(!bat)0;
   C.attore(s,x,1660,790,o);
   if(!bat){g.save();g.translate(x-128,1650-(mu?Math.abs(Math.sin(t*8.4))*20:0));g.rotate(mu?Math.sin(t*8)*.05:0);g.fillStyle='rgba(28,10,30,.3)';g.fillRect(-72,-152,160,128);g.fillStyle=C.BO;g.fillRect(-84,-166,164,132);g.fillStyle='#8a4a2a';g.fillRect(-76,-158,148,116);g.fillStyle='#f3b73b';g.fillRect(-50,-158,14,116);g.fillRect(32,-158,14,116);g.strokeStyle=C.BO;g.lineWidth=16;g.beginPath();g.moveTo(-26,-166);g.lineTo(-26,-190);g.lineTo(22,-190);g.lineTo(22,-166);g.stroke();g.strokeStyle='#5a2f1e';g.lineWidth=9;g.stroke();g.restore()}
   if(bat){g.fillStyle=C.RO;g.textAlign='center';g.font='190px Abr';g.fillText('?',x,1092)}}
 g.restore();
 C.strip('1908',540,470,196,{a:seg(t,t08-.12,t08+.14)*(1-seg(t,tVal-.35,tVal-.15)),r:-.03,bg:C.RO,c:'#fff6dc'});
 C.strip("Valle dell'Inferno",540,456,104,{a:seg(t,tVal-.1,tVal+.15)*(1-seg(t,tSar-.25,tSar-.08)),r:-.025,bg:C.GI});
 C.strip('Una leggenda',540,452,104,{a:seg(t,tLeg-.1,tLeg+.15)*(1-seg(t,t08-.4,t08-.2)),r:-.02,f:'Fel',it:1});
 C.strip('Sarà vero?',540,470,168,{a:seg(t,tVero-.1,tVero+.14)*(1-seg(t,P4-.05,P4+.15)),r:-.03,bg:C.GI})}
/* 4 · il libro e la domanda */
function s4(t){if(t<P4)return;C.raggi('#2f6b5a','#377a67',540,820,t*.05,20);var via=E.io(seg(t,T5-.1,T5+.5));
 if(t>T5-.2){C.inpiedi(1,1345,function(){C.put(S.pal[0],40,1345,{k:.95,sy:C.alza(t,T5+.0,.45)});C.put(S.pal[2],1040,1345,{k:1,sy:C.alza(t,T5+.08,.45)});C.put(S.cim,880,1345,{k:.8,sy:C.alza(t,T5+.12,.5)});var kq=C.alza(t,T5+.05,.5);C.put(S.bar,470,1345,{k:.62,sy:kq});if(kq>.6){g.save();g.textAlign='center';g.font='62px Abr';g.fillStyle='#ffd9a0';g.shadowColor='#ff6a3a';g.shadowBlur=20;g.fillText('BAR',470,1345-323*kq);g.restore()}});C.striscia(-200,1300,lerp(2000,1335,E.back(seg(t,T5,T5+.5))),900,'#d9b98a',C.ondina(200,8,1));
  var gd=Math.sin((t-tGuar)*4.5),oc=t>tGuar-.2?(gd>0?S.pD:S.pS):S.p0;C.attore(oc,250,1640,650,{sy:C.alza(t,T5+.2,.45),b1:2,b2:-.5+Math.sin(t*4)*.12});C.attore(S.donnaG,560,1625,620,{sy:C.alza(t,T5+.32,.45),b1:2.5+Math.sin(t*5)*.15,b2:-.75+Math.sin(t*5)*.15});C.attore(S.rag,850,1650,640,{sy:C.alza(t,T5+.44,.45),b1:-2.5+Math.sin(t*6)*.15,b2:1.1});
  [[300,1800,.95],[760,1820,.95]].forEach(function(q,i){var a=C.alza(t,T5+.36+i*.1,.45);g.save();g.translate(q[0],q[1]);g.scale(1,a);C.put(S.tav,0,0,{k:q[2]});[-60,40].forEach(function(X,j){C.put(S.taz,X,-240,{k:1})});g.restore()})}
 if(via<1){g.save();g.translate(-via*1100,via*60);g.rotate(-via*.3);C.copertina(t,P4+.05,{c1:'#f0b25a',titolo:'Lo stradone',ty:165,sz:100,autore:'Francesco Pecoraro',anno:'Ponte alle Grazie, 2019',ta:tFra,disegno:function(g,W,H,t){g.fillStyle='#fff3c8';g.beginPath();g.arc(-150,-90,84,0,TAU);g.fill();C.striscia(-W/2-20,W/2+20,60,600,'#8fb27a',C.ondina(120,26,1),{st:10,bordo:7});C.put(S.cim,180,190,{k:.44});C.put(S.pal[2],-230,200,{k:.42});C.put(S.pal[3],-110,200,{k:.36});C.put(S.pal[1],270,200,{k:.4});C.striscia(-W/2-20,W/2+20,196,600,'#d9b98a',C.ondina(120,5,1),{st:10,bordo:7});g.fillStyle='#6b6470';g.beginPath();g.moveTo(-10,205);g.lineTo(60,205);g.lineTo(330,440);g.lineTo(-330,440);g.fill();g.fillStyle='#fbf1da';[[22,220,8,14],[14,248,12,20],[4,286,18,28],[-12,336,26,40]].forEach(function(q){g.fillRect(q[0],q[1],q[2],q[3])});C.attore(S.p0,-190,360,270,{b1:1.9,b2:1.2});C.put(S.tav,-160,372,{k:.32})}});g.restore()}
 if(t>T5){C.strip('A Valle Aurelia,',470,440,100,{a:seg(t,A('valle',1)-.1,A('valle',1)+.15),r:-.025});C.strip('da quale bar',580,560,118,{a:seg(t,tQual-.1,tQual+.15),r:.02,bg:C.GI});C.strip('guardi il quartiere?',540,680,96,{a:seg(t,tGuar-.1,tGuar+.15),r:-.015,bg:C.RO,c:'#fff6dc'});C.strip('Scrivilo nei commenti',540,798,70,{a:seg(t,tQuar+.5,tQuar+.75),bg:C.INK,c:'#fff6dc',r:.01})}}
function scena(t){g.fillStyle='#4a2f2a';g.fillRect(0,0,1080,1920);if(t<P4+.1)C.pagine(1330,{tavolo:'#4a2f2a'});if(t<P2+.25)s1(t);if(t>=P2&&t<P3+.25)s2(t);C.volta(t,P2+.02);if(t>=P3&&t<P4+.26)s3(t);C.volta(t,P3+.02);
 if(t>=P4-.24){var u=seg(t,P4-.24,P4+.24);if(t>=P4)s4(t);if(u<1){var x=lerp(-1500,1500,E.io(u));g.fillStyle='rgba(28,10,30,.35)';g.fillRect(x-160,0,1420,1920);g.fillStyle=C.BO;g.fillRect(x-140,0,1380,1920);g.fillStyle=C.GI;g.fillRect(x-122,0,1344,1920)}}}
C.avvia(DUR,prepara,scena,{segui:tMa+.1,muti:function(w){return w[1]>=A('lo',1)-.02}});
})();
