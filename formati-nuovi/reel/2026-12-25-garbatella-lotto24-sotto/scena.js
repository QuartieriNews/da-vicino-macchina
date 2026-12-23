(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,S=SOTTO,TAU=Math.PI*2,PI=Math.PI,DUR=52.6,g,B={};
var CR='#fbf1da',INK='#1c1016',GI='#f3b73b',RO='#c9302a',BO='#fdf6e6',BL='#24365e',VE='#2f6b3a';
function W(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0]===w&&n--===0)return PAROLE[i][1];throw new Error('W '+w)}
var tOgn=W('ogni'),tNom=W('nome'),tArc=W('architetto?'),tTre=W('Tredici'),tBas=W('basse,'),tDiv=W('diverse,'),tBar=W('barocchetto.'),tE=W('E'),tOgu=W('ognuna,'),tNo2=W('nome',1),tDis=W('disegnata.'),tTor=W('Torniamo'),tSet=W('settembre'),t29=W('1929.'),tRo=W('Roma'),tCon=W('congresso'),tInt=W('internazionale'),tAbi=W("dell'abitazione"),tPia=W('piani'),tAri=W('arrivano'),tMon=W('mondo.'),tIst=W("L'Istituto"),tMos=W('mostrare'),tCos=W('costruisce'),tCP=W('casa',1),tPre=W('prepara'),tVet=W('vetrina.'),tLe=W('Le'),tMod=W('modello»'),tQua=W('quattro'),tMes=W('mesi,'),tSei=W('sei'),tAr2=W('architetti:'),tTra=W('tra'),tDeR=W('De'),tMar=W('Plinio'),tMcc=W('Marchi'),tGin=W('Gino'),tPoi=W('Poi'),tDel=W('delegati'),tVed=W('vederle,'),tMst=W('mostra.'),tFin=W('Finita'),tRes=W('restano,'),tVan=W('vanno'),tFam=W('famiglie.'),tPch=W('Perché',1),tVe2=W('vetrina:'),tOg2=W('ogni',1),tFir=W('firmato,'),tMo2=W('mostrare',1),tMn2=W('mondo.',1),tQ=DUR-2.8;
function box(x,y,w,h,c,b,r){b=b===undefined?8:b;if(b){g.fillStyle=BO;g.beginPath();g.roundRect(x-b,y-b,w+2*b,h+2*b,(r||0)+b*.6);g.fill()}g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r||0);g.fill()}
function sag(p,c,w){g.lineJoin='round';g.strokeStyle=BO;g.lineWidth=w||16;g.stroke(p);g.fillStyle=c;g.fill(p)}
var CO=[['#e8a552','#a8402e'],['#d9705a','#8a3a2a'],['#f0c878','#9a4a30'],['#c9584a','#7a3024'],['#a9b98a','#8a4a34'],['#e8b8a0','#a04a38'],['#d98a44','#7a3a28']];
/* ---- una palazzina: base al centro in (x,y), larga 260; o.gambe, o.occhi, o.luce, o.cr (crescita 0..1) ---- */
function fin(x,y,w,h,c,arco,luce){g.fillStyle='#fff8ea';g.beginPath();g.roundRect(x-w/2-6,y-6,w+12,h+12,arco?[w/2,w/2,2,2]:3);g.fill();g.fillStyle=luce?'#ffd977':'#33425f';g.beginPath();g.roundRect(x-w/2,y,w,h,arco?[w/2,w/2,0,0]:0);g.fill();g.fillStyle=VE;g.fillRect(x-w/2-20,y,15,h);g.fillRect(x+w/2+5,y,15,h)}
function conchiglia(x,y,r){g.fillStyle='#fff8ea';g.beginPath();g.arc(x,y,r,PI,TAU);g.fill();g.strokeStyle='rgba(150,100,70,.6)';g.lineWidth=3;for(var i=1;i<5;i++){g.beginPath();g.moveTo(x,y);g.lineTo(x-Math.cos(i*PI/5)*r,y-Math.sin(i*PI/5)*r);g.stroke()}}
function casa(x,y,s,i,o){o=o||{};var t=o.t||0,f=i%7,c=o.c||CO[(i*3+Math.floor(i/7))%7],pa=o.passo,j=pa!==undefined?Math.abs(Math.sin(pa))*16:0,ga=o.gambe||0,q,k,lu=o.luce;g.save();g.translate(x,y);g.scale(s*(o.mir?-1:1),s);if(o.r)g.rotate(o.r);
 if(ga>0)[-1,1].forEach(function(z){var a=pa!==undefined?Math.sin(pa+(z>0?PI:0))*.5:0;g.save();g.translate(z*56,-84*ga);g.rotate(a);g.lineCap='round';g.strokeStyle=BO;g.lineWidth=32;g.beginPath();g.moveTo(0,0);g.lineTo(0,74*ga);g.stroke();g.strokeStyle='#3a2a34';g.lineWidth=20;g.stroke();sag(P('M-12 '+(72*ga-10)+' L10 '+(72*ga-10)+' L40 '+(72*ga+8)+' L40 '+(72*ga+14)+' L-4 '+(72*ga+14)+' L-10 '+(72*ga+26)+' L-16 '+(72*ga+26)+' Z'),RO,8);g.restore()});
 g.translate(0,-84*ga-j);if(pa!==undefined)g.rotate(Math.sin(pa)*.06);if(o.cr!==undefined){g.beginPath();g.rect(-220,-520*clamp(o.cr),440,540);g.clip()}
 // sagoma per tipo
 if(f===0){sag(P('M-124 0 L-124 -230 C-124 -262 -96 -258 -88 -282 C-76 -318 -40 -322 0 -350 C40 -322 76 -318 88 -282 C96 -258 124 -262 124 -230 L124 0 Z'),c[0]);conchiglia(0,-270,30)}
 else if(f===1){box(-56,-370,112,130,c[0]);sag(P('M-76 -366 L0 -412 L76 -366 Z'),c[1],14);fin(0,-346,34,56,0,1,lu);box(-130,-244,260,244,c[0]);sag(P('M-150 -240 L-110 -282 L110 -282 L150 -240 Z'),c[1],14)}
 else if(f===2){box(-126,-300,252,300,c[0]);sag(P('M-150 -296 L0 -356 L150 -296 Z'),c[1],14);for(q=-1;q<2;q++){g.fillStyle='#fff8ea';g.beginPath();g.roundRect(q*74-32,-284,64,84,[32,32,0,0]);g.fill();g.fillStyle='#5a3a30';g.beginPath();g.roundRect(q*74-25,-276,50,76,[25,25,0,0]);g.fill()}}
 else if(f===3){box(-130,-210,176,210,c[0]);sag(P('M-150 -206 L-128 -246 L46 -246 L62 -206 Z'),c[1],14);box(36,-318,94,318,c[0]);sag(P('M18 -314 L83 -366 L148 -314 Z'),c[1],14);fin(83,-292,34,54,0,1,lu)}
 else if(f===4){sag(P('M-126 0 L-126 -250 L-92 -250 C-92 -300 -52 -296 -46 -326 C-36 -360 36 -360 46 -326 C52 -296 92 -300 92 -250 L126 -250 L126 0 Z'),c[0]);g.fillStyle='#fff8ea';g.beginPath();g.arc(0,-300,27,0,TAU);g.fill();g.fillStyle=lu?'#ffd977':'#33425f';g.beginPath();g.arc(0,-300,19,0,TAU);g.fill();[-109,109].forEach(function(z){g.fillStyle=BO;g.beginPath();g.arc(z,-268,17,0,TAU);g.fill()})}
 else if(f===5){box(-128,-262,256,262,c[0]);sag(P('M-150 -258 L-86 -318 L86 -318 L150 -258 Z'),c[1],14);box(58,-372,34,72,c[0],7);box(-70,-356,56,56,c[0],7);fin(-42,-344,28,36,0,1,lu)}
 else{box(-128,-236,256,236,c[0]);sag(P('M-128 -232 C-100 -240 -92 -286 -52 -288 C-40 -330 40 -330 52 -288 C92 -286 100 -240 128 -232 Z'),c[0],16);conchiglia(0,-268,26);[-1,1].forEach(function(z){sag(P('M'+(z*118-10)+' -232 L'+(z*118)+' -276 L'+(z*118+10)+' -232 Z'),'#fff8ea',7)})}
 // zoccolo, fascia, portone
 g.fillStyle='rgba(255,248,234,.9)';g.fillRect(-128,-14,256,14);g.fillRect(-124,-104,248,9);g.fillStyle='rgba(90,40,30,.12)';g.fillRect(70,-228,54,214);
 g.fillStyle='#fff8ea';g.beginPath();g.roundRect(-35,-88,70,88,[35,35,0,0]);g.fill();g.fillStyle=o.porta||'#5a3322';g.beginPath();g.roundRect(-27,-80,54,80,[27,27,0,0]);g.fill();g.fillStyle=GI;g.beginPath();g.arc(15,-34,5,0,TAU);g.fill();
 [-86,86].forEach(function(z){fin(z,-74,30,42,0,1,lu)});
 // la targa accanto al portone
 if(o.targa!==0){g.fillStyle='#fff';g.strokeStyle='#8a7a68';g.lineWidth=3;g.fillRect(-20,-104,40,13);g.strokeRect(-20,-104,40,13);g.fillStyle='#6b5a50';g.fillRect(-14,-99,28,3)}
 // le finestre del piano di sopra: occhi oppure finestre
 if(o.occhi===0)[-62,0,62].forEach(function(z){fin(z,-184,34,58,0,z===0,lu)});else{var bl=((t+i*.77)%3)>2.86?.1:1;[-52,52].forEach(function(z){g.fillStyle='#fff8ea';g.beginPath();g.roundRect(z-36,-202,72,86,[36,36,4,4]);g.fill();g.save();g.translate(z,-160);g.scale(1,bl);g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=5;g.beginPath();g.arc(0,0,27,0,TAU);g.fill();g.stroke();g.fillStyle=INK;g.beginPath();g.arc((o.sx===undefined?.4:o.sx)*10,(o.sy||0)*10,12,0,TAU);g.fill();g.restore();if(o.trucco){g.strokeStyle=INK;g.lineWidth=5;for(q=0;q<3;q++){g.beginPath();g.moveTo(z+(q-1)*16,-186);g.lineTo(z+(q-1)*24,-202);g.stroke()}}});g.strokeStyle=INK;g.lineWidth=6;g.lineCap='round';g.beginPath();g.arc(0,-134,13,.2,PI-.2);g.stroke()}
 if(o.cart){g.save();g.translate(132,-120);g.rotate(.10+Math.sin(t*3+i)*.08);g.strokeStyle='#6b5a4a';g.lineWidth=5;g.beginPath();g.moveTo(-20,-20);g.lineTo(16,14);g.stroke();sag(P('M0 24 L22 2 L44 24 L44 110 L0 110 Z'),GI,8);g.fillStyle=INK;g.beginPath();g.arc(22,24,6,0,TAU);g.fill();g.restore()}
 g.restore()}
function cielo(a,b){var gr=g.createLinearGradient(0,0,0,1150);gr.addColorStop(0,a||'#5fb7dc');gr.addColorStop(1,b||'#fdeec2');g.fillStyle=gr;g.fillRect(-1600,-900,6200,4200)}
function strada(){C.striscia(-900,3000,1100,900,'#e0c08a',C.ondina(230,8,2),{om:.12});C.striscia(-900,3000,1290,1100,'#c99c62',C.ondina(190,12,5),{om:.12});g.fillStyle='rgba(120,70,40,.25)';for(var i=0;i<26;i++){g.beginPath();g.ellipse((i*331)%1500-200,1340+(i*173)%520,30+(i%3)*8,10,0,0,TAU);g.fill()}}
/* ---- 1 e 2: il lotto ---- */
var LO=[];(function(){var r=[[5,810,.62],[4,950,.72],[4,1110,.86]],n=0;r.forEach(function(q){for(var i=0;i<q[0];i++)LO.push([540+(i-(q[0]-1)/2)*(q[2]*300),q[1],q[2],n++])})})();
function lotto(t,fin){cielo();g.fillStyle='rgba(255,246,214,.95)';g.beginPath();g.arc(880,440,80,0,TAU);g.fill();g.save();g.translate(0,1500);S.nuvole([[90,-1050,.9],[560,-1130,.8],[930,-960,.6]],t);g.restore();
 var u=fin?0:E.io(seg(t,tTre-.45,tTre+.15));
 C.striscia(-900,3000,760,900,'#a9c56a',C.ondina(260,18,1),{om:.1});for(var i=0;i<7;i++)C.put(B.pi[i%2],-120+i*210,790,{k:.52+(i%3)*.06});C.striscia(-900,3000,840,900,'#8cb85a',C.ondina(210,12,3),{om:.1});
 if(u>0){LO.forEach(function(q,k){var a=E.back(seg(t,tTre-.05+k*.062,tTre+.28+k*.062)),st=t>tDiv-.1&&t<tE?Math.sin((t-tDiv)*9+k*.8)*.06:0;if(a>0)casa(q[0],q[1],q[2]*a,q[3],{t:t,sx:Math.sin(t*2+k)*.7,r:st})})}
 strada();
 if(u<1){g.save();g.translate(0,u*1100);[[180,1,.94],[540,0,1.16],[902,4,.94]].forEach(function(q,k){casa(q[0],1120+(k===1?22:0),q[2],q[1],{t:t,sx:k===0?.7:k===2?-.7:Math.sin(t*1.8)*.7,trucco:k===1,cart:k===1})});g.restore()}}
/* ---- 3: il portone e la targa ---- */
function portone(t){var c='#e8a552',i,j,R=L.rng(4);g.fillStyle=c;g.fillRect(-900,-900,3000,3800);for(j=0;j<30;j++)for(i=0;i<12;i++){g.fillStyle='rgba('+(R()<.5?'255,235,190':'150,70,40')+','+R()*.10+')';g.fillRect(-400+i*180+(j%2)*90,-300+j*90,172,82)}
 g.fillStyle='#fff8ea';g.beginPath();g.roundRect(20,560,520,900,[260,260,0,0]);g.fill();g.fillStyle='#d9c4a4';g.beginPath();g.roundRect(48,590,464,900,[232,232,0,0]);g.fill();var ap=E.i(seg(t,tTor-.25,tTor+.45));g.fillStyle='#1c1228';g.beginPath();g.roundRect(70,612,420,900,[210,210,0,0]);g.fill();g.save();g.beginPath();g.roundRect(70,612,420,900,[210,210,0,0]);g.clip();[0,1].forEach(function(k){g.save();g.translate(k?490:70,0);g.scale((1-ap*.92)*(k?-1:1),1);g.fillStyle='#5a3322';g.fillRect(0,600,210,900);g.fillStyle='#7a4a30';[640,900,1160].forEach(function(y){g.beginPath();g.roundRect(28,y,154,220,14);g.fill()});g.fillStyle=GI;g.beginPath();g.arc(184,1080,15,0,TAU);g.fill();g.restore()});g.restore();conchiglia(280,590,74);
 var k=E.back(seg(t,tE+.35,tE+.75));g.save();g.translate(778,880);g.rotate(-.02);g.scale(k*.94,k*.94);g.fillStyle='rgba(60,20,20,.3)';g.beginPath();g.roundRect(-218,-136,460,300,14);g.fill();box(-230,-150,460,300,'#f7f2e8',9,14);g.strokeStyle='#cfc4b2';g.lineWidth=6;g.strokeRect(-212,-132,424,264);[[-198,-118],[198,-118],[-198,118],[198,118]].forEach(function(q){g.fillStyle='#9a8f80';g.beginPath();g.arc(q[0],q[1],9,0,TAU);g.fill()});g.fillStyle='#3a2a2c';g.textAlign='center';g.font='54px Abr';g.fillText('ARCHITETTO',0,-46);
 // la firma si scrive da sola
 var f=E.io(seg(t,tNo2-.05,tDis+.35)),pp=[[-160,54],[-120,6],[-96,70],[-60,20],[-30,64],[4,14],[30,70],[66,24],[96,66],[130,20],[164,58]],n=pp.length-1,m=f*n;g.strokeStyle=RO;g.lineWidth=13;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(pp[0][0],pp[0][1]);var lx=pp[0][0],ly=pp[0][1];for(i=1;i<=n;i++){var z=clamp(m-(i-1));if(z<=0)break;lx=lerp(pp[i-1][0],pp[i][0],z);ly=lerp(pp[i-1][1],pp[i][1],z);g.lineTo(lx,ly)}if(f>0)g.stroke();
 g.save();g.translate(lx,ly);g.rotate(.62+Math.sin(t*20)*.04*(f<1?1:0));sag(P('M0 0 L-17 -42 L-17 -236 L17 -236 L17 -42 Z'),GI,10);g.fillStyle='#f4d7b8';g.beginPath();g.moveTo(0,0);g.lineTo(-17,-42);g.lineTo(17,-42);g.fill();g.fillStyle=INK;g.beginPath();g.moveTo(0,0);g.lineTo(-7,-17);g.lineTo(7,-17);g.fill();g.fillStyle='#e2574c';g.fillRect(-17,-236,34,30);g.restore();g.restore()}
/* ---- 4: il congresso ---- */
function congresso(t){var i,gr=g.createLinearGradient(0,0,0,1200);gr.addColorStop(0,'#8a5a44');gr.addColorStop(1,'#e0b070');g.fillStyle=gr;g.fillRect(-300,-300,1700,2600);
 // la sala con le colonne
 for(i=0;i<5;i++){var x=60+i*240;box(x-44,430,88,700,'#f0dcb4',9);g.fillStyle='rgba(120,70,40,.16)';[-26,-6,14].forEach(function(z){g.fillRect(x+z,440,10,690)});box(x-62,410,124,34,'#f7ead0',8);box(x-62,1084,124,40,'#f7ead0',8)}
 // drappo del congresso
 var k=E.back(seg(t,tCon-.1,tCon+.3));g.save();g.translate(540,520);g.scale(1,k);sag(P('M-420 0 L420 0 L420 250 C300 290 180 240 0 280 C-180 240 -300 290 -420 250 Z'),RO,18);g.fillStyle=CR;g.textAlign='center';g.font='92px Abr';g.fillText('CONGRESSO',0,98);var n2=seg(t,tInt-.05,tInt+.2);g.globalAlpha=n2;g.font='68px Abr';g.fillStyle=GI;g.fillText('INTERNAZIONALE',0,176);g.globalAlpha=1;g.font='42px Abr';g.fillStyle=CR;if(t>tAbi-.05)g.fillText(t>tPia-.05?'abitazione · piani regolatori':'abitazione',0,232);g.restore();
 C.striscia(-300,1700,1120,1000,'#a8583a',C.ondina(240,5,1),{om:.12});C.striscia(-300,1700,1330,1000,'#8a4630',C.ondina(200,7,3),{om:.12});
 // i delegati: arrivano da tutte e due le parti
 [[190,0,1],[380,1,-1],[570,2,1],[760,3,-1],[930,4,1]].forEach(function(q,k){var a=E.o(seg(t,tAri-.45+k*.12,tAri+.75+k*.12)),x=lerp(q[2]>0?-260:1340,q[0],a),mv=a<.97;C.attore(B.de[q[1]],x,1180+(k%2)*70,430,{passo:mv?t*11+k:undefined,b1:PI*.62,b2:t>tMon-.3?-PI*(.28+.05*Math.sin(t*9+k)):PI*.18,l:170});g.save();g.translate(x-56,1010+(k%2)*70);g.rotate(-.5);box(-13,-92,26,184,'#f7f2e8',6,8);g.fillStyle='#5a8fc4';g.fillRect(-13,-20,26,12);g.restore();g.save();g.translate(x+66,1190+(k%2)*70);g.scale(.62,.62);valigia(k);g.restore()})}
function valigia(k){g.strokeStyle=INK;g.lineWidth=8;g.beginPath();g.arc(0,-76,20,PI,TAU);g.stroke();box(-58,-76,116,80,['#b5623a','#5a6b8a','#6b7a4a','#8a4a5a','#a87a3c'][k%5],7,10);g.fillStyle='rgba(40,20,20,.3)';g.fillRect(-36,-76,12,80);g.fillRect(24,-76,12,80)}
/* ---- 5: la vetrina ---- */
function lampada(x,y,on,t){g.strokeStyle='#3a2a34';g.lineWidth=7;g.beginPath();g.moveTo(x,y-120);g.lineTo(x,y);g.stroke();if(on>0){g.save();g.globalAlpha*=on;var gr=g.createLinearGradient(0,y,0,y+520);gr.addColorStop(0,'rgba(255,240,170,.55)');gr.addColorStop(1,'rgba(255,240,170,0)');g.fillStyle=gr;g.beginPath();g.moveTo(x-30,y);g.lineTo(x+30,y);g.lineTo(x+170,y+520);g.lineTo(x-170,y+520);g.fill();g.restore()}sag(P('M'+(x-40)+' '+(y+10)+' L'+(x-20)+' '+(y-30)+' L'+(x+20)+' '+(y-30)+' L'+(x+40)+' '+(y+10)+' Z'),'#3a2a34',8)}
function vetrina(t,o){o=o||{};var i,sa=o.sa===undefined?1:o.sa,te=o.te===undefined?1:o.te;g.fillStyle='#b5533c';g.fillRect(-400,-400,1900,2800);var R=L.rng(8);for(var j=0;j<24;j++)for(i=0;i<12;i++){g.fillStyle='rgba('+(R()<.5?'255,200,160':'80,20,20')+','+R()*.13+')';g.fillRect(-300+i*150+(j%2)*75,-200+j*90,142,82)}
 box(70,560,940,560,'#2a1f3a',16);g.save();g.beginPath();g.rect(70,560,940,560);g.clip();var gr=g.createLinearGradient(0,560,0,1120);gr.addColorStop(0,'#fbe3b0');gr.addColorStop(1,'#f0c078');g.fillStyle=gr;g.fillRect(70,560,940,560);g.fillStyle='#8a4a34';g.fillRect(70,1040,940,90);g.fillStyle=BO;g.fillRect(70,1034,940,8);[250,540,830].forEach(function(x){lampada(x,600,te,t)});if(o.dentro)o.dentro();
 // tende
 if(te<1){[0,1].forEach(function(k){g.save();g.translate(k?1010:70,0);g.scale(k?-1:1,1);var w=lerp(480,70,te);for(var z=0;z<6;z++){g.fillStyle=z%2?'#a8283a':'#c2374a';g.beginPath();g.moveTo(z*w/6,540);g.lineTo((z+1)*w/6+2,540);g.lineTo((z+1)*w/6+2,1130);g.lineTo(z*w/6,1130);g.fill()}g.restore()})}
 // riflessi del vetro
 g.fillStyle='rgba(255,255,255,.16)';g.beginPath();g.moveTo(150,560);g.lineTo(270,560);g.lineTo(90,1120);g.lineTo(-30,1120);g.fill();g.beginPath();g.moveTo(310,560);g.lineTo(350,560);g.lineTo(170,1120);g.lineTo(130,1120);g.fill();
 if(sa<1){g.save();g.translate(0,-600*sa);for(j=0;j<14;j++){g.fillStyle=j%2?'#8a94a0':'#a3adb8';g.fillRect(70,560+j*42,940,42);g.fillStyle='rgba(40,40,60,.25)';g.fillRect(70,560+j*42+36,940,6)}g.restore()}g.restore();
 g.strokeStyle=BO;g.lineWidth=26;g.strokeRect(70,560,940,560);g.strokeStyle='#7a4526';g.lineWidth=14;g.strokeRect(70,560,940,560);
 // tenda parasole e insegna
 for(i=0;i<10;i++){var x=40+i*100;g.fillStyle=BO;g.beginPath();g.moveTo(x-5,470);g.lineTo(x+105,470);g.lineTo(x+105,560);g.arc(x+50,560,55,0,PI);g.fill();g.fillStyle=i%2?'#fff3d6':RO;g.beginPath();g.moveTo(x,470);g.lineTo(x+100,470);g.lineTo(x+100,558);g.arc(x+50,558,50,0,PI);g.fill()}
 box(120,366,840,104,BL,9,12);g.fillStyle=GI;g.textAlign='center';g.font='64px Abr';g.fillText(o.ins||'ISTITUTO CASE POPOLARI',540,440,790);
 g.fillStyle='#7a4526';g.fillRect(-400,1130,1900,30);C.striscia(-400,1700,1158,1100,'#c9a878',C.ondina(230,6,2),{om:.12});C.striscia(-400,1700,1360,1000,'#a88458',C.ondina(200,9,5),{om:.12})}
function cantiere(t){var i,cr=E.sine(seg(t,tLe-.1,tMes+.45)),n=13;for(i=0;i<n;i++){var r=i<7?0:1,k=r?i-7:i,x=r?160+k*152:130+k*137,y=r?1060:900,s=r?.50:.44,c=clamp(cr*1.7-(i%5)*.16);if(c<=0)continue;if(!r&&c>0){g.fillStyle='#6b4a34';g.fillRect(x-66,y,132,10)}casa(x,y,s,i,{t:t,cr:c,sx:Math.sin(t*2+i)*.6});if(c<1){g.fillStyle='#d9705a';g.save();g.translate(x+Math.sin(t*15+i)*36,y-520*s*c-14);g.fillRect(-20,-9,40,18);g.restore()}}}
function mesi(t){var k=E.back(seg(t,tMod-.2,tMod+.15))*(1-E.i(seg(t,tTra-.3,tTra-.05)));if(k<=0)return;var n=clamp(1+Math.floor(seg(t,tMod+.05,tMes+.1)*3.99),1,4),fr=(seg(t,tMod+.05,tMes+.1)*3.99)%1;g.save();g.translate(860,1405);g.rotate(.05);g.scale(k,k);g.fillStyle='rgba(28,10,30,.3)';g.fillRect(-122,-130,266,300);box(-134,-144,268,300,'#fffaf0',9,8);g.fillStyle=RO;g.fillRect(-134,-144,268,74);g.fillStyle='#fff';g.textAlign='center';g.font='52px Abr';g.fillText(n>1?'MESI':'MESE',0,-88);g.fillStyle=INK;g.font='190px Abr';g.fillText(n,0,112);if(fr<.35&&n>1){g.save();g.translate(0,-70);g.rotate(-fr*2.4);g.globalAlpha=1-fr/.35;g.fillStyle='#efe6d2';g.fillRect(-134,0,268,226);g.restore()}g.restore()}
function sei(t){for(var i=0;i<6;i++){var k=E.back(seg(t,tSei-.1+i*.07,tSei+.2+i*.07));if(k<=0)continue;C.attore(B.ar[i%B.ar.length],110+i*112,1650,360,{b1:PI*.6,b2:-PI*(.26+.05*Math.sin(t*10+i)),l:150,a:1,sy:k});g.save();g.translate(110+i*112+72,1420-6*Math.sin(t*10+i));g.rotate(.4);sag(P('M0 40 L-10 14 L-10 -70 L10 -70 L10 14 Z'),[GI,'#e2574c','#5a8fc4'][i%3],7);g.restore()}}
/* ---- 6: la sfilata ---- */
function platea(t,lato,fl){for(var i=0;i<5;i++){var x=lato<0?[60,170,20,130,60][i]:[1020,910,1060,950,1020][i],y=[1010,1110,1230,1350,1500][i],s=[230,280,340,390,450][i];C.attore(B.de[(i+(lato>0?2:0))%5],x,y+s*.42,s*1.25,{b1:lato<0?PI*.6:-PI*.80,b2:lato<0?-PI*.2:PI*.4,l:150})}}
function flash(t,x,y,f){var q=((t*1.7+f)%1);if(q<.16){var k=1-q/.16;g.save();g.translate(x,y);g.globalAlpha=k;g.fillStyle='#fff';g.beginPath();for(var i=0;i<16;i++){var r=i%2?34:120*(.6+k*.5);g[i?'lineTo':'moveTo'](Math.cos(i*PI/8+f)*r,Math.sin(i*PI/8+f)*r)}g.fill();g.restore()}}
function sfilata(t){var i;g.fillStyle='#2a1838';g.fillRect(-400,-400,1900,2800);
 for(i=0;i<9;i++){g.fillStyle=i%2?'#6b1f3a':'#8a2a48';g.fillRect(-60+i*140,-200,140,1130)}
 [[200,0],[540,1],[880,2]].forEach(function(q){g.save();g.globalAlpha=.20+.05*Math.sin(t*3+q[1]);g.fillStyle='#fff0b0';g.translate(q[0],180);g.rotate(Math.sin(t*1.1+q[1]*2)*.16);g.beginPath();g.moveTo(-24,0);g.lineTo(24,0);g.lineTo(220,1100);g.lineTo(-220,1100);g.fill();g.restore()});
 // l'insegna della sfilata, con le lampadine
 box(110,360,860,150,BL,10,20);for(i=0;i<18;i++){var on=(Math.floor(t*6)+i)%3===0;g.fillStyle=on?'#fff6c4':'#c98d3a';g.beginPath();g.arc(i<18?140+i*47:140,i<18?378:0,8,0,TAU);g.fill();g.beginPath();g.arc(i<18?140+i*47:140,i<18?492:0,8,0,TAU);g.fill()}g.fillStyle=GI;g.textAlign='center';g.font='86px Abr';g.fillText('CASE MODELLO',540,466,800);
 // la passerella
 g.fillStyle='#1c1028';g.fillRect(-400,930,1900,1400);sag(P('M400 930 L680 930 L1010 2000 L70 2000 Z'),'#f4e6cc',18);g.save();g.beginPath();g.moveTo(400,930);g.lineTo(680,930);g.lineTo(1010,2000);g.lineTo(70,2000);g.clip();g.fillStyle='rgba(160,110,70,.18)';for(i=0;i<9;i++){var z=((i/9+t*.05)%1);g.fillRect(0,930+z*z*1070,1080,8+z*14)}g.restore();
 var MO=[[tTra-.25,0,'Mario De Renzi',tDeR-.38],[tMar-.45,1,'Plinio Marconi',tMar],[tMcc-.7,4,'Mario Marchi',tMcc-.26],[tGin-.5,2,'Gino Cancellotti',tGin]];
 for(i=3;i>=0;i--){var u=(t-MO[i][0]),nx=i<3?MO[i+1][0]:tPoi+.2;if(u<0||t>nx+.55)continue;var a=E.o(clamp(u/.85)),ex=E.i(seg(t,nx+.0,nx+.5)),s=lerp(.35,1.28,a),x=lerp(540,540,a)+ex*(i%2?-900:900);casa(x,lerp(940,1165,a),s,MO[i][1],{t:t,gambe:1,passo:t*(a<.9||ex>0?13:6),trucco:1,sx:Math.sin(t*2.4)*.8,cart:1,mir:i%2,targa:0})}
 // i delegati del congresso: tutte le case in passerella
 if(t>tPoi-.1){for(i=5;i>=0;i--){u=(t-tPoi-i*.42)*.44;if(u<=0||u>1.25)continue;casa(540+Math.sin(u*9+i)*40*u,lerp(935,1760,u*u*.8+u*.2),lerp(.34,1.55,u*u*.7+u*.3),[3,5,6,0,1,4][i],{t:t,gambe:1,passo:t*11+i,trucco:1,cart:1,sx:Math.sin(t*2+i)})}var pl=E.o(seg(t,tPoi-.1,tDel+.3));g.save();g.translate(-(1-pl)*420,0);platea(t,-1);g.restore();g.save();g.translate((1-pl)*420,0);platea(t,1);g.restore()}
 if(t>tTra)for(i=0;i<6;i++)flash(t,[110,980,190,900,60,1030][i],[1000,960,1180,1160,820,800][i],i*.37);
 }
/* ---- 7: la visita e' finita, arrivano le famiglie ---- */
function famiglie(t){var n=E.io(seg(t,tFin+.1,tRes-.1)),i;cielo('#f2a65a','#fdeec2');g.fillStyle='rgba(255,246,214,.95)';g.beginPath();g.arc(220,560,96,0,TAU);g.fill();g.save();g.translate(0,1500);S.nuvole([[560,-1080,.8],[860,-1020,.7]],t);g.restore();C.striscia(-900,3000,860,900,'#a9c56a',C.ondina(260,14,1),{om:.1});for(i=0;i<7;i++)C.put(B.pi[i%2],-120+i*210,880,{k:.5+(i%3)*.05});C.striscia(-900,3000,930,900,'#8cb85a',C.ondina(210,10,3),{om:.1});
 [[-40,3,.86],[540,0,1.12],[1120,5,.86],[262,6,.94],[818,1,.94]].forEach(function(q,k){var ga=1-n;casa(q[0],1090+(q[2]>1?26:0),q[2],q[1],{t:t,gambe:ga,passo:ga>.5?t*9+k:undefined,luce:t>tVan-.2+k*.12,sx:t>tVan-.3?Math.sin(t*2)*.4:0,sy:t>tVan-.3?.7:0})});
 strada();
 // il corteo del trasloco
 var a=E.o(seg(t,tE<0?0:W('ci')-.35,tFam+.55));[[0,0],[165,1],[300,2],[480,3]].forEach(function(q,k){var x=lerp(-620,250,a)+q[0];C.attore(B.fa[q[1]],x,1330,[400,390,250,410][k],{passo:a<.98?t*11+k:undefined,b1:PI*.6,b2:k===2?-PI*(.25+.08*Math.sin(t*9)):PI*.2,l:150});});
 var mx=lerp(-620,250,a);g.save();g.translate(mx+240,960);g.rotate(Math.sin(t*11)*.02);box(-300,-56,600,60,'#f7f2e8',9,18);g.strokeStyle='#c98d8d';g.lineWidth=7;for(i=0;i<9;i++){g.beginPath();g.moveTo(-270+i*68,-54);g.lineTo(-270+i*68,2);g.stroke()}g.restore();g.save();g.translate(mx+88,1330);g.scale(.72,.72);valigia(0);g.restore();g.save();g.translate(mx+568,1330);g.scale(.8,.8);valigia(1);g.restore()}
/* ---- 8: la vetrina con le case vere, e il mondo che guarda ---- */
function mondo(x,y,r,t,sx){g.fillStyle=BO;g.beginPath();g.arc(x,y,r+10,0,TAU);g.fill();g.save();g.beginPath();g.arc(x,y,r,0,TAU);g.clip();g.fillStyle='#4a9cc4';g.fillRect(x-r,y-r,2*r,2*r);g.fillStyle='#8cb85a';var d=(t*40)%(r*3.2);for(var k=-1;k<2;k++){var ox=x-d+k*r*3.2;[[0,-.4,.5,.34],[.35,.3,.3,.5],[1.4,-.3,.62,.4],[1.6,.45,.28,.26],[2.3,-.1,.3,.5]].forEach(function(q){g.beginPath();g.ellipse(ox+q[0]*r,y+q[1]*r,q[2]*r,q[3]*r,.3,0,TAU);g.fill()})}g.fillStyle='rgba(20,30,60,.16)';g.beginPath();g.arc(x+r*.5,y+r*.3,r*1.2,-.9,1.9);g.fill();g.restore();[-.3,.3].forEach(function(q){g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=r*.04;g.beginPath();g.arc(x+q*r,y-r*.12,r*.21,0,TAU);g.fill();g.stroke();g.fillStyle=INK;g.beginPath();g.arc(x+q*r+(sx||0)*r*.08,y-r*.12-r*.07,r*.10,0,TAU);g.fill()});g.strokeStyle=INK;g.lineWidth=r*.06;g.lineCap='round';g.beginPath();g.arc(x,y+r*.24,r*.2,.1,PI-.1);g.stroke()}
function finale(t){vetrina(t,{ins:'CASE MODELLO',dentro:function(){[[215,1],[540,0],[865,4]].forEach(function(q,k){var h=t>tFir-.1?Math.abs(Math.sin((t-tFir)*7+k))*16*(1-seg(t,tMn2,tMn2+.5)):0;casa(q[0],1040-h,k===1?1.05:.92,q[1],{t:t,sx:Math.sin(t*1.7+k)*.7,trucco:k===1,cart:t>tFir-.1,luce:0,targa:0})})}});
 var m=E.back(seg(t,tMo2-.1,tMo2+.45));if(m>0)mondo(540,1520+(1-m)*600,190,t,Math.sin(t*1.6));if(t>tFir)for(var i=0;i<4;i++)if(t<tMn2+.4)flash(t,[180,890,330,760][i],[1250,1230,1330,1320][i],i*.31)}
function iride(cx,cy,r,f){f();return;if(r>=1450){f();return}if(r<=0)return;g.save();g.fillStyle=BO;g.beginPath();g.arc(cx,cy,r+16,0,TAU);g.fill();g.beginPath();g.arc(cx,cy,r,0,TAU);g.clip();f();g.restore()}
function zo(cx,cy,z,f){z=Math.min(z,1.45);g.save();g.translate(540,860);g.scale(z,z);g.translate(-cx,-cy);f();g.restore()}
function quadro(QI,t){var a1=tE-.35,a2=t29+.35,a3=tIst-.45,a4=tTra-.42,a5=tFin-.4,a6=tPch-.45;

 
 if(QI===0){zo(540,860,key([[0,1],[tOgn,1.0],[tArc+.3,1.08,'io'],[tTre-.2,1.0,'io'],[tE,1.05,'sine']],t),function(){lotto(t)});}
 if(QI===1){{var z=key([[a1,1],[tDis+.3,1.06,'sine'],[tTor+.1,1.1],[a2+.7,5,'i']],t),x=key([[a1,540],[tTor+.05,540],[tTor+.9,290,'io']],t),y=key([[tTor,860],[tTor+.9,1000,'io']],t);iride(540,900,lerp(0,1500,E.i(seg(t,a1,a1+.65))),function(){zo(x,y,z,function(){portone(t)})})}}
 if(QI===2){iride(540,860,lerp(0,1500,E.i(seg(t,a2,a2+.65))),function(){zo(540,860,key([[a2,1.08],[tMon,1,'o']],t),function(){congresso(t)})});}
 if(QI===3){iride(540,860,lerp(0,1500,E.i(seg(t,a3,a3+.65))),function(){var z=key([[a3,1.05],[tCos,1.0,'o'],[tVet+.6,1.05,'io'],[tLe,1.0,'io'],[tAr2+.6,1]],t);zo(540,860,z,function(){vetrina(t,{sa:E.io(seg(t,tMos-.4,tMos+.35)),te:E.io(seg(t,tVet-.12,tVet+.45)),dentro:function(){if(t>tVet)cantiere(t);else if(t>tCP-.2){casa(540,1040,.9*E.back(seg(t,tCP-.1,tCP+.25)),0,{t:t})}}});sei(t);mesi(t)})});}
 if(QI===4){iride(540,860,lerp(0,1500,E.i(seg(t,a4,a4+.6))),function(){sfilata(t)});}
 if(QI===5){iride(540,860,lerp(0,1500,E.i(seg(t,a5,a5+.65))),function(){famiglie(t)});}
 if(QI===6){iride(540,860,lerp(0,1500,E.i(seg(t,a6,a6+.65))),function(){zo(540,860,key([[a6,1.06],[tVe2,1,'o'],[tMn2+.5,1.0]],t),function(){finale(t)})});}}
var TAP=(function(t){var a1=tE-.35,a2=t29+.35,a3=tIst-.45,a4=tTra-.42,a5=tFin-.4,a6=tPch-.45;

 return[0,(a1)+.3,(a2)+.3,(a3)+.3,(a4)+.3,(a5)+.3,(a6)+.3]})(0);
var VG=VIAGGIO.fai(Object.assign({DUR:DUR,tappe:[{T:0,su:1,z:0.95,f:function(t){quadro(0,t)}},
 {T:TAP[1],f:function(t){quadro(1,t)}},
 {T:TAP[2],f:function(t){quadro(2,t)}},
 {T:TAP[3],s:0.84,f:function(t){quadro(3,t)}},
 {T:TAP[4],f:function(t){quadro(4,t)}},
 {T:TAP[5],f:function(t){quadro(5,t)}},
 {T:TAP[6],su:1,z:0.95,f:function(t){quadro(6,t)}}]},{"strada": 900}));
function scena(t){VG(t);g=C.K.g;var a1=tE-.35,a2=t29+.35,a3=tIst-.45,a4=tTra-.42,a5=tFin-.4,a6=tPch-.45;

 var su=E.i(seg(t,tTre-.35,tTre+0));if(su<1){g.save();g.translate(0,-760*su);C.strip('Garbatella · lotto 24',540,400,82,{r:-.02,bg:GI});C.lettere('OGNI CASA',540,536,138,[RO,BL,VE],{max:900,t:t,balla:1});C.lettere("HA LA SUA FIRMA?",540,662,112,[BL,RO,'#8b1f4a','#c8741c'],{max:900,t:t,balla:1});g.restore()}
 function s(a,b,c,x,y,z,o){C.strip(a,x,y,z,Object.assign({a:seg(t,b-.08,b+.14)*(1-seg(t,c-.16,c-.02))},o||{}))}
 var n=clamp(Math.floor((t-tTre+.05)/.062)+1,1,13);if(t>tTre-.05)s(n+' palazzine',tTre+.05,tBas-.02,540,430,104,{r:-.015});s('basse',tBas,tDiv-.3,540,430,116,{bg:GI,r:.015});s('tutte diverse',tDiv-.22,W('in')-.02,540,430,108,{bg:RO,c:CR,r:-.015});s('in stile barocchetto',W('in'),tE-.2,540,430,94,{r:.012});
 s('chi l’ha disegnata?',tOgu+.3,tTor-.1,540,430,94,{bg:GI,r:-.012});
 S.anni(t,tTor+.05,t29+.05,t29+1.2,2026,1929,470);
 s('arrivano da tutto il mondo',tAri+.2,tIst-.45,540,430,78,{bg:GI,r:-.012});
 s('la vetrina',tVet-.1,tLe-.15,540,860,130,{bg:RO,c:CR,r:-.03});

 var MO=[['Mario De Renzi',W('Mario')],['Plinio Marconi',tMar],['Mario Marchi',W('Mario',1)],['Gino Cancellotti',tGin]];MO.forEach(function(q,i){s('firmata '+q[0],q[1],i<3?MO[i+1][1]-.02:tPoi-.05,540,592,q[0].length>14?70:76,{bg:i%2?'#fff':GI,r:i%2?.012:-.012})});
 s('come in una mostra!',tMst-.75,tFin-.35,540,592,88,{bg:RO,c:CR,r:-.015});
 s('le case restano',W('case')-.1,W('ci')-.05,540,430,104,{r:-.015});s('e si riempiono di famiglie',W('ci'),tPch-.4,540,430,80,{bg:GI,r:.012});
 S.chiusura(t,tQ,DUR,'Abiti nel lotto 24?','Che nome hai sulla targa?',{s1:88,s2:76});S.anello(t,DUR)}
function prepara(){g=C.K.g;var p=C.persona;S.terra(5);
 B.de=[p({tipo:'giacca',c1:'#3a3a4a',c2:'#2a2a34',c3:CR,hat:'feltro',hatc:'#2a2a34',barba:'#3a241c'}),p({tipo:'giacca',c1:'#6b4a34',c2:'#4a3424',c3:CR,hat:'coppola',occhi:'gioia'}),p({tipo:'gonna',c1:'#5a3a72',c2:'#3a2a5a',hair:'lunghi',cap:'#3a241c',occhi:'gioia'}),p({tipo:'giacca',c1:'#2f5a4a',c2:'#3a3440',c3:CR,hat:'feltro',hatc:'#4a3a2a',pelle:3}),p({tipo:'giacca',c1:'#8a3a3a',c2:'#3a2a34',c3:CR,hair:'corti',cap:'#c8741c',barba:'#c8741c',pelle:0})];
 B.ar=[p({tipo:'giacca',c1:'#e9e2d2',c2:'#4a4452',c3:CR,hair:'corti',cap:'#3a241c'}),p({tipo:'giacca',c1:'#5a6b8a',c2:'#2a2a3c',c3:CR,hat:'feltro',hatc:'#3a3440'}),p({tipo:'giacca',c1:'#a8583a',c2:'#4a3424',c3:CR,hair:'corti',cap:'#1c1016',barba:'#1c1016'}),p({tipo:'giacca',c1:'#6b7a4a',c2:'#3a3440',c3:CR,hat:'coppola'}),p({tipo:'giacca',c1:'#c9a25a',c2:'#4a3424',c3:CR,hair:'corti',cap:'#8a8a92'}),p({tipo:'giacca',c1:'#7a4a6b',c2:'#2a2a3c',c3:CR,hair:'corti',cap:'#6b3a22'})];
 B.fa=[p({tipo:'canotta',c1:'#fff3d6',c2:'#4a5a7a',hat:'coppola',occhi:'gioia',pelle:1}),p({tipo:'gonna',c1:'#c2503a',c2:'#e9c987',hair:'lunghi',cap:'#3a241c',occhi:'gioia'}),p({tipo:'canotta',c1:'#5a8fc4',c2:'#8a5a34',hair:'corti',cap:'#6b3a22',occhi:'gioia'}),p({tipo:'gonna',c1:'#6b7a94',c2:'#4a4452',hair:'velo',cap:'#8a8a92',occhi:'gioia'})];
 B.pi=[C.pino(1),C.pino(2)]}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:15.25,max:21});
})();
