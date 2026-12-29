/* Trieste-Salario, Perché…?: le torri di viale Etiopia e il loro cappello. Un viaggio solo: otto torri che si mettono il cappello, la salita fino al tetto, la strada degli anni Cinquanta, su lungo il pilastro che dimagrisce, la rivista del 1958, il cappello che si alza e sotto c'e' il bucato, giu' nel fosso con le baracche, De Sica, la casa in una notte, il tetto all'alba, le torri sullo sfondo, i panni di oggi. */
(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,V=S.V,TAU=Math.PI*2,PI=Math.PI,g,B={},TT=0;
var {tempo,CR,INK,GI,BO,RO,VE,BL,cerchio,rr,poli,forma,pieno,linea,scritta,con,et,coriandoli}=AT;
var DUR=66.7;
function X(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().replace(/[.,:;?!«»"]/g,'')===w&&n--===0)return PAROLE[i][1];throw new Error('parola '+w)}
var tOtt=X('otto'),tPor=X('portano'),tCap=X('cappello'),tNov=X('nove'),tDie=X('dieci'),tCem=X('cemento'),tCim=X('cima'),tTet=X('tetto'),tCas=X('casa'),tCam=X('campagna'),tPer=X('perché'),tSon=X('sono'),tVia=X('viale'),tEti=X('etiopia'),tAnn=X('anni'),tCin=X('cinquanta'),tPil=X('pilastri'),tSal=X('salendo'),tDim=X('dimagriscono'),t5=X('5'),tOgn=X('ogni'),tUna=X('una'),tRiv=X('rivista'),t58=X('1958'),tQue=X('quei'),tChi=X('chiama'),tCpp=X('cappellini'),tEal=X('allora'),tCos=X('cosa'),tSot=X('sotto'),tCa2=X('cappello',1),tMa=X('ma'),tPag=X('pagina'),tIlB=X('bucato')-.14,tLas=X('lassù'),tLav=X('lavatoi'),tPos=X('posto'),tSte=X('stendere'),tPan=X('panni'),tGiu=X('giù'),tDav=X('davanti'),tTo2=X('torri',1),tBar=X('baracche'),tPro=X('proprio'),tVit=X('vittorio'),tGir=X('gira'),tUsc=X('uscito'),t56=X('1956'),tDue=X('due'),tFan=X('fanno'),tCa3=X('casa',1),tNot=X('notte'),tNas=X('nascosto'),tSe=X('se'),tAlb=X("all'alba"),tTe2=X('tetto',1),tNon=X('non'),tCac=X('cacciare'),tDie2=X('dietro'),tVed=X('vedono'),tTo3=X('torri',2),tFil=X('film',1),tPr2=X('proprio',1),tTe3=X('tetto',2),tNel=X('nel',2),tPa2=X('palazzo'),tPn2=X('panni',1),tDov=X('dove'),tStn=X('stendono');
var SK=2300,FO=620,CI=4050,CS=5000,FI=8200,TE=-1655;   /* scheletro, fondo del fosso, regista, casa degli sposi, finale, quota del tetto */
function luce(x,y,r,c,a){a=clamp(a===undefined?1:a);if(a<=0)return;g.save();g.globalAlpha*=a;var q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.replace(/,[^,]*\)$/,',0)'));g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
var CAM=[[0,[30,-1700,.66]],[.62,[0,-1640,.70],'sine'],[1.95,[395,-1225,.312],'io'],[tOtt+.75,[395,-1225,.316],'sine'],[tCap+.45,[380,-1240,.322],'sine'],
 [tNov+.45,[0,-420,.66]],[tDie+.15,[0,-700,.64],'sine'],[tCim-.15,[0,-1560,.72],'io'],[tCas,[215,-1790,.84]],[tPer-.15,[235,-1800,.90],'sine'],[tPer+.85,[210,-1800,.93],'sine'],
 [tSon+1.0,[40,-440,.76]],[tAnn,[190,-430,.80],'sine'],[tCin+.65,[260,-430,.80],'sine'],
 [tPil+.15,[SK,-330,.84]],[tSal+.05,[SK,-380,.88],'sine'],[t5,[SK,-930,.88],'sine'],[tOgn+.55,[SK,-1500,.92],'sine'],
 [tRiv+.35,[SK,-2620,.92]],[t58,[SK-60,-2600,.98],'sine'],[tQue+.2,[SK+110,-2600,1.06],'sine'],[tCpp+.3,[SK,-2660,.90],'sine'],[tCpp+.75,[SK-40,-2670,.90],'sine'],
 [tEal+.35,[0,-1760,1.05]],[tSot,[0,-1740,1.18],'sine'],[tMa-.1,[20,-1770,1.12],'sine'],[tMa+1.6,[-30,-1790,1.02],'sine'],[tIlB-.12,[0,-1760,1.16],'sine'],
 [tIlB+.55,[0,-1850,.92]],[tLas-.05,[0,-1840,.98],'sine'],[tLav-.05,[-150,-1770,1.56]],[tPos-.1,[-110,-1770,1.62],'sine'],[tSte+.1,[140,-1775,1.50]],[tPan+.35,[165,-1780,1.56],'sine'],
 [tDav-.2,[1500,-900,.50],'io'],[tBar-.05,[3500,250,.78]],[tBar+.55,[3560,250,.82],'sine'],
 [tVit+.1,[CI+40,240,.86]],[tUsc,[CI+70,225,.93],'sine'],[t56+.75,[CI+90,235,.88],'sine'],
 [tDue+.75,[CS,240,.86]],[tNot,[CS,255,.95],'sine'],[tNas+.45,[CS,265,1.0],'sine'],
 [tAlb+.2,[CS+20,215,.82]],[tTe2+.4,[CS+20,225,.90],'sine'],[tNon+.3,[CS+170,230,.86],'sine'],[tCac+.4,[CS+175,235,.89],'sine'],
 [tVed,[CS-250,-200,.47]],[tTo3+.5,[CS-280,-215,.49],'sine'],[tFil,[CS-330,-220,.46],'sine'],[tTe3+.45,[CS-360,-235,.49],'sine'],
 [tNel+.35,[FI,-640,.60]],[DUR-.3,[FI+20,-630,.65],'sine'],[DUR,[FI+20,-630,.655],'sine']];
/* notte e alba nel fosso */
function buio(t){return E.sine(seg(t,tDue-.35,tDue+.55))*(1-E.sine(seg(t,tSe-.1,tAlb+.75)))}
function alba(t){return seg(t,tSe-.1,tAlb+.6)*(1-seg(t,tVed-.2,tTo3+.6))}
function cielo(t){var n=buio(t),a=alba(t),m=function(h1,h2,u){var f=function(h){return[1,3,5].map(function(i){return parseInt(h.substr(i,2),16)})},p=f(h1),q=f(h2);return'rgb('+p.map(function(v,i){return Math.round(lerp(v,q[i],u))}).join()+')'};
 var K=[['#5fb2d4','#13204a','#6d86c4'],['#bfe3df','#2c3f7c','#f0a8a0'],['#ffeec2','#4a5a98','#ffd98a']].map(function(c){return m2(c)});function m2(c){return n>0?m(c[0],c[1],n):m(c[0],c[2],a)}if(n>0&&t>tSe-.1)K=[['#6d86c4','#13204a'],['#f0a8a0','#2c3f7c'],['#ffd98a','#4a5a98']].map(function(c){return m(c[0],c[1],n)});
 var y1=V.c[0]>2900&&V.c[0]<7000?FO:40,y0=y1-2600,q=g.createLinearGradient(0,y0,0,y1);q.addColorStop(0,K[0]);q.addColorStop(.6,K[1]);q.addColorStop(1,K[2]);g.fillStyle=q;g.fillRect(V.x0-30,V.y0-30,V.x1-V.x0+60,V.y1-V.y0+60);
 if(n<.5)luce(V.c[0]+300/V.z,V.y0+430/V.z,360/V.z,'rgba(255,246,206,.95)',(1-n*2)*.8);
 if(n>0){g.save();g.globalAlpha=n;for(var i=0;i<46;i++){var sx=V.x0+((i*397)%1080)/V.z,sy=V.y0+((i*233)%820)/V.z;pieno(cerchio(sx,sy,(2+(i%3)*1.6+Math.sin(t*4+i)*1)/V.z),'#fff6d0')}g.restore();con(V.x0+850/V.z,V.y0+330/V.z,{k:n/V.z,r:-.3},function(){luce(0,0,190,'rgba(255,244,200,.7)',1);forma(P('M20 -74 A76 76 0 1 0 60 44 A62 62 0 1 1 20 -74 Z'),'#fff0b8',10)})}
 for(i=0;i<5;i++){var W=(V.x1-V.x0)+900,x=(((i*640+t*36-V.c[0]*.15)%W)+W)%W+V.x0-450;C.put(B.nuv,x,V.y0+(620+(i%3)*150)/V.z+(i%2)*60,{k:.95/Math.max(.5,V.z)*.9,a:1-n*.75})}}
function citta(){var d=V.c[0]*.34;for(var i=Math.floor((V.x0-d-300)/330);i*330+d<V.x1+300;i++){var j=((i%3)+3)%3;C.put(B.pal[j],i*330+d,10,{k:.92+(((i%2)+2)%2)*.14})}}
/* ---- la torre e il suo cappello ---- */
var FL=150,PT=160;
function torre(col,n,maj,ombra){var w=560,h=PT+n*FL;return C.sprite(w,h,function(x){C.ritaglia(x,[[P('M0 0 L560 0 L560 '+h+' L0 '+h+' Z'),'#b8afa2']],16);
  var ma=function(X,Y,W,H,s){x.fillStyle='#fdf6e6';x.fillRect(X,Y,W,H);var q=H/2;for(var i=0;i*q<W-2;i++)for(var j=0;j<2;j++){x.fillStyle=maj[(i+j+s)%3];x.beginPath();var a=X+i*q,b=Y+j*q;if((i+j+s)%2){x.moveTo(a,b);x.lineTo(a+q,b);x.lineTo(a,b+q)}else{x.moveTo(a+q,b);x.lineTo(a+q,b+q);x.lineTo(a,b+q)}x.fill()}};
  for(var j=0;j<n;j++){var y=h-PT-(j+1)*FL,lo=j===4||j===n-1,pw=54-j*3.4;
   if(lo){x.fillStyle='#4a3a4a';x.fillRect(12,y+12,536,FL-12);x.fillStyle=col[1];x.fillRect(12,y+40,536,FL-40);for(var i=0;i<5;i++){x.fillStyle='#5a4a56';x.fillRect(48+i*104,y+58,56,FL-58);x.fillStyle=(i+j)%3===0?'#ffdf90':'#8fb0ba';x.fillRect(54+i*104,y+64,44,FL-64)}x.fillStyle='rgba(28,10,30,.32)';x.fillRect(12,y+12,536,34);x.strokeStyle='#2f3a44';x.lineWidth=5;x.beginPath();x.moveTo(12,y+92);x.lineTo(548,y+92);x.stroke();x.lineWidth=3;for(i=0;i<40;i++){x.beginPath();x.moveTo(18+i*13.6,y+92);x.lineTo(18+i*13.6,y+FL);x.stroke()}for(i=0;i<4;i++){x.fillStyle='#c4623a';x.fillRect(66+i*132,y+76,34,18);x.fillStyle='#4f8a45';x.beginPath();x.arc(83+i*132,y+70,17,PI,TAU);x.fill()}}
   else for(i=0;i<3;i++){var X=26+i*172,W=164;x.fillStyle=col[0];x.fillRect(X,y+14,W,FL-14);x.fillStyle='rgba(255,255,255,.18)';x.fillRect(X,y+14,30,FL-14);x.fillStyle='#fdf6e6';x.fillRect(X+32,y+26,100,70);x.fillStyle=(i*5+j*3)%7===2?'#ffd98a':'#5a7486';x.fillRect(X+39,y+32,86,60);x.fillStyle='#8a5a34';x.fillRect(X+79,y+32,7,60);x.fillRect(X+39,y+32,86,5);x.fillStyle='rgba(250,246,234,.92)';x.fillRect(X+39,y+32,86,10+((i*7+j*5)%4)*11);ma(X+26,y+98,112,44,i+j)}
   x.fillStyle='#d2cabc';x.fillRect(0,y,560,14);x.fillStyle='rgba(40,20,40,.22)';x.fillRect(0,y+14,560,5);
   [0,1,2,3].forEach(function(i){var X=[0,190,370,560][i],a=i===0?0:i===3?-pw:-pw/2;x.fillStyle='#d2cabc';x.fillRect(X+a,y,pw,FL);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(X+a+3,y,6,FL);x.fillStyle='rgba(40,20,40,.16)';x.fillRect(X+a+pw-9,y,9,FL)})}
  var b=h-PT;x.fillStyle='#8a8296';x.fillRect(0,b,560,PT);x.fillStyle='#d2cabc';x.fillRect(0,b,560,16);[24,166,306,446].forEach(function(X,i){x.fillStyle=['#3a6a5a','#4a2a22','#a83a2a','#2f4f7a'][i];x.fillRect(X,b+36,94,PT-36);x.fillStyle=i===1?'#e8c08a':'#f6e2b0';x.fillRect(X+10,b+48,74,PT-(i===1?52:78))});x.fillStyle='#d2cabc';[0,132,272,412,506].forEach(function(X){x.fillRect(X,b,i===0?56:54,PT)});if(ombra){x.fillStyle='rgba(52,38,86,.36)';x.fillRect(0,0,560,h)}
 },{s:1,m:30})}
/* tetto spiovente a lastre, con la fascia come un nastro di cappello */
function cappello(c1,c2,ombra){return C.sprite(720,350,function(x){var p=P('M6 344 L236 30 L484 30 L714 344 Z');C.ritaglia(x,[[P('M430 80 L430 4 L484 4 L484 110 Z'),'#b8afa2'],[p,c1]],16);x.save();x.clip(p);var R=L.rng(4);for(var j=0;j<9;j++){for(var i=0;i<16;i++){x.fillStyle=['rgba(255,235,200,.16)','rgba(30,10,30,.12)','rgba(255,235,200,.05)'][Math.floor(R()*3)];x.fillRect(i*48+(j%2)*24-20,30+j*32,46,30)}x.fillStyle='rgba(30,10,30,.28)';x.fillRect(0,58+j*32,720,4)}x.fillStyle='rgba(30,8,30,.20)';x.beginPath();x.moveTo(484,30);x.lineTo(714,344);x.lineTo(560,344);x.lineTo(420,30);x.fill();x.fillStyle=c2;x.fillRect(0,296,720,34);x.fillStyle='rgba(255,255,255,.22)';x.fillRect(0,298,720,7);if(ombra){x.fillStyle='rgba(52,38,86,.36)';x.fillRect(0,0,720,350)}x.restore()},{s:1.25,m:30})}
function metti(i,x,k,y,h,o){o=o||{};var T=B.to[i],n=T.h,yy=y||0;C.put(T,x,yy,{k:k});var b=yy-n*k+10*k;con(x+(o.dx||0),b-(h||0),{r:o.r||0,k:k*(o.k||1)},function(){C.put(B.ca[i>3?3+i%3:i%3],0,0,{sy:o.sy})})}
/* cappelli dell'inizio: cadono uno dopo l'altro e poi salutano */
function su(t,i){var a=t<tOtt?0:0,c=E.bounce?0:0,f=E.i(seg(t,.05+i*.17,.55+i*.17)),h=(1-f)*(420+i*70),im=t-(.55+i*.17),bo=im>0&&im<.8?Math.exp(-im*6)*Math.abs(Math.sin(im*13))*70:0,sa=t>tPor?Math.sin(clamp((t-tPor-.1-i*.05)/1.45)*PI):0,sa2=Math.sin(clamp((t-tCap-.02-i*.03)/.75)*PI);
 return{h:h+bo+sa*150+sa2*120,r:(1-f)*(i%2?.5:-.5)*Math.sin(t*5+i)+sa*(i%2?.20:-.20)+sa2*(i%2?-.16:.16),sy:im>0&&im<.3?1-.22*Math.sin(im/.3*PI):1}}
/* ---- panni ---- */
function panno(n,x,y,k,t,c,s){con(x,y,{k:k,r:Math.sin(t*2.6+x*.02)*.05},function(){g.transform(1,0,Math.sin(t*3.1+x*.013)*.13,1,0,0);
 if(n==='len'){var w=Math.sin(t*3.4+x*.02)*10;forma(P('M-84 0 L84 0 C'+(90+w)+' 70 '+(78-w)+' 130 '+(88+w)+' 190 C40 '+(206+w)+' -30 '+(180-w)+' -88 '+(196+w)+' C-78 130 -92 70 -84 0 Z'),c,9);g.save();g.clip(P('M-90 0 L92 0 L92 210 L-92 210 Z'));g.fillStyle=s||'rgba(60,110,170,.35)';g.fillRect(-88,146,180,12);g.fillRect(-88,164,180,6);g.restore()}
 else if(n==='mag'){forma(P('M-34 0 L-14 0 C-8 16 8 16 14 0 L34 0 L78 34 L56 66 L38 52 L42 142 L-42 142 L-38 52 L-56 66 L-78 34 Z'),c,8);if(s){for(var i=0;i<4;i++)pieno(rr(-38,62+i*21,76,9),s)}}
 else if(n==='pan'){forma(P('M-38 0 L38 0 L46 158 L10 158 L0 52 L-10 158 L-46 158 Z'),c,8);pieno(rr(-38,0,76,12),'rgba(30,10,30,.25)')}
 else if(n==='ves'){forma(P('M-26 0 L-12 0 C-6 14 6 14 12 0 L26 0 L34 52 L70 166 L-70 166 L-34 52 Z'),c,8);for(i=0;i<9;i++)pieno(cerchio(-36+((i*31)%74),70+((i*23)%84),5),s||'#fff')}
 else{forma(P('M-14 0 L14 0 L14 54 C34 62 44 72 40 88 L-4 88 C-16 84 -14 60 -14 0 Z'),c,7);pieno(rr(-14,8,28,9),s||RO)}
 [-1,1].forEach(function(q){var w=n==='len'?70:n==='cal'?0:24;if(w||q>0)pieno(rr(q*w-4,-14,8,26,2),'#c98a4a')})})}
function filo(x0,y0,x1,y1,sag,l,t,k){g.strokeStyle='#fdf6e6';g.lineWidth=9*(k||1);g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo((x0+x1)/2,(y0+y1)/2+sag*2,x1,y1);g.stroke();g.strokeStyle='#5a4a4a';g.lineWidth=4*(k||1);g.stroke();l.forEach(function(q,i){var u=(i+.5+(q[4]||0))/l.length,y=lerp(lerp(y0,(y0+y1)/2+sag*2,u),lerp((y0+y1)/2+sag*2,y1,u),u);panno(q[0],lerp(x0,x1,u),y+4,q[3]||k||1,t,q[1],q[2])})}
function gente(t,x,y,h,S_,o){o=o||{};C.attore(S_,x,y-Math.abs(Math.sin(t*(o.v||4)+x))*(o.s===undefined?8:o.s),h,{b1:o.b1===undefined?2.0+Math.sin(t*3+x)*.08:o.b1,b2:o.b2===undefined?1.1+Math.sin(t*3+x+1)*.08:o.b2,l:o.l||165,mir:o.mir,r:(o.r||0)+Math.sin(t*2.2+x)*.03,mano:o.mano})}
function auto(x,k,c,mir,t){con(x,-26+Math.sin(t*14+x*.01)*2,{k:k,sx:mir?-1:1},function(){C.put(B[c],0,0,{})})}
/* ---- casa di campagna, calata con le corde accanto al tetto ---- */
function campagna(x,y,t,e){con(x,y-(1-e)*1100,{r:Math.sin(t*2)*.022},function(){[-200,200].forEach(function(q){linea([q,-60,q*.7,-1300],BO,12);linea([q,-60,q*.7,-1300],'#8a5a31',6)});
 forma(P('M-300 60 C-260 -30 -120 -40 0 -34 C130 -40 260 -20 300 60 C200 96 -200 96 -300 60 Z'),'#7aa845',14);forma(rr(-170,-190,340,176,3),'#f3dcae',13);[-104,104].forEach(function(q){forma(rr(q-34,-144,68,74,3),'#4a6a5a',7,0);pieno(rr(q-3,-144,6,74),'#fdf6e6')});forma(P('M-30 -14 L-30 -92 A30 30 0 0 1 30 -92 L30 -14 Z'),'#7a4a2c',8,0);forma(rr(66,-352,44,90,3),'#d9a878',9);C.put(B.ca[0],0,-176,{k:.60});
 for(var i=0;i<4;i++){var u=(t*.5+i/4)%1;g.save();g.globalAlpha=(1-u)*.8;pieno(cerchio(88+Math.sin(u*6+i)*18,-370-u*150,14+u*26),'#fffaf0');g.restore()}
 con(-226,-6+Math.abs(Math.sin(t*6))*-12,{k:.62,sx:1},function(){forma(P('M-60 -20 C-70 -80 -30 -76 -6 -62 C6 -110 48 -110 46 -76 L64 -66 L46 -58 C46 -10 10 10 -20 8 C-44 6 -54 0 -60 -20 Z'),'#fffaf0',9);pieno(P('M14 -104 C10 -126 24 -126 28 -112 C32 -128 46 -122 40 -100 Z'),RO);pieno(cerchio(30,-82,5),INK);linea([-14,8,-14,28],'#d98a2a',6);linea([4,8,4,28],'#d98a2a',6)})})}
/* ---- lo scheletro: il pilastro che dimagrisce ---- */
function larg(y){return lerp(230,78,clamp(-y/1660))}
function scheletro(t){con(SK,0,{},function(){var j,y,i;
 [-430,430].forEach(function(q){for(j=0;j<10;j++){var w=lerp(78,34,j/10);pieno(rr(q-w/2,-PT-(j+1)*FL,w,FL),'#b8afa2')}pieno(rr(q-40,-PT,80,PT),'#b8afa2')});
 for(j=0;j<=10;j++){y=-PT-j*FL;forma(rr(-620,y-14,1240,28,3),'#c9c0b2',9)}
 var p=new Path2D();p.moveTo(-larg(0)/2,6);for(j=0;j<=10;j++){y=-PT-j*FL;p.lineTo(-larg(y+FL)/2,y);p.lineTo(-larg(y)/2,y)}for(j=10;j>=0;j--){y=-PT-j*FL;p.lineTo(larg(y)/2,y);p.lineTo(larg(y+FL)/2,y)}p.lineTo(larg(0)/2,6);p.closePath();forma(p,'#dcd3c4',16);g.save();g.clip(p);g.fillStyle='rgba(40,20,40,.16)';g.beginPath();g.moveTo(40,10);g.lineTo(140,10);g.lineTo(140,-1700);g.lineTo(12,-1700);g.fill();var R=L.rng(6);for(i=0;i<150;i++)pieno(cerchio((R()-.5)*230,-R()*1660,2+R()*4),R()<.5?'rgba(90,70,80,.25)':'rgba(255,255,255,.35)');g.restore();
 /* le cinture: una per piano, sempre piu' strette */for(j=0;j<10;j+=1){y=-PT-j*FL-FL*.52;var w=larg(-PT-j*FL),v=seg(-y,0,1),q=E.back(seg((-V.c[1]+420/V.z)-(-y),0,120));if(q<=0)continue;var st=1+.05*Math.sin(t*7+j);
  con(0,y,{sy:q},function(){forma(rr(-w/2*st-7,-19,w*st+14,38,6),j%2?'#7a3a24':RO,8);forma(rr(-24,-25,48,50,7),GI,6,0);pieno(rr(-13,-14,26,28,4),j%2?'#7a3a24':RO)});
  if(t>t5-1.0||j>3){var d=j%2?-1:1;con(d*(w/2+150),y,{k:q,r:d*.05+Math.sin(t*3+j)*.03},function(){forma(rr(-112,-44,224,88,10),'#fffdf6',11);scritta('−5 cm',0,24,'70px Abr',RO)})}}
 /* il muratore con il metro, in basso, e gli operai sui solai */
 gente(t,-330,16,440,B.op[0][t>tDim?1:0],{b1:2.2,b2:-.1+Math.sin(t*4)*.05,l:170,mano:function(gg,m1,m2){linea([m2[0],m2[1],m2[0]+430,m2[1]],BO,34);linea([m2[0],m2[1],m2[0]+430,m2[1]],GI,22);for(var i=0;i<11;i++)linea([m2[0]+20+i*39,m2[1]-9,m2[0]+20+i*39,m2[1]+(i%2?0:7)],INK,4)}});
 gente(t,360,16,430,B.op[1][t>tDim?1:0],{mir:true,b1:t>tDim?-2.2+Math.sin(t*8)*.2:undefined,b2:t>tDim?-.9+Math.sin(t*8+1)*.2:undefined});
 [[-300,3,0],[300,5,1],[-280,8,1]].forEach(function(q){gente(t,q[0],-PT-q[1]*FL-10,132,B.op[q[2]][1],{mir:q[0]>0,b2:-.8+Math.sin(t*6+q[1])*.3})})})}
/* ---- la rivista spagnola ---- */
function rivista(t){var a=E.back(seg(t,tUna-.05,tUna+.65)),y=-2620;if(a<=0)return;con(SK,y,{k:.2+.8*a,r:(1-a)*.8+Math.sin(t*1.8)*.014},function(){[-330,330].forEach(function(q){linea([q,-280,q*.8,-1500],BO,12);linea([q,-280,q*.8,-1500],'#8a5a31',6)});
 forma(rr(-486,-300,972,620,8),'#a83a2a',14);[-1,1].forEach(function(q){forma(q<0?P('M0 -274 C-160 -300 -330 -290 -466 -276 L-466 298 C-330 284 -160 274 0 300 Z'):P('M0 -274 C160 -300 330 -290 466 -276 L466 298 C330 284 160 274 0 300 Z'),'#fbf3df',6,0)});
 var om=g.createLinearGradient(-90,0,90,0);om.addColorStop(0,'rgba(80,40,30,0)');om.addColorStop(.5,'rgba(80,40,30,.42)');om.addColorStop(1,'rgba(80,40,30,0)');g.fillStyle=om;g.fillRect(-90,-280,180,570);
 /* a sinistra il disegno della torre */g.save();g.beginPath();g.rect(-450,-262,430,540);g.clip();g.strokeStyle='rgba(60,100,150,.20)';g.lineWidth=2;for(var i=0;i<14;i++){g.beginPath();g.moveTo(-450+i*34,-262);g.lineTo(-450+i*34,280);g.moveTo(-450,-262+i*42);g.lineTo(-20,-262+i*42);g.stroke()}g.restore();con(-240,262,{k:.235},function(){C.put(B.to[1],0,0,{})});var hh=t>tQue?Math.abs(Math.sin((t-tQue)*5.2))*46*(1-seg(t,tCpp+.4,tCpp+.9)):0;con(-240,262-B.to[1].h*.235-hh,{k:.24,r:Math.sin(t*7)*.10*(hh>0?1:0)},function(){C.put(B.ca[0],0,0,{})});
 /* a destra le righe e la parola */scritta('1958',246,-168,'104px Abr',INK);for(i=0;i<9;i++){var ry=-116+i*44;if(i>3&&i<6)continue;pieno(rr(52,ry,i%4===3?250:388,15,6),'rgba(70,44,60,.34)')}
 var q=E.back(seg(t,tQue-.1,tQue+.35));if(q>0){pieno(rr(46,58,400*clamp(q),78,6),'#ffd95a');g.save();g.globalAlpha*=clamp(q);scritta('sombreretes',246,114,'62px Abr',RO);g.restore()}else{pieno(rr(52,60,388,15,6),'rgba(70,44,60,.34)');pieno(rr(52,104,388,15,6),'rgba(70,44,60,.34)')}});
 /* i cappellini che saltano fuori */for(var i=0;i<9;i++){var u=(t-tCpp+.05-i*.05)/1.25;if(u<=0||u>=1)continue;var x=SK-240+Math.cos(-PI*(.08+i*.105))*(u*760),yy=y-120+Math.sin(-PI*(.08+i*.105))*u*620+u*u*420;con(x,yy,{k:.28,r:Math.sin(t*5+i)*.5+u*3*(i%2?1:-1)},function(){C.put(B.ca[i%3],0,0,{ay:.5})})}}
/* ---- la torre della storia, con la soffitta dei panni ---- */
function eroe(t){var a=su(t,0),ap=E.back(seg(t,tIlB-.06,tIlB+.42)),wo=seg(t,tEal-.1,tSot)*(1-seg(t,tIlB-.1,tIlB)),pe=Math.sin(clamp((t-tSot+.1)/1.1)*PI)*46,h=t<tNov?a.h:pe,r=t<tNov?a.r:Math.sin(t*(t>tMa?5.5:9))*.035*wo,sc=t<tNov+.4?a.sy:1;
 C.put(B.to[0],0,0,{});var b=TE;
 if(wo>0){luce(0,b-10,520,'rgba(255,226,130,.95)',wo*(.35+.25*Math.sin(t*6)+(pe>4?.4:0)))}
 if(ap>0)soffitta(t,b,ap);
 var chiude=E.io(seg(t,tDav+.1,tDav+.9)),v=ap*(1-chiude),vx=v*430,vy=v*560;
 con(vx,b+5-h-vy-(v>0?Math.sin(t*2.2)*14:0),{r:r+v*.46+(v>0?Math.sin(t*1.7)*.05:0)},function(){C.put(B.ca[0],0,0,{sy:sc})});
 /* due piccioni sul colmo */if(t>tEal-.6&&ap<=0)[[-70,0],[50,1]].forEach(function(q){con(q[0]+Math.sin(t*1.4+q[1])*16,b-314-h-Math.abs(Math.sin(t*7+q[1]))*9,{k:.62,sx:q[1]?-1:1,r:r},function(){C.put(B.pic,0,0,{})})});
 if(ap>0&&ap<9)[[-70,0,-1],[50,1,1]].forEach(function(q){var u=seg(t,tIlB-.06,tIlB+1.0);if(u<1)con(q[0]+q[2]*u*700,b-330-u*620,{k:.66,sx:q[2],r:Math.sin(t*30)*.2},function(){C.put(B.pic,0,0,{})})});
 /* lo scoppio dei panni */var N=[['mag','#e2503a','#fff'],['cal','#f3b73b',RO],['pan','#3a6fa8'],['ves','#d9468a','#fff'],['len','#fffaf0'],['cal','#5fa8a0','#fff'],['mag','#fffaf0','#3a6fa8'],['cal','#e2503a',GI],['mag','#6fa84a'],['cal','#fffaf0',BL]];
 N.forEach(function(q,i){var u=(t-tIlB+.02-i*.03)/1.35;if(u<=0||u>=1)return;var an=-PI*(.10+i*.088),x=Math.cos(an)*u*820,y=b-140+Math.sin(an)*u*900+u*u*760;con(x,y,{r:u*5*(i%2?1:-1)+i,a:1-seg(u,.82,1)},function(){panno(q[0],0,-70,.95,t,q[1],q[2])})})}
function soffitta(t,b,ap){var hh=clamp(ap,0,1.15);con(0,b,{sy:hh},function(){
 forma(rr(-330,-300,660,306,4),'#ffe6b4',14);luce(0,-200,360,'rgba(255,250,220,.9)',.8);[-310,-105,105,310].forEach(function(q){pieno(rr(q-11,-300,22,300),'#b8794a')});pieno(rr(-330,-300,660,20),'#9a5f38');pieno(rr(-330,-16,660,22),'#d2cabc');
 /* finestrelle */[-208,0,208].forEach(function(q){forma(rr(q-30,-262,60,46,4),'#9fd0dc',7,0);pieno(rr(q-2,-262,4,46),BO)})});
 if(ap<.5)return;var e=E.back(seg(t,tIlB+.15,tIlB+.6));
 con(0,b,{k:1},function(){
 /* il filo dietro */filo(20,-226,322,-226,10,[['len','#fffaf0',null,.52],['mag','#e2503a','#fff',.56],['len','#cfe6ee','rgba(200,60,60,.4)',.52],['cal','#f3b73b',RO,.6]],t,.55);
 /* i due lavatoi di pietra con la schiuma */
 gente(t,-262,-22,232,B.la[0][1],{s:3,b1:1.25+Math.sin(t*9)*.22,b2:.95+Math.sin(t*9)*.22,l:150});gente(t,-84,-22,226,B.la[1][1],{s:3,mir:true,b1:1.25+Math.sin(t*8+1)*.22,b2:.95+Math.sin(t*8+1)*.22,l:150});
 forma(P('M-300 -104 L-26 -104 L-38 -12 L-288 -12 Z'),'#a8a29a',10);pieno(rr(-300,-112,274,18,4),'#d2cabc');pieno(rr(-166,-104,10,92),'#d2cabc');[-228,-96].forEach(function(q,i){pieno(cerchio(q,-108,52,11),'#8fd0e0');for(var j=0;j<6;j++)pieno(cerchio(q-42+j*17,-114+Math.sin(t*4+j+i)*3,11+(j%3)*3),'#fffdf8');con(q+Math.sin(t*9+i)*16,-122,{k:.34,r:Math.sin(t*9)*.4},function(){panno('mag',0,-20,1,t,i?'#e2503a':'#3a6fa8')})});
 [-164].forEach(function(q){linea([q,-112,q,-166,q+26,-166],BO,20);linea([q,-112,q,-166,q+26,-166],'#7a8494',11);for(var j=0;j<4;j++){var u=(t*2+j/4)%1;pieno(cerchio(q+27,-158+u*44,4),'#8fd0e0')}});
 for(var i=0;i<12;i++){var u=(t*.45+i/12)%1;g.save();g.globalAlpha=(1-u)*.9;g.strokeStyle='#ffffff';g.lineWidth=3;g.fillStyle='rgba(170,220,240,.35)';var c=cerchio(-286+((i*67)%260)+Math.sin(t*2+i)*9,-120-u*210,7+(i%4)*4);g.fill(c);g.stroke(c);g.restore()}
 /* chi stende */
 gente(t,84,-10,242,B.la[2][1],{s:3,b1:-2.0+Math.sin(t*4)*.12,b2:-1.1+Math.sin(t*4+1)*.12,l:170});gente(t,262,-10,236,B.la[3][1],{s:3,mir:true,b1:-2.0+Math.sin(t*4+2)*.12,b2:-1.1+Math.sin(t*4+3)*.12,l:170});
 forma(P('M140 -62 L212 -62 L200 -10 L152 -10 Z'),'#c98a4a',8);for(i=0;i<5;i++)pieno(cerchio(150+i*13,-64,12),['#fffaf0','#e2503a','#cfe6ee','#f3b73b','#fffaf0'][i]);
 filo(-20,-196+0,330,-190,14,[['mag','#3a6fa8','#fff',.60],['pan','#8a6a4a',null,.52],['ves','#d9468a','#fff',.56],['mag','#fffaf0','#e2503a',.58]],t,.6)})}
/* ---- giu', nel fosso: le baracche ---- */
function prof(x){return lerp(0,FO,E.io(seg(x,2950,3250)))}
function baracca(x,k,c,i,t){con(x,FO+6,{k:k,r:[-.02,.025,-.015,.02][i%4]},function(){forma(P('M-190 0 L-180 -230 L176 -250 L190 0 Z'),c,12);g.save();g.clip(P('M-190 0 L-180 -230 L176 -250 L190 0 Z'));for(var j=0;j<11;j++)pieno(rr(-190+j*36,-260,5,264),'rgba(40,20,20,.28)');g.restore();forma(P('M-226 -214 L-214 -262 L206 -286 L226 -240 Z'),'#8a94a0',11);for(j=0;j<12;j++)linea([-206+j*36,-258-j*2,-212+j*37,-218-j*2],'rgba(40,40,60,.35)',5);forma(rr(-40,-176,84,178,3),'#5a3a2a',9);forma(rr(82,-170,66,62,3),t>tDue-.2&&t<tAlb?'#ffd98a':'#6a8a94',8,0);pieno(rr(112,-170,6,62),BO);forma(rr(-140,-338,30,92,3),'#6a6470',8);for(j=0;j<4;j++){var u=(t*.45+j/4+i*.2)%1;g.save();g.globalAlpha=(1-u)*.6;pieno(cerchio(-125+Math.sin(u*5+j)*20,-350-u*170,14+u*30),'#f3ecdf');g.restore()}[[-90,-262],[60,-272]].forEach(function(q){pieno(cerchio(q[0],q[1]-8,22,13),'#a08a78')})})}
function cinepresa(x,y,k,t){con(x,y,{k:k},function(){[[-90,0],[0,20],[90,0]].forEach(function(q){linea([0,-250,q[0],q[1]],BO,24);linea([0,-250,q[0],q[1]],'#7a4a2c',13)});var gi=t*5;[[-52,-440],[58,-440]].forEach(function(q,i){con(q[0],q[1],{r:gi},function(){forma(cerchio(0,0,58),'#3a3640',10);for(var j=0;j<5;j++)pieno(cerchio(Math.cos(j*TAU/5)*32,Math.sin(j*TAU/5)*32,12),'#c9c4bc')})});forma(rr(-96,-388,190,138,10),'#4a4550',12);forma(P('M94 -352 L150 -372 L150 -270 L94 -290 Z'),'#2f2b36',10);pieno(cerchio(-30,-320,26),'#c9c4bc');pieno(rr(20,-350,54,18),RO)})}
function ciak(x,y,k,r,a,s1,s2){con(x,y,{k:k,r:r},function(){forma(rr(-170,-110,340,236,8),'#2a2630',14);con(-170,-112,{r:-a},function(){forma(rr(0,-52,340,50,6),'#2a2630',12);for(var i=0;i<5;i++)pieno(poli([14+i*68,-50,48+i*68,-50,30+i*68,-4,-4+i*68,-4]),'#fdf6e6')});for(var i=0;i<5;i++)pieno(poli([-156+i*68,-106,-122+i*68,-106,-104+i*68,-68,-138+i*68,-68]),'#fdf6e6');scritta(s1,0,6,'62px Abr','#fdf6e6');scritta(s2,0,92,'84px Abr',GI)})}
function fosso(t){var n=buio(t),i;
 /* le torri sull'altra sponda */
 C.striscia(V.x0-60,V.x1+60,330,700,n>.5?'#3f5a4a':'#8aa85a',C.ondina(260,16,2),{om:.14,bordo:7});
 [3420,3900,4380,4860,5340,5820].forEach(function(x,i){var sa=Math.sin(clamp((t-tTo3+.15-i*.05)/.9)*PI)*(t>tDie2?1:0),s2=Math.sin(clamp((t-tTe3+.1-i*.04)/.8)*PI);metti(i%4,x,.60,348,(sa+s2)*120,{r:(sa+s2)*(i%2?.2:-.2)})});
 if(n>0){g.save();g.globalAlpha=n*.50;g.fillStyle='#17204a';g.fillRect(V.x0-30,V.y0-30,V.x1-V.x0+60,FO-V.y0);g.restore()}
 S.suolo(FO,3400,[[0,n>.5?'#5a4a4a':'#a5784a'],[.12,'#8a5a3c'],[.4,'#5f3a34'],[1,'#33203a']],function(x){return Math.sin(x/150)*7},{st:380});
 for(i=Math.floor((V.x0-200)/470);i*470<V.x1+200;i++){if(i*470<3300)continue;var a=Math.abs((i*7919)%97)/97;VIAGGIO.reperto(['stivale','vaso','osso','conchiglia','lisca','vaso'][((i%6)+6)%6],i*470+a*120,FO+330+a*420,.9+a*.5,(a-.5)*1.4)}
 var on=function(x,w){return x+w>V.x0&&x-w<V.x1};
 [[3390,.92,'#b98a5a',0],[3760,.80,'#9a7a6a',1],[4480,.78,'#a88a62',2],[5560,.86,'#b98a5a',3],[5930,.80,'#8a7a6a',1]].forEach(function(q){if(on(q[0],260))baracca(q[0],q[1],q[2],q[3],t)});
 if(on(3560,500)){filo(3330,330,3790,360,16,[['cal','#fffaf0',RO,.7],['mag','#cfe6ee',null,.7],['pan','#8a6a4a',null,.62],['mag','#e9b05a',null,.7],['cal','#e2503a','#fff',.7]],t,.7);gente(t,3560,FO+14,330,B.am[2][0],{});gente(t,3690,FO+18,220,B.bi[0],{s:22,v:7,b1:-2.3+Math.sin(t*8)*.3,b2:-.8+Math.sin(t*8)*.3});gente(t,3440,FO+18,210,B.bi[1],{s:24,v:6,mir:true,b1:-2.3+Math.sin(t*7)*.3,b2:-.8+Math.sin(t*7)*.3})}
 /* il regista */if(on(CI,620)&&t>tBar-.3&&t<tSe+8){var ga=E.i(seg(t,tGir-.12,tGir+.02)),ap=.55*(1-ga)+(t>tGir+.05?0:0);if(n<1||t>tDie2){cinepresa(CI-60,FO+14,.86,t);gente(t,CI-250,FO+20,450,B.re[t>tVit&&t<tGir?1:0],{b1:2.0,b2:t>tVit-.1&&t<tUsc?-.65+Math.sin(t*7)*.12:.9,l:180});
   if(t<tDue+.4)con(CI+250,FO+20,{},function(){gente(t,150,0,410,B.am[1][1],{mir:true,b1:2.0,b2:.10,l:170});ciak(-52,-228,.76+Math.max(0,.10*Math.sin(seg(t,tGir,tGir+.35)*PI)),-.05+Math.sin(t*2)*.02,ap,'CIAK',t>t56-.12?'1956':'?')})}}
 /* gli sposi e la casa in una notte */if(on(CS,760)&&t>tDue-.6)sposi(t,n)}
function sposi(t,n){var R0=9,su_=clamp((t-tDue-.35)/(tNas+.25-tDue-.35)),nm=Math.round(su_*R0*7),x=CS,W=364,hB=30,i;
 if(n>0)luce(x,FO-130,620,'rgba(255,206,110,.75)',n*(.75+.15*Math.sin(t*9)));
 con(x,FO+4,{},function(){/* il muro, un mattone alla volta */
  pieno(rr(-W/2,-Math.ceil(nm/7)*hB,W,Math.ceil(nm/7)*hB),'#e6d2b0');for(i=0;i<nm;i++){var r=Math.floor(i/7),c=i%7,off=r%2?26:0,bx=-W/2+c*52+off,bw=c===6&&off?26:49,a=E.back(seg(su_*R0*7-i,0,3));if(r%2&&c===0)pieno(rr(-W/2,-(r+1)*hB+2,24,hB-4),AT.ROSSI[(r)%5]);var inP=bx+bw>-42&&bx<42&&r<6,inF=bx+bw>80&&bx<140&&r>3&&r<7;if(inP||inF)continue;con(bx+bw/2,-(r+.5)*hB-(1-a)*60,{k:clamp(a,0,1.2)},function(){pieno(rr(-bw/2+1,-hB/2+2,bw-2,hB-4,2),AT.ROSSI[(i*3+r)%5])})}
  if(nm>40){forma(rr(-40,-182,80,184,3),'#7a4a2c',8,0);pieno(cerchio(24,-90,6),GI)}
  g.strokeStyle=BO;g.lineWidth=9;if(nm>=63)g.strokeRect(-W/2,-R0*hB,W,R0*hB);
  /* il tetto: il cappello della casa */var ca=E.i(seg(t,tTe2-.42,tTe2+.05)),im=t-tTe2-.05,bo=im>0&&im<.7?Math.exp(-im*6)*Math.abs(Math.sin(im*13))*44:0,s2=Math.sin(clamp((t-tTe3+.1)/.8)*PI)*70;if(ca>0)con(0,-R0*hB+6-(1-ca)*900-bo-s2,{r:(1-ca)*.35+s2*.002},function(){C.put(B.ca[1],0,0,{k:.63,sy:im>0&&im<.25?1-.2*Math.sin(im/.25*PI):1})});
  if(im>0&&im<1)for(i=0;i<12;i++){var an=-PI*(i+.5)/12;g.save();g.globalAlpha=(1-im)*.8;pieno(cerchio(Math.cos(an)*(200+im*260),-R0*hB+Math.sin(an)*im*90,24+im*34),['#e8d2a8','#f3e2c0'][i%2]);g.restore()}});
 var fatto=t>tTe2+.05,gi=function(p){return-2.3+Math.sin(t*6+p)*.18},lav=t<tSe-.1,mb=function(gg,m1,m2){forma(rr(m2[0]-46,m2[1]-34,92,46,4),'#c4532f',9)};
 gente(t,x-330,FO+18,430,B.sp[0][fatto?1:0],fatto?{b1:gi(0),b2:-.85+Math.sin(t*6)*.18,s:20,v:6}:{b1:1.0+Math.sin(t*7)*.3,b2:.15+Math.sin(t*7)*.45,s:10,v:7,mano:lav?mb:null});
 gente(t,x+318,FO+18,410,B.sp[1][fatto?1:0],fatto?{mir:true,b1:gi(1),b2:-.85+Math.sin(t*6+1)*.18,s:20,v:6}:{mir:true,b1:1.0+Math.sin(t*7+2)*.3,b2:.15+Math.sin(t*7+2)*.45,s:10,v:7,mano:lav?mb:null});
 if(n>.05)[[-210,0],[214,1]].forEach(function(q){con(x+q[0],FO+8,{k:n},function(){linea([0,0,0,-250],BO,18);linea([0,0,0,-250],'#6a4a30',10);luce(0,-250,150,'rgba(255,220,120,.95)',.9);forma(rr(-20,-286,40,56,6),'#ffe08a',8);pieno(rr(-24,-292,48,10,3),'#3a3640')})});
 /* le guardie arrivano e si fermano */var gu=E.o(seg(t,tTe2+.45,tNon+.55))*(1-E.io(seg(t,tCac+.25,tVed+.5)));if(gu>0)[[0,0],[1,150]].forEach(function(q){gente(t,x+lerp(1150,560,gu)+q[1],FO+20,450,B.gu[t>tNon+.2?1:0],{mir:true,s:gu<1?16:4,v:gu<1?9:3,b1:t>tNon+.2?-2.4+Math.sin(t*3)*.08:2.0,b2:t>tNon+.2?-.75+Math.sin(t*3+1)*.08:1.1})});
 /* il sole dell'alba */}
/* ---- la domanda: i panni tra due palazzi ---- */
function finale(t){con(FI,0,{},function(){C.put(B.fp[0],-700,10,{k:1});C.put(B.fp[1],720,10,{k:1});
 var F=[[-985,[['len','#fffaf0'],['mag','#e2503a','#fff'],['pan','#3a6fa8'],['len','#cfe6ee','rgba(200,60,60,.4)']]],[-745,[['ves','#d9468a','#fff'],['cal','#f3b73b',RO],['len','#ffe9a8','rgba(200,90,40,.45)'],['mag','#6fa84a','#fff']]]];
 F.forEach(function(q,i){var e=E.back(seg(t,tNel-.25+i*.10,tNel+.35+i*.10));if(e>0)con(0,0,{},function(){filo(-430,q[0],450,q[0]+(i%2?26:-20),34,q[1].map(function(z){return z.concat(z.length<3?[null]:[]).slice(0,3).concat([.92*e])}),t,1.1)})});
 [[-372,-868,0],[392,-576,1]].forEach(function(q,i){});
 gente(t,-250,20,430,B.am[0][(t*1.5)%1<.5?1:2],{b1:-2.2+Math.sin(t*5)*.2,b2:-.9+Math.sin(t*5+1)*.2,s:12});gente(t,30,20,400,B.am[2][1],{b2:-.9+Math.sin(t*4)*.2,s:10});gente(t,290,20,440,B.am[3][(t*1.5+.5)%1<.5?1:2],{mir:true,b1:-2.2+Math.sin(t*5+2)*.2,b2:-.9+Math.sin(t*5+3)*.2,s:12})})}
/* ---- il mondo ---- */
function mondo(t){cielo(t);var i;
 if(V.x0<3300&&V.y0<100)citta();
 if(V.x1>2850&&V.x0<6900)fosso(t);
 if(V.x0<3400){/* la sponda alta */
  if(V.x1>2900){g.save();var p=new Path2D();p.moveTo(V.x0-60,3400);p.lineTo(V.x0-60,0);for(var x=Math.max(V.x0-60,2700);x<=3300;x+=25)p.lineTo(x,prof(x));p.lineTo(3300,3400);p.closePath();var o_=new Path2D();for(x=Math.max(V.x0-60,2700);x<=3290;x+=20)o_.lineTo(x,prof(x));g.strokeStyle='#fdf6e6';g.lineWidth=16;g.stroke(o_);g.clip(p);S.suolo(-20,3400,[[0,'#7a9a4a'],[.03,'#a5683c'],[.2,'#8a5034'],[.5,'#5f3a34'],[1,'#33203a']],null,{st:380});g.restore()}
  else S.suolo(0,3400,[[0,'#a5683c'],[.2,'#8a5034'],[.5,'#5f3a34'],[1,'#33203a']],function(x){return Math.sin(x/190)*6},{st:380});
  for(i=Math.floor((V.x0-200)/470);i*470<Math.min(2800,V.x1+200);i++){var a=Math.abs((i*7919)%97)/97;VIAGGIO.reperto(['osso','vaso','stivale','conchiglia','lisca','vaso'][((i%6)+6)%6],i*470+a*120,360+a*620,.9+a*.5,(a-.5)*1.4)}
  /* le torri */if(V.y0<60&&V.x0<1900){[[-395,6,.80,1],[395,5,.80,2],[1185,7,.80,4],[1950,6,.80,6]].forEach(function(q){var s=su(t,q[3]);if(t>tNov+.3)s={h:0,r:0};metti(q[1],q[0],q[2],-6,s.h,s)});g.save();[[-790,1,3],[790,3,5],[1580,2,7]].forEach(function(q){var s=su(t,q[2]);if(t>tNov+.3)s={h:0,r:0};metti(q[1],q[0],1,0,s.h,s)});g.restore();
   if(t>tNov-.2&&t<tSon+.6)campagna(470,-1600,t,E.back(seg(t,tTet-.15,tCas+.25))*(1-E.i(seg(t,tSon-.25,tSon+.35))));
   eroe(t)}
  if(V.x1>1500&&t>tCin-.5&&t<tEal+.7)scheletro(t);
  if(t>tUna-.2&&t<tEal+.5)rivista(t);
  if(V.y1>-120&&V.x0<2900){/* strada */var xe=Math.min(V.x1+40,2850);pieno(rr(V.x0-40,-30,xe-V.x0+40,46),'#a79fb0');pieno(rr(V.x0-40,-36,xe-V.x0+40,9),'rgba(255,255,255,.6)');strada(t)}}
 if(V.x1>7300)con(0,0,{},function(){if(V.x0>5000){S.suolo(0,2600,[[0,'#a5683c'],[.2,'#8a5034'],[.5,'#5f3a34'],[1,'#33203a']],function(x){return Math.sin(x/190)*6},{st:380});pieno(rr(V.x0-40,-14,V.x1-V.x0+80,36),'#cbb9a6')}finale(t)})}
function strada(t){if(t<tNov-.2){for(var i=0;i<6;i++){var s=i%2?-1:1,W=4200,x=(((i*730+s*t*(320+i*30))%W)+W)%W;auto(V.x0-300+x,1.0,['au1','au2','au3'][i%3],s<0,t)}return}
 if(t>tCin+1.4)return;
 /* i primi inquilini: l'auto con le valigie, chi arriva, i bambini */
 var e=E.o(seg(t,tSon-.1,tVia+.5)),ax=lerp(-1150,-150,e);con(ax,0,{},function(){[[-46,-170,90,60,'#8a5a31'],[-70,-222,120,54,'#c94a3a'],[-20,-262,64,42,'#3a6fa8']].forEach(function(q){con(0,Math.sin(t*13)*3,{},function(){forma(rr(q[0],q[1],q[2],q[3],6),q[4],9);pieno(rr(q[0]+q[2]/2-10,q[1]-7,20,9,3),INK)})});auto(0,1.35,'au1',false,t)});
 gente(t,190,24,440,B.am[0][1],{b2:-.8+Math.sin(t*6)*.25,s:12});gente(t,400,24,420,B.am[2][1],{mir:true,b1:-2.2+Math.sin(t*5)*.2,s:12});gente(t,545,30,250,B.bi[0],{s:34,v:6,b1:-2.4+Math.sin(t*8)*.3,b2:-.7+Math.sin(t*8)*.3});
 var sg=E.back(seg(t,tVia-.25,tVia+.15));if(sg>0)con(300,-700,{k:sg,r:Math.sin(t*2)*.012},function(){forma(rr(-330,-104,660,196,6),'#f3efe6',15);g.strokeStyle='#4a4550';g.lineWidth=5;g.strokeRect(-312,-86,624,160);scritta('VIALE',0,-26,'50px Fel','#2a2430');scritta('ETIOPIA',0,52,'88px Abr','#2a2430')})}
/* ---- scritte ---- */
function pellicola(t){var a=seg(t,tFil-.25,tFil+.05)*(1-seg(t,tNel-.35,tNel-.1));if(a<=0)return;[0,1].forEach(function(q){g.save();g.translate(q?1080-86*a:-86+86*a,0);g.fillStyle='#17131c';g.fillRect(0,0,86,1920);g.fillStyle='#f6ecd6';for(var i=-1;i<25;i++)g.fill(rr(24,((i*84+t*150)%2016),38,48,8));g.restore()})}
function sopra(t){
 if(t<tCap-.02)C.lettere('8 PALAZZI',540,484,170,[RO,GI,'#2f7a45',BL],{max:900,t:t,balla:1});if(t<tCap-.02&&t>tPor-.1)C.strip('portano…',540,596,84,{a:seg(t,tPor-.1,tPor+.12),r:-.014,bg:BL,c:CR});
 et('il cappello!',tCap+.0,tNov-.06,{z:150,y:478,bg:GI});et('9 o 10 piani',tNov+.05,tCem-.12,{z:128,y:446});et('di cemento',tCem-.04,tCim-.2,{z:128,y:446,bg:BL,c:CR});et('e in cima…',tCim-.12,tCas-.12,{z:124,y:446});et('un tetto di campagna!',tCas-.04,tPer-.12,{z:92,y:446,bg:GI});
 et('perché?',tPer-.04,tSon+.1,{z:190,y:462,bg:RO,c:CR});et('viale Etiopia',tSon+.7,tAnn-.45,{z:118,y:446});et('primi anni ’50',tAnn-.35,tPil-.40,{z:118,y:446,bg:GI});
 et('guarda i pilastri',tPil-.25,tDim-.12,{z:104,y:446});et('dimagriscono!',tDim-.04,t5-.10,{z:122,y:446,bg:RO,c:CR});et('5 cm a ogni piano',t5-.02,tUna-.05,{z:100,y:446,bg:GI});
 et('una rivista spagnola',tRiv-.15,t58-.25,{z:92,y:446});et('nel 1958',t58-.15,tChi-.12,{z:128,y:446,bg:BL,c:CR});et('«cappellini»!',tCpp-.10,tEal-.15,{z:128,y:446,bg:GI});
 et('e sotto il cappello?',tCos-.15,tMa-.1,{z:98,y:446,bg:RO,c:CR});et('il bucato!',tIlB-.02,tLas-.1,{z:158,y:470,bg:RO,c:CR});et('ci sono i lavatoi',tLas+.35,tPos-.20,{z:104,y:446});et('e i panni stesi!',tPos-.05,tGiu-.25,{z:112,y:446,bg:GI});
 et('e giù?',tGiu-.12,tBar-.25,{z:160,y:456});et('le baracche',tBar-.15,tPro+.2,{z:128,y:446,bg:BL,c:CR});et('Vittorio De Sica',tVit-.06,tGir+.2,{z:110,y:446});et('gira un film',tGir+.28,tUsc-.05,{z:120,y:446,bg:GI});et('esce nel 1956',tUsc+.03,tDue-.10,{z:116,y:446,bg:RO,c:CR});
 et('due sposi…',tDue+.02,tFan-.05,{z:124,y:446});et('la casa in una notte!',tCa3-.25,tNas-.25,{z:90,y:446,bg:GI});et('di nascosto',tNas-.17,tSe-.05,{z:120,y:446,bg:BL,c:CR});et("all'alba…",tAlb-.05,tTe2-.42,{z:140,y:450});et("c'è il tetto!",tTe2-.05,tNon-.05,{z:128,y:446,bg:GI});et('nessuno li caccia più',tNon+.03,tDie2-.08,{z:88,y:446,bg:RO,c:CR});
 et('dietro, le torri',tVed-.15,tFil-.30,{z:112,y:446});pellicola(t);et('e il film si chiama…',tFil-.05,tTe3-.32,{z:88,y:446});if(t>tTe3-.30&&t<tNel-.05){g.save();g.globalAlpha=1-seg(t,tNel-.2,tNel-.05);C.lettere('IL TETTO',540,506,168,[RO,GI,BL],{max:860,t0:tTe3-.28,t:t,d:.03,balla:1});g.restore()}
 if(t<DUR-.34&&t>tNel-.1){C.strip('E nel tuo palazzo,',540,436,94,{a:seg(t,tNel+.02,tNel+.26),r:-.014});C.strip('i panni dove si stendono?',540,544,78,{a:seg(t,tPn2-.16,tPn2+.08),r:.010,bg:GI});C.strip('Scrivilo nei commenti',540,648,72,{a:seg(t,tStn+.42,tStn+.66),bg:INK,c:CR,r:-.008})}}
/* ---- burattini ---- */
function prepara(){g=C.K.g;tempo(0);S.terra(5);var ps=C.persona;B.nuv=C.nuvola();B.pic=AT.piccione();B.au1=AT.auto('#e2503a');B.au2=AT.auto('#f3e2b8');B.au3=AT.auto('#3a8a9a');
 var M=[['#2f6f9a','#f3b73b','#fdf6e6'],['#c4452f','#2f7a5a','#f3d27a'],['#24365e','#e07a4a','#8fc0c8'],['#2f7a45','#d42a1e','#f6e2b0']];
 var TC=[['#f4c766','#dda64c'],['#ec9c80','#d47c62'],['#9fc4cc','#7fa6b2'],['#b4cc8a','#93ae6a']],TN=[10,9,10,10];B.to=TC.map(function(c,i){return torre(c,TN[i],M[i])}).concat(TC.map(function(c,i){return torre(c,TN[i],M[i],1)}));
 B.ca=[['#b5583c','#4a2430'],['#a04a3a','#24365e'],['#c06a44','#5a2a2a']].map(function(c){return cappello(c[0],c[1])});B.ca=B.ca.concat([['#b5583c','#4a2430'],['#a04a3a','#24365e'],['#c06a44','#5a2a2a']].map(function(c){return cappello(c[0],c[1],1)}));
 B.pal=[['#e6cfa8','#b8694a',4,5],['#e0b8a0','#8a4a34',4,5],['#cfd4b4','#5a7a6a',4,5]].map(function(q,z){return C.palazzo({w:290,h:[560,500,610][z],c:q[0],tetto:q[1],n:q[2],piani:q[3],piatto:1})});
 B.fp=[C.palazzo({w:560,h:1330,c:'#e8a878',tetto:'#a8502f',n:3,piani:6,piatto:1,luce:function(i,j){return(i*3+j*5)%7===1}}),C.palazzo({w:560,h:1250,c:'#f0d08a',tetto:'#8a4a34',n:3,piani:6,piatto:1,luce:function(i,j){return(i*5+j*3)%7===2}})];
 function v(o,e,f){return ps(Object.assign({s:.66},o,e||{},f?{extra:f}:{}))}
 B.am=[{tipo:'giacca',c1:'#5a6a8a',c2:'#3a3244',c3:'#fdf6e6',hair:'corti',cap:'#2a1a12',pelle:1},{tipo:'giacca',c1:'#8a6a4a',c2:'#3a4a6a',c3:'#fdf6e6',crav:0,hat:'coppola',hair:'corti',cap:'#5a4636',pelle:0},{tipo:'gonna',c1:'#c2408a',c2:GI,hair:'lunghi',cap:'#3a1c18',pelle:0},{tipo:'gonna',c1:'#2f8a7a',c2:'#fffaf0',hair:'frangia',cap:'#c98a3a',pelle:3}].map(function(o){return[v(o),v(o,{occhi:'gioia',bocca:'ride'}),v(o,{occhi:'gioia'})]});
 B.bi=[v({tipo:'canotta',c1:'#e2503a',c2:'#3a4a6a',hair:'ricci',cap:'#2a1a12',pelle:1},{occhi:'gioia',bocca:'ride'}),v({tipo:'canotta',c1:'#f3e2b8',c2:'#6a4a3a',hair:'corti',cap:'#7a4a2a',pelle:0},{occhi:'gioia',bocca:'ride'})];
 B.op=[{tipo:'canotta',c1:'#fffaf0',c2:'#5a6a8a',hat:'coppola',hatc:'#d9b98a',hatc2:'#b8945a',hair:'corti',cap:'#3a241c',pelle:2},{tipo:'canotta',c1:'#cfe0e6',c2:'#7a5a3a',hat:'coppola',hatc:'#e6d2a8',hatc2:'#b89a62',hair:'corti',cap:'#1c1218',pelle:1}].map(function(o){return[v(o),v(o,{occhi:'gioia',bocca:'ride'})]});
 var gre=function(x){x.fillStyle='#fffaf0';x.beginPath();x.moveTo(172,430);x.lineTo(272,430);x.lineTo(300,700);x.lineTo(144,700);x.closePath();x.fill();x.strokeStyle='rgba(60,110,170,.5)';x.lineWidth=8;x.beginPath();x.moveTo(150,664);x.lineTo(296,664);x.stroke()};
 B.la=[{tipo:'gonna',c1:'#3a7ab0',c2:'#fffaf0',hair:'velo',cap:'#e2503a',pelle:0},{tipo:'gonna',c1:'#d9643a',c2:'#fffaf0',hair:'frangia',cap:'#2a1a18',pelle:1},{tipo:'gonna',c1:'#5a8a4a',c2:'#fffaf0',hair:'lunghi',cap:'#8a4a24',pelle:3},{tipo:'canotta',c1:'#fffaf0',c2:'#4a5a7a',hair:'corti',cap:'#2a1a12',pelle:1}].map(function(o){return[v(o,{},o.tipo==='gonna'?gre:null),v(o,{occhi:'gioia',bocca:'ride'},o.tipo==='gonna'?gre:null)]});
 var sci=function(x){x.fillStyle='#f3e2b8';x.beginPath();x.roundRect(168,300,108,34,14);x.fill();x.beginPath();x.moveTo(236,320);x.lineTo(278,330);x.lineTo(292,470);x.lineTo(246,470);x.closePath();x.fill();x.strokeStyle='rgba(160,60,40,.6)';x.lineWidth=6;[430,446].forEach(function(y){x.beginPath();x.moveTo(248,y);x.lineTo(288,y);x.stroke()})};
 var re={tipo:'giacca',c1:'#4a5262',c2:'#33303c',c3:'#fdf6e6',crav:0,hair:'corti',cap:'#d6d2cc',pelle:1};B.re=[v(re,{occhi:'gioia'},sci),v(re,{bocca:'ride'},sci)];
 B.sp=[{tipo:'canotta',c1:'#fffaf0',c2:'#5a4a3a',hair:'ricci',cap:'#1c1218',pelle:1},{tipo:'gonna',c1:'#e8c8a0',c2:RO,hair:'lunghi',cap:'#3a201a',pelle:0}].map(function(o){return[v(o),v(o,{occhi:'gioia',bocca:'ride'})]});
 var gu={tipo:'giacca',c1:'#3a5a4a',c2:'#2f4a3c',c3:'#3a5a4a',crav:0,hat:'coppola',hatc:'#2f4a3c',hatc2:'#1c2a24',hair:'corti',cap:'#2a1a12',pelle:0};B.gu=[v(gu),v(gu,{bocca:'o'})]}
function scena(t){TT=t;tempo(t);g=C.K.g;g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);S.vista(CAM,t,function(){mondo(t)});sopra(t);S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:tMa,prima:1,parla:tPag+.48-tMa,max:21});
})();
