/* Marconi, Perché…?: l'airone di via Ravizza. Uno spaccato solo: a sinistra la rampa e il garage del palazzo, in fondo la porticina di ferro, il corridoio che scende, la stanza dipinta sotto la strada, sopra via Ravizza. Le epoche cambiano intorno alla stanza: oggi, Roma antica, il 1966 con lo scavo, i palazzi che crescono, i giorni di apertura. Tutto disegnato da noi. */
(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,V=S.V,TAU=Math.PI*2,PI=Math.PI,g,B={},TT=0;
var {tempo,usa,CR,INK,GI,BO,RO,VE,BL,cerchio,rr,poli,forma,pieno,linea,scritta,con,et,coriandoli,pinoGrande}=AT;var {cipresso}=PZ;
var DUR=61.3,VI='#8a2f6e';
function X(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().replace(/[.,:;?!«»"]/g,'')===w&&n--===0)return PAROLE[i][1];throw new Error('parola '+w)}
var tGar=X('garage'),tAir=X('airone'),t18=X('1800'),tSce=X('scendi'),tRam=X('rampa'),tFon=X('fondo',1),tPor=X('porticina'),tDiL=X('di',2)-.1,tSot=X('sotto'),tRav=X('ravizza'),tSta=X('stanza'),tDip=X('dipinta'),tA1=X('airone',1),tPav=X('pavone'),tCol=X('colomba'),tAna=X("un'anatra"),t3=X('3'),tMar=X('marini'),tChe=X('che'),tFan=X('fanno'),tSo2=X('sotto',1),tInv=X('ma'),tPag=X('pagina'),tTom=X('è'),tTo2=X('tomba'),tQui=X('qui'),tCen=X('ceneri'),tFam=X('famiglia'),tPer=X('per'),tUcc=X('uccelli'),tAni=X("l'anima"),tVol=X('vola'),tLai=X("l'airone"),tNas=X('nastro'),tNel=X("nell'aria"),tDis=X('disegna'),tUna=X('una',5),tM=X('m'),tFor=X('forse'),tIni=X("l'iniziale"),tMa2=X('ma',1),tNom=X('nome'),tSa=X('sa'),tLa=X('trovano')-.12,t66=X('1966'),tSca=X('scavando'),tPal=X('palazzina'),tInt=X('intorno'),tCre=X('crescono'),tPa2=X('palazzi'),tLei=X('lei'),tSo3=X('sotto',2),tStr=X('strada'),tSal=X('salva'),tOgg=X('oggi'),tSol=X('solo'),tGio=X('giorni'),tENe=X('nel',1)-.1,tTuo=X('tuo'),tGa2=X('garage',1),tCos=X('cosa'),tFin=X("c'è",2);
var T7=tTom-.18,T11=tLa-.22,T13=tOgg-.40,T14=tENe-.42;
/* ---- misure dello spaccato ---- */
var FG=620,GX0=-2300,GX1=330,CX0=500,CX1=1800,CC=1150,FT=1000,XP=20;
function cyG(z,fs){return FG-(fs-900)/z}
function cyT(z,fs){return FT-(fs-900)/z}
function cyS(z,fs){return 0-(fs-900)/z}
var CH=P('M500 1010 L500 600 Q500 330 1150 330 Q1800 330 1800 600 L1800 1010 Z'),CO=P('M318 340 L380 340 L522 620 L522 1010 L452 1010 L372 632 L318 632 Z');
function volta(x){var s=Math.abs(x-CC)/650;s=Math.sqrt(clamp(1-s));return 600*s*s*0+600*(1-s)*(1-s)*1+660*s*(1-s)*1+330*s*s}
function h1(n){var v=Math.sin(n*127.1+3.7)*43758.5453;return v-Math.floor(v)}
function luce(x,y,r,c,a){a=clamp(a===undefined?1:a);if(a<=0)return;g.save();g.globalAlpha*=a;var q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.replace(/,[^,]*\)$/,',0)'));g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function vis(a,b){return b>V.x0&&a<V.x1}
function spr(w,h,f,o){return C.sprite(w,h,function(x){var G=g;g=x;usa(x);f(x);g=G;usa(C.K.g)},o||{s:1.25,m:0,ombra:0})}
function polv(x,y,u,n,k,c){if(u<=0||u>=1)return;var R=L.rng(Math.round(Math.abs(x))+n);u=E.o(u)*.92+.08;for(var i=0;i<n;i++){var a=-PI*(i+.5+(R()-.5)*.9)/n,d=.55+R()*.75,q=.6+R()*.8;g.save();g.globalAlpha=(1-u)*(.45+R()*.4);pieno(cerchio(x+Math.cos(a)*(50+u*380)*k*d,y+Math.sin(a)*(24+u*250)*k*d,(26+u*60)*k*q),(c||['#d9c0a0','#c4a684','#efe0c4'])[i%3]);g.restore()}}
/* ---- telecamera ---- */
var CAM=[[0,[-250,cyG(1.42,1500),1.42]],[tGar+.2,[-190,cyG(1.50,1500),1.50],'sine'],[tAir+.2,[-300,cyG(1.62,1500),1.62]],[tSce-.30,[-318,cyG(1.72,1500),1.72],'sine'],
 [tSce+.42,[-2860,240,.86]],[tRam+.35,[-2640,300,.92],'sine'],[tFon+.75,[-560,cyG(1.26,1500),1.26],'io'],[tPor-.05,[-330,cyG(1.36,1500),1.36],'sine'],[tPor+.55,[-20,cyG(2.05,1500),2.05]],[tDiL-.05,[0,cyG(2.18,1500),2.18],'sine'],
 [tDiL+.45,[40,cyG(2.30,1500),2.30],'sine'],[tSot+.45,[900,240,.64],'io'],[tSta-.10,[950,250,.67],'sine'],[tDip,[CC-60,cyT(1.02,1400),1.02],'io'],[tA1-.18,[CC-90,cyT(1.06,1400),1.06],'sine'],
 [tA1+.28,[790,cyT(1.55,1470),1.55]],[tPav-.12,[812,cyT(1.60,1470),1.60],'sine'],[tPav+.34,[1140,cyT(1.55,1470),1.55]],[tCol-.12,[1160,cyT(1.58,1470),1.58],'sine'],[tCol+.34,[1425,cyT(1.60,1470),1.60]],[tAna-.10,[1440,cyT(1.62,1470),1.62],'sine'],[tAna+.30,[1590,cyT(1.62,1470),1.62]],[t3-.42,[1596,cyT(1.66,1470),1.66],'sine'],
 [t3+.10,[CC,cyT(.80,1400),.80]],[tChe-.12,[CC,cyT(.86,1400),.86],'sine'],[tChe+.45,[CC-60,cyT(1.16,1430),1.16]],[tInv-.05,[CC-50,cyT(1.21,1430),1.21],'sine'],[tInv+1.7,[CC-30,cyT(1.17,1430),1.17],'sine'],[T7-.05,[CC-10,cyT(1.24,1430),1.24],'sine'],
 [T7+.60,[CC,cyT(.82,1390),.82]],[tQui-.12,[CC,cyT(.88,1390),.88],'sine'],[tQui+.55,[800,cyT(1.42,1440),1.42]],[tPer-.22,[850,cyT(1.50,1440),1.50],'sine'],
 [tPer+.55,[CC,cyT(1.05,1400),1.05]],[tAni-.10,[CC,cyT(1.12,1400),1.12],'sine'],[tVol+1.0,[CC,-790,.92],'io'],[tNas-.1,[CC,-800,.95],'sine'],[tM+.1,[CC,-800,.99],'sine'],[tFor-.18,[CC,-790,1.02],'sine'],
 [tFor+.50,[CC,cyS(1.04,1480),1.04]],[T11-.02,[CC,cyS(1.10,1480),1.10],'sine'],[t66-.05,[790,-190,.92],'io'],[tSca-.10,[770,-150,.98],'sine'],[tPal-.05,[745,240,1.04],'io'],[tPal+.62,[850,462,1.02],'io'],[tInt-.12,[870,470,1.05],'sine'],
 [tCre+.10,[CC,130,.40],'io'],[tLei-.15,[CC,120,.425],'sine'],[tSo3+.30,[CC,330,.62]],[tStr+.42,[CC,340,.65],'sine'],[tSal+.10,[CC,cyT(.86,1420),.86]],[T13,[CC,cyT(.92,1420),.92],'sine'],
 [T13+.62,[-150,cyG(1.30,1500),1.30]],[T14,[-100,cyG(1.42,1500),1.42],'sine'],[T14+.70,[-1236,cyG(.80,1480),.80]],[DUR,[-1236,cyG(.875,1490),.875],'sine']];
/* ================= animali dipinti ================= */
function ala(x,y,w,k,c,c2){var ty=-lerp(-120,290,(w+1)/2),tx=-96;con(x,y,{k:k},function(){var p=P('M74 -14 C70 '+ty*.55+' 20 '+ty*.95+' '+tx+' '+ty+' C'+(tx-64)+' '+ty*.62+' -132 '+ty*.28+' -96 6 Z');forma(p,c,11,0);g.save();g.clip(p);g.beginPath();g.moveTo(tx-90,ty*1.1);g.lineTo(tx+66,ty*1.05);g.lineTo(-10,ty*.56);g.lineTo(-150,ty*.50);g.closePath();g.fillStyle=c2;g.fill();g.restore();for(var i=0;i<4;i++)linea([lerp(-70,40,i/3),ty*.16,lerp(tx-26,tx+40,i/3),ty*.74],'rgba(30,20,50,.22)',5)})}
function airone(x,y,k,o){o=o||{};con(x,y,{k:k,sx:o.mir?-1:1,r:o.r||0,a:o.a},function(){var w=Math.sin(o.f||0);
 ala(-4,-26,w*.92,.92,'#7c96b4','#3f4f6c');
 [[0,18],[22,6]].forEach(function(q){linea([-112,q[1],-196,q[1]+26+w*5,-300,q[1]+22-w*10],BO,22);linea([-112,q[1],-196,q[1]+26+w*5,-300,q[1]+22-w*10],'#d9863a',10);linea([-300,q[1]+22-w*10,-336,q[1]+8-w*10],'#d9863a',7);linea([-300,q[1]+22-w*10,-338,q[1]+30-w*10],'#d9863a',7)});
 forma(P('M-84 -24 L-196 -18 L-182 18 L-84 30 Z'),'#6f88a6',10,0);
 var N='M84 -12 C176 24 214 -52 158 -88 C118 -116 138 -172 196 -164';g.lineCap='round';g.strokeStyle=BO;g.lineWidth=54;g.stroke(P(N));
 forma(P('M-122 0 C-112 -52 20 -66 100 -34 C130 -18 118 30 74 42 C0 60 -92 48 -122 0 Z'),'#a9bdd3',11,0);pieno(P('M-80 26 C-20 54 50 50 92 22 C60 28 -20 30 -80 26 Z'),'rgba(255,255,255,.4)');
 g.strokeStyle='#e6eef4';g.lineWidth=36;g.stroke(P(N));linea([120,2,150,-14],'rgba(40,40,70,.45)',5);linea([168,-60,152,-82],'rgba(40,40,70,.45)',5);
 linea([188,-184,126,-204,84,-192],BO,17);linea([206,-184,132,-210,78,-204],INK,8);
 forma(poli([228,-184,352,-158,228,-152]),'#eba43a',9,0);forma(cerchio(206,-168,37,25),'#f3f7f9',10,0);pieno(P('M174 -178 C190 -196 226 -196 238 -180 C216 -186 196 -184 174 -178 Z'),INK);pieno(cerchio(216,-170,7),INK);pieno(cerchio(218,-172,2.4),'#fff');
 ala(16,-22,w,1,'#8fa8c6','#4a5c7c');if(o.becco)o.becco()})}
function pavone(x,y,k,o){o=o||{};con(x,y,{k:k,sx:o.mir?-1:1,r:o.r||0},function(){var u=clamp(o.ruota===undefined?0:o.ruota,0,1.15),i,n=13;
 if(u<.15){forma(P('M-20 -70 C-120 -60 -230 -10 -330 26 C-300 52 -160 40 -20 -20 Z'),'#2f7f78',11,0);for(i=0;i<5;i++){pieno(cerchio(-120-i*44,-22+i*11,13,9),GI);pieno(cerchio(-120-i*44,-22+i*11,6,4),BL)}}
 else for(i=0;i<n;i++){var a=-PI/2+(i/(n-1)-.5)*PI*1.12*u,l=236*(.6+.4*u);con(-10,-60,{r:a+PI/2},function(){forma(P('M0 0 C-34 -'+l*.4+' -40 -'+l*.86+' 0 -'+l+' C40 -'+l*.86+' 34 -'+l*.4+' 0 0 Z'),i%2?'#2f7f78':'#3c9484',8,0);pieno(cerchio(0,-l*.80,20,26),GI);pieno(cerchio(0,-l*.79,12,16),'#2a6ab0');pieno(cerchio(0,-l*.77,6,8),INK)})}
 linea([-14,-14,-18,44,2,46],BO,18);linea([20,-14,18,44,40,46],BO,18);linea([-14,-14,-18,44,2,46],'#c98a4a',8);linea([20,-14,18,44,40,46],'#c98a4a',8);
 forma(P('M-60 -40 C-50 -100 30 -100 40 -150 C44 -196 96 -200 98 -164 C98 -120 90 -40 40 -10 C0 10 -60 0 -60 -40 Z'),'#2a62a8',11,0);for(i=0;i<3;i++){linea([74,-190,56+i*16,-232],'#2a62a8',5);pieno(cerchio(56+i*16,-236,7),GI)}pieno(poli([96,-172,126,-160,96,-152]),'#e8a13a');pieno(cerchio(78,-170,6.5),'#fff');pieno(cerchio(79,-170,3.6),INK);pieno(P('M-44 -40 C-20 -70 20 -62 30 -40 C10 -14 -30 -14 -44 -40 Z'),'rgba(140,200,220,.5)')})}
function colomba(x,y,k,o){o=o||{};con(x,y,{k:k,sx:o.mir?-1:1,r:o.r||0,a:o.a},function(){var w=Math.sin(o.f||0);if(o.glo)luce(0,0,260,'rgba(255,240,170,.95)',o.glo);ala(-6,-14,w*.9,.62,'#e6dccb','#cbbda6');forma(P('M-70 -8 L-158 -30 L-150 20 L-70 22 Z'),'#efe6d6',10,0);forma(P('M-92 0 C-70 -44 20 -50 60 -34 C70 -66 118 -66 122 -34 C120 -10 100 30 40 38 C-20 46 -80 30 -92 0 Z'),'#fffaf0',11,0);pieno(poli([120,-38,150,-28,120,-20]),'#e8923a');pieno(cerchio(98,-40,6),INK);ala(6,-10,w,.70,'#fffdf6','#e2d6c0')})}
function anatra(x,y,k,o){o=o||{};con(x,y,{k:k,sx:o.mir?-1:1,r:o.r||0,a:o.a},function(){var w=o.vola?Math.sin(o.f||0):0;if(o.vola)ala(-6,-14,w*.9,.60,'#7a5a3e','#5a4030');else{linea([-10,36,-14,72,14,74],'#e8923a',9);linea([26,36,24,72,52,74],'#e8923a',9)}
 forma(P('M-140 -36 C-100 -30 -70 -60 0 -52 C40 -48 56 -62 58 -96 C60 -140 126 -142 130 -100 C132 -60 118 30 40 42 C-50 54 -120 30 -140 -36 Z'),'#9a7450',11,0);g.save();g.clip(P('M-140 -36 C-100 -30 -70 -60 0 -52 C40 -48 56 -62 58 -96 C60 -140 126 -142 130 -100 C132 -60 118 30 40 42 C-50 54 -120 30 -140 -36 Z'));pieno(rr(48,-150,100,90),'#2f7a4a');pieno(rr(48,-62,100,14),'#fffaf0');g.restore();forma(P('M126 -112 C150 -112 176 -104 182 -92 C160 -86 140 -86 124 -88 Z'),'#eba43a',7,0);pieno(cerchio(100,-108,7),'#fff');pieno(cerchio(102,-108,4),INK);
 if(o.vola)ala(6,-10,w,.68,'#8a6848','#5f4534');else{forma(P('M-90 -14 C-50 -44 20 -40 40 -14 C10 20 -60 20 -90 -14 Z'),'#7a5a3e',7,0);pieno(rr(-50,-16,64,9),'#3a6ab0')}})}
function ippo(x,y,k,o){o=o||{};var c=o.c||'#3f8f8a',c2=o.c2||'#2c6f6e';con(x,y,{k:k,sx:o.mir?-1:1,r:o.r||0},function(){var f=o.f||0,i,N=22,A=[];for(i=0;i<=N;i++){var u=i/N,a=u*4.9;A.push([lerp(20,-150,Math.min(1,u*1.4))+Math.cos(a+1.4)*38*u-60*u*(1-u),40+Math.sin(u*PI*1.25)*74+Math.sin(f+u*5)*11*u-120*Math.max(0,u-.55),lerp(50,10,u)])}
 A.forEach(function(q){pieno(cerchio(q[0],q[1],q[2]+8),BO)});var z=A[N];con(z[0],z[1],{r:-.7+Math.sin(f)*.2},function(){forma(P('M0 14 C-60 6 -96 -30 -104 -74 C-64 -60 -40 -50 -20 -34 C-20 -66 -10 -90 14 -112 C30 -70 28 -20 0 14 Z'),GI,9,0)});A.forEach(function(q,i){pieno(cerchio(q[0],q[1],q[2]),i%3===1?c2:c)});
 linea([64,44,120,70+Math.sin(f)*14,104,112+Math.sin(f)*14],BO,30);linea([64,44,120,70+Math.sin(f)*14,104,112+Math.sin(f)*14],c2,17);
 forma(P('M-34 40 C-50 -30 -6 -80 26 -130 C40 -160 86 -166 104 -140 L168 -96 C176 -78 162 -62 142 -66 L96 -82 C92 -30 96 30 62 72 C30 96 -20 90 -34 40 Z'),c,11,0);
 for(i=0;i<5;i++)forma(poli([8-i*12+i*2,-122+i*34,-40-i*8,-126+i*34+Math.sin(f+i)*7,-6-i*7,-92+i*34]),'#e2653a',6,0);forma(poli([44,-150,50,-190,74,-154]),c,7,0);pieno(cerchio(92,-124,7),'#fff');pieno(cerchio(94,-124,4.4),INK);pieno(cerchio(158,-84,4),INK);
 linea([84,40,146,18-Math.sin(f)*16,150,62-Math.sin(f)*16],BO,30);linea([84,40,146,18-Math.sin(f)*16,150,62-Math.sin(f)*16],c,17)})}
/* ================= la stanza dipinta ================= */
function rosa(x,y,k,r){con(x,y,{k:k,r:r||0},function(){linea([0,0,-6,46],'#4f8a45',6);pieno(P('M-4 30 C-40 20 -40 0 -36 -2 C-14 0 -4 14 -4 30 Z'),'#5f9a50');pieno(P('M-4 40 C30 34 34 14 32 10 C10 12 -2 24 -4 40 Z'),'#4f8a45');[[0,-10,17],[-14,2,14],[14,2,14],[0,8,13]].forEach(function(q){pieno(cerchio(q[0],q[1],q[2]),'#d23a3a')});pieno(cerchio(0,0,7),'#f3a0a0')})}
function ghirlanda(x0,x1,y,h){var i,n=15;g.strokeStyle='#5f9a50';g.lineWidth=13;g.lineCap='round';g.beginPath();g.moveTo(x0,y);g.quadraticCurveTo((x0+x1)/2,y+h*2,x1,y);g.stroke();for(i=0;i<=n;i++){var u=i/n,x=lerp(x0,x1,u),yy=y+h*4*u*(1-u);pieno(cerchio(x,yy+(i%2?7:-7),13,7,i%2?.8:-.8),i%2?'#4f8a45':'#7ab060');if(i%3===1)pieno(cerchio(x,yy,9),i%2?'#d23a3a':GI)}[x0,x1].forEach(function(x){pieno(cerchio(x,y,12),'#c23a2a');linea([x-3,y,x-12,y+40],'#c23a2a',6);linea([x+3,y,x+12,y+44],'#c23a2a',6)})}
function cesto(x,y,k){con(x,y,{k:k},function(){[[-34,-54,'#d23a3a'],[0,-62,GI],[34,-54,'#7a3a8a'],[-16,-78,'#7ab060'],[18,-80,'#e8923a']].forEach(function(q){pieno(cerchio(q[0],q[1],20),q[2]);pieno(cerchio(q[0]-6,q[1]-7,6),'rgba(255,255,255,.45)')});pieno(P('M-64 -46 L64 -46 L46 10 L-46 10 Z'),'#c98a4a');for(var i=0;i<4;i++)linea([-58+i*6,-34+i*13,58-i*6,-34+i*13],'#8f5a2c',5);for(i=0;i<5;i++)linea([-44+i*22,-44,-34+i*17,8],'#8f5a2c',4)})}
function urna(x,y,k,c){con(x,y,{k:k},function(){pieno(P('M-26 -64 L26 -64 L20 -54 C50 -40 44 -10 24 0 L-24 0 C-44 -10 -50 -40 -20 -54 Z'),c||'#c2703a');pieno(rr(-30,-74,60,13,5),'#a85a2c');pieno(cerchio(0,-80,8),'#a85a2c');linea([-34,-30,34,-30],'rgba(255,235,200,.5)',4);pieno(cerchio(-14,-42,7,12,.4),'rgba(255,255,255,.28)')})}
var NI=[596,742,888,1412,1558,1704];   /* le nicchie piccole */
function parete(x,ro){/* coordinate del mondo spostate: origine (500,330) */g.save();g.translate(-500,-330);g.save();g.clip(CH);
 var q=g.createLinearGradient(0,330,0,1010);q.addColorStop(0,'#fbf6e9');q.addColorStop(1,'#eee2ca');g.fillStyle=q;g.fillRect(480,310,1340,720);
 /* i fianchi, per dare fondo */g.fillStyle='rgba(120,80,60,.13)';g.beginPath();g.moveTo(480,300);g.lineTo(560,470);g.lineTo(560,940);g.lineTo(480,1020);g.fill();g.beginPath();g.moveTo(1820,300);g.lineTo(1740,470);g.lineTo(1740,940);g.lineTo(1820,1020);g.fill();
 g.lineJoin='round';[[34,'#c8322a',17],[60,'#4f8a45',8],[76,'#e0a02c',7]].forEach(function(z){g.strokeStyle=z[1];g.lineWidth=z[2];g.beginPath();g.moveTo(500+z[0],930);g.lineTo(500+z[0],600);g.quadraticCurveTo(500+z[0],330+z[0],1150,330+z[0]);g.quadraticCurveTo(1800-z[0],330+z[0],1800-z[0],600);g.lineTo(1800-z[0],930);g.stroke()});
 linea([540,790,1760,790],'#c8322a',14);linea([540,804,1760,804],'#e0a02c',5);
 [968,1330].forEach(function(X){linea([X,520,X,784],'#c8322a',9);linea([X+9,520,X+9,784],'#4f8a45',4)});linea([1524,560,1524,784],'#c8322a',9);
 ghirlanda(640,950,500,26);ghirlanda(990,1310,452,22);ghirlanda(1350,1640,500,26);rosa(1000,740,.7,-.3);rosa(1300,740,.7,.3);rosa(640,740,.7,.2);rosa(1700,740,.6,-.2);rosa(940,560,.55,.4);rosa(1370,570,.55,-.4);cesto(1150,440,.62);
 /* le nicchie */NI.forEach(function(X,i){var p=P('M'+(X-50)+' 936 L'+(X-50)+' 868 A50 50 0 0 1 '+(X+50)+' 868 L'+(X+50)+' 936 Z');g.strokeStyle='#c8322a';g.lineWidth=16;g.stroke(p);pieno(p,'#3a2430');pieno(rr(X-60,930,120,14),'#d9c49a');if(ro||i%3!==1)urna(X,930,.86,i%2?'#c2703a':'#b5602f')});
 /* la nicchia grande */var A=P('M1010 960 L1010 900 A140 116 0 0 1 1290 900 L1290 960 Z');g.strokeStyle='#c8322a';g.lineWidth=20;g.stroke(A);g.strokeStyle='#e0a02c';g.lineWidth=5;g.stroke(A);pieno(A,'#44293a');forma(rr(1022,912,256,60,6),'#e2d2ae',8,0);for(var i=0;i<4;i++)pieno(rr(1040+i*58,924,44,34,4),'rgba(140,100,70,.35)');
 /* il pavimento */g.fillStyle='#b99a72';g.beginPath();g.moveTo(560,940);g.lineTo(1740,940);g.lineTo(1830,1030);g.lineTo(470,1030);g.fill();for(i=0;i<9;i++)linea([560+i*148,942,500+i*162,1010],'rgba(80,50,40,.28)',5);linea([530,974,1770,974],'rgba(80,50,40,.28)',5);
 if(!ro){var R=L.rng(9);for(i=0;i<9;i++){var a=560+R()*1180,b=400+R()*380,p=new Path2D(),j;for(j=0;j<9;j++){var aa=j/9*TAU,rr2=(16+R()*30);p[j?'lineTo':'moveTo'](a+Math.cos(aa)*rr2*1.4,b+Math.sin(aa)*rr2)}p.closePath();pieno(p,'#d3bf9c')}for(i=0;i<8;i++){a=560+R()*1180;b=380+R()*420;linea([a,b,a+20-R()*40,b+30,a+40-R()*80,b+66],'rgba(90,60,50,.40)',3.5)}g.fillStyle='rgba(150,120,90,.12)';g.fillRect(480,310,1340,720)}
 g.restore();g.restore()}
function uccelliMuro(t,o){/* gli animali dipinti, vivi quando tocca a loro */var vA=o.a||0,vP=o.p||0,vC=o.c||0,vN=o.n||0;
 if(!o.via){airone(764,672+Math.sin(t*2)*4-vA*8,.70*(1+.16*vA),{f:vA>.02?t*8:.6+Math.sin(t*2)*.16,r:-.06});
  pavone(1138,738,.66*(1+.10*vP),{ruota:vP>.02?vP:.0});
  con(1474,770,{k:.8},function(){pieno(P('M-34 -84 L34 -84 L26 -70 C52 -50 46 -14 24 0 L-24 0 C-46 -14 -52 -50 -26 -70 Z'),'#c2703a');pieno(cerchio(0,-84,32,8),'#6fa8c4')});colomba(1408,650+Math.sin(t*2.4)*5,.70*(1+.16*vC),{f:vC>.02?t*11:.5+Math.sin(t*2)*.2,r:.16});
  anatra(1628,728-Math.abs(Math.sin(t*9))*18*vN,.62*(1+.18*vN),{r:Math.sin(t*9)*.06*vN})}}
var STATO=0;
function stanzaDip(e,t){/* e: oggi | roma | 66 */if(!S.vede(300,1060)||!vis(460,1840))return;
 g.save();g.lineJoin='round';g.strokeStyle='rgba(16,5,10,.70)';g.lineWidth=52;g.stroke(CH);g.strokeStyle='#d9ab72';g.lineWidth=24;g.stroke(CH);g.restore();
 C.put(e==='roma'?B.muR:B.muO,CC,1010,{});g.save();g.clip(CH);
 var o={};if(e==='oggi'&&t<tInv){o.a=E.sine(seg(t,tA1-.25,tA1+.2))*(1-seg(t,tPav+.1,tPav+.6));o.p=E.back(seg(t,tPav-.12,tPav+.4))*(t<t3+9?1:1);o.c=E.sine(seg(t,tCol-.25,tCol+.2))*(1-seg(t,tAna+.1,tAna+.6));o.n=E.sine(seg(t,tAna-.15,tAna+.2))*(1-seg(t,t3,t3+.4))}else if(e==='oggi'&&t<T7+1)o.p=1;else o.p=e==='66'?(t>tLei?1:0):1;
 if(e==='66'&&t>tSo3)o.a=o.c=seg(t,tSo3,tSo3+.4);o.via=e==='roma'&&t>tUcc-.1;uccelliMuro(t,o);
 g.restore()}
/* il buio: e' chiaro solo dove arriva la luce */
function buio(a,L_){if(a<=0)return;g.save();g.clip(CH);var c=B.bu,x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.clearRect(0,0,680,360);x.fillStyle='rgba(16,8,26,'+a+')';x.fillRect(0,0,680,360);x.globalCompositeOperation='destination-out';x.setTransform(.5,0,0,.5,-240,-160);L_.forEach(function(q){if(q.p){var gr=x.createLinearGradient(q.x,q.y0,q.x,q.y1);gr.addColorStop(0,'rgba(0,0,0,'+q.a+')');gr.addColorStop(1,'rgba(0,0,0,'+q.a*.7+')');x.fillStyle=gr;x.fill(q.p);return}var r=x.createRadialGradient(q.x,q.y,0,q.x,q.y,Math.max(1,q.r));r.addColorStop(0,'rgba(0,0,0,'+q.a+')');r.addColorStop(.72,'rgba(0,0,0,'+q.a*.92+')');r.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=r;x.fillRect(q.x-q.r,q.y-q.r,2*q.r,2*q.r)});g.drawImage(c,480,320,1360,720);g.restore()}
function lucerna(x,y,t){con(x,y,{},function(){luce(0,-30,210,'rgba(255,206,100,.85)',.85+.12*Math.sin(t*17+x));forma(P('M-44 6 C-44 36 30 36 40 10 L64 -4 L58 -14 L24 -8 L-34 -8 Z'),'#c2703a',8,0);con(61,-18,{k:.30+.03*Math.sin(t*23+x),r:Math.sin(t*9+x)*.1},function(){C.put(B.fia,0,0,{})})})}
/* ================= garage, rampa, corridoio ================= */
function corridoio(t){if(!vis(100,560))return;g.save();g.lineJoin='round';g.strokeStyle='rgba(16,5,10,.62)';g.lineWidth=44;g.stroke(CO);g.strokeStyle='#d9ab72';g.lineWidth=20;g.stroke(CO);var q=g.createLinearGradient(160,0,520,0);q.addColorStop(0,'#5a3f38');q.addColorStop(1,'#7a5442');g.fillStyle=q;g.fill(CO);g.save();g.clip(CO);for(var i=0;i<8;i++)pieno(rr(330+i*17,622+i*50,260,60),i%2?'#8d7a68':'#a08c76');g.restore();g.restore()}
function porta(t,ap,cart){con(XP,FG,{},function(){forma(rr(-104,-292,208,296,8),'#8f8578',12);pieno(rr(-86,-272,172,272),'#1a1018');if(ap>0){var q=g.createLinearGradient(0,-272,0,0);q.addColorStop(0,'#ffe9a0');q.addColorStop(1,'#f3a63b');g.save();g.globalAlpha*=clamp(ap*1.4);g.fillStyle=q;g.fillRect(-86,-272,172,272);for(var i=0;i<4;i++)pieno(rr(-86+i*13,-30-i*26,172-i*26,8),'rgba(120,60,30,.35)');g.restore()}
  var w=lerp(1,.16,ap);con(-86,0,{sx:w},function(){forma(rr(0,-272,172,272,4),'#7a5a4a',7,0);pieno(rr(10,-262,152,252),'#8f6a54');for(var i=0;i<3;i++){pieno(rr(12,-240+i*88,148,16),'#5f463c');[28,84,142].forEach(function(X){pieno(cerchio(X,-232+i*88,5),'#c9b29a')})}pieno(cerchio(36,-60,26,16,.5),'rgba(190,92,40,.55)');pieno(cerchio(120,-196,20,13,-.4),'rgba(190,92,40,.55)');pieno(cerchio(104,-24,30,12),'rgba(190,92,40,.5)');forma(rr(128,-150,20,54,8),'#e0c08a',5,0);linea([138,-112,156,-112],'#3a2a2a',7)});
  if(ap>0){g.save();g.globalAlpha=ap*.5;g.fillStyle='#ffe9a0';g.beginPath();g.moveTo(-60,-262);g.lineTo(86,-262);g.lineTo(60,22);g.lineTo(-330,22);g.fill();g.restore()}
  if(cart){var r=cart(t);con(0,-338,{k:1,sy:r.sy,r:Math.sin(t*2.2)*.02},function(){forma(rr(-116,-34,232,66,8),r.c,9);scritta(r.s,0,18,'50px Abr',CR)})}})}
function autoP(c,x,k,o){o=o||{};con(x,FG+8,{k:k,sx:o.mir?-1:1,r:o.r||0},function(){C.put(B[c],0,0,{});if(o.fari){g.save();g.globalAlpha=.42;g.fillStyle='#fff3b0';g.beginPath();g.moveTo(140,-62);g.lineTo(520,-150);g.lineTo(520,10);g.lineTo(140,-34);g.fill();g.restore();pieno(cerchio(140,-50,12,14),'#fffbe0')}})}
var BX=[-1700,-1390,-1080,-770];
function box(t){BX.forEach(function(x,i){if(!vis(x-170,x+170))return;var q=[tENe+.05,tTuo+.10,tGa2+.28,tCos-.05][i],u=t>T14-.2?E.o(seg(t,q,q+.34)):0;forma(rr(x-144,FG-338,288,342,4),'#8f8578',12);pieno(rr(x-128,FG-322,256,322),'#2a2230');
 if(u>0){g.save();g.beginPath();g.rect(x-128,FG-322,256,322);g.clip();luce(x,FG-300,360,'rgba(255,240,190,.55)',1);con(x,FG,{},function(){var b=Math.sin(t*4+i)*3;
  if(i===0){/* la bicicletta */[-58,58].forEach(function(q){PZ.ruota(q,-46,44,t*1.5,'#3a3440')});linea([-58,-46,-8,-54,34,-120,-30,-120,-58,-46],BO,20);linea([-8,-54,-30,-124],BO,20);linea([34,-120,58,-46],BO,20);linea([-58,-46,-8,-54,34,-120,-30,-120,-58,-46],RO,10);linea([-8,-54,-34,-140],RO,10);linea([26,-150,34,-120,58,-46],RO,10);forma(rr(-60,-154,52,16,8),INK,6,0);linea([26,-150,60,-160],INK,9);forma(rr(-112,-236,66,58,4),'#c9a26a',7);forma(rr(-20,-252,90,60,4),'#d9b47a',7);linea([-128,-176,128,-176],'#7a5a3a',10)}
  else if(i===1){/* gli scatoloni */[[-52,0,120,92],[62,0,108,78],[-34,-92,132,84],[56,-78,86,66],[-20,-176,104,70]].forEach(function(q,j){con(q[0],q[1]+(j===4?b:0),{r:(j%2?.03:-.03)},function(){forma(rr(-q[2]/2,-q[3],q[2],q[3],3),['#c9a26a','#d9b47a','#b98e58'][j%3],7);pieno(rr(-11,-q[3],22,q[3]),'rgba(255,240,205,.6)')})});scritta('NON',-34,-124,'36px Abr',INK);scritta('APRIRE',-34,-100,'26px Abr',INK)}
  else if(i===2){/* l'albero di Natale */forma(rr(-14,-40,28,42,3),'#7a4c2a',7,0);[[0,-34,108],[0,-100,86],[0,-162,62]].forEach(function(q){forma(poli([-q[2],q[1],0,q[1]-104,q[2],q[1]]),'#2f7a45',8,0)});for(var j=0;j<11;j++)pieno(cerchio(-70+((j*53)%140)*(1-j/18),-50-j*17,10),(Math.floor(t*4)+j)%3?[RO,GI,'#5fb0d8'][j%3]:'#fffbe0');S.stella(g,0,-268+b,30,GI,Math.sin(t*3)*.2)}
  else {/* l'airone! */luce(0,-150,240,'rgba(255,214,110,.8)',1);airone(-6,-116+Math.sin(t*3)*8,.56,{f:t*8})}});g.restore()}
 if(u<1){var h=322*(1-u);pieno(rr(x-128,FG-322,256,h),['#5f8a9a','#b5655a','#6a8a5f','#b58a4a'][i]);for(var j=0;j*30<h;j++)pieno(rr(x-128,FG-322+h-j*30-7,256,6),'rgba(20,16,30,.32)');pieno(rr(x-26,FG-322+h-26,52,11,5),'#e6d8b8')}
 forma(cerchio(x,FG-372,30),'#fbf1da',7,0);scritta(String(i+1),x,FG-358,'42px Abr',INK)})}
function garage(t){if(!S.vede(40,700))return;var x,i;
 /* la rampa */if(vis(-3400,-2200)){var rp=P('M-3260 -10 L-2290 -10 L-2290 640 L-2330 640 Z');pieno(P('M-3230 -30 L-2290 -30 L-2290 630 L-2330 630 Z'),'#a99f92');g.save();g.clip(rp);for(i=0;i<9;i++)pieno(rr(-3200+i*110,-20,54,700),'rgba(60,40,50,.07)');g.restore();linea([-3260,-2,-2330,626,-2260,626],BO,38);linea([-3260,-2,-2330,626,-2260,626],'#5b5868',26);linea([-3120,70,-2380,570],GI,7)}
 if(!vis(GX0-60,GX1+60))return;pieno(rr(GX0-26,62,GX1-GX0+52,FG+18-62,8),'#2f2530');var q=g.createLinearGradient(0,90,0,FG);q.addColorStop(0,'#cfc6b6');q.addColorStop(1,'#b7ab9c');g.fillStyle=q;g.fillRect(GX0,88,GX1-GX0,FG-88);pieno(rr(GX0,FG-116,GX1-GX0,54),'#d9a83a');for(x=Math.max(GX0,Math.floor(V.x0/84)*84);x<Math.min(GX1-40,V.x1);x+=84)pieno(poli([x,FG-62,x+40,FG-62,x+76,FG-116,x+36,FG-116]),'#3a3440');
 linea([GX0,132,GX1,132],'#8d8a9a',20);linea([GX0,127,GX1,127],'rgba(255,255,255,.4)',5);
 box(t);
 pieno(rr(GX0,FG-2,GX1-GX0,24),'#6a6472');for(x=-2150;x<GX1;x+=210)pieno(rr(x,FG+2,8,18),'#f4ecd8');
 [-2060,-1545,-1235,-925,-610].forEach(function(x){if(vis(x-40,x+40)&&!(x<-600&&x>-1900&&t>T14-.6)){forma(rr(x-30,88,60,FG-88,3),'#a39889',9);pieno(rr(x-30,FG-180,60,90),RO)}});
 for(i=0;i<8;i++){x=-2140+i*300;if(vis(x-200,x+200)){forma(rr(x-84,92,168,15,7),'#fffef2',6,0);g.save();g.globalAlpha=.15+(i===6?.05*Math.sin(t*23):0);g.fillStyle='#fffbe0';g.beginPath();g.moveTo(x-80,106);g.lineTo(x+80,106);g.lineTo(x+190,FG);g.lineTo(x-190,FG);g.fill();g.restore()}}}
/* ================= sopra ================= */
function cielo(e,t){var n={oggi:['#5fb0d2','#a9d8dc','#fdeec6'],roma:['#f0a05a','#f8cf8a','#fff0c0'],'66':['#6fb8d6','#c4e2d6','#ffe9b0']}[e];S.cielo(Math.max(-1700,V.y0),30,n);if(e==='roma')luce(1560,-330,560,'rgba(255,250,214,.98)',1);for(var i=0;i<5;i++)C.put(B.nuv,((i*560+t*30-V.c[0]*.2)%3000+3000)%3000+V.c[0]-1500,(e==='roma'?-1220:-900)+(i%2)*260,{k:.7+(i%3)*.2,a:e==='roma'?.65:.95})}
var PZX=[[-3010,2],[-2360,0],[-1710,1],[-1060,3],[-410+0,0],[2320,1],[2970,2],[3620,0]];
function palazzi(e,t){PZX.forEach(function(q,i){var x=q[0]+ (i<5?290:0),u=1;if(x<V.x0-420||x>V.x1+420)return;if(i<5&&x<-2100)return;if(e==='66'){var d=i<5?(4-i)*.13:(i-5)*.13+.06,t0=tCre-.28+d;u=t<t0?0:E.back(seg(t,t0,t0+.62));if(u<=0)return;
  /* le fondamenta che scendono */var f=E.o(seg(t,t0,t0+.4));if(i!==4&&f>0)[-220,0,220].forEach(function(z){pieno(rr(x+z-24,0,48,360*f),'#9a938e');pieno(rr(x+z-24,0,12,360*f),'rgba(255,255,255,.25)')})}
 C.put(B.pal[q[1]],x,2,{sy:u})})}
function strada(e,t){var a=V.x0-40,b=V.x1+40,x;if(e==='roma'){C.striscia(a,b,-150,240,'#a9b86a',function(x){return Math.sin(x/420)*60+Math.sin(x/190)*20},{om:.1,bordo:7});C.striscia(a,b,-40,90,'#8fa858',function(x){return Math.sin(x/300)*14},{om:.1,bordo:7});return}
 if(e==='66'){var u=E.io(seg(t,tLei-.05,tStr-.10));C.striscia(a,b,-10,70,'#8fae58',function(x){return Math.sin(x/170)*7},{om:.1,bordo:7});if(u>0){var x0=250,x1=lerp(250,2050,u);pieno(rr(x0,-22,x1-x0,60,6),BO);pieno(rr(x0,-14,x1-x0,52),'#5b5868');for(x=x0+40;x<x1-80;x+=150)pieno(rr(x,6,84,9),'rgba(255,246,220,.8)');if(u<1)con(x1,-20,{r:x1/64},function(){forma(cerchio(0,-60+60,64),GI,12,0);[0,1,2].forEach(function(i){linea([Math.cos(i*PI/3)*-56,Math.sin(i*PI/3)*-56,Math.cos(i*PI/3)*56,Math.sin(i*PI/3)*56],'#b5781a',9)})});}
  if(t>tCre+.4){pieno(rr(a,-8,Math.max(0,250-a),46),'#cbb9a6');pieno(rr(2050,-8,Math.max(0,b-2050),46),'#cbb9a6')}return}
 pieno(rr(a,-14,b-a,54),'#5b5868');pieno(rr(a,-20,b-a,10),'#8d8a9a');for(x=Math.floor(a/150)*150;x<b;x+=150)if(x>250&&x<2000)pieno(rr(x,8,84,9),'rgba(255,246,220,.75)');pieno(rr(Math.max(a,-2290),-16,Math.max(0,250-Math.max(a,-2290)),50),'#cbb9a6');pieno(rr(2050,-16,Math.max(0,b-2050),50),'#cbb9a6')}
function targa(t,a,k,X0){if(a<=0)return;con(X0||CC+30,-16,{k:k||1.3,sy:a},function(){linea([-150,0,-150,-200],BO,26);linea([150,0,150,-200],BO,26);linea([-150,0,-150,-200],'#5a6470',14);linea([150,0,150,-200],'#5a6470',14);forma(rr(-240,-270,480,150,6),'#f3efe6',14);g.strokeStyle='#4a4550';g.lineWidth=5;g.strokeRect(-226,-256,452,122);scritta('VIA',0,-214,'38px Fel','#2a2430');scritta('RAVIZZA',0,-156,'66px Abr','#2a2430')})}
function autoS(t,v0){[[0,'au1',210],[1,'au3',-180],[2,'au2',150]].forEach(function(q){var W=2500,x=((q[2]*t+q[0]*860+v0)%W+W)%W-120;if(x>200&&x<2100)con(x,-6+(q[2]<0?-8:10),{k:1.0,sx:q[2]<0?-1:1},function(){C.put(B[q[1]],0,0,{})})})}
/* ================= il nastro e la lettera M ================= */
var MP=(function(){var K_=[[-520,150],[-420,250],[-345,140],[-262,-268],[0,96],[262,-268],[345,190],[420,250]],o=[],i,j;function cr(a,b,c,d,u){return .5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u*u*u)}for(i=0;i<K_.length-1;i++){var A=K_[Math.max(0,i-1)],a=K_[i],b=K_[i+1],D=K_[Math.min(K_.length-1,i+2)];for(j=0;j<16;j++){var u=j/16,r=.55;o.push([lerp(a[0]+(b[0]-a[0])*u,cr(A[0],a[0],b[0],D[0],u),r),lerp(a[1]+(b[1]-a[1])*u,cr(A[1],a[1],b[1],D[1],u),r)])}}o.push(K_[K_.length-1]);return o})();
function nastroM(cx,cy,s,u0,u1,t,o){o=o||{};var W=s*(o.w||1);var n=MP.length-1,a=[],i;for(i=Math.ceil(u0*n);i<=u1*n;i++){var q=MP[i],w=Math.sin(i*.33-t*5)*7*(o.calmo?.4:1);a.push(cx+q[0]*s+w*.4,cy+q[1]*s+w)}var k=Math.min(n-1e-6,u1*n),j=Math.floor(k),e=[lerp(MP[j][0],MP[j+1][0],k-j)*s+cx,lerp(MP[j][1],MP[j+1][1],k-j)*s+cy,Math.atan2(MP[j+1][1]-MP[j][1],MP[j+1][0]-MP[j][0])];a.push(e[0],e[1]);if(a.length>3&&o.a!==0){g.save();if(o.a!==undefined)g.globalAlpha*=o.a;g.save();g.translate(8*s,14*s);linea(a,'rgba(60,20,40,.22)',62*W);g.restore();linea(a,BO,78*W);linea(a,o.c||VI,54*W);linea(a,'rgba(255,255,255,.28)',12*W);g.restore()}return e}
/* ================= le epoche ================= */
function mondo(e,t){var i;
 if(V.y0<60){cielo(e,t);if(e==='roma'){[-180,40,520,1830,2080,2400].forEach(function(x,i){cipresso(x,-60,[.9,.66,.5,.62,.95,.7][i],i%2?'#3f6a4a':'#2f5a44')});pinoGrande(260,-60,.8,1);pinoGrande(2230,-60,.74,2)}else if(e==='66'&&t<tCre+.5){[300,1650,2300].forEach(function(x,i){pinoGrande(x-V.c[0]*.05,-20,.62+.1*i,i)})}
  if(e!=='roma')palazzi(e,t);strada(e,t)}
 S.suolo(24,2600,[[0,'#a5683c'],[.16,'#8a5034'],[.40,'#6f4434'],[1,'#33203a']],function(x){return Math.sin(x/190)*5},{st:300});
 if(V.y0<60&&e!=='roma'&&e!=='66')strada(e,t);if(e==='66'&&V.y0<60&&t>tLei-.05)strada(e,t);
 for(i=Math.floor((V.x0-200)/330);i*330<V.x1+200;i++){var h=h1(i),rx=i*330+h*120,ry=1130+h1(i*3)*420;if(ry<V.y1+90)VIAGGIO.reperto(['vaso','osso','conchiglia','vaso','lisca','osso'][((i%6)+6)%6],rx,ry,.8+h*.5,(h-.5)*1.5);if(rx>2060&&rx<4200)VIAGGIO.reperto(['osso','vaso','conchiglia'][((i%3)+3)%3],rx,300+h1(i*5)*560,.8+h*.4,(h-.5)*1.5)}
 if(e==='roma'){[[-240,260],[60,560],[330,300],[1980,420],[240,860]].forEach(function(q,i){VIAGGIO.reperto(['osso','conchiglia','vaso','lisca','osso'][i],q[0],q[1],.8,i-.6)})}
 if(e!=='roma'&&!(e==='66'&&t<tCre+.35)){garage(t);corridoio(t)}
 stanzaDip(e,t)}
/* ================= personaggi ================= */
function at(p,x,h,o,y){o=o||{};C.attore(p,x,y,h,Object.assign({l:165},o))}
function torcia(m,a,l,al){g.save();g.translate(m[0],m[1]);g.rotate(a);g.globalAlpha*=al===undefined?.5:al;var q=g.createLinearGradient(0,0,l,0);q.addColorStop(0,'rgba(255,246,190,.95)');q.addColorStop(1,'rgba(255,246,190,0)');g.fillStyle=q;g.beginPath();g.moveTo(20,-16);g.lineTo(l,-l*.34);g.lineTo(l,l*.34);g.lineTo(20,16);g.fill();g.restore();con(m[0],m[1],{r:a},function(){forma(rr(-40,-17,64,34,8),'#3a3440',7,0);forma(rr(18,-24,26,48,6),GI,7,0)})}
/* ---- 1. il gancio ---- */
function gancio(t){if(t>tSce+.2)return;var ap=E.back(seg(t,-.4,.35)),f=t*9.5;porta(t,clamp(ap,0,1.05));autoP('au1',-452,1.28,{r:t>tAir&&t<tAir+1.2?Math.sin(t*34)*.012:0});
 if(t>tAir-.05&&Math.floor(t*5)%2)[-452-182,-452+178].forEach(function(x){luce(x,FG-56,90,'rgba(255,170,40,.95)',1)});
 var u=t<tAir+.2,sp=t>tGar+.3;
 at(sp?B.do.o:B.do.n,-150+14*Math.sin(t*1.4),410,{b1:sp?-2.4+Math.sin(t*13)*.14:1.9,b2:sp?-.62+Math.sin(t*13+1)*.14:.9},FG+14);
 var q=key([[0,[10,318,.60]],[.75,[-190,206,.86]],[tGar-.2,[-345,236,.92],'sine'],[tAir+.05,[-392,292,.98]],[tSce,[-384,288,1.04],'sine'],[tSce+.4,[-380,280,1.04]]],t);
 /* piume che volano */for(var i=0;i<9;i++){var v=(t*.42+i/9)%1;con(-60-i*70+Math.sin(t*2+i)*30,200+v*380,{r:Math.sin(t*3+i)*.9,a:Math.min(1,(1-v)*3)},function(){forma(P('M-24 0 C-10 -14 16 -12 28 0 C16 10 -10 12 -24 0 Z'),i%2?'#a9bdd3':'#f3f7f9',5,0)})}
 airone(q[0],q[1]+Math.sin(t*3.2)*10,q[2]*.80,{f:f,mir:t>tGar-.1?0:1,r:Math.sin(t*2)*.05})}
/* ---- 2. la rampa ---- */
function rampa(t){if(t<tSce-.4||t>tDiL+1.4)return;var u=seg(t,tSce-.1,tFon+.72);
 var x=key([[tSce-.2,-3240],[tRam+.35,-2520,'sine'],[tFon+.72,-452,'io']],t),y=x<-2330?lerp(0,FG,clamp((x+3260)/930)):FG,r=x<-2360?.59:x<-2300?lerp(.59,0,(x+2360)/60):0;
 if(V.x0<-2400){con(-2270,-10,{},function(){linea([0,0,0,-330],BO,30);linea([0,0,0,-330],'#5a6470',16);forma(rr(-190,-450,380,140,10),BL,14);scritta('GARAGE',0,-356,'86px Abr',CR)});con(-3300,-20,{},function(){forma(rr(-16,-120,32,120,4),GI,9);var on=Math.floor(t*6)%2;if(on)luce(0,-140,150,'rgba(255,170,40,.9)',1);forma(cerchio(0,-140,24),on?'#ffd27a':'#d9861a',8,0)})}
 porta(t,E.o(seg(t,tDiL-.02,tDiL+.42)));
 con(x,y+8,{k:1.28,r:r},function(){C.put(B.au1,0,0,{});if(t<tFon+1.1){g.save();g.globalAlpha=.42;g.fillStyle='#fff3b0';g.beginPath();g.moveTo(140,-62);g.lineTo(560,-150);g.lineTo(560,14);g.lineTo(140,-34);g.fill();g.restore();pieno(cerchio(140,-50,12,14),'#fffbe0')}});
 if(t>tPor-.55){var a=E.o(seg(t,tPor-.45,tPor+.25)),ap=t>tDiL;at(ap?B.do.o:B.do.n,lerp(-330,-152,a),400,{passo:a<1?t*11:0,b1:ap?-2.1:1.8,b2:-.25+Math.sin(t*3)*.05,mano:function(G,m1,m2){torcia(m2,-.05,560,ap?.25:.55)}},FG+14)}}
/* ---- 3-5. la stanza di oggi ---- */
function stanzaOggi(t){if(t<tSot-.4||t>T7+.7)return;
 var r=E.o(seg(t,tSta+.12,tDip+.35))*1500,L_=[{x:520,y:880,r:330,a:.75*seg(t,tDiL+.3,tSot+.3)}];if(r>0)L_.push({x:620,y:820,r:r,a:1});if(t<tDip+.6)buio(.90,L_);else{var f=.24;buio(f,[{x:CC-60+Math.sin(t*.9)*160,y:660,r:760,a:.9}])}
 if(r>0&&r<1450){g.save();g.clip(CH);g.strokeStyle='rgba(255,236,160,'+(.8*(1-r/1500))+')';g.lineWidth=26;g.stroke(cerchio(620,820,r*.86));g.restore()}
 /* i cavalli marini escono dalle nicchie */
 var K_=[[742,900,820,600,'#3f8f8a','#2c6f6e',0],[1150,890,1150,560,'#c2573a','#97402a',0],[1558,900,1490,600,'#4f7ab0','#3a5c8a',1]];
 var vel=seg(t,t3-.15,t3+.2)*(1-seg(t,tChe,tChe+.4));if(vel>0){g.save();g.globalAlpha=.42*vel;g.fillStyle='#1a0c22';g.fill(CH);g.restore()}
 K_.forEach(function(q,i){var a=E.back(seg(t,t3-.12+i*.17,t3+.34+i*.17))*(1-E.io(seg(t,tChe-.05+i*.06,tChe+.4+i*.06))),s=1;if(a<=0.01)return;var b=Math.sin(t*3.4+i*1.3)*16;ippo(lerp(q[0],lerp([735,1150,1570][i],q[2],s),clamp(a,0,1.1)),lerp(q[1],lerp([640,540,640][i],q[3]+40,s),clamp(a,0,1.1))+b,lerp(.25,lerp(.52,1.0,s),clamp(a,0,1.05)),{f:t*6+i,c:q[4],c2:q[5],mir:q[6],r:Math.sin(t*2.2+i)*.08})});
 /* chi e' entrato */
 if(t>tChe-.35){var a=E.o(seg(t,tChe-.35,tChe+.35)),z=t>tInv-.1;at(z?B.do.n:B.do.o,lerp(480,850,a),420,{passo:a<1?t*11:0,b1:z?-2.0+Math.sin(t*3)*.1:1.8,b2:-.75+Math.sin(t*1.6)*.35,mano:function(G,m1,m2){torcia(m2,-.75+Math.sin(t*1.6)*.35,900,.32)}},1040);
  at(z?B.ki.n:B.ki.o,lerp(1900,1430,a),330,{mir:true,passo:a<1?t*13:0,b1:-2.2+Math.sin(t*5)*.2,b2:z?.6:-.8+Math.sin(t*6)*.2},1044);
  var qd=C.alza(t,tFan-.05,.4)*(1-seg(t,T7,T7+.3));if(qd>0){AT.domanda(qd*.9,1010+Math.sin(t*2.6)*10,640,-.12+Math.sin(t*3)*.08);AT.domanda(qd*.62,1300+Math.sin(t*2.2+1)*10,690,.14+Math.sin(t*3+1)*.08)}}}
/* ---- 6-7. Roma antica ---- */
function romani(t){if(t<T7-.05||t>T11+.75)return;
 if(V.y1>500){g.save();g.clip(CH);luce(CC,700,820,'rgba(255,214,120,.28)',1);g.restore();buio(.30,[{x:640,y:760,r:430,a:1},{x:1660,y:760,r:430,a:1},{x:CC,y:820,r:520,a:1}]);
  NI.forEach(function(x,i){var a=seg(t,tCen-.55+i*.12,tCen-.3+i*.12)*(1-seg(t,tVol,tVol+.5));luce(x,896,120,'rgba(255,214,110,.75)',a*(.8+.2*Math.sin(t*9+i)))});
  g.save();g.clip(CH);lucerna(560,960,t);lucerna(1716,960,t+2);g.restore();
  if(t<tVol+.6){var a=E.o(seg(t,T7+.1,T7+.7)),q=E.io(seg(t,tQui+.1,tCen+.35));
   at(B.pa.n,lerp(500,960,a),520,{b1:1.9,b2:lerp(.5,-.05,q),passo:a<1?t*9:0,r:.02*Math.sin(t*2)},1064);at(B.ma.g,lerp(1850,1400,a),500,{mir:true,b1:1.7,b2:.9,passo:a<1?t*9:0,r:.02*Math.sin(t*2+1)},1064);at(B.fi.g,lerp(1950,1610,a),350,{mir:true,b1:1.8,b2:1.1,passo:a<1?t*10:0},1064);
   con(lerp(500,960,a)+lerp(120,172,q),lerp(850,768,q),{k:1},function(){urna(0,0,1.15,'#d9824a')})}}
 /* l'anima che vola via */if(t>tUcc-.15&&t<tFor){var u=seg(t,tAni-.55,tVol+1.0);
  var up=E.sine(seg(t,tUcc-.1,tUcc+.3))*(1-seg(t,tLai,tLai+.6));if(up>0){g.save();g.globalAlpha=.42*up;var q2=g.createLinearGradient(0,-1300,0,960);q2.addColorStop(0,'rgba(255,248,210,0)');q2.addColorStop(.35,'rgba(255,246,200,.9)');q2.addColorStop(1,'rgba(255,232,150,.9)');g.fillStyle=q2;g.beginPath();g.moveTo(CC-60,960);g.lineTo(CC+60,960);g.lineTo(CC+330,-1300);g.lineTo(CC-330,-1300);g.fill();g.restore()}
  var y=key([[tUcc-.1,930],[tAni-.1,650,'o'],[tVol+1.0,-860,'io'],[tLai+.5,-1500,'i'],[tLai+1,-2600]],t),k=key([[tUcc-.1,.2],[tAni-.1,.95],[tVol+1,1.25],[tLai+1,1.2]],t);
  /* pavone e anatra lasciano il muro e la seguono */[[1628,728,250,60],[1138,738,-250,190]].forEach(function(q,i){var w=E.io(seg(t,tUcc-.05+i*.08,tVol+.75+i*.08)),dy=y-(-860),xx=lerp(q[0],CC+q[2],w)+Math.sin(t*3+i)*14*w,yy=lerp(q[1]-90*E.sine(seg(t,tUcc,tAni)),-860+q[3],w)+Math.min(0,t>tVol+1?dy:0);if(i===0)anatra(xx,yy,lerp(.62,.86,w),{f:t*13,vola:1,r:-.4*w});else pavone(xx,yy,lerp(.66,.62,w),{ruota:1-w,r:-.25*w})});
  colomba(CC+Math.sin(t*2.6)*26,y,k,{f:t*11,r:-.5,glo:.95})}
 /* l'airone, il nastro, la M */
 if(t>tLai-.25&&t<T11+.8){var u1=key([[tLai-.2,0],[tNas+.1,.13,'sine'],[tNel+.05,.20,'sine'],[tM-.12,1,'sine']],t),m=E.io(seg(t,tFor-.05,tFor+.62)),s=lerp(.86,.17,m)*(1+.10*Math.sin(seg(t,tM-.05,tM+.35)*PI)),cx=lerp(CC-64,CC-322,m),cy=lerp(-800,-862,m);
  if(u1>.002||t>tLai+.3){var pre=E.o(seg(t,tLai-.2,tLai+.55));if(u1<.35){/* il nastro che entra con lui */var x0=cx+MP[0][0]*s,y0=cy+MP[0][1]*s,a=[];for(var i=0;i<14;i++)a.push(lerp(x0-560,x0,i/13)-(1-pre)*700,y0+Math.sin(i*.7-t*6)*26*(1-i/14)-20*(1-i/13));g.save();g.globalAlpha=1-seg(u1,.14,.32);linea(a,BO,78*s);linea(a,VI,54*s);linea(a,'rgba(255,255,255,.28)',12*s);g.restore()}
   var h=nastroM(cx,cy,s,0,Math.max(.004,u1),t,{calmo:m>.5,c:m>.6?RO:VI,w:lerp(1,2.1,m),a:1-seg(t,tFor+.52,tFor+.66)});var vi=1-seg(t,tFor,tFor+.35),fuori=E.i(seg(t,tM+.35,tFor+.3));if(vi>0)airone(h[0]+34-(1-pre)*760+fuori*700,h[1]-26-fuori*260,.80,{f:t*(u1<1?11:8),r:clamp(h[2]*.30,-.42,.42)*(1-fuori)})}}
 /* la famiglia e la targa con il nome */
 if(t>tFor-.3){var a=E.back(seg(t,tFor+.05,tFor+.55));con(CC,-862,{k:Math.max(.001,a),r:Math.sin(t*1.8)*.008},function(){});
  if(a>0){con(CC,-862,{k:a},function(){[-1,1].forEach(function(d){forma(poli([d*405,-20,d*486,-86,d*486,86,d*405,20]),'#d9c8a4',13,0)});forma(rr(-420,-112,840,224,4),'#efe3c8',16);g.strokeStyle='#b89a6e';g.lineWidth=7;g.strokeRect(-398,-90,796,180);for(var i=1;i<6;i++){var x=-322+i*129,fermo=t>tNom+.05+i*.13,s=fermo?'?':'ABCDEILNORSTV'[Math.floor(t*13+i*5)%13];pieno(rr(x-48,58,96,8),'rgba(120,80,50,.5)');con(x,fermo?0:Math.sin(t*20+i)*4,{k:fermo?1+.3*Math.exp(-(t-tNom-.05-i*.13)*8):1},function(){scritta(s,0,46,'132px Abr',fermo?RO:'rgba(90,60,50,.45)')})}pieno(rr(-322-48,58,96,8),'rgba(120,80,50,.5)')});var s2=C.alza(t,tFor+.5,.3);if(s2>0)con(CC-322,-862,{k:s2*(1+.05*Math.sin(t*5))},function(){scritta('M',0,46,'138px Abr',RO)})}
  var b=E.o(seg(t,tFor+.05,tFor+.75)),no=t>tMa2+.1,sh=no?Math.abs(Math.sin((t-tMa2)*7))*10*(1-seg(t,tMa2,tMa2+1)):0;[[B.pa,-290,530,0],[B.ma,20,510,0],[B.fi,300,380,1]].forEach(function(q,i){at(no?q[0].g:q[0].n,CC+q[1]+(1-b)*(i?900:-900),q[2],{mir:q[3]===1,passo:b<1?t*10:0,b1:no?-2.55+Math.sin(t*3+i)*.08:1.9+Math.sin(t*2+i)*.06,b2:no?-.6+Math.sin(t*3+i)*.08:-1.0+Math.sin(t*2.4+i)*.14},4-sh)})}}
/* ---- 8. il 1966 ---- */
function scavo(t){if(t<T11-.05)return;var g0=t<tPal,yb=key([[T11,70],[t66,110],[tSca,150,'sine'],[tPal-.02,392,'sine'],[tPal+.08,430,'i']],t),ch=seg(t,tCre-.2,tCre+.15);
 if(t<tCre+.35){/* la buca */var p=P('M520 -30 L548 '+yb*.7+' L560 '+yb+' L872 '+yb+' L886 '+yb*.66+' L910 -30 Z');g.save();g.globalAlpha=1-ch;g.strokeStyle='rgba(16,5,10,.6)';g.lineWidth=34;g.lineJoin='round';g.stroke(p);var q=g.createLinearGradient(0,0,0,430);q.addColorStop(0,'#7fc0d6');q.addColorStop(.10,'#7a4a33');q.addColorStop(1,'#5a3228');g.fillStyle=q;g.fill(p);pieno(rr(500,-420,430,432),'rgba(0,0,0,0)');
  if(t>tPal)pieno(poli([640,yb-14,800,yb-14,782,470,660,470]),'#ffeeb0');g.restore();
  /* luce nella stanza */}
 if(t<tCre+.4){var L_=[];if(t>tPal-.02){var u=E.o(seg(t,tPal-.02,tPal+.35)),bp=P('M650 330 L790 330 L'+lerp(790,1080,u)+' '+lerp(330,1010,u)+' L'+lerp(650,520,u)+' '+lerp(330,1010,u)+' Z');L_=[{p:bp,x:0,y0:330,y1:1010,a:.95*u},{x:770,y:690,r:330*u,a:.95}]}buio(.93*(1-seg(t,tCre-.1,tCre+.4)),L_);
  /* gli scavatori */[[620,0,0],[812,1,1]].forEach(function(z,i){var c=t>tPal+.02,h=Math.sin(t*7.4+i*2.6);at(c?B.op[i].o:B.op[i].n,z[0],330,{mir:z[2]===1,b1:c?-2.4+Math.sin(t*14)*.15:-.5+h*.5,b2:c?-.6+Math.sin(t*14+1)*.15:-.2+h*.55,l:180,r:c?0:h*.05,mano:c?null:function(gg,m1,m2){AT.piccone(gg,[(m1[0]+m2[0])/2,(m1[1]+m2[1])/2],-.35+h*.5)}},yb-2)});
  if(g0&&t>T11+.4)for(var i=0;i<12;i++){var v=(t*1.9+i/12)%1;con(716+(i%2?1:-1)*(40+h1(i)*230)*v,yb-20-Math.sin(v*PI)*(120+h1(i*3)*230),{r:v*7,a:1-v},function(){pieno(poli([-15,-11,13,-13,17,11,-11,15]),['#8a5638','#c9a468','#6f4434'][i%3])})}
  if(t>tPal-.03){polv(720,470,seg(t,tPal-.03,tPal+.9),12,1);for(i=0;i<12;i++){v=seg(t,tPal,tPal+.55+h1(i)*.35);if(v<1)con(640+h1(i*3)*170,430+v*v*520,{r:v*8*(i%2?1:-1)},function(){forma(poli([-22,-15,17,-19,23,13,-13,19]),i%2?'#b98a5a':'#f0e6d0',5,0)})}}
  /* il cartello */con(1260,-14,{},function(){linea([-150,0,-150,-240],BO,26);linea([150,0,150,-240],BO,26);linea([-150,0,-150,-240],'#8a5a31',14);linea([150,0,150,-240],'#8a5a31',14);forma(rr(-230,-430,460,250,4),'#fbf1da',14);scritta('QUI SORGERÀ',0,-368,'52px Abr',INK);scritta('UNA PALAZZINA',0,-310,'56px Abr',RO);scritta('via Ravizza',0,-240,'italic 54px Fel',INK)});
  [[1700,1],[1960,0]].forEach(function(q){con(q[0],-10,{},function(){forma(P('M-150 0 Q-60 -120 20 -104 Q90 -120 150 0 Z'),'#a5683c',11)})})}
 /* salva! */if(t>tLei-.2&&t<T13+.7){var b=1-.98*seg(t,tSo3-.1,tSo3+.35);buio(.75*b*seg(t,tCre,tCre+.4),[]);var a=E.o(seg(t,tSal-.08,tSal+.3));if(a>0){for(i=0;i<3;i++){v=((t-tSal)*.9+i/3)%1;if(t>tSal){g.save();g.globalAlpha=(1-v)*.8;g.strokeStyle='#ffe08a';g.lineWidth=20*(1-v)+4;g.translate(CC,670);g.scale(1+v*.24,1+v*.34);g.translate(-CC,-670);g.stroke(CH);g.restore()}}[[735,640],[1150,560],[1570,640]].forEach(function(q,i){ippo(q[0],q[1]+Math.sin(t*6+i)*22,.72*a,{f:t*8+i,c:['#3f8f8a','#c2573a','#4f7ab0'][i],c2:['#2c6f6e','#97402a','#3a5c8a'][i],mir:i===2,r:Math.sin(t*5+i)*.12})});coriandoli(tSal+.02,CC,520,46,[RO,GI,'#5fb0d8','#fff'],{v:760,d:1.6,s:6})}}
 if(t>tLei+.2&&t<T13+.7){targa(t,E.back(seg(t,tStr-.12,tStr+.22))*(1-seg(t,tSal-.3,tSal-.1)),1.08);if(t>tStr+.2)autoS(t,300)}}
/* ---- 9. i giorni speciali ---- */
function visite(t){if(t<T13-.05)return;var ap=E.o(seg(t,tOgg+.05,tOgg+.45));if(V.x1>-500){porta(t,ap,function(t){var u=seg(t,tOgg-.05,tOgg+.35);return u<.5?{s:'CHIUSO',c:RO,sy:1-u*2+.001}:{s:'APERTO',c:VE,sy:u*2-1}});
  var w=t-T13;[[B.gu.r,-190,0],[B.ki.n,-370,1],[B.do.n,-520,2],[B.no.r,-690,3]].forEach(function(q,i){var x=q[1]-190+w*78;at(q[0],x,i===1?270:338,{passo:t*7+i,b1:i===0?-1.9+Math.sin(t*4)*.1:1.8,b2:i===0?.4:-.3+Math.sin(t*4+i)*.1,mano:i===0?function(G,m1){con(m1[0],m1[1],{r:.08*Math.sin(t*6)},function(){linea([0,30,0,-190],BO,24);linea([0,30,0,-190],'#8a5a31',12);forma(poli([4,-190,150,-150+Math.sin(t*8)*10,4,-104]),RO,10)})}:i===2?function(G,m1,m2){torcia(m2,-.1,420,.35)}:null},FG+14)})}}
/* ================= scritte ================= */
function sopra(t){
 if(t<tAir-.06){C.lettere('UN AIRONE',540,500,176,[RO,BL,RO,'#b5361f'],{max:900,t:t,balla:1});C.strip('in fondo al garage?',540,612,92,{r:-.014,bg:GI,a:1})}
 et('1800 anni!',t18-.14,tSce-.25,{z:160,y:446,bg:RO,c:CR});
 et('giù per la rampa',tRam-.16,tFon-.05,{z:112,y:446,bg:GI});et('una porticina di ferro',tPor-.10,tDiL-.10,{z:92,y:446});et('e di là?',tDiL-.02,tSot-.08,{z:140,y:446,bg:RO,c:CR});
 et('una stanza dipinta!',tSta,tA1-.24,{z:104,y:446,bg:GI});
 et('un airone',tA1-.10,tPav-.16,{z:130,y:446,bg:GI});et('un pavone',tPav-.06,tCol-.22,{z:130,y:446,bg:'#2f7f78',c:CR});et('una colomba',tCol-.10,tAna-.12,{z:124,y:446});et("un'anatra",tAna-.02,t3-.36,{z:130,y:446,bg:'#2f7a4a',c:CR});et('3 cavalli marini!',t3-.08,tChe-.16,{z:114,y:446,bg:RO,c:CR});
 et('che ci fanno qui?',tChe-.04,tInv-.12,{z:116,y:446});
 et('È una tomba!',tTo2-.22,tQui-.10,{z:142,y:446,bg:INK,c:CR});et('qui le ceneri…',tQui,tFam-.22,{z:116,y:446});et('…di una famiglia',tFam-.16,tPer-.10,{z:112,y:446,bg:GI});
 et('per alcuni studiosi…',tPer,tUcc-.16,{z:92,y:446});et("sono l'anima",tUcc+.1,tVol-.12,{z:122,y:446,bg:GI});et('che vola via!',tVol-.04,tLai+.05,{z:124,y:446,bg:GI});
 et('ha un nastro…',tLai+.30,tNel+.10,{z:112,y:420});et('una M!',tM-.10,tFor-.10,{z:156,y:440,bg:RO,c:CR});
 et("è l'iniziale?",tIni-.1,tMa2-.05,{z:104,y:792,bg:GI});et('il nome non si sa',tNom-.10,T11-.05,{z:98,y:792,bg:RO,c:CR});
 et('1966',t66-.16,tSca-.10,{z:210,y:470,bg:RO,c:CR});et('scavano…',tSca-.04,tPal-.14,{z:124,y:446});et('e la trovano!',tPal+.02,tInt-.10,{z:112,y:424,bg:GI});
 et('crescono i palazzi',tCre-.18,tLei-.10,{z:104,y:446});et('lei è sotto la strada',tLei,tSal-.42,{z:92,y:400,bg:INK,c:CR});et('SALVA!',tSal-.06,T13+.16,{z:190,y:446,bg:VE,c:CR});
 et('solo in giorni speciali',tSol-.10,T14-.02,{z:86,y:446,bg:GI});
 if(t<DUR-.34&&t>T14){C.strip('E nel tuo garage,',540,424,102,{a:seg(t,tENe-.02,tENe+.22),r:-.014});C.strip("che cosa c'è?",540,546,118,{a:seg(t,tCos-.30,tCos-.05),r:.010,bg:GI});C.strip('Scrivilo nei commenti',540,664,74,{a:seg(t,tFin+.30,tFin+.55),bg:INK,c:CR,r:-.008})}}
/* ================= preparazione ================= */
function prepara(){g=C.K.g;tempo(0);S.terra(5);var ps=C.persona;B.nuv=C.nuvola();B.fia=AT.fiamma();B.au1=AT.auto('#e2503a');B.au2=AT.auto('#f3e2b8');B.au3=AT.auto('#3a8a9a');B.bu=C.mk(680,360);
 B.muR=spr(1300,680,function(x){parete(x,1)});B.muO=spr(1300,680,function(x){parete(x,0)});
 B.pal=[['#e8b070','#a85a40',4,5,1180],['#d98f72','#8a4a34',4,5,1100],['#d8cfa4','#5a7a6a',4,5,1240],['#e6c68a','#9a5a4a',4,6,1300]].map(function(q){return C.palazzo({w:640,h:q[4],c:q[0],tetto:q[1],n:q[2],piani:q[3],piatto:1,luce:function(i,j){return (i*3+j*5)%7===0}})});
 var urlo=function(x){x.fillStyle='#5a1420';x.beginPath();x.ellipse(221,252,22,24,0,0,TAU);x.fill();x.fillStyle='#e0707a';x.beginPath();x.ellipse(221,265,13,8,0,0,TAU);x.fill()};
 function v(o,e,f){return ps(Object.assign({s:.70},o,e||{},f?{extra:f}:{}))}
 function tre(o){return{n:v(o),o:v(o,{},urlo),r:v(o,{occhi:'gioia',bocca:'ride'}),g:v(o,{bocca:'giu'})}}
 B.do=tre({tipo:'giacca',c1:'#3a6aa8',c2:'#3a3448',c3:'#fdf6e6',crav:0,hair:'lunghi',cap:'#4a2a1c',pelle:1});B.ki=tre({tipo:'canotta',c1:'#e2653a',c2:'#3a5a8a',hair:'ricci',cap:'#2a1a12',pelle:2});B.no=tre({tipo:'giacca',c1:'#8a6a4a',c2:'#4a5a6a',c3:'#fdf6e6',crav:0,hat:'coppola',hair:'corti',cap:'#d9d2c6',pelle:0});B.gu=tre({tipo:'gonna',c1:'#2f7a5a',c2:GI,hair:'frangia',cap:'#1c1218',pelle:3});
 B.pa=tre({tipo:'tunica',c1:'#fbf3e0',c2:'#a8322a',c3:'#a8322a',hair:'corti',cap:'#3a241c',barba:'#4a3024',pelle:1});B.ma=tre({tipo:'veste',c1:'#d9a04a',c2:'#8a2f6e',c3:'#8a2f6e',hair:'velo',cap:'#e8d8b0',pelle:0});B.fi=tre({tipo:'tunica',c1:'#e8e0cc',c2:'#3f8f8a',c3:'#3f8f8a',hair:'ricci',cap:'#5a3420',pelle:1});
 B.op=[{tipo:'canotta',c1:'#f3ead4',c2:'#4a5a7a',hat:'coppola',hatc:'#6a5a4a',hatc2:'#4a3e34',hair:'corti',cap:'#2a1a12',pelle:2},{tipo:'giacca',c1:'#5a7a9a',c2:'#4a3a34',c3:'#e6d8b8',crav:0,hat:'coppola',hatc:'#8a6a4a',hatc2:'#5f4834',hair:'corti',cap:'#5a3a24',barba:0,pelle:1}].map(tre)}
/* ================= la scena ================= */
var EP=[['oggi',0],['roma',T7],['66',T11]];
function tutto(e,t){mondo(e==='66'&&t>T13?'oggi':e,t);if(e==='oggi'){gancio(t);rampa(t);stanzaOggi(t);if(V.y0<40&&t>tDiL&&t<tA1){targa(t,E.back(seg(t,tSot-.05,tSot+.4)),2.0,900);autoS(t,0)}}else if(e==='roma')romani(t);else{scavo(t);visite(t)}}
function scena(t){TT=t;tempo(t);g=C.K.g;g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);var i=0,k;for(k=0;k<EP.length;k++)if(t>=EP[k][1])i=k;var u=i?seg(t,EP[i][1],EP[i][1]+.62):1;
 var e=EP[i][0]==='66'&&t>T13+.1?'66':EP[i][0];
 S.vista(CAM,t,function(){if(u<1)tutto(EP[i-1][0],t);else tutto(e,t)});
 if(u<1){var r=E.io(u)*1300;g.save();g.fillStyle='rgba(28,10,30,.35)';g.fill(cerchio(548,790,r+34));g.fillStyle=BO;g.fill(cerchio(540,780,r+18));g.clip(cerchio(540,780,r));g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);S.vista(CAM,t,function(){tutto(e,t)});g.restore()}
 sopra(t);S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:tInv-.02,prima:1,parla:tPag+.48-tInv,max:21});
})();
