(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,S=SOTTO,TAU=Math.PI*2,PI=Math.PI,g,B={},TT=0;
var {tempo,CR,INK,GI,BO,RO,VE,BL,cerchio,rr,poli,forma,pieno,linea,scritta,con,et,lett,coriandoli,schermo,domanda,occhiali}=AT;var {uccelli,ruota,portico,lampione}=PZ;
var DUR=62.1,tArr=A('arrivato'),tSqu=A('squalo'),tBic=A('bicicletta'),tPal=A('palombo'),tSq2=A('squalo',1),tVer=A('vero'),tLun=A('lungo'),tMet=A('metro'),tSel=A('sella'),tLad=A('ladro'),tCiu=A('ciuffo'),tBio=A('biondo'),tRub=A('rubato'),tMer=A('mercati'),tDue=A('due'),tMrl=A('merluzzi'),tPed=A('pedala'),tQua=A('quarto'),tMar=A('maranella'),tMa1=A('ma',1),tMal=A('male'),tPuz=A('puzza'),tAmm=A('ammoniaca'),tEad=A('adesso'),tVen=A('venderlo'),tMa2=A('ma',3),tPag=A('pagina'),tUn=A("po'"),tSan=A('sangue'),tCol=A('colore'),tBel=A('bello'),tDu2=A('due',1),tLim=A('limoni'),tPu2=A('puzza',1),tSpa=A('sparisce'),tRag=A('ragazzo'),tTav=A('tavolino'),tMez=A("mezz'ora"),tTut=A('tutto'),tVnd=A('venduto'),tSem=A('sembra'),tCro=A('cronaca'),tInv=A('invece'),tRac=A('racconto'),tIl=A('«il'),tPie=A('pier'),tEsc=A('esce'),tGio=A('giornale'),t50=A('1950'),tPas=A('pasolini',1),tRom=A('roma'),tMes=A('mesi'),tLav=A('lavoro'),tSol=A('soldi'),tMa3=A('maranella',1),tAnc=A('ancora'),tOgg=A('oggi'),tPia=A('piazza'),tTu=A('tu,'),tCos=A('cosa'),tCom=A('comprare');
var P2=tPal-.62,P3=tSel-.42,P4=tRub-.42,P5=tPed-.34,P6=tMa1-.30,P7=tUn-.42,P7b=tDu2-.26,P8=tRag-.42,P9=tSem-.36,P10=tEsc-.36,P10b=tPas-.34,P11=tMa3-.62,P12=tTu-.36,SEG=tMa2;
function cam(t,a,b,z0,z1,cx,cy,f){var p=clamp((t-a)/(b-a)),u=.45*E.sine(p)+.55*E.io(clamp((p-.32)/.36));schermo(lerp(z0,z1>z0?z1+.04:z1,u)+.012+Math.sin(t*1.9)*.006,cx,cy,function(){g.save();g.translate(Math.sin(t*1.1)*9,Math.sin(t*1.5+1)*5);f();g.restore()})}
function ombra(x,y,w,h){pieno(cerchio(x,y,w,h||w*.14),'rgba(30,12,28,.30)')}
function h(i,s){var v=Math.sin(i*127.1+(s||0)*311.7)*43758.5453;return v-Math.floor(v)}
var PAGINA=[10,1340,1070,1340,1192,1872,-112,1872];
function suolo(c,f){pieno(poli(PAGINA),c);g.save();g.clip(poli(PAGINA));if(f)f();g.restore()}
/* selciato che scorre: d = metri fatti */
function strada(c,c2,d){suolo(c,function(){for(var r=0;r<9;r++){var y=1352+r*60,k=1+r*.09;for(var i=-1;i<16;i++){var X=((i*92*k-(d||0)*k)%(16*92*k)+16*92*k)%(16*92*k)-120+(r%2)*46;pieno(rr(X,y,80*k,46,9),(i+r)%3?c2:'rgba(255,240,215,.16)')}}})}
var Q=[];function etq(){var a=arguments;Q.push(function(){et.apply(null,a)})}
function via(d,y,k,se,n){n=n||7;for(var i=0;i<n;i++){var T=n*330*k,X=((i*330*k-d)%T+T)%T-300*k;C.put(B.pal[(i+(se||0))%5],X+165*k,y,{k:k})}}
/* ---------- lo squalo (palombo) di profilo, guarda a destra, origine al centro del corpo, lungo circa 830 ---------- */
function squalo(x,y,k,o){o=o||{};var c=o.c||'#7f93a6',c2=o.c2||'#eef0ea',c3=o.c3||'#64788c',w=(o.coda===undefined?Math.sin(TT*7)*.16:o.coda);
 con(x,y,{k:k,sx:o.mir?-1:1,sy:o.sy,r:o.r||0},function(){
  con(-262,2,{r:w},function(){forma(P('M26 -26 C-30 -22 -76 -54 -150 -148 C-160 -84 -124 -30 -92 -2 C-116 24 -120 56 -110 90 C-72 46 -30 24 26 24 Z'),c3,13)});
  forma(P('M96 -78 C80 -138 44 -178 -4 -194 C10 -146 -4 -104 -44 -62 Z'),c3,13);forma(P('M-134 -46 C-142 -86 -164 -110 -198 -118 C-190 -84 -196 -56 -216 -30 Z'),c3,11);
  con(150,44,{r:Math.sin(TT*3.3)*.08+(o.pinna||0)},function(){forma(P('M44 -10 C30 46 -14 96 -78 118 C-66 66 -58 30 -40 -8 Z'),c3,12)});
  forma(P('M412 -8 C370 -62 262 -96 122 -94 C-40 -92 -170 -48 -276 -24 L-276 22 C-160 44 -20 72 118 66 C240 60 344 42 398 14 C410 8 416 0 412 -8 Z'),c,14);
  pieno(P('M400 12 C344 42 240 60 118 66 C-20 72 -160 44 -276 22 L-276 10 C-150 22 0 36 130 28 C240 24 340 16 402 4 Z'),c2);
  pieno(P('M360 -46 C290 -78 200 -86 122 -84 C-20 -82 -130 -50 -230 -28 C-120 -54 0 -66 120 -66 C220 -66 300 -56 360 -46 Z'),'rgba(255,255,255,.28)');
  for(var i=0;i<5;i++){g.strokeStyle='rgba(30,40,60,.55)';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(206+i*15,-26);g.quadraticCurveTo(198+i*15,0,206+i*15,22);g.stroke()}
  var ap=o.bocca||0;if(ap>.02)forma(P('M390 14 C356 30 322 36 300 34 C318 '+(40+ap*52)+' 356 '+(40+ap*50)+' 390 14 Z'),'#7a2a32',5,0);else{g.strokeStyle='#3a2a3a';g.lineWidth=6;g.beginPath();g.moveTo(386,16);g.quadraticCurveTo(340,38,300,26);g.stroke()}
  if(o.morto){linea([312,-40,336,-16],INK,8);linea([336,-40,312,-16],INK,8)}else{pieno(cerchio(326,-28,19,17),'#fff');pieno(cerchio(330+(o.guarda||0),-27,10,12),INK);pieno(cerchio(334,-32,4),'#fff');linea([302,-54,346,-50],'rgba(30,40,60,.6)',7)}
  if(o.macchie){g.save();g.globalAlpha*=o.macchie;[[60,-30,38,20],[-90,-14,30,15],[210,-46,22,12],[-20,14,26,12],[-190,-6,20,10],[150,16,30,12]].forEach(function(q){pieno(cerchio(q[0],q[1],q[2],q[3]),'rgba(110,140,50,.75)')});g.restore()}
  if(o.sopra)o.sopra()})}
function merluzzo(x,y,k,o){o=o||{};con(x,y,{k:k,r:o.r||0,sx:o.mir?-1:1},function(){var c=o.c||'#c9a86a';con(-104,0,{r:Math.sin(TT*9+x)*.25},function(){forma(P('M10 -10 L-56 -44 L-42 0 L-56 44 L10 10 Z'),'#a88848',9)});forma(P('M-30 -44 L10 -78 L52 -42 Z'),'#a88848',8,0);forma(P('M130 4 C92 -46 -30 -60 -112 -8 L-112 10 C-30 56 92 48 130 4 Z'),c,10);pieno(P('M126 10 C92 48 -30 56 -112 10 C-30 26 60 26 126 10 Z'),'#f3e6c4');pieno(cerchio(88,-10,11),'#fff');pieno(cerchio(90,-9,6),INK);g.strokeStyle='rgba(80,50,30,.5)';g.lineWidth=5;g.beginPath();g.arc(48,0,28,-1,1);g.stroke()})}
function limone(x,y,k,r,met){con(x,y,{k:k,r:r||0},function(){if(met){forma(P('M-70 0 A70 62 0 0 0 70 0 Z'),'#f3cf2e',10);pieno(cerchio(0,0,70,20),'#fff6c8');pieno(cerchio(0,0,56,14),'#f6e06a');for(var i=0;i<6;i++){var a=i*PI/3;linea([0,0,Math.cos(a)*54,Math.sin(a)*13],'#fff6c8',4)}}else{forma(P('M-92 0 C-84 -14 -72 -20 -62 -40 C-34 -74 34 -74 62 -40 C72 -20 84 -14 96 0 C84 14 72 20 62 40 C34 74 -34 74 -62 40 C-72 20 -84 14 -92 0 Z'),'#f3cf2e',11);pieno(cerchio(-14,-28,34,13,-.3),'rgba(255,255,255,.45)')}})}
/* puzza che sale */
function puzza(x,y,w,a,n){if(a<=0)return;g.save();g.globalAlpha*=a;for(var i=0;i<n;i++){var X=x-w/2+i*w/(n-1),u=(TT*.55+i*.37)%1,Y=y-u*210;g.globalAlpha=a*Math.sin(u*PI);g.strokeStyle='#8fae3a';g.lineWidth=17;g.lineCap='round';g.beginPath();for(var j=0;j<=9;j++)g.lineTo(X+Math.sin(j*.9+TT*4+i)*20,Y-j*17);g.stroke();g.strokeStyle='#c9dc6a';g.lineWidth=7;g.stroke()}g.restore()}
function mosche(x,y,rx,ry,n,a){for(var i=0;i<n;i++){var q=TT*(2.4+h(i)*1.6)+i*2.1,X=x+Math.cos(q)*rx*(.6+h(i,2)*.5)+Math.sin(q*3.1)*24,Y=y+Math.sin(q*1.7)*ry;con(X,Y,{a:a,k:1.15},function(){var b=Math.sin(TT*40+i)*.35;pieno(cerchio(-9,-10,5,14,-.7+b),'rgba(196,222,236,.85)');pieno(cerchio(9,-10,5,14,.7-b),'rgba(196,222,236,.85)');pieno(cerchio(0,2,7,11),'#2a2630');pieno(cerchio(0,-9,6),'#6a2a2a')})}}
/* orologio: arco giallo dei minuti passati */
function orologio(x,y,k,mi,o){o=o||{};con(x,y,{k:k,r:Math.sin(TT*5)*.03},function(){forma(cerchio(0,0,120),'#fbf1da',18);pieno(cerchio(0,0,112),'#2f4a5a');pieno(cerchio(0,0,98),'#fff8ea');var a=-PI/2+mi/60*TAU;if(mi>0){g.beginPath();g.moveTo(0,0);g.arc(0,0,90,-PI/2,a);g.closePath();g.fillStyle=o.c||GI;g.fill()}for(var i=0;i<12;i++){var q=i*PI/6;linea([Math.cos(q)*78,Math.sin(q)*78,Math.cos(q)*90,Math.sin(q)*90],INK,i%3?4:9)}linea([0,0,Math.cos(a)*74,Math.sin(a)*74],INK,9);linea([0,0,Math.cos(-PI/2+mi/720*TAU-.9)*46,Math.sin(-PI/2+mi/720*TAU-.9)*46],INK,12);pieno(cerchio(0,0,11),RO)})}
/* busto di un burattino tagliato ai fianchi: origine ai fianchi, k = scala dello sprite */
function busto(Sp,x,y,k,r,o){o=o||{};con(x,y,{k:k,r:r,sx:o.mir?-1:1},function(){var m=Sp.m,s=Sp.s,T=o.taglio||566;if(o.dietro)o.dietro();g.drawImage(Sp.c,0,0,(440+2*m)*s,(T+m)*s,-220-m,-T-m,440+2*m,T+m);if(o.sopra)o.sopra()})}
/* il ciuffo biondo: vivo, si muove con il vento. Coordinate dello sprite */
function ciuffo(v,k){con(0,-500,{k:k||1,r:Math.sin(TT*6)*.05+(v||0)},function(){forma(P('M-104 40 C-132 -44 -70 -104 10 -104 C60 -128 150 -112 178 -52 C150 -70 120 -66 104 -50 C140 -40 150 -8 138 26 C120 -4 96 -12 70 -6 C30 -30 -50 -20 -104 40 Z'),'#f0b93a',13);g.strokeStyle='#c98a1e';g.lineWidth=8;g.lineCap='round';[[-70,0,-20,-70,70,-72],[-40,-12,20,-50,110,-34],[0,-24,50,-90,140,-78]].forEach(function(q){g.beginPath();g.moveTo(q[0],q[1]);g.quadraticCurveTo(q[2],q[3],q[4],q[5]);g.stroke()})})}
function ciuffoA(x,y,hh,rot,v,ks){con(x,y,{r:rot||0},function(){con(0,-314*hh/900,{k:hh/900},function(){ciuffo(v,ks)})})}
/* bicicletta con il ladro e lo squalo legato dietro; guarda a destra; origine a terra, sotto la sella. f = fase dei pedali */
function bici(x,y,k,f,o){o=o||{};con(x,y,{k:k,r:o.r||0},function(){var c='#c8402f',mz=[-10,-122],i;if(o.om!==0)ombra(0,4,360,26);
 function gamba(ph,col,sc){var px=mz[0]+Math.cos(f+ph)*52,py=mz[1]+Math.sin(f+ph)*52,hx=-66,hy=-392,dx=px-hx,dy=py-hy,d=Math.min(318,Math.hypot(dx,dy)),l=162,a=Math.atan2(dy,dx)-Math.acos(clamp(d/(2*l),-1,1)),kx=hx+Math.cos(a)*l,ky=hy+Math.sin(a)*l;linea([mz[0],mz[1],px,py],'#5a5560',12);linea([hx,hy,kx,ky,px,py-14],BO,56);linea([hx,hy,kx,ky,px,py-14],col,42);forma(P('M'+(px-30)+' '+(py-20)+' L'+(px+22)+' '+(py-22)+' C'+(px+50)+' '+(py-16)+' '+(px+54)+' '+(py+4)+' '+(px+52)+' '+(py+8)+' L'+(px-30)+' '+(py+8)+' Z'),sc,8,0)}
 gamba(PI,'#4a4a68','#3b241a');
 [-190,196].forEach(function(X){con(X,-114,{},function(){g.strokeStyle=BO;g.lineWidth=34;g.stroke(cerchio(0,0,104));g.strokeStyle='#2a2630';g.lineWidth=19;g.stroke(cerchio(0,0,104));for(i=0;i<6;i++){var q=f+i*PI/6;linea([Math.cos(q)*98,Math.sin(q)*98,-Math.cos(q)*98,-Math.sin(q)*98],'rgba(120,115,130,.75)',4)}pieno(cerchio(0,0,14),'#8a8590')})});
 function telaio(cc,w){linea([-190,-114,mz[0],mz[1],138,-316,-80,-306,-190,-114],cc,w);linea([mz[0],mz[1],-92,-356],cc,w);linea([196,-114,150,-260,126,-372],cc,w)}telaio(BO,30);telaio(c,17);
 linea([126,-372,196,-392,214,-366],BO,26);linea([126,-372,196,-392,214,-366],'#5a5560',13);forma(rr(-142,-384,104,28,14),'#3b241a',9);forma(cerchio(176,-330,24),'#ffe9a0',8,0);pieno(cerchio(mz[0],mz[1],22),'#8a8590');
 linea([-190,-114,-250,-262],BO,22);linea([-190,-114,-250,-262],'#5a5560',10);forma(rr(-330,-276,250,18,4),'#8a5a31',8,0);
 if(o.carico)o.carico();
 var ang=.16+Math.sin(f*2)*.02+(o.piega||0);
 if(o.chi!==0){var kk=.62;con(-66,-392,{r:ang},function(){busto(o.sp||B.lad,0,20,kk,0,{sopra:function(){ciuffo(o.vento===undefined?-.10:o.vento)}})});
  var sx=-66+Math.cos(ang)*46+Math.sin(ang)*120,sy=-392+Math.sin(ang)*46-Math.cos(ang)*120;var dx=196-sx,dy=-398-sy;if(o.b1!==undefined){var s2=-66-Math.cos(ang)*52+Math.sin(ang)*120,sy2=-392-Math.sin(ang)*52-Math.cos(ang)*120;C.braccio(s2,sy2,o.b1,120,'#fbf1da','#efc39b',{corta:1,w:19})}C.braccio(sx,sy,Math.atan2(dy,dx),Math.hypot(dx,dy)-10,'#fbf1da','#efc39b',{corta:1,w:19,curva:.12})}
 gamba(0,'#5a5a80','#4a2a1c');if(o.sopra)o.sopra()})}
/* il carico: squalo piu' due merluzzi, legati con lo spago */
function carico(o){o=o||{};return function(){merluzzo(-236,-250,.86,{r:.05});merluzzo(-300,-214,.86,{r:-.05,c:'#d9b878'});squalo(-318,-362,.80,{mir:1,c:o.c,c3:o.c3,macchie:o.macchie,morto:o.morto,bocca:o.bocca,guarda:o.guarda,coda:Math.sin(TT*9)*.2,r:Math.sin(TT*8)*.025});[-380,-190].forEach(function(X){linea([X,-440,X+10,-262],BO,15);linea([X,-440,X+10,-262],'#a8713c',8)})}}
function scatta(u){return u<0?0:Math.sin(u*22)*Math.exp(-u*5)}
/* ---------- 1: arriva lo squalo in bicicletta ---------- */
function s1(t){var X=key([[0,690],[tArr+.2,790,'sine'],[tSqu+.25,750],[tBic+.3,790,'sine'],[P2+.1,1010,'sine']],t),bo=t>tSqu-.05?clamp((t-tSqu+.05)*7)*(1-seg(t,tBic,tBic+.3))+Math.abs(Math.sin(t*9))*.25:.25+Math.abs(Math.sin(t*8))*.2;
 cam(t,0,P2,1.0,1.05,560,1080,function(){C.raggi('#f2a65a','#f6b56c',760,700,t*0.060,18);pieno(cerchio(860,640,96),'#ffe9b0');via(t*80+100,1012,.62,1,8);via(t*160+40,1335,1.02,3);
  uccelli(5,900-t*110,560,t,'#5a2a2a')});
 strada('#8a6a62','rgba(40,20,30,.18)',t*280);
 /* chi scappa */[[170,1850,440,0,B.g[0]],[920,1856,450,1,B.g[1]],[540,1880,400,2,B.g[2]]].forEach(function(q,i){var sa=clamp((t-.25-i*.14)*4),j=Math.abs(Math.sin(t*9+i*1.2))*54*sa;ombra(q[0],q[1]+4,96);C.attore(q[4],q[0]+(i===0?-1:i===1?1:0)*sa*26,q[1]-j,q[2],{r:Math.sin(t*10+i)*.05*sa,b1:lerp(1.9,-2.3,sa)+Math.sin(t*13+i)*.2,b2:lerp(1.2,-.85,sa)+Math.sin(t*13+i+1)*.2,l:180})});
 schermo(1.0+Math.sin(t*1.9)*.006,540,1080,function(){for(var i=0;i<6;i++){var u=(t*1.7+i/6)%1;g.save();g.globalAlpha=(1-u)*.6;pieno(cerchio(X-250-u*190,1440-u*50-(i%3)*14,14+u*40),'#fff0d8');g.restore()}
  var sa=Math.sin(PI*seg(t,.95,1.6)),sb=Math.sin(PI*seg(t,tSqu-.05,tSqu+.5));ombra(X-40,1474,330-sa*60,22);bici(X,1470-Math.abs(Math.sin(t*8.5))*9-sa*92-sb*56,1.06,t*8.4,{om:0,r:Math.sin(t*8.5)*.018-.02-.13*Math.sin(PI*2*seg(t,.95,1.6))*.8+sb*.05,carico:carico({bocca:bo,guarda:Math.sin(t*5)*6})})});
 Q.push(function(){if(t>P2+.05)return;var q=1-seg(t,P2-.12,P2+.05);C.strip('Uno squalo',540,424,152,{a:q,r:-.018+Math.sin(t*2)*.004,bg:CR});C.strip('in bicicletta?!',540,584,112,{a:seg(t,.12,.4)*q,bg:RO,c:CR,r:.012})})}
/* ---------- 2: il palombo e' uno squalo, un metro ---------- */
function s2(t){if(t<P2)return;var u=(t-P2),sal=seg(t,tSq2-.40,tVer+.35),me=E.io(seg(t,tLun-.05,tMet+.05)),fuori=t>tVer+.35;
 cam(t,P2,P3,1.03,1.08,540,980,function(){C.raggi('#8fd0dc','#a3dae3',540,760,t*0.050,18);C.put(B.nuv,240+u*50,640,{k:.7});C.put(B.nuv,900-u*40,740,{k:.55});
  [[930,'#5fa8bd',34,190],[1010,'#4693ad',30,150],[1100,'#327c98',26,130]].forEach(function(q,i){C.striscia(-400,1500,q[0]+Math.sin(t*2+i)*9,900,q[1],C.festone(q[3],q[2],t*(60+i*50)),{om:.14});
   if(i===0&&t<tSq2-.42){var fx=lerp(-120,640,seg(t,P2-.2,tSq2-.3));con(fx,944+Math.sin(t*6)*8,{k:1.15},function(){forma(P('M80 40 C66 -60 20 -120 -50 -142 C-26 -80 -44 -20 -96 40 Z'),'#64788c',13)})}
   if(i===1&&sal>0&&!fuori){var a=lerp(PI*1.02,PI*2.02,sal);squalo(540-Math.cos(a)*-390,1120+Math.sin(a)*430,.82,{r:lerp(-1.0,1.0,sal),bocca:.7,coda:Math.sin(t*16)*.3})}});
  if(sal>0&&sal<1)for(var i=0;i<22;i++){var v=300+h(i)*430,a2=-PI/2+(h(i,2)-.5)*1.5,q=(t-tSq2+.35);if(q>0&&q<1.1)pieno(cerchio(200+Math.cos(a2)*v*q,1060+Math.sin(a2)*v*q+780*q*q,7+h(i,3)*13),i%3?'#e4f6fa':'#8fd0dc')}});
 /* disteso sul marmo, con il metro */
 suolo('#2f6f88',function(){for(var i=0;i<14;i++){var y=1370+i*38,x=((t*60*(1+i%3)+i*170)%1500)-200;linea([x,y,x+110,y-8,x+220,y],'rgba(255,255,255,.28)',7)}});
 var k=C.alza(t,tVer+.28,.36);if(k>0){con(540,1100,{sy:1,k:k},function(){forma(rr(-500,-40,1000,96,10),'#f4f0e6',14);for(var i=0;i<9;i++)linea([-470+i*118,-20,-420+i*118,40],'rgba(120,110,130,.20)',5);for(i=0;i<20;i++)forma(cerchio(-470+i*50,58+(i%2)*10,26,22),i%3?'#dff2f8':'#ffffff',6,0);squalo(-18,-96,1.12,{bocca:.12+Math.abs(Math.sin(t*4))*.2,guarda:Math.sin(t*3)*6})})}
 if(me>0){var x0=66,x1=66+me*944;forma(rr(x0,1290,x1-x0,70,4),GI,10);for(var i=0;i<=20;i++){var X=x0+i*47.2;if(X<x1-4)linea([X,1290,X,1290+(i%5?24:44)],INK,i%5?4:7)}forma(rr(x1-14,1276,28,100,5),'#c8402f',7,0)}
 etq('il palombo',tPal-.15,P3+.05,{z:140,y:440,bg:CR});etq('è uno squalo vero!',tSq2-.05,tLun-.05,{z:92,y:592,bg:RO,c:CR,r:.012});etq('lungo circa 1 metro',tLun-.02,P3+.05,{z:92,y:592,bg:GI,r:.012})}
/* ---------- 3: il ladro con il ciuffo ---------- */
function s3(t){if(t<P3)return;var oc=t>tLad-.05;cam(t,P3,P4,1.0,1.10,540,860,function(){C.raggi(oc?'#5a4a7a':'#d9785a',oc?'#66558a':'#e08a6a',540,760,t*0.080,18);via(t*200,1335,1.15,2);if(oc){g.save();g.globalAlpha=.55;pieno(poli([330,300,750,300,1080,1500,0,1500]),'#ffe9a0');g.restore()}});
 strada('#7a5a5a','rgba(40,20,30,.18)',t*340);
 var su=Math.abs(Math.sin(t*8))*12,v=t>tCiu-.1?Math.sin((t-tCiu)*12)*.22*Math.exp(-(t-tCiu)*.9):0;
 con(540+Math.sin(t*2.2)*20,1560-su,{},function(){/* manubrio davanti */busto(t>tLad+.1&&t<tCiu?B.lad3:B.lad2,0,0,1.38,Math.sin(t*3)*.04,{sopra:function(){ciuffo(-.06+v,1.02+(t>tCiu-.1?.16*E.back(clamp((t-tCiu+.1)*4)):0))}});
  C.braccio(-112,-318,2.18,130,'#fbf1da','#efc39b',{corta:1,w:36,curva:.12});C.braccio(112,-318,.96,130,'#fbf1da','#efc39b',{corta:1,w:36,curva:-.12});linea([-250,-170,-120,-206,120,-206,250,-170],BO,50);linea([-250,-170,-120,-206,120,-206,250,-170],'#5a5560',28);linea([0,-206,0,200],BO,56);linea([0,-206,0,200],'#c8402f',34);forma(cerchio(0,-150,62),'#ffe9a0',12);[-250,250].forEach(function(X){linea([X-20,-164,X+20,-172],'#3b241a',46)});
  [-196,196].forEach(function(X){pieno(cerchio(X,-196,44),BO);pieno(cerchio(X,-196,36),'#efc39b')});linea([0,40,0,420],BO,96);linea([0,40,0,420],'#2a2630',70)});
 etq('un ladro…',tLad-.12,tCiu-.1,{z:150,y:440,bg:INK,c:CR});etq('…col ciuffo biondo',tCiu-.08,P4+.05,{z:104,y:440,bg:GI})}
/* ---------- 4: rubato ai Mercati Generali ---------- */
function cassa(x,y,k,n){con(x,y,{k:k},function(){forma(rr(-120,-84,240,88,5),'#b07a42',10);linea([-112,-56,112,-56],'rgba(60,24,14,.35)',5);linea([-112,-28,112,-28],'rgba(60,24,14,.35)',5);for(var i=0;i<(n||3);i++)merluzzo(-66+i*62,-96-(i%2)*12,.52,{r:-.3+i*.24,c:['#c9a86a','#9fb0b8','#d9785a'][i%3]})})}
function s4(t){if(t<P4)return;var u=t-P4,X=lerp(250,860,E.sine(seg(t,P4-.2,P5+.25)));
 cam(t,P4,P5,1.05,1.0,540,1060,function(){C.raggi('#7fb0c0','#8cbccb',540,760,t*0.050,18);C.put(B.nuv,820-u*50,620,{k:.6});
  portico(540,1335,1.72,6,{t:'#a8482f'});con(540,700,{r:-.004},function(){forma(rr(-430,-62,860,124,6),'#fbf1da',14);scritta('MERCATI GENERALI',0,30,'88px Abr','#8a2f2a')});
  for(var i=0;i<5;i++)C.put(B.lamp,130+i*205,1040+Math.sin(t*3+i)*6,{k:1})});
 suolo('#b9a48c',function(){for(var i=0;i<26;i++)pieno(cerchio(h(i)*1200-60,1370+h(i,2)*480,60*h(i,3)+20,10),'rgba(90,150,180,.28)')});
 [[130,1420,1.0],[930,1410,1.05],[330,1390,.8],[740,1392,.8]].forEach(function(q,i){cassa(q[0],q[1],q[2],3)});
 /* il guardiano corre dietro */var gx=X-520;ombra(gx,1764,130);C.attore(B.gua,gx,1760,900,{passo:t*12,r:.09,b1:-2.5+Math.sin(t*14)*.3,b2:-.35+Math.sin(t*12)*.2,l:190});
 /* il ladro con lo squalo sotto il braccio */var sl=Math.abs(Math.sin(t*13))*30,rl=.07+Math.sin(t*13)*.03;ombra(X,1874,170);C.attore(B.ladC,X,1870-sl,1040,{r:rl});ciuffoA(X,1870-sl,1040,rl,-.14);
 con(X,1870-sl,{r:rl},function(){squalo(30,-400,1.0,{r:-.07+Math.sin(t*13)*.04,bocca:.3+Math.abs(Math.sin(t*7))*.4,coda:Math.sin(t*14)*.3});C.braccio(-88,-640,1.30,210,'#fbf1da','#efc39b',{corta:1,w:28,curva:.18});C.braccio(90,-640,1.42,220,'#fbf1da','#efc39b',{corta:1,w:28,curva:-.18})});
 /* i merluzzi volano */if(t>tDue-.1)[0,1].forEach(function(i){var q=clamp((t-tDue+.1-i*.22)/1.1),mx=lerp(1010-i*900,X+230-i*330,q),my=lerp(1370,1590+i*50,q)-Math.sin(q*PI)*70;merluzzo(mx,my,1.15,{r:q*TAU*1.1+(i?.4:0),c:i?'#9fb0b8':'#c9a86a'})});
 etq('rubato!',tRub-.08,tMrl-.35,{z:150,y:440,bg:RO,c:CR});etq('+ 2 merluzzi',tMrl-.30,P5+.05,{z:124,y:440,bg:GI,r:.012})}
/* ---------- 5: di corsa alla Maranella ---------- */
function s5(t){if(t<P5)return;var d=(t-P5),fre=E.io(seg(t,tMar-.15,P6)),D=d*560-fre*220,mi=15*E.io(seg(t,tPed+.3,tQua+.75));
 cam(t,P5,P6,1.06,1.0,540,1080,function(){C.raggi('#f3c65a','#f7d272',540,740,t*0.070,18);C.put(B.nuv,1100-d*150,650,{k:.6});C.put(B.nuv,1700-d*190,720,{k:.7});via(D*.42+300,1070,.6,0,8);via(D+100,1335,1.06,2)});
 strada('#8a6a62','rgba(40,20,30,.18)',D*1.6);
 var cx=lerp(1500,0,E.o(seg(t,tMar-.55,tMar+.35)));if(cx<1490){bancarella(200+cx,1345,.95,'#2f7a45',{merce:frutta('#e8432f','#f3b73b')});bancarella(900+cx,1345,.95,'#c8402f',{merce:frutta('#7aa845','#f3cf2e')})}
 schermo(1,540,1080,function(){for(var i=0;i<9;i++){var y=1090+h(i)*420,u=(t*2.4+h(i,2))%1;g.save();g.globalAlpha=.55*(1-fre);linea([lerp(1200,-300,u),y,lerp(1200,-300,u)+190,y],'#fff6e0',9);g.restore()}
  bici(700+Math.sin(t*2)*24,1570-Math.abs(Math.sin(t*10))*10,1.0,t*13-fre*5,{r:Math.sin(t*10)*.022-.03+fre*.05,piega:.05,vento:-.2,sp:B.ladG,carico:carico({bocca:.3+Math.abs(Math.sin(t*9))*.3})})});
 Q.push(function(){if(t<P5+.1||t>P6)return;var k=C.alza(t,P5+.12,.35)*(1-seg(t,P6-.14,P6));if(k>0)orologio(212,520,1.1*k,mi)});etq("un quarto d'ora",tQua-.12,P6+.05,{x:690,z:84,y:480,bg:CR});etq('alla Maranella!',tMar-.12,P6+.05,{x:690,z:84,y:600,bg:RO,c:CR,r:.014})}
/* ---------- 6 e 7: e' andato a male. E adesso? (resta anche durante l'invito) ---------- */
function bancarella(x,y,k,c,o){o=o||{};con(x,y,{k:k,sy:o.sy},function(){[-190,190].forEach(function(X){linea([X,0,X,-420],BO,28);linea([X,0,X,-420],'#8a5a31',15)});forma(rr(-220,-170,440,150,4),'#b07a42',12);for(var i=0;i<4;i++)linea([-212,-136+i*34,212,-136+i*34],'rgba(60,24,14,.3)',5);if(o.merce)o.merce();for(i=0;i<8;i++){var p=P('M'+(-240+i*60)+' -470 L'+(-180+i*60)+' -470 L'+(-172+i*60)+' -384 A34 34 0 0 1 '+(-240+i*60)+' -384 Z');forma(p,i%2?'#fff6e0':c,7,0)}})}
function frutta(c,c2){return function(){for(var r=0;r<3;r++)for(var i=0;i<8-r;i++)forma(cerchio(-178+i*50+r*25,-190-r*36,26),(i+r)%2?c:c2,5,0)}}
function s6(t){if(t<P6)return;var ve=E.io(seg(t,tMal-.45,tMal+.25)),do_=t>tEad-.35,cx=lerp(1.0,1.10,E.io(seg(t,tEad-.4,tEad+.3)));
 schermo(cx*(1+Math.sin(t*1.9)*.007),540,1160,function(){g.save();g.translate(Math.sin(t*1.25)*16,Math.sin(t*1.7+1)*7);
  C.raggi(do_?'#6a5a8a':'#a9bf6a',do_?'#77669a':'#b5c97a',540,860,t*(do_?0.080:0.040),18);via(120+Math.sin(t*.4)*30,1335,.92,1);bancarella(120,1345,.95,'#2f7a45',{merce:frutta('#e8432f','#f3b73b')});bancarella(960,1345,.95,'#c8402f',{merce:frutta('#7aa845','#f3cf2e')});g.restore();
 suolo('#8a6a62',function(){});g.save();g.clip(poli(PAGINA));for(var r=0;r<9;r++)for(var i=0;i<14;i++)pieno(rr(-120+i*96+(r%2)*46,1352+r*60,82,46,9),(i+r)%3?'rgba(40,20,30,.18)':'rgba(255,240,215,.16)');g.restore();
 /* chi si tappa il naso */[[165,1700,560,0,B.n[0]],[915,1716,570,1,B.n[1]]].forEach(function(q,i){var a=E.o(seg(t,tPuz-.1+i*.12,tPuz+.4+i*.12));ombra(q[0],q[1]+4,110);C.attore(q[4],q[0]+(i?1:-1)*a*12,q[1],q[2],{r:(i?1:-1)*a*.10+Math.sin(t*3+i)*.02,b1:i?lerp(1.9,1.7,a):lerp(1.9,1.7,a),b2:lerp(1.3,-2.02,a),l:lerp(180,158,a)})});
 /* il ladro dietro la cassetta: annusa, poi ci pensa su */var tr=t>tPuz&&t<tPuz+1?Math.sin(t*40)*4:0,rl=Math.sin(t*(do_?1.7:3))*.035;C.attore(ve>.4?B.ladT:B.lad,540+tr,1570,790,{r:rl,b1:do_?lerp(1.9,-1.98,E.o(seg(t,tEad-.3,tEad+.1))):1.9,b2:do_?1.15:ve>.4?-2.02:1.3,l:do_?190:165});ciuffoA(540+tr,1570,790,rl,ve>.4?.10+scatta(t-tMal)*.2:-.05);if(do_){var kq=C.alza(t,tEad-.1,.4);[[250,840,.9],[840,800,1.1],[930,1010,.6]].forEach(function(q,i){domanda(kq*q[2],q[0],q[1]+Math.sin(t*3+i*2)*16,Math.sin(t*2.4+i)*.16)})}
 /* cassetta e squalo */forma(rr(190,1500,700,150,6),'#b07a42',14);for(i=0;i<3;i++)linea([204,1536+i*40,876,1536+i*40],'rgba(60,24,14,.32)',6);
 var col=function(a,b){return 'rgb('+a.map(function(v,i){return Math.round(lerp(v,b[i],ve))}).join()+')'};
 ombra(540,1840,190);
 squalo(530,1424+ve*14,1.02,{c:col([127,147,166],[148,164,92]),c2:col([238,240,234],[226,226,170]),c3:col([100,120,140],[116,132,66]),macchie:ve,morto:ve>.5,coda:lerp(Math.sin(t*7)*.16,.5,ve),r:ve*.03,bocca:ve*.45});
 puzza(540,1330,640,ve,7);mosche(540,1330,380,70,8,ve);
 });
 etq('andato a male!',tMal-.30,tEad-.4,{z:112,y:440,bg:VE,c:CR});etq('puzza di ammoniaca',tPuz-.08,tEad-.4,{z:88,y:580,bg:CR,r:.012});etq('e adesso?',tEad-.15,tMa2,{z:140,y:440,bg:GI});
 }
/* ---------- 8: il colore ---------- */
function mano(x,y,k,r,f){con(x,y,{k:k,r:r},function(){C.braccio(0,0,0,420,'#fbf1da','#efc39b',{corta:1,w:46});if(f)con(440,0,{},f)})}
function pennello(){linea([-10,0,120,0],BO,38);linea([-10,0,120,0],'#8a5a31',22);forma(rr(110,-24,44,48,4),'#c9ccd2',7,0);forma(P('M154 -26 L226 -14 C246 0 236 10 226 14 L154 26 Z'),'#c22a2a',8,0)}
function s7(t){if(t<P7)return;var u=E.io(seg(t,tSan-.15,tBel-.05)),px=lerp(-410,400,u);cam(t,P7,P7b,1.0,1.08,540,1040,function(){C.raggi('#e58a6a','#ea9a7c',540,1000,t*0.090,20);
  forma(rr(-60,1190,1200,150,4),'#f4f0e6',14);for(var i=0;i<10;i++)linea([-30+i*120,1214,20+i*120,1320],'rgba(120,110,130,.18)',6);
  /* sotto: verde; sopra: colorato fino al pennello */function pesce(o){squalo(520,1060,1.16,o)}
  pesce({c:'#94a45c',c2:'#e2e2aa',c3:'#748442',macchie:1,morto:1,coda:.35});
  g.save();g.beginPath();g.rect(-200,600,720+px*1.16+20,900);g.clip();pesce({c:'#8fa3b8',c2:'#f7d9d2',c3:'#6a7f96',coda:.35,sopra:function(){g.save();g.globalAlpha*=.42;pieno(P('M400 12 C344 42 240 60 118 66 C-20 72 -160 44 -276 22 L-276 -4 C-150 8 0 20 130 14 C240 10 340 2 402 -4 Z'),'#e2525a');g.restore()}});g.restore();puzza(540,960,700,1-u*.5,7);mosche(560,900,380,80,6,1);
  var bx=520+px*1.16,by=1050+Math.sin(t*22)*56;con(bx,by,{r:-.95},function(){con(-226,0,{},pennello)});var hx=bx-120,hy=by+168;mano(hx+261,hy+358,1.0,-2.2);
  con(150,1330,{k:C.alza(t,tUn-.2,.35)},function(){forma(rr(-70,-130,140,134,8),'#c9ccd2',10);pieno(cerchio(0,-128,66,16),'#c22a2a');linea([-70,-124,-60,-190,60,-190,70,-124],'#8a8590',7)});
  if(t>tBel-.1)for(i=0;i<7;i++){var q=(t-tBel+.1-i*.05);if(q>0){var X=180+i*120,Y=960+Math.sin(i*2.4)*130;con(X,Y,{k:Math.sin(clamp(q*1.7)*PI)*1.3,r:q*2},function(){pieno(poli([0,-46,10,-10,46,0,10,10,0,46,-10,10,-46,0,-10,-10]),'#fff6c8')})}}});
 suolo('#d9785a',function(){for(var i=0;i<30;i++)pieno(cerchio(h(i)*1200-60,1370+h(i,2)*480,12+20*h(i,3),6+8*h(i,3)),'rgba(255,235,215,.35)')});
 con(300,1640,{r:-.05},function(){cassa(0,0,1.35,3)});con(800,1700,{r:.04},function(){cassa(0,0,1.45,3)});
 etq("1. un po' di sangue",tUn-.15,tCol-.12,{z:100,y:440,bg:CR});etq('…e torna bello!',tCol-.08,P7b+.05,{z:112,y:440,bg:RO,c:CR,r:.012})}
/* ---------- 9: i limoni ---------- */
function s7b(t){if(t<P7b)return;var sp=E.io(seg(t,tLim+.05,tSpa+.1)),st=t>tLim?Math.abs(Math.sin((t-tLim)*9))*.22*(1-seg(t,tSpa+.2,tSpa+.5)):0;cam(t,P7b,P8,1.07,1.0,540,1040,function(){C.raggi('#7fc0a0','#90ccae',540,900,-t*0.090,20);
  forma(rr(-60,1190,1200,150,4),'#f4f0e6',14);for(var i=0;i<10;i++)linea([-30+i*120,1214,20+i*120,1320],'rgba(120,110,130,.18)',6);
  squalo(520,1070,1.16,{c:'#8fa3b8',c2:'#f7d9d2',c3:'#6a7f96',morto:sp<.6,coda:.15+Math.sin(t*5)*.05,guarda:Math.sin(t*4)*5});puzza(540,960,700,1-sp,7);mosche(560,900,380+sp*700,80+sp*400,6,1-seg(sp,.7,1));
  [[300,.0],[760,.18]].forEach(function(q,j){var a=E.back(seg(t,tDu2-.1+q[1],tDu2+.3+q[1])),Y=lerp(420,780,a)+Math.sin(t*4+j)*8;con(q[0],Y-20,{sx:1+st*.3,sy:1-st},function(){limone(0,0,1.9,(t>tLim?PI:0)+Math.sin(t*5+j)*.08,t>tLim)});
   if(t>tLim)for(var i=0;i<7;i++){var u=((t-tLim)*1.9+i/7)%1;if(t<tSpa+.4)con(q[0]-56+h(i,j+3)*112,Y+30+u*u*250,{k:1.3*(1-u*.3)},function(){forma(P('M0 -24 C14 -4 18 6 0 18 C-18 6 -14 -4 0 -24 Z'),'#f6e06a',5,0)})}});
  if(t>tSpa-.1)for(i=0;i<9;i++){var q=(t-tSpa+.1-i*.04);if(q>0){con(120+i*105,980+Math.sin(i*2.1)*140,{k:Math.sin(clamp(q*1.6)*PI)*1.4,r:q*2.2},function(){pieno(poli([0,-46,10,-10,46,0,10,10,0,46,-10,10,-46,0,-10,-10]),'#ffffff')})}}});
 suolo('#4f9a78',function(){for(var i=0;i<30;i++)pieno(cerchio(h(i)*1200-60,1370+h(i,2)*480,12+20*h(i,3),6+8*h(i,3)),'rgba(255,250,200,.35)')});
 [[180,1700,1.1],[520,1770,1.3],[880,1690,1.15],[700,1560,.9],[340,1540,.85]].forEach(function(q,i){ombra(q[0],q[1]+60*q[2],80*q[2]);limone(q[0]+Math.sin(t*2+i)*10,q[1]-Math.abs(Math.sin(t*3+i))*14,q[2],Math.sin(t*2+i)*.3+i)});
 etq('2. due limoni',tDu2-.12,tPu2-.14,{z:124,y:440,bg:GI});etq('via la puzza!',tPu2-.10,P8+.05,{z:124,y:440,bg:CR,r:.012})}
/* ---------- 10: il tavolino, tutto venduto ---------- */
function s8(t){if(t<P8)return;var mi=30*E.io(seg(t,tMez-.3,tVnd-.1)),ta=E.o(seg(t,tTav-.55,tTav+.05)),q=1-E.io(seg(t,tMez-.1,tVnd-.05)),n=Math.round(q*7);
 cam(t,P8,P9,1.0,1.07,540,1080,function(){C.raggi('#f2a65a','#f6b56c',540,820,t*0.060,18);via(60+t*14,1335,1.0,4);bancarella(120,1345,.95,'#2f7a45',{merce:frutta('#e8432f','#f3b73b')});bancarella(968,1345,.95,'#24365e',{merce:frutta('#7aa845','#f3cf2e')})});
 strada('#8a6a62','rgba(40,20,30,.18)',0);
 /* il ladro dietro al tavolino */ombra(540,1560,150);C.attore(t>tVnd-.1?B.ladR:B.ladF,540,1560,760,{sy:C.alza(t,P8+.05,.4),r:Math.sin(t*4)*.03,b1:-2.3+Math.sin(t*8)*.25,b2:t>tMez?-.9+Math.sin(t*9)*.3:1.2,l:190});if(t>P8+.35)ciuffoA(540,1560,760,Math.sin(t*4)*.03,-.05);
 /* ragazzo con il tavolino */var rx=lerp(1500,935,ta);var tx=lerp(1240,540,ta);
 ombra(rx,1770,110);C.attore(B.rag,rx,1766,600,{passo:t<tTav+.1?t*12:undefined,b1:t<tTav+.4?-2.9:1.9,b2:t<tTav+.4?-.3:-.8+Math.sin(t*8)*.2,l:170});
 con(tx,1660,{r:(1-ta)*.12+Math.sin(t*12)*.03*(1-ta)},function(){[-300,300].forEach(function(X){linea([X,-200,X*1.05,40],BO,40);linea([X,-200,X*1.05,40],'#7a4a2a',25)});forma(rr(-370,-230,740,54,6),'#a8693a',14);linea([-350,-204,350,-204],'rgba(255,230,190,.35)',6);
  if(ta>.96||t>tTav){var k=C.alza(t,tTav+.02,.34);if(k>0){if(q>.96)squalo(0,-306,.84*k,{c:'#8fa3b8',c2:'#f7d9d2',c3:'#6a7f96',coda:Math.sin(t*5)*.12});else for(var i=0;i<n;i++)con(-262+i*88,-262,{r:Math.sin(i*2)*.08},function(){forma(rr(-36,-66,72,72,20),'#8fa3b8',8);pieno(rr(-27,-57,54,54,14),'#f7e3dc');pieno(cerchio(0,-30,9),'#d9785a')})}}});
 /* clienti */[[170,1880,520,B.cl[0]],[430,1896,480,B.cl[1]],[700,1896,490,B.cl[2]]].forEach(function(c,i){var a=C.alza(t,tMez-.35+i*.13,.4);if(a>0){ombra(c[0],c[1],110);C.attore(c[3],c[0],c[1],c[2],{sy:a,passo:t*8+i*1.4,b1:-2.2+Math.sin(t*10+i)*.3,b2:-.95+Math.sin(t*11+i)*.3,l:180})}});
 if(t>tMez-.1&&t<tVnd+.2)for(var i=0;i<7;i++){var u=((t-tMez)*1.1+i/7)%1;con(lerp(540,[150,420,740][i%3],u),1400+u*180-Math.sin(u*PI)*170,{r:u*5,k:.9},function(){forma(cerchio(0,0,24),GI,6,0);scritta('L',0,10,'28px Abr','#8a5a1a')})}
 Q.push(function(){if(t<tMez-.4||t>P9)return;var k=C.alza(t,tMez-.35,.35)*(1-seg(t,P9-.14,P9));if(k>0)orologio(240,520,1.18*k,mi)});etq("mezz'ora…",tMez-.12,tTut-.1,{x:690,z:108,y:480,bg:CR});
 Q.push(function(){var a=seg(t,tTut-.05,tTut+.18)*(1-seg(t,P9-.14,P9+.02));if(a>0)con(690,540,{k:lerp(2.1,1,E.o(a)),a:a*1.6,r:-.10},function(){forma(rr(-290,-124,580,248,14),RO,14);g.strokeStyle=CR;g.lineWidth=6;g.strokeRect(-268,-102,536,204);scritta('TUTTO',0,-12,'92px Abr',CR);scritta('VENDUTO!',0,80,'92px Abr',CR)})});
 if(t<tTav+.1)etq('un tavolino in prestito',tRag+.3,tMez-.42,{z:82,y:440,bg:GI})}
/* ---------- 11: sembra cronaca... e' un racconto ---------- */
function foglioGiornale(x,y,k,r,o){o=o||{};con(x,y,{k:k,r:r,sx:o.sx},function(){forma(rr(-330,-430,660,860,4),'#f3ead2',14);scritta(o.te||'ULTIME NOTIZIE',0,-340,'66px Abr',INK);linea([-300,-312,300,-312],INK,5);linea([-300,-300,300,-300],INK,2);var R=o.righe||[];R.forEach(function(s,i){scritta(s,0,-206+i*96,(o.z||88)+'px Abr',i%2?RO:INK)});var y0=-206+R.length*96-50;if(o.foto!==0){pieno(rr(-300,y0,350,250),'#c9bfa6');g.save();g.beginPath();g.rect(-300,y0,350,250);g.clip();con(0,0,{},function(){squalo(-120,y0+130,.38,{c:'#6a6a72',c2:'#d9d4c6',c3:'#54545c'})});g.restore()}for(var j=0;j<10;j++){pieno(rr(70,y0+j*28,230,10),'rgba(50,40,50,.38)');if(j<7)pieno(rr(-300,y0+274+j*28,600*(j===6?.5:1),10),'rgba(50,40,50,.38)')}})}
function s9(t){if(t<P9)return;var gi=E.o(seg(t,P9+.02,tCro+.1)),via_=E.i(seg(t,tInv-.1,tInv+.35));cam(t,P9,P10,1.0,1.05,540,900,function(){var r=t>tInv;C.raggi(r?'#c8402f':'#8a94a8',r?'#d25240':'#98a2b4',540,860,t*(r?0.050:0.150),20);for(var i=0;i<14;i++){var u=((t*.35+h(i))%1);con(h(i,2)*1080,420+u*900,{r:Math.sin(t*2+i)*.8,a:Math.min(1,(1-u)*3)},function(){forma(rr(-40,-54,80,108,3),r?'#fff6dc':'#e4dcc6',5);for(var l=0;l<5;l++)linea([-26,-34+l*17,24,-34+l*17],'rgba(80,60,60,.35)',4)})}});
 suolo('#7a4a3a',function(){for(var i=0;i<9;i++)linea([-140,1372+i*56,1240,1372+i*56],'rgba(40,14,20,.28)',5)});[[150,1620,-.3,'#fff6dc'],[420,1740,.16,'#efe2c2'],[720,1600,-.1,'#fff6dc'],[950,1740,.28,'#efe2c2']].forEach(function(q,i){con(q[0]+Math.sin(t*1.3+i)*14,q[1],{r:q[2]+Math.sin(t*1.6+i)*.05,k:1.5},function(){forma(rr(-80,-100,160,200,4),q[3],7);for(var l=0;l<8;l++)linea([-58,-74+l*21,(l===7?-6:58),-74+l*21],'rgba(80,60,60,.38)',6)})});con(560,1800,{r:-.35+Math.sin(t*3)*.05},function(){linea([-190,0,150,0],BO,38);linea([-190,0,150,0],GI,24);forma(poli([150,-14,200,0,150,14]),'#f0d0a0',5,0);pieno(poli([184,-6,202,0,184,6]),INK)});
 if(via_<1)foglioGiornale(540,lerp(1000,2300,via_),lerp(.2,1.0,gi),lerp(-7.5,-.05,gi)+via_*.9,{righe:['RUBATO','UNO SQUALO!'],z:96});
 C.copertina(t,tRac+.05,{y:770,titolo:'Il palombo',sz:104,ty:146,autore:'Pier Paolo Pasolini',ta:tPie-.15,anno:'racconto, 1950',c1:'#2f6f88',disegno:function(gg,W,H,t){C.raggi('#f3c65a','#f6d07a',0,40,t*0.060,18,-W/2,-H/2,W,H);pieno(cerchio(150,-60,74),'#fff3c8');g.save();g.translate(0,0);C.striscia(-W/2-40,W/2+60,196,400,'#8a5a4a',function(){return 0},{om:.1});bici(70,196,.60,t*7,{r:Math.sin(t*7)*.02,om:0,carico:carico({})});g.restore()}});
 etq('sembra cronaca…',tSem-.05,tInv-.05,{z:104,y:420,bg:CR});etq('…è un racconto!',tInv+.05,tRac+.32,{z:108,y:420,bg:GI,r:.012})}
/* ---------- 12: 1950 ---------- */
function s10(t){if(t<P10)return;var u=t-P10;cam(t,P10,P10b,1.05,1.0,540,1080,function(){C.raggi('#d9b27a','#e0bd8a',540,780,t*0.060,18);via(t*60,1335,1.06,3);C.put(B.nuv,300+u*40,640,{k:.6})});strada('#8a6a62','rgba(40,20,30,.18)',t*90);
 /* rotativa: i giornali scorrono */for(var i=0;i<7;i++){var X=((i*230+t*330)%1610)-260;con(X,1360+Math.sin(i+t*5)*8,{r:Math.sin(i*2+t*3)*.05,k:.34},function(){foglioGiornale(0,0,1,0,{righe:['IL','PALOMBO'],z:120,te:'RACCONTI'})})}
 ombra(540,1874,170);C.attore(B.str,540,1868,1040,{r:Math.sin(t*5)*.04,passo:t*5,b1:-2.3+Math.sin(t*9)*.25,b2:-.8+Math.sin(t*9+1)*.3,l:200,mano:function(gg,a,b){con(a[0]-6,a[1]-40,{k:.42,r:-.2+Math.sin(t*9)*.15},function(){foglioGiornale(0,0,1,0,{righe:['IL','PALOMBO'],z:120,te:'RACCONTI'})})}});
 [[150,1850,500,B.cl[0]],[930,1856,510,B.cl[2]]].forEach(function(c,i){ombra(c[0],c[1],100);C.attore(c[3],c[0],c[1],c[2],{sy:C.alza(t,P10+.15+i*.12,.4),passo:t*7+i,b1:1.9,b2:-.8+Math.sin(t*6+i)*.2,l:170,mir:i})});
 Q.push(function(){if(t<P10+.02||t>P10b+.02)return;var q=1-seg(t,P10b-.14,P10b);g.save();g.globalAlpha*=q;if(t>t50-.25)C.lettere('1950',540,560,250,[RO,INK],{t0:t50-.2,t:t,d:.09,max:820,balla:1});g.restore()});etq('esce su un giornale',tEsc-.05,t50-.28,{z:100,y:450,bg:CR})}
/* ---------- 13: Pasolini, a Roma da pochi mesi ---------- */
function s10b(t){if(t<P10b)return;var u=t-P10b,X=key([[P10b,230],[tMes,500,'sine'],[P11,560]],t),ta=E.back(seg(t,tSol-.15,tSol+.25)),fer=seg(t,tMes-.2,tMes+.2);
 cam(t,P10b,P11,1.0,1.08,540,1060,function(){C.raggi('#7f93b8','#8c9fc2',540,780,t*0.040,18);pieno(cerchio(840,640,86),'#fff0c8');C.put(B.nuv,260+u*40,660,{k:.7});via(X*.7+200,1080,.6,2,8);via(X*1.3,1335,1.02,0);con(900,1335,{k:1.2,sy:1},function(){});});
 strada('#6a6a80','rgba(30,20,50,.20)',X*2);lampione(930,1420,1.12,{luce:1});
 ombra(X,1874,180);C.attore(t>tLav-.2?B.ppT:B.pp,X,1868,1040,{passo:fer<1?t*7:undefined,r:Math.sin(t*2)*.02,b1:t>tLav-.1?lerp(1.5,2.6,E.o(seg(t,tLav-.1,tLav+.3))):1.62,b2:t>tLav-.1?lerp(1.5,.55,E.o(seg(t,tLav-.1,tLav+.3))):1.4+Math.sin(t*7)*.1,l:195,mano:function(gg,a,b){if(t<tLav-.1||a)con(-190,-50,{r:Math.sin(t*7)*.04},function(){forma(rr(-120,-150,220,160,14),'#8a5a31',12);linea([-50,-150,-50,-184,30,-184,30,-150],'#5a3420',14);linea([-120,-90,100,-90],'rgba(60,24,14,.35)',6);forma(rr(-28,-104,40,28,4),GI,5,0)});
  /* tasche vuote */if(ta>0)[-1,1].forEach(function(d){con(d*92,-330,{k:ta,r:d*-.5+Math.sin(t*5)*.06},function(){forma(P('M-30 -14 L30 -14 L40 66 C20 90 -20 90 -40 66 Z'),'#fff6e0',9)})})}});
 if(t>tSol)for(var i=0;i<2;i++){var q=t-tSol-i*.2;if(q>0)con(X+(i?170:-170),1500+q*150+Math.sin(q*7)*10,{r:Math.sin(q*6)*.8,a:1-q/1.6,k:1.1},function(){pieno(cerchio(-9,-6,14,7,-.5),'#e9dcc0');pieno(cerchio(9,-6,14,7,.5),'#e9dcc0');pieno(cerchio(0,4,5,14),'#6a5a4a')})}
 etq('Pasolini',tPas-.12,tRom-.05,{z:150,y:440,bg:CR});etq('a Roma da pochi mesi',tRom-.02,tLav-.42,{z:94,y:440,bg:GI,r:.010});etq('senza lavoro',tLav-.35,P11+.05,{z:112,y:430,bg:CR});etq('e senza soldi',tSol-.42,P11+.05,{z:112,y:572,bg:RO,c:CR,r:.012})}
/* ---------- 14: piazza della Marranella ---------- */
function targa(x,y,k,R,o){o=o||{};con(x,y,{k:k,r:o.r||0,sx:o.sx,sy:o.sy},function(){var z=o.z||62,W=o.w||440,Hh=56+R.length*(z*1.16);forma(rr(-W/2,-Hh/2,W,Hh,5),'#f4f0e6',14);pieno(P('M'+(-W/2)+' '+(-Hh/2)+' L'+W*.1+' '+(-Hh/2)+' L'+(-W*.22)+' '+Hh/2+' L'+(-W/2)+' '+Hh/2+' Z'),'rgba(255,255,255,.55)');g.strokeStyle='#a89f92';g.lineWidth=4;g.strokeRect(-W/2+15,-Hh/2+15,W-30,Hh-30);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(function(q){pieno(cerchio(q[0]*(W/2-28),q[1]*(Hh/2-28),7),'#7d8794')});R.forEach(function(s,i){var Y=-Hh/2+28+z*(.93+i*1.14);scritta(s,2,Y+3,z+'px Fel','rgba(255,255,255,.9)');scritta(s,0,Y,z+'px Fel','#2b1f24')})})}
function s11(t){if(t<P11)return;var u=t-P11,og=seg(t,tOgg-.25,tOgg+.15);cam(t,P11,P12,1.08,1.0,540,1040,function(){C.raggi('#8fd0dc','#9fd9e3',540,760,t*0.050,18);pieno(cerchio(200,650,70),'#fff3b8');C.put(B.nuv,760-u*40,620,{k:.7});[[60,1],[330,3],[610,0],[890,2],[1130,4]].forEach(function(q,i){C.put(B.pal[q[1]],q[0],1335,{k:1.16,sy:C.alza(t,P11+.02+i*.06,.4)})});});
 strada('#5a5a68','rgba(20,16,36,.18)',0);for(var i=0;i<6;i++)pieno(poli([120+i*150,1470,210+i*150,1470,196+i*160,1590,90+i*160,1590]),'rgba(255,250,235,.75)');
 [[B.a[0],1500,470,1],[B.a[1],1440,-380,-1],[B.a[2],1720,520,1]].forEach(function(q,i){var X=q[3]>0?((t-P11)*q[2]+i*350)%1700-300:1300+((t-P11)*q[2]);if(og>0||i<9)C.put(q[0],X,q[1]+(i===2?90:0),{k:i===2?1.7:1.15,mir:q[3]<0})});
 var k=C.alza(t,tOgg-.05,.4);if(k>0){con(540,1010,{k:k},function(){linea([-330,0,-330,520],BO,40);linea([330,0,330,520],BO,40);linea([-330,0,-330,520],'#7d8794',24);linea([330,0,330,520],'#7d8794',24);targa(0,-60,1.0,['PIAZZA','DELLA MARRANELLA'],{w:910,z:70,r:Math.sin(t*2.6)*.01})})}
 [[210,1868,560,B.cl[1]],[870,1868,570,B.m]].forEach(function(c,i){ombra(c[0],c[1],110);C.attore(c[3],c[0]+(i?-1:1)*u*30,c[1],c[2],{passo:t*7+i,b1:1.9+Math.sin(t*7)*.2,b2:1.2-Math.sin(t*7)*.2,l:170})});
 etq("la Maranella c'è ancora",tMa3-.15,tOgg-.1,{z:88,y:440,bg:CR});etq('eccola!',tOgg-.02,P12+.05,{z:140,y:440,bg:RO,c:CR,r:.012})}
/* ---------- 15: la domanda ---------- */
function s12(t){if(t<P12)return;var u=t-P12;cam(t,P12,DUR,1.05,1.0,540,1100,function(){C.raggi('#f2a65a','#f6b56c',540,860,t*0.070,18);via(40+u*12,1090,.62,1,8);bancarella(130,1345,1.05,'#2f7a45',{sy:C.alza(t,P12+.05,.4),merce:frutta('#e8432f','#f3b73b')});bancarella(960,1345,1.05,'#24365e',{sy:C.alza(t,P12+.15,.4),merce:frutta('#7aa845','#f3cf2e')});bancarella(545,1345,.98,'#c8402f',{sy:C.alza(t,P12+.25,.4),merce:function(){for(var i=0;i<4;i++)merluzzo(-120+i*82,-196,.62,{r:-.2+i*.1,c:['#c9a86a','#9fb0b8'][i%2]})}})});
 strada('#8a6a62','rgba(40,20,30,.18)',0);
 [[170,1600,520,B.cl[0]],[900,1610,530,B.cl[2]]].forEach(function(c,i){ombra(c[0],c[1],100);C.attore(c[3],c[0]+Math.sin(t*1.4+i)*20,c[1],c[2],{passo:t*5+i,mir:i,b1:1.9,b2:-.8+Math.sin(t*6+i)*.25,l:170})});
 bici(lerp(-420,1500,seg(t,P12+.35,DUR+1.2)),1862-Math.abs(Math.sin(t*8.5))*8,.76,t*8.4,{r:Math.sin(t*8.5)*.018,sp:B.ladG,b1:-2.2+Math.sin(t*9)*.3,carico:carico({bocca:.3})});
 Q.push(function(){C.strip('E tu, alla Marranella,',540,420,90,{a:seg(t,tTu-.3,tTu-.05),r:-.014});C.strip('che cosa ci andavi',540,536,98,{a:seg(t,tCos-.45,tCos-.2),r:.010,bg:GI});C.strip('a comprare?',540,654,112,{a:seg(t,tCom-.35,tCom-.1),r:-.008,bg:RO,c:CR});C.strip('Scrivilo nei commenti',540,764,60,{a:seg(t,tCom+.6,tCom+.85),bg:INK,c:CR,r:-.006})})}
function prepara(){g=C.K.g;tempo(0);var ps=C.persona;
 function righe(x){x.save();x.beginPath();x.moveTo(176,310);x.lineTo(190,310);x.quadraticCurveTo(221,352,252,310);x.lineTo(268,310);x.quadraticCurveTo(300,372,298,400);x.lineTo(300,560);x.lineTo(142,560);x.lineTo(144,400);x.quadraticCurveTo(142,372,176,310);x.clip();x.fillStyle='#2f5a7a';for(var i=0;i<8;i++)x.fillRect(130,356+i*34,190,15);x.restore()}
 var ld={tipo:'canotta',c1:'#fbf1da',c2:'#4a4a68',hair:'corti',cap:'#f0b93a',pelle:0,extra:righe,scarpe:'#4a2a1c'},q=function(o){var s=ps(Object.assign({},ld,o));s.corta=1;return s};
 B.lad=q({occhi:'aperti',bocca:'ride',s:.9});B.ladG=q({occhi:'gioia',bocca:'ride',s:.9});B.lad2=q({occhi:'aperti',s:1.5});B.lad3=q({occhi:'gioia',bocca:'ride',s:1.5});B.ladC=q({bocca:'o',s:.95});B.ladF=q({bocca:'ride',s:.9});B.ladR=q({occhi:'gioia',bocca:'ride',s:.9});B.ladT=q({sop:-1,bocca:'giu',s:.95});
 B.g=[{tipo:'giacca',c1:'#5a4a7a',c2:'#3a3440',c3:'#fbf1da',hair:'corti',cap:'#3a241c',pelle:1,bocca:'o'},{tipo:'gonna',c1:'#c8402f',c2:'#fbf1da',hair:'lunghi',cap:'#5a2f1c',pelle:0,bocca:'o'},{tipo:'canotta',c1:'#3f7f8a',c2:'#3a3440',hair:'ricci',cap:'#2a1a16',pelle:2,bocca:'o'}].map(function(o){o.s=.68;return ps(o)});
 B.n=[ps({tipo:'gonna',c1:'#8a3a5a',c2:GI,hair:'velo',cap:'#2f7a8a',pelle:0,bocca:'giu',sop:-1,occhi:'chiusi',s:.68}),ps({tipo:'giacca',c1:'#4f7f4c',c2:'#3a3440',c3:'#fbf1da',hat:'coppola',pelle:1,bocca:'giu',sop:-1,occhi:'chiusi',s:.68})];
 B.gua=ps({tipo:'giacca',c1:'#24365e',c2:'#24365e',c3:'#fbf1da',crav:INK,hat:'coppola',hatc:'#24365e',hatc2:'#141f3a',pelle:1,bocca:'o',sop:-1,s:.8,extra:AT.baffi('#3a241c')});
 B.rag=ps({tipo:'canotta',c1:'#f3b73b',c2:'#2f5a7a',hair:'ricci',cap:'#3a241c',pelle:1,bocca:'ride',occhi:'gioia',s:.75});B.rag.corta=1;
 B.cl=[ps({tipo:'gonna',c1:'#2f7a6a',c2:'#f3c65a',hair:'velo',cap:'#c8402f',pelle:0,bocca:'ride',occhi:'gioia',s:.75}),ps({tipo:'giacca',c1:'#7a4a3a',c2:'#3a3a4a',c3:'#fbf1da',hat:'feltro',pelle:1,bocca:'ride',s:.75}),ps({tipo:'gonna',c1:'#c8658a',c2:'#fbf1da',hair:'lunghi',cap:'#2a1a16',pelle:3,bocca:'ride',occhi:'gioia',s:.75})];
 B.str=ps({tipo:'canotta',c1:'#c8402f',c2:'#4a4a5a',hat:'coppola',hatc:'#8a6a4a',hatc2:'#6a4a34',pelle:0,bocca:'o',s:.95});B.str.corta=1;
 B.m=ps({tipo:'giacca',c1:'#2f8a94',c2:'#24365e',c3:'#fff6e0',crav:0,hair:'ricci',cap:'#2a1a16',pelle:2,bocca:'ride',occhi:'gioia',s:.7});
 var pp={tipo:'giacca',c1:'#6a5a4a',c2:'#4a4452',c3:'#fbf1da',crav:'#7a2a2a',hair:'corti',cap:'#2f1f1a',pelle:0,s:1.0};B.pp=ps(pp);B.ppT=ps(Object.assign({},pp,{bocca:'giu'}));
 B.pal=[['#d9954a','#8a3a26',300,560,4],['#c9664a','#7a3222',330,620,5],['#e8c98a','#a8482f',300,500,4],['#d07a50','#8a3a26',320,590,5],['#e3b05a','#8a3a26',310,540,4]].map(function(q){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:4,piani:q[4],piatto:1,pers:'#4f7a5a'})});B.nuv=C.nuvola();
 B.lamp=C.sprite(110,90,function(x){C.ritaglia(x,[[P('M50 0 L60 0 L60 34 L104 78 L6 78 L50 34 Z'),'#4a5a5a']],8);x.fillStyle='#ffe9a0';x.fillRect(22,74,66,10)},{s:1,m:16,b:6,dx:3,dy:4});
 B.a=[AT.auto('#d42a1e'),AT.auto('#f3b73b'),AT.auto('#2f6e8e')]}
function scena(t){TT=t;tempo(t);g=C.K.g;C.nelLibro(t,[s1,s2,s3,s4,s5,s6,s7,s7b,s8,s9,s10,s10b,s11,s12],[P2,P3,P4,P5,P6,P7,P7b,P8,P9,P10,P10b,P11,P12],{tavolo:'#3a2a3a'});var q=Q;Q=[];q.forEach(function(f){f()});S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:SEG,prima:1,parla:tPag+.42-SEG,max:21});
})();
