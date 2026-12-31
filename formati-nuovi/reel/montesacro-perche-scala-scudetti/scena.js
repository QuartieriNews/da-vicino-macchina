/* Montesacro, Perché…?: la scalinata di via Tremiti che cambiava squadra. Un viaggio solo: la scala vista da viale Tirreno; giu' negli strati di vernice fino al 1983 (il piu' vecchio), poi si risale: 2000, 2001; di nuovo in strada, la scala sotto il telo; Leopardi; i versi dal basso verso l'alto; la cima con il mare; giu' a viale Tirreno. */
(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,V=S.V,TAU=Math.PI*2,PI=Math.PI,g,B={},TT=0;
var {tempo,CR,INK,GI,BO,RO,VE,BL,cerchio,rr,poli,forma,pieno,linea,scritta,con,et}=AT;
var DUR=66.6,GR='#f4b41f',RS='#a51f2e',AZ='#6fb9e6',BI='#fbf6ea',PT=['#c9bba6','#bfae98','#d2c5b0','#b9a892'];
function X(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().replace(/[.,:;?!«»"]/g,'')===w&&n--===0)return PAROLE[i][1];throw new Error('parola '+w)}
var tSca=X('scala'),tCam=X('cambiava'),tSqu=X('squadra'),tVia=X('è'),tTre=X('tremiti'),tQua=X('quasi'),tCen=X('cento'),tRip=X('ripidissimi'),tNel=X('nel'),t83=X('1983'),tRom=X('roma'),tFal=X('falcao'),tVin=X('vince'),tScu=X('scudetto'),tAlc=X('alcuni'),tDip=X('dipingono'),tGia=X('giallo'),tRos=X('rosso'),tN2=X('nel',1),t00=X('2000'),tVi2=X('vince',1),tLaz=X('lazio'),tPoc=X('pochi'),tGio=X('giorni'),tBia=X('bianca'),tAzz=X('azzurra'),tMa=X('ma'),tDur=X('dura'),tAnn=X('anno'),tN3=X('nel',2),t01=X('2001'),tVi3=X('vince',2),tRo2=X('roma',1),tRid=X('ridipinge'),tTut=X('tutto'),tE=X('e',6),tDop=X('dopo'),tCh=X('di',4),tDiv=X('diventata'),tMa2=X('ma',1),tPag=X('pagina'),tGi=X('giacomo'),tLeo=X('leopardi'),t21=X('2021'),tLun=X('lungo'),tRes=X('restauro'),tSui=X('sui'),tInf=X("l'infinito"),tVer=X('verso'),tOgn=X('ogni'),tQuT=X('quattro'),tSc2=X('scalini'),tPer=X('per'),tLeg=X('leggerlo'),tToc=X('tocca'),tSal=X('salire'),tSem=X('sempre'),tErm=X("quest'ermo"),tCol=X('colle'),tCo2=X('colle',1),tPie=X('piedi'),tUlt=X("l'ultimo"),tFin=X('finisce'),tMar=X('mare'),tESc=X('scala',2),tGua=X('guarda'),tPar=X('parte'),tVil=X('viale'),tTir=X('tirreno'),tTu=X('tu'),tQue=X('quella'),tDi=X('colore'),tRic=X('ricordi');
if(!(tE>tTut&&tE<tDop+.01))tE=tDop-.1;
/* ---- i gradini, dal basso in alto ---- */
function gradini(N,h0,w0,kk){var a=[],y=0,i;for(i=0;i<=N;i++){var k=Math.pow(kk,i/N);a.push({y:-y,k:k,w:w0*k,h:h0*k});y+=h0*k}return a}
var GG=gradini(60,54,470,.40),HG=-GG[60].y,GP=gradini(22,50,400,.50),HP=-GP[22].y;
function su(G,u){var i=clamp(Math.floor(u),0,G.length-1),j=Math.min(i+1,G.length-1),f=u-i;return{y:lerp(G[i].y,G[j].y,f),k:lerp(G[i].k,G[j].k,f),w:lerp(G[i].w,G[j].w,f)}}
function YU(u){return su(GG,u).y}
/* quota delle stanze nella vernice */
var R3=1720,R2=3420,R1=5120,HS=660,LS=[[300,600,'grigio'],[600,2560,'roma'],[2560,4260,'lazio'],[4260,6100,'roma']];
var CIMA=-HG;
var CAM=[[0,[0,-930,.60]],[tCam,[0,-960,.625],'sine'],[tVia-.30,[0,-990,.66],'sine'],
 [tVia+.40,[-350,-360,1.12],'io'],[tQua-.10,[-330,-372,1.20],'sine'],[tRip+.10,[0,CIMA+210,1.12],'io'],[tNel-.38,[0,CIMA+150,1.22],'sine'],
 [tNel+.95,[0,R1,.90],'io'],[tVin,[0,R1-6,.93],'sine'],[tAlc-.10,[0,R1-20,.99],'sine'],[tDip+.35,[0,R1+4,.96],'sine'],[tN2-.25,[0,R1-10,.92],'sine'],
 [tN2+.95,[0,R2,.90],'io'],[tPoc-.10,[0,R2-8,.94],'sine'],[tGio+.75,[0,R2-14,1.0],'sine'],[tBia+.40,[0,R2+4,.95],'sine'],[tMa+.1,[0,R2-4,.95],'sine'],[tAnn+.15,[-70,R2+60,1.10],'io'],[tN3-.10,[-74,R2+56,1.12],'sine'],
 [tN3+.85,[0,R3,.90],'io'],[tVi3+.3,[0,R3-4,.94],'sine'],[tRid-.10,[-10,R3-10,.99],'sine'],[tE-.28,[0,R3-20,.94],'sine'],
 [tE+.75,[0,-545,.86],'io'],[tMa2+.3,[0,-525,.93],'sine'],[tGi-.35,[0,-500,1.0],'sine'],
 [tGi+.30,[0,-430,1.10],'io'],[t21-.25,[0,-440,1.22],'sine'],[t21+.40,[0,-930,.62],'io'],[tRes+.1,[0,-900,.66],'sine'],[tSui+.55,[0,-470,1.02],'io'],[tInf+.45,[0,-600,.98],'sine'],
 [tVer+.15,[0,-170,1.20],'io'],[tSc2+.2,[0,-182,1.26],'sine'],[tSal+.1,[14,-262,1.14],'sine'],
 [tSem+.12,[0,20,1.40],'io'],[tCol+.25,[0,14,1.50],'sine'],[tCo2-.10,[60,YU(25)-130,1.24],'io'],[tPie+.10,[50,YU(47)-110,1.50],'sine'],
 [tUlt+.40,[0,CIMA+40,1.72],'io'],[tFin+.15,[0,CIMA+26,1.80],'sine'],[tMar+.05,[0,CIMA-130,1.30],'io'],[tESc-.05,[0,CIMA-140,1.36],'sine'],
 [tPar-.10,[0,-700,.95],'io'],[tVil+.05,[190,-350,1.12],'io'],[tTu-.30,[200,-360,1.18],'sine'],[tTu+.45,[0,-890,.63],'io'],[DUR-.36,[0,-930,.60],'sine'],[DUR,[0,-930,.60],'sine']];
function luce(x,y,r,c,a){a=clamp(a===undefined?1:a);if(a<=0)return;g.save();g.globalAlpha*=a;var q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.replace(/,[^,]*\)$/,',0)'));g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
/* mani di vernice: {t:quando parte dal primo gradino,d:quanto ci mette ad arrivare in cima,f:gradino->colore} */
var pietra=function(i){return PT[i%4]},roma=function(i){return i%2?RS:GR},lazio=function(i){return i%2?AZ:BI},bianco=function(i){return i%4?'#f6efe0':'#fffaf0'};
function mano(t,d,f,o){return Object.assign({t:t,d:d,f:f},o||{})}
function colore(i,N,t,M){var c=M[0].f(i),n=null,p=0,j;for(j=1;j<M.length;j++){var m=M[j],q=m.f(i);if(!q)continue;p=seg(t,m.t+m.d*i/N,m.t+m.d*i/N+.16);if(p>=1){c=q;n=null}else if(p>0){n=q;break}else break}return[c,n,p]}
/* la scala vista da davanti; oy=quota della base in coordinate di mondo (per saltare i gradini fuori vista) */
function scala(G,t,M,oy,o){o=o||{};var N=G.length-1,i,y0=V.y0-oy,y1=V.y1-oy;
 /* fianchi in muratura */
 forma(poli([-G[0].w-62,6,-G[N].w-30,G[N].y,-G[N].w,G[N].y,-G[0].w,6]),o.muro||'#e6d3ae',10,0);forma(poli([G[0].w+62,6,G[N].w+30,G[N].y,G[N].w,G[N].y,G[0].w,6]),o.muro2||'#cdb48c',10,0);
 for(i=N-1;i>=0;i--){var q=G[i],n=G[i+1];if(q.y<y0-80||n.y>y1+40)continue;var r=q.h*.76,yr=q.y-r,c=colore(i,N,t,M);
  g.fillStyle='#fff3d8';g.beginPath();g.moveTo(-q.w,yr);g.lineTo(q.w,yr);g.lineTo(n.w,n.y);g.lineTo(-n.w,n.y);g.fill();
  g.fillStyle=c[0];g.fillRect(-q.w,yr,2*q.w,r+1);if(c[1]){g.fillStyle=c[1];var w=2*q.w*c[2];g.fillRect(i%2?q.w-w:-q.w,yr,w,r+1)}
  g.fillStyle='rgba(40,14,30,.26)';g.fillRect(-q.w,yr,2*q.w,Math.max(2,r*.16));g.fillStyle='rgba(255,255,255,.20)';g.fillRect(-q.w,yr+r*.78,2*q.w,r*.12)}
 /* luce da sinistra, ombra a destra */
 g.fillStyle='rgba(60,20,50,.10)';g.beginPath();g.moveTo(G[0].w*.35,6);g.lineTo(G[N].w*.35,G[N].y);g.lineTo(G[N].w,G[N].y);g.lineTo(G[0].w,6);g.fill()
 /* corrimano */;[-1,1].forEach(function(m){linea([m*(G[0].w+30),-96,m*(G[N].w+15),G[N].y-40],BO,17);linea([m*(G[0].w+30),-96,m*(G[N].w+15),G[N].y-40],'#4a5a55',9);for(var j=0;j<=N;j+=Math.round(N/7)){var z=G[j];linea([m*(z.w+30*z.k+4),z.y,m*(z.w+30*z.k+4),z.y-94*z.k],'#4a5a55',8*z.k+2)}})
 /* la pennellessa che corre davanti alla vernice */;M.forEach(function(m){if(m.no||m.t===undefined)return;var u=(t-m.t)/m.d*N;if(u<-1||u>N+.5)return;var z=su(G,clamp(u,0,N)),x=Math.sin(u*.9)*z.w*.72;pennellessa(x,z.y-10*z.k,(.72*z.k+.28)*(o.kp||1),m.c||m.f(Math.floor(clamp(u,0,N-1))),Math.cos(u*.9)*.35)})}
/* pennello grande, la punta nell'origine */
function pennellessa(x,y,k,c,r){con(x,y,{k:k,r:r},function(){forma(P('M-14 -150 C-20 -230 -26 -300 -12 -330 C-4 -346 14 -346 20 -330 C32 -300 26 -230 18 -150 Z'),'#c98a4a',10);forma(rr(-66,-158,132,54,5),'#aeb6c0',10);pieno(rr(-66,-146,132,8),'rgba(255,255,255,.6)');forma(P('M-62 -106 L62 -106 C70 -60 62 -20 48 2 C30 -10 18 14 2 4 C-16 14 -30 -8 -46 4 C-62 -20 -70 -60 -62 -106 Z'),'#f0dcb0',9);pieno(P('M-65 -62 L65 -62 C66 -30 58 -12 48 2 C30 -10 18 14 2 4 C-16 14 -30 -8 -46 4 C-58 -12 -66 -30 -65 -62 Z'),c)})}
function pennello(m,a,c,k){con(m[0],m[1],{r:a,k:k||1.7},function(){linea([0,20,0,-96],BO,26);linea([0,20,0,-96],'#c98a4a',14);forma(rr(-19,-122,38,30,3),'#aeb6c0',8,0);forma(P('M-19 -122 L19 -122 C24 -150 14 -172 0 -184 C-14 -172 -24 -150 -19 -122 Z'),c,8,0)})}
function secchio(x,y,k,c){con(x,y,{k:k},function(){g.strokeStyle='#6a7480';g.lineWidth=6;g.beginPath();g.arc(0,-78,48,PI,TAU);g.stroke();forma(P('M-50 -80 L50 -80 L38 0 L-38 0 Z'),'#c3ccd4',9);forma(cerchio(0,-80,50,13),c,7,0);pieno(P('M14 -72 C30 -70 34 -40 26 -22 C18 -34 16 -50 14 -72 Z'),c)})}
/* scudetto tricolore dipinto e pallone */
function scudo(x,y,k,r){con(x,y,{k:k,r:r||0},function(){var p=P('M-92 -110 L92 -110 L92 10 C92 74 40 112 0 134 C-40 112 -92 74 -92 10 Z');forma(p,'#fffaf0',17);g.save();g.clip(p);pieno(rr(-92,-120,61,270),'#2f8a4a');pieno(rr(31,-120,61,270),'#d2322a');pieno(rr(-92,-120,30,270),'rgba(255,255,255,.12)');g.restore()})}
function palla(x,y,r,a){con(x,y,{r:a,k:r/50},function(){forma(cerchio(0,0,50),'#fffdf6',9);var i;pieno(poli([0,-18,17,-5,11,15,-11,15,-17,-5]),INK);for(i=0;i<5;i++){var q=i*TAU/5-PI/2;linea([Math.cos(q)*18,Math.sin(q)*18,Math.cos(q)*34,Math.sin(q)*34],INK,4);pieno(poli([Math.cos(q-.24)*49,Math.sin(q-.24)*49,Math.cos(q)*33,Math.sin(q)*33,Math.cos(q+.24)*49,Math.sin(q+.24)*49]),INK)}})}
/* il pallone rimbalza giu' per la scala da t0 */
function rotola(G,t,t0,d,x0,x1){var u=seg(t,t0,t0+d);if(u<=0||u>=1)return;var N=G.length-1,n=lerp(N,0,u),z=su(G,n),b=Math.abs(Math.sin(u*PI*7))*120*z.k;palla(lerp(x0*z.k,x1,u)*1,z.y-46*z.k-b,48*z.k,u*26)}
function bandiera(x,y,k,t,c1,c2,i){con(x,y,{k:k,r:Math.sin(t*3.4+i)*.20},function(){linea([0,0,0,-330],BO,20);linea([0,0,0,-330],'#8a5a31',11);[[c1,0],[c2,1]].forEach(function(q){var p=new Path2D(),j,h=62;p.moveTo(4,-326+q[1]*h);for(j=0;j<=8;j++)p.lineTo(4+j*24,-326+q[1]*h+Math.sin(t*9-j*.8+i)*j*2.2);for(j=8;j>=0;j--)p.lineTo(4+j*24,-326+(q[1]+1)*h+Math.sin(t*9-j*.8+i)*j*2.2);p.closePath();forma(p,q[0],8,q[1]?0:1)})})}
/* ---- in superficie ---- */
var CIELI=[['#4d9ec4','#a9dbe0','#fbe7b6'],['#e0705a','#f5a55f','#ffe0a0']];
function cielo(t){var q=g.createLinearGradient(0,-3400,0,60),s=seg(t,tCo2,tUlt+.5)*(1-seg(t,tPar,tVil));q.addColorStop(0,'#3f8fc0');q.addColorStop(.5,'#9fd8e0');q.addColorStop(1,'#fdeabc');g.fillStyle=q;g.fillRect(V.x0-30,V.y0-30,V.x1-V.x0+60,Math.max(0,90-V.y0));if(s>0){g.save();g.globalAlpha=s;q=g.createLinearGradient(0,-3300,0,-1500);q.addColorStop(0,'#d9605a');q.addColorStop(.55,'#f7a45c');q.addColorStop(1,'#ffe3a0');g.fillStyle=q;g.fillRect(V.x0-30,V.y0-30,V.x1-V.x0+60,Math.max(0,90-V.y0));g.restore()}
 var sx=V.c[0]*.6+330,sy=CIMA-330+s*250;luce(sx,sy,520,'rgba(255,240,170,.9)',.9);forma(cerchio(sx,sy,120),'#ffe07a',12,0);
 for(var i=0;i<6;i++){var W=3400,x=(((i*640+t*46)%W)+W)%W-1700+V.c[0]*.4;C.put(B.nuv,x,CIMA-260+((i*311)%900),{k:1.0+(i%3)*.25})}}
var CASE=[[-1720,-60,3,1.15],[-1330,-30,0,1.1],[-960,-20,1,1.05],[960,-20,2,1.05],[1330,-30,1,1.1],[1720,-60,0,1.15]],ALTE=[[-1180,-1010,2,.80],[-900,-1230,0,.72],[-660,-1590,1,.60],[1180,-1010,1,.80],[900,-1230,3,.72],[660,-1590,2,.60]],TOP=[[-620,3,.55],[-420,1,.52],[-230,2,.50],[230,0,.50],[420,2,.52],[620,1,.55]];
function colleVerde(){/* il colle: due piani di verde che salgono ai lati della scala */
 var cx=V.c[0];g.save();g.translate(cx*.12,0);forma(poli([-2600,40,-2600,-900,-1500,-1500,-700,CIMA-20,700,CIMA-20,1500,-1500,2600,-900,2600,40]),'#8fb36a',0,0);g.restore();
 ALTE.forEach(function(q){C.put(B.pal[q[2]],q[0]+cx*.08,q[1]+90,{k:q[3]})});
 forma(P('M-2600 40 L-2600 -420 C-1900 -620 -1500 -700 -1160 -860 C-900 -1040 -560 -1500 -330 '+(CIMA+10)+' L330 '+(CIMA+10)+' C560 -1500 900 -1040 1160 -860 C1500 -700 1900 -620 2600 -420 L2600 40 Z'),'#5f9450',12,0);
 forma(P('M-2600 40 L-2600 -220 C-1700 -330 -1100 -470 -760 -760 C-600 -960 -420 -1500 -300 '+(CIMA+30)+' L300 '+(CIMA+30)+' C420 -1500 600 -960 760 -760 C1100 -470 1700 -330 2600 -220 L2600 40 Z'),'#47803f',10,0)}
var ALB=[[-590,-1180,.42,0],[600,-1120,.44,1],[-470,-1610,.32,1],[480,-1640,.32,0],[-800,-620,.60,1],[820,-640,.60,0],[-690,-250,.70,0],[720,-240,.72,1]];
function alberi(t){ALB.forEach(function(a,i){if(a[1]<V.y0-300||a[1]-620*a[2]>V.y1)return;C.put(a[3]?B.pino:B.pio,a[0],a[1],{k:a[2]*1.25,r:Math.sin(t*1.3+i)*.02})})}
function targa(x,y,a,b,k,p){con(x,y,{k:k*p},function(){forma(rr(-150,-74,300,148,5),'#fffaf0',14);g.strokeStyle='#8a8478';g.lineWidth=5;g.strokeRect(-138,-62,276,124);scritta(a,0,-10,'50px Abr',INK);scritta(b,0,44,'50px Abr',INK)})}
var W1=mano(-.75,1.5,roma),MG=function(t){
 if(t<tVia+.1)return[{f:lazio},W1,mano(tSca-.12,.85,lazio),mano(tCam+.05,.85,roma)];
 if(t<tE-.4)return[{f:roma},mano(tVia-.30,.45,pietra,{no:1})];
 if(t<tVil)return[{f:bianco}];
 var f=t-tTu;return[{f:bianco},mano(tQue-.10,.60,roma),mano(tDi-.35,.60,lazio),mano(tRic-.10,.75,roma)]};
/* i versi: uno ogni quattro gradini, dal basso */
var VS=["Sempre caro mi fu quest'ermo colle,",'e questa siepe, che da tanta parte',"dell'ultimo orizzonte il guardo esclude.",'Ma sedendo e mirando, interminati','spazi di là da quella, e sovrumani','silenzi, e profondissima quïete','io nel pensier mi fingo; ove per poco','il cor non si spaura. E come il vento','odo stormir tra queste piante, io quello','infinito silenzio a questa voce',"vo comparando: e mi sovvien l'eterno,",'e le morte stagioni, e la presente','e viva, e il suon di lei. Così tra questa',"immensità s'annega il pensier mio:","e il naufragar m'è dolce in questo mare."];
function versi(t){if(t<tSui||t>tQue+.1)return;VS.forEach(function(s,j){var i=j*4,q=GG[i],r=q.h*.76,a=tSui+.15+j*.125,p=seg(t,a,a+.30);if(p<=0||q.y<V.y0-60||q.y-q.h>V.y1+20)return;var z=r*.92;g.save();g.beginPath();g.rect(-q.w,q.y-q.h-10,2*q.w*p,q.h+30);g.clip();g.font=z+'px Abr';g.textAlign='center';g.textBaseline='alphabetic';var y=q.y-r*.24;
  var acceso=j===0&&t>tSem-.1&&t<tCo2+.2||j===14&&t>tUlt+.1&&t<tPar;if(acceso){g.fillStyle=j?'#bfe3f2':'#ffe08a';g.fillRect(-q.w,q.y-r,2*q.w*(j?1:seg(t,tSem-.1,tSem+.2)),r)}
  g.fillStyle=j===14&&acceso?'#14507a':INK;g.fillText(s,0,y);
  if(j===0&&acceso){var T=[tSem,X('caro'),X('mi'),X('fu'),tErm,tCol],W=s.split(' '),x=-g.measureText(s).width/2;g.textAlign='left';W.forEach(function(w,n){if(t>T[n]-.04){g.fillStyle=RO;g.fillText(w,x,y)}x+=g.measureText(w+' ').width})}
  g.restore()})}
/* il telo del restauro, con il punto interrogativo */
function telo(t){if(t<tE-.4||t>tLeo+.4)return;var c=E.i(seg(t,tGi-.12,tGi+.42)),y1=lerp(GG[50].y,-40,c),z=su(GG,50*(1-c)),w1=z.w+50,p=new Path2D(),i,n=10;if(c>=1)return;p.moveTo(-w1,y1);for(i=1;i<=n;i++)p.lineTo(-w1+2*w1*i/n,y1+(i%2?16:0));p.lineTo(GG[1].w+40,-20);for(i=n;i>=0;i--)p.lineTo(-GG[1].w-40+2*(GG[1].w+40)*i/n,-20+Math.sin(t*4+i*1.3)*13+(i%2?-22:0));p.closePath();forma(p,'#e9e2d2',15);g.save();g.clip(p);for(i=-4;i<5;i++){g.fillStyle=i%2?'rgba(90,70,110,.10)':'rgba(255,255,255,.35)';g.beginPath();g.moveTo(i*w1/4.5,y1);g.lineTo((i+1)*w1/4.5,y1);g.lineTo((i+1)*118+Math.sin(t*3+i)*22,0);g.lineTo(i*118+Math.sin(t*3+i+1)*22,0);g.fill()}g.restore();
 if(c<.35){var e=E.back(seg(t,tCh-.15,tCh+.18));var sp=1-E.i(seg(t,tGi-.28,tGi-.06));con(0,-570,{k:2.5*e*sp,r:Math.sin(t*2.2)*.07},function(){AT.domanda(1,0,0,0)});[[-250,-420,.8,.3],[255,-470,.9,-.3]].forEach(function(q,i){con(q[0],q[1]+Math.sin(t*3+i*2)*14,{k:q[2]*E.back(seg(t,tDiv-.25+i*.12,tDiv+.05+i*.12))*sp,r:q[3]},function(){AT.domanda(1,0,0,0)})})}}
function ponteggio(t){var a=E.back(seg(t,tE-.2,tE+.35)),b=E.i(seg(t,tSui-.5,tSui)),k=a*(1-b);if(t<tE-.3||k<=0.01)return;[-1,1].forEach(function(m){con(m*(560+300*b),6,{sy:k},function(){var i;[-52,52].forEach(function(x){linea([x,0,x,-1180],BO,22);linea([x,0,x,-1180],'#e0a53a',12)});for(i=0;i<5;i++){linea([-52,-i*236,52,-(i+1)*236],'#c2852a',8);forma(rr(-84,-(i+1)*236-12,168,22,3),'#a8703f',7)}})})}
/* mare in cima e in basso */
function onde(t,y,x0,x1,a,h){[['#2f7fb0',26,1.0,0],['#4fa3cc',22,-1.3,30],['#8fd0e4',16,1.7,62]].forEach(function(q,i){C.striscia(x0,x1,y+q[3]*a,h,q[0],function(x){return -Math.abs(Math.sin(x/92+t*q[2]*1.6+i))*q[1]*a},{bordo:7,om:.14,st:18})})}
function barchetta(x,y,k,r){con(x,y,{k:k,r:r},function(){forma(poli([-58,-34,0,-120,58,-34]),'#fffdf6',9);pieno(poli([0,-120,58,-34,0,-34]),'#dfe6ee');forma(P('M-104 -44 L104 -44 L64 14 L-64 14 Z'),'#fffdf6',9);pieno(P('M0 -44 L104 -44 L64 14 L0 14 Z'),'#e3e9f0')})}
function pesce(x,y,k,r,c){con(x,y,{k:k,r:r},function(){forma(poli([-40,0,-82,-32,-82,32]),c,8);forma(cerchio(0,0,58,30),c,9);pieno(cerchio(28,-8,8),'#fff');pieno(cerchio(30,-8,4.5),INK);linea([4,-18,0,0,4,18],'rgba(255,255,255,.6)',5)})}
function cima(t){/* terrazza in alto */var z=GG[60];forma(rr(-330,z.y-16,660,30,3),'#f3e4c2',9,0);TOP.forEach(function(q){if(!(t>tCo2&&t<tPar+.3))C.put(B.pal[q[1]],q[0],z.y-6,{k:q[2]})});[-265,265].forEach(function(x){PZ.lampione(x,z.y-8,.40,{luce:t>tCo2&&t<tPar})});
}
function mareAlto(t){var z=GG[60],a=E.o(seg(t,tUlt-.2,tFin+.1))*(1-seg(t,tPar-.2,tPar+.15)),b=E.o(seg(t,tFin-.15,tMar+.1));if(a<=0)return;var y=z.y+20-(90+110*b)*a;onde(t,y,V.x0-60,V.x1+60,.5+.5*b,520);if(b>0)barchetta(Math.sin(t*1.1)*110+20,y-14+Math.sin(t*2.6)*9,.80*E.back(b),Math.sin(t*2.2)*.10);PZ.uccelli(4,-190,z.y-430,t,'#fffaf0')}
function gente(t){/* chi sta ai piedi della scala */
 var i,Fa=t<tVia+.3||t>tTu-.12;
 if(Fa){[[-405,0],[-265,1],[300,2],[430,3]].forEach(function(q,j){var lz=j>1,s=(j%2?-.2:.2),sal=t*8+j;C.attore((lz?B.lz:B.rm)[j%2][1],q[0],34+(j%2)*18,[410,360,365,415][j],{passo:sal,b1:2.6+Math.sin(t*7+j)*.35,b2:-.75+Math.sin(t*7+j)*.35,l:165,r:s*.12,mano:function(gg,m1,m2){pennello(j<2?m1:m2,Math.sin(t*7+j)*.3,lz?AZ:(j?RS:GR),1.5)}})});
  secchio(-130,46,.92,GR);secchio(-30,58,.92,RS);secchio(90,52,.92,AZ)}
 if(t>tE-.3&&t<tGi+.9){var v=1-E.i(seg(t,tGi+.05,tGi+.5));[[-430,0,0],[430,1,1]].forEach(function(q,j){C.attore((j?B.lz:B.rm)[0][t>tGi-.1?1:0],q[0]+(j?1:-1)*(1-v)*420,30,470,{mir:!!j,b1:2.3+Math.sin(t*3+j)*.12,b2:-.55+Math.sin(t*2.6+j)*.14,l:160,r:Math.sin(t*2+j)*.03})})}}
function leopardi(t){if(t<tGi-.05||t>tSui+.5)return;var e=E.back(seg(t,tGi+.12,tGi+.45)),v=E.io(seg(t,t21-.2,t21+.6));con(0,0,{},function(){if(t<t21)C.raggi;var x=0-v*330,gi=t<t21;luce(x,-300,460,'rgba(255,240,170,.95)',.85*e*(1-v));C.attore(B.leo[t>tLeo+.2?1:0],x,34,lerp(620,430,v),{sy:e,b1:2.25+Math.sin(t*3)*.08,b2:gi?-.62+Math.sin(t*5)*.10:.9,l:170,r:Math.sin(t*2.4)*.03,mano:function(gg,m1,m2){if(gi)con(m2[0],m2[1]-20,{r:.15+Math.sin(t*5)*.1,k:.62},function(){forma(rr(-90,-150,180,230,6),'#7a2a3a',12);pieno(rr(-90,-150,26,230),'rgba(0,0,0,.2)');scritta('L’infi-',14,-60,'44px Abr',GI);scritta('nito',14,-8,'44px Abr',GI)})}});
  if(t<t21+.3)palla(x+190+Math.sin(t*4)*20,-26-Math.abs(Math.sin(t*5.2))*90,52,t*4)})}
/* chi scrive i versi */
function artista(t){if(t<tSui-.45||t>tVer+.1)return;var u=clamp((t-tSui-.15)/.125*4,0,46),z=su(GG,u),e=E.back(seg(t,tSui-.42,tSui-.1))*(1-seg(t,tVer-.2,tVer+.1));C.attore(B.art,z.w*.80,z.y+6,400*z.k+20,{mir:true,sy:e,passo:t*9,b1:2.7+Math.sin(t*14)*.35,b2:1.2,l:170,mano:function(gg,m1){pennello(m1,-.5+Math.sin(t*14)*.4,INK,1.5)}})}
/* chi sale: u = gradino */
function chiSale(t){if(t<tPer-.3||t>tFin+.6)return;var u=key([[tPer-.3,-1],[tLeg,0,'sine'],[tSal+.2,2.6,'sine'],[tSem+.1,3,'sine'],[tCol+.2,4,'sine'],[tCo2-.10,25,'sine'],[tPie+.10,47,'sine'],[tUlt+.35,57,'sine'],[tFin+.4,60,'sine']],t),z=su(GG,Math.max(0,u)),st=t>tCo2-.3,mo=t<tSal+.3||t>tCol+.2,x=.84*z.w;
 C.attore(B.sal[st?1:0],x,z.y+4,430*z.k,{passo:mo?t*10:0,b1:2.0+Math.sin(t*10)*.5,b2:1.0-Math.sin(t*10)*.5,l:165,r:st?.10:.03});
 if(st&&t<tUlt+.3)for(var i=0;i<5;i++){var q=(t*1.7+i/5)%1;g.save();g.globalAlpha=1-q;con(x+(i-2)*36*z.k*(1+q),z.y-(400+q*80)*z.k+q*q*60,{k:z.k*1.1,r:(i-2)*.3},function(){pieno(P('M0 -20 C14 0 14 14 0 16 C-14 14 -14 0 0 -20 Z'),'#7cc8ea')});g.restore()}}
function conta(t){/* 1 2 3 4 sui gradini */[1,2,3,4].forEach(function(n,i){var q=GG[i+1],a=tOgn-.05+i*.17,e=E.back(seg(t,a,a+.2))*(1-seg(t,tPer-.05,tPer+.15));if(e>0)con(-330*q.k+0,q.y-q.h*.38,{k:e},function(){forma(cerchio(0,0,33),n===4?RO:GI,9);scritta(String(n),0,16,'46px Abr',n===4?CR:INK)})})}
function strada(t){pieno(rr(V.x0-40,2,V.x1-V.x0+80,72),'#e2d2b2');pieno(rr(V.x0-40,2,V.x1-V.x0+80,10),'rgba(255,255,255,.5)');for(var x=Math.floor((V.x0-60)/130)*130;x<V.x1+60;x+=130)pieno(rr(x,10,5,62),'rgba(90,60,50,.3)');pieno(rr(V.x0-40,74,V.x1-V.x0+80,120),'#5a5a6c');for(x=Math.floor((V.x0-60)/190)*190;x<V.x1+60;x+=190)pieno(rr(x,128,100,10),'rgba(255,246,214,.8)');
 [[1,716,-430,1],[0,-24,520,0],[2,1336,520,0]].forEach(function(q){var W=5200,x=(((q[1]+q[2]*t+2600)%W)+W)%W-2600;C.put(B.au[q[0]],x,q[3]?142:186+Math.sin(t*17+x*.01)*2,{k:1.02,mir:!!q[3]})})}
function superficie(t){cielo(t);mareAlto(t);colleVerde();cima(t);con(0,0,{},function(){alberi(t);scala(GG,t,MG(t),0);versi(t);conta(t)});CASE.forEach(function(q){C.put(B.pal[q[2]],q[0],16,{k:q[3]})});
 if(t<tVia+1.8)rotola(GG,t,-.55,2.3,-60,150);
 ponteggio(t);telo(t);artista(t);chiSale(t);
 targa(-640,-330,'VIA','TREMITI',1.05,t<tNel+.5&&t>tVia-.5?E.back(seg(t,tVia-.1,tVia+.3)):t>tE&&t<tTu+1?1:0);
 var tv=t>tPar-.4?E.back(seg(t,tVil-.15,tVil+.18)):0;
 /* il mare arriva ai piedi della scala */var m=E.back(seg(t,tPar+.05,tVil+.2))*(1-seg(t,tQue-.25,tQue+.15));
 strada(t);gente(t);leopardi(t);
 if(m>0){onde(t,60-150*m,V.x0-60,V.x1+60,Math.max(.01,m),130+150*m);barchetta(-120+Math.sin(t*1.3)*70,40-110*m,1.1*m,Math.sin(t*2.4)*.12);[[60,0,'#f0904a'],[430,.45,'#f3b73b']].forEach(function(q,i){var u=((t-tVil+.2)*.9+q[1])%1;if(t>tVil-.15)pesce(q[0]+u*190,-70-Math.sin(u*PI)*230,1.05*m,-1.0+u*2.0,q[2])})}
 if(tv>0&&t<tTu+.5)con(430,40,{sy:1},function(){linea([0,0,0,-560*tv],BO,28);linea([0,0,0,-560*tv],'#4a5a55',16);targa(0,-560,'VIALE','TIRRENO',1.35,tv)})}
/* ---- gli strati di vernice ---- */
function strato(y0,y1,tipo,n){if(!S.vede(y0-160,y1+40))return;var c=tipo==='roma'?[RS,'#c23036',GR]:tipo==='lazio'?['#4f9fd2',AZ,BI]:['#a39c98','#b3aca6','#c7c0b8'],i,x,q=new Path2D();
 q.moveTo(V.x0-40,y1+60);q.lineTo(V.x0-40,y0);for(x=Math.floor((V.x0-40)/110)*110;x<V.x1+110;x+=110){var h=60+Math.abs(((x*13+n*977)%1000)/1000)*110;q.lineTo(x+14,y0);q.lineTo(x+20,y0-6);q.quadraticCurveTo(x+55,y0-26,x+92,y0-6);q.lineTo(x+110,y0)}q.lineTo(V.x1+60,y1+60);q.closePath();g.save();g.fillStyle=c[0];g.fill(q);g.clip(q);
 /* pennellate: strisce larghe, ondulate, che scorrono piano */for(i=Math.floor((Math.max(y0,V.y0)-200)/150);i*150<Math.min(y1,V.y1)+150;i++){var Y=i*150+((TT*4)%300)*(tipo==='grigio'?0:1),k=((i%2)+2)%2;g.fillStyle=k?c[2]:c[1];g.beginPath();g.moveTo(V.x0-20,Y);for(x=V.x0-20;x<=V.x1+60;x+=50)g.lineTo(x,Y+Math.sin(x/170+i*1.7)*20);for(x=V.x1+60;x>=V.x0-20;x-=50)g.lineTo(x,Y+(k?70:104)+Math.sin(x/150+i*2.1)*17);g.fill();g.strokeStyle='rgba(255,255,255,.16)';g.lineWidth=5;for(var j=0;j<3;j++){g.beginPath();for(x=V.x0-20;x<=V.x1+60;x+=50)g.lineTo(x,Y+18+j*20+Math.sin(x/170+i*1.7)*20);g.stroke()}}g.restore();
 /* la vernice dello strato sopra che cola */}
function colate(y,c,n){if(!S.vede(y-60,y+260))return;var x,p=new Path2D();p.moveTo(V.x0-60,y-46);for(x=Math.floor((V.x0-60)/96)*96;x<V.x1+100;x+=96){var h=46+Math.abs(((x/96*379+n*211)%97)/97)*150+Math.sin(TT*1.5+x)*9;p.lineTo(x+8,y);p.lineTo(x+14,y+h-26);p.quadraticCurveTo(x+34,y+h+22,x+54,y+h-26);p.lineTo(x+60,y);p.quadraticCurveTo(x+78,y+18,x+96,y)}p.lineTo(V.x1+100,y-46);p.closePath();g.save();g.translate(6,14);g.fillStyle='rgba(28,10,30,.30)';g.fill(p);g.restore();g.strokeStyle=BO;g.lineWidth=11;g.stroke(p);g.fillStyle=c;g.fill(p)}
function pozzo(){if(!B.pz){B.pz=new Path2D();B.pz.moveTo(0,372);B.pz.bezierCurveTo(0,640,120,760,0,R3-HS+60);B.pz.moveTo(0,R3+HS-60);B.pz.lineTo(0,R2-HS+60);B.pz.moveTo(0,R2+HS-60);B.pz.lineTo(0,R1-HS+60)}S.buco(B.pz,330,{b:'#fdf6e6',c:'#2c1720'});g.save();g.strokeStyle='#f3dfb4';g.lineWidth=250;g.lineCap='butt';g.setLineDash([20,34]);g.stroke(B.pz);g.setLineDash([8,46]);g.strokeStyle='rgba(120,60,50,.5)';g.lineDashOffset=-20;g.stroke(B.pz);g.restore()}
function anno(y,s,t,b,c){if(!S.vede(y-200,y+200))return;[-1,1].forEach(function(m){con(m*395,y,{r:m*.05+Math.sin(t*2+m)*.02},function(){forma(rr(-128,-58,256,116,8),b,13);scritta(s,0,34,'96px Abr',c)})})}
function stanza(Y,p,c1,c2,f){if(!S.vede(Y-HS-140,Y+HS+140))return;g.save();g.lineJoin='round';g.strokeStyle='rgba(16,5,10,.45)';g.lineWidth=60;g.stroke(p);g.strokeStyle=BO;g.lineWidth=34;g.stroke(p);var q=g.createLinearGradient(0,Y-HS,0,Y+HS);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fill(p);g.save();g.clip(p);g.translate(0,Y);f();g.restore();g.restore()}
var BS=520;/* quota della base della scala nella stanza */
function quinte(t,tinta,luci){/* palazzi ai lati e in fondo */[[-560,0,.62],[-330,2,.46],[330,1,.46],[560,3,.62]].forEach(function(q){C.put((luci?B.notte:B.pal)[q[1]],q[0]-V.c[0]*.10,BS-190,{k:q[2]})});forma(P('M-700 '+(BS+20)+' L-700 '+(BS-300)+' C-520 '+(BS-330)+' -380 '+(BS-520)+' -210 '+(BS-HP+4)+' L210 '+(BS-HP+4)+' C380 '+(BS-520)+' 520 '+(BS-330)+' 700 '+(BS-300)+' L700 '+(BS+20)+' Z'),tinta,10,0);forma(rr(-250,BS-HP-14,500,24,3),'#f3e4c2',8,0)}
function terra(){pieno(rr(-760,BS-2,1520,200),'#e2d2b2');pieno(rr(-760,BS-2,1520,10),'rgba(255,255,255,.5)');for(var x=-700;x<760;x+=130)pieno(rr(x,BS+8,5,160),'rgba(90,60,50,.25)')}
function festa(t,sq,x,h,j,dy,o){C.attore(sq[o.g?1:o.tri?2:0],x,BS+(dy?0:44)+dy,h,Object.assign({l:165},o))}
function st83(t){if(t<tNel-.2||t>tN2+1)return;stanza(R1,B.s1,'#1f2a5e','#5a6aa8',function(){var i;for(i=0;i<26;i++)pieno(cerchio(-560+((i*397)%1120),-640+((i*211)%520),3+(i%3)*2),'rgba(255,246,214,'+(.5+.4*Math.sin(t*3+i))+')');forma(cerchio(330,-500,56),'#fff3c4',10,0);luce(330,-500,220,'rgba(255,243,196,.6)',.8);
  quinte(t,'#33605a',1);[-250,250].forEach(function(x){PZ.lampione(x*1.0,BS-HP-8,.44,{luce:1})});
  con(0,BS,{},function(){scala(GP,t,[{f:pietra},mano(tGia-.55,.62,function(i){return i%2?null:GR},{c:GR}),mano(tRos-.30,.62,function(i){return i%2?RS:null},{c:RS})],R1+BS,{kp:.8,muro:'#b9a98c',muro2:'#97866c'})});
  /* lo scudetto */var e=E.elastic(seg(t,tScu-.18,tScu+.7));var pic=E.io(seg(t,tAlc-.15,tAlc+.35));if(e>0)scudo(0,lerp(-60,-210,pic),lerp(2.0,.80,pic)*e,Math.sin(t*2.4)*.05);
  terra();luce(-300,BS-150,420,'rgba(255,190,90,.6)',.7);luce(320,BS-150,420,'rgba(255,190,90,.6)',.7);
  secchio(-150,BS+70,1.05,GR);secchio(150,BS+70,1.05,RS);
  if(t<tDip-.2)[[-560,GR,RS],[560,RS,GR]].forEach(function(q,j){bandiera(q[0]*.86,BS-150,1.05,t,q[1],q[2],j)});
  [[-432,450,0],[-250,330,-262],[250,330,-262],[432,455,0]].forEach(function(q,j){var pi=t>tAlc-.1;festa(t,B.rm[j%2],q[0],q[1],j,q[2],pi?{mir:j>1,g:1,b1:2.5+Math.sin(t*10+j)*.4,b2:-.5+Math.sin(t*10+j)*.45,passo:t*6+j,mano:function(gg,m1,m2){pennello(m2,.5+Math.sin(t*10+j)*.4,j%2?RS:GR,1.7)}}:{g:1,passo:t*11+j*1.4,b1:3.9+Math.sin(t*9+j)*.35,b2:-.85+Math.sin(t*9+j)*.35})});
  AT.coriandoli(tVin-.05,-260,-80,40,[GR,RS],{d:2.2,v:900,s:4});AT.coriandoli(tScu-.05,250,-60,46,[GR,RS,'#fff'],{d:2.2,v:950,s:9})})}
function calendario(t){var a=E.back(seg(t,tPoc-.15,tPoc+.15))*(1-seg(t,tBia-.30,tBia-.05));if(a<=0)return;con(0,-40,{k:1.02*a,r:-.03+Math.sin(t*2)*.02},function(){forma(rr(-170,-190,340,370,8),'#fffaf0',16);pieno(rr(-170,-190,340,84),'#2a6fa5');scritta('MAGGIO',0,-128,'58px Abr',CR);var n=14+Math.min(3,Math.floor(Math.max(0,t-tPoc-.15)/.30)),f=((t-tPoc-.15)/.30)%1;scritta(String(n),0,110,'190px Abr',INK);if(t>tPoc+.15&&n<17&&n>14){g.save();g.translate(0,-104);g.transform(1,0,-.25*f,1-f*1.5,0,0);g.globalAlpha=1-f*.5;pieno(rr(-160,0,320,270,4),'#f3ead6');scritta(String(n-1),0,214,'190px Abr',INK);g.restore()}[-90,90].forEach(function(x){forma(rr(x-11,-226,22,60,10),'#aeb6c0',6)})})}
function st00(t){if(t<tN2-.4||t>tN3+1)return;stanza(R2,B.s2,'#5fb4dc','#fdeabc',function(){forma(cerchio(-330,-480,70),'#ffe07a',10,0);luce(-330,-480,300,'rgba(255,240,170,.9)',.9);for(var i=0;i<3;i++)C.put(B.nuv,-420+((i*430+t*40)%1100),-330-i*70,{k:.8});
  quinte(t,'#5f9450');con(0,BS,{},function(){scala(GP,t,[{f:roma},mano(tBia-.45,.60,function(i){return i%2?null:BI},{c:BI}),mano(tAzz-.30,.62,function(i){return i%2?AZ:null},{c:AZ})],R2+BS,{kp:.8})});terra();
  var e=E.elastic(seg(t,tLaz-.12,tLaz+.7))*(1-seg(t,tPoc-.1,tPoc+.15));if(e>0)scudo(0,-60,1.9*e,Math.sin(t*2.4)*.05);
  secchio(-150,BS+70,1.05,BI);secchio(150,BS+70,1.05,AZ);
  if(t<tPoc)[[-560,BI,AZ],[560,AZ,BI]].forEach(function(q,j){bandiera(q[0]*.86,BS-150,1.05,t,q[1],q[2],j)});
  [[-432,450,0],[-250,330,-262],[250,330,-262],[432,455,0]].forEach(function(q,j){if(j===0&&t>tMa-.2)return;var pi=t>tPoc+.4;festa(t,B.lz[j%2],q[0],q[1],j,q[2],pi?{mir:j>1,g:1,b1:2.5+Math.sin(t*10+j)*.4,b2:-.5+Math.sin(t*10+j)*.45,passo:t*6+j,mano:function(gg,m1,m2){pennello(m2,.5+Math.sin(t*10+j)*.4,j%2?AZ:BI,1.7)}}:{g:1,passo:t*11+j*1.4,b1:3.9+Math.sin(t*9+j)*.35,b2:-.85+Math.sin(t*9+j)*.35})});
  /* il romanista aspetta, con il secchio gia' pronto */if(t>tMa-.25){var u=E.back(seg(t,tMa-.2,tMa+.15)),z=t>tAnn-.1;C.attore(B.rm[0][z?1:0],-420,BS+44,470,{sy:u,b1:2.0,b2:z?-.95+Math.sin(t*9)*.25:.9,l:165,r:Math.sin(t*4)*.04,mano:function(gg,m1,m2){if(z)pennello(m2,.2+Math.sin(t*9)*.3,RS,1.7)}});secchio(-540,BS+72,1.1*u,GR)}
  calendario(t);AT.coriandoli(tVi2-.05,-260,-80,40,[AZ,BI],{d:2.0,v:900,s:14});AT.coriandoli(tLaz-.05,250,-60,46,[AZ,'#fff','#2a6fa5'],{d:2.0,v:950,s:19})})}
function st01(t){if(t<tN3-.4||t>tE+1)return;stanza(R3,B.s3,'#d9605a','#ffd99a',function(){forma(cerchio(300,-300,84),'#ffd76a',10,0);luce(300,-300,340,'rgba(255,230,140,.9)',.9);PZ.uccelli(4,-330,-470,t,'#5a2a3a');
  quinte(t,'#6a7a45');con(0,BS,{},function(){scala(GP,t,[{f:lazio},mano(tRid-.30,.95,roma)],R3+BS,{kp:.95})});terra();
  var e=E.elastic(seg(t,tRo2-.12,tRo2+.6))*(1-seg(t,tRid-.35,tRid-.1));if(e>0)scudo(0,-60,1.9*e,Math.sin(t*2.4)*.05);
  secchio(-150,BS+70,1.05,GR);secchio(-40,BS+84,1.05,RS);
  if(t<tRid)bandiera(-480,BS-150,1.05,t,GR,RS,0);
  [[-432,455,0],[-250,330,-262]].forEach(function(q,j){var pi=t>tRid-.4;festa(t,B.rm[j%2],q[0],q[1],j,q[2],pi?{g:1,b1:2.5+Math.sin(t*11+j)*.4,b2:-.5+Math.sin(t*11+j)*.5,passo:t*7+j,mano:function(gg,m1,m2){pennello(m2,.5+Math.sin(t*11+j)*.4,j%2?RS:GR,1.7)}}:{g:1,passo:t*11+j*1.4,b1:3.9+Math.sin(t*9+j)*.35,b2:-.85+Math.sin(t*9+j)*.35})});
  /* i laziali ci restano male */[[250,330,-262],[438,455,0]].forEach(function(q,j){festa(t,B.lz[j%2],q[0],q[1],j,q[2],{mir:true,tri:t>tVi3-.1,b1:1.9+Math.sin(t*2+j)*.05,b2:1.25+Math.sin(t*2+j)*.05,r:Math.sin(t*2.4+j)*.04+(t>tVi3?.05:0)})});
  AT.coriandoli(tVi3+.1,-300,-80,40,[GR,RS],{d:2.0,v:900,s:24});AT.coriandoli(tTut-.1,0,-120,60,[GR,RS],{d:1.6,v:1000,s:29})})}
function mondo(t){if(V.y0<90)superficie(t);if(V.y1>185){pieno(rr(V.x0-40,190,V.x1-V.x0+80,260),'#fffaf0');strato(LS[3][0],LS[3][1]+400,'roma',3);strato(LS[2][0],LS[2][1]-60,'lazio',2);strato(LS[1][0],LS[1][1]-60,'roma',1);strato(LS[0][0],LS[0][1]-60,'grigio',0);colate(300,'#fffaf0',1);colate(600,'#b3aca6',2);colate(2560,RS,3);colate(4260,'#4f9fd2',4);
  if(t>tRip&&t<tE+.75)pozzo();anno(R3-HS-150,'2001',t,GR,INK);anno(R2-HS-150,'2000',t,BI,'#2a6fa5');anno(R1-HS-150,'1983',t,GR,RS);st83(t);st00(t);st01(t)}}
/* ---- scritte ---- */
function sopra(t){
 if(t<tVia-.22){var a=1-seg(t,tVia-.42,tVia-.22);g.save();g.globalAlpha=a;C.strip('questa scala',540,404,78,{r:-.015});C.lettere('CAMBIAVA',540,584,146,[GR,RS],{max:900,t:t,balla:1});C.lettere('SQUADRA!',540,732,146,[AZ,'#2a6fa5'],{max:900,t:t,balla:1});g.restore()}
 et('via Tremiti',tTre-.10,tQua-.05,{z:120,y:446});
 if(t>tQua-.05&&t<tNel-.12){var n=Math.round(99*E.sine(seg(t,tQua,tRip-.05)));C.strip(t>tRip-.05?'ripidissimi!':n>96?'quasi 100!':'gradini: '+n,540,450,t>tRip-.05?128:124,{a:seg(t,tQua-.05,tQua+.15)*(1-seg(t,tNel-.3,tNel-.12)),r:-.018,bg:t>tRip-.05?RO:CR,c:t>tRip-.05?CR:INK})}
 S.anni(t,tNel-.02,t83+.42,tFal-.12,2027,1983,452,170);
 et('la Roma di Falcao e Conti',tFal-.02,tVin-.10,{z:78,y:440,bg:GR});et('scudetto!',tVin+.02,tAlc-.25,{z:138,y:440,bg:RS,c:GR});
 et('vernice e pennelli…',tAlc-.05,tGia-.18,{z:104,y:440});et('gialla',tGia-.08,tRos-.16,{z:150,y:440,bg:GR});et('e rossa!',tRos-.06,tN2-.14,{z:150,y:440,bg:RS,c:GR});
 S.anni(t,tN2+.02,t00+.12,tVi2+.02,1983,2000,452,170);et('scudetto alla Lazio!',tVi2+.12,tPoc-.12,{z:98,y:440,bg:AZ});et('pochi giorni dopo…',tPoc+.02,tBia-.32,{z:104,y:440});et('bianca e azzurra!',tBia-.10,tMa-.12,{z:112,y:440,bg:AZ});
 et('dura solo un anno',tDur+.02,tN3-.10,{z:108,y:440});S.anni(t,tN3+.05,t01+.10,tVi3+.05,2000,2001,452,170);et('di nuovo la Roma',tVi3+.15,tRid-.18,{z:108,y:440,bg:GR});et('e si ridipinge!',tRid-.08,tE-.14,{z:122,y:440,bg:RS,c:GR});
 et('e dopo?',tE+.02,tCh-.10,{z:150,y:440});et('di che squadra è?',tCh+.02,tMa2-.03,{z:110,y:440,bg:GI});
 et('Giacomo Leopardi!',tGi+.05,t21-.35,{z:98,y:440,bg:INK,c:CR});
 et('2021',t21-.05,tLun-.35,{z:170,y:450,bg:RO,c:CR});et('dopo un lungo restauro',tLun-.25,tSui-.12,{z:86,y:440});et('arriva «L’infinito»',tSui+.20,tVer-.32,{z:102,y:440,bg:GI});
 et('1 verso ogni 4 scalini',tVer+.05,tPer-.08,{z:90,y:440});et('per leggerlo… si sale!',tPer+.05,tSem-.14,{z:90,y:440,bg:GI});
 et('il primo verso',tSem+.10,tCol+.35,{z:96,y:440,bg:INK,c:CR});et('il colle, a piedi!',tCo2-.12,tUlt-.12,{z:112,y:440,bg:GI});
 et('l’ultimo verso',tUlt+.12,tFin+.15,{z:112,y:440,bg:INK,c:CR});et('finisce nel mare',tFin+.28,tESc-.15,{z:112,y:440,bg:'#2a6fa5',c:CR});
 et('e da dove parte?',tGua-.25,tVil-.18,{z:108,y:440});et('da viale Tirreno!',tVil-.02,tTu-.18,{z:110,y:440,bg:'#2a6fa5',c:CR});
 if(t<DUR-.34&&t>tTu-.2){C.strip('Tu, di che colore',540,404,94,{a:seg(t,tTu-.02,tTu+.2),r:-.012,bg:CR});C.strip('te la ricordi?',540,514,108,{a:seg(t,tDi-.12,tDi+.12),r:.010,bg:GI});C.strip('Scrivilo nei commenti',540,618,62,{a:seg(t,tRic-.05,tRic+.18),bg:INK,c:CR,r:-.006})}}
/* ---- burattini e sagome ---- */
function prepara(){g=C.K.g;tempo(0);S.terra(8);var ps=C.persona;B.nuv=C.nuvola({c:'#fffaf0'});B.au=[AT.auto('#c2313a'),AT.auto('#2f7a6a'),AT.auto('#e0a53a')];B.pino=C.pino({c:'#2f6b3a'});B.pio=C.pioppo({c:'#3f7a45'});
 var tin=[['#e9a25a','#a8482f'],['#e7c07a','#9a4a34'],['#d9805a','#8a3a2a'],['#f0cf95','#a85a3a']];
 function pz(i,l){return C.palazzo({w:[340,360,330,350][i],h:[620,560,690,600][i],c:l?['#4a4a7a','#55507c','#434272','#5a5482'][i]:tin[i][0],tetto:l?'#2f2f5a':tin[i][1],n:4,piani:[5,4,6,5][i],luce:l?function(a,b){return (a*3+b*5+i)%7<3}:null})}
 B.pal=[0,1,2,3].map(function(i){return pz(i,0)});B.notte=[0,1,2,3].map(function(i){return pz(i,1)});
 /* sciarpa a strisce, senza stemmi */
 function sciarpa(a,b){return function(x){var p=P('M150 288 C190 322 252 322 292 288 L298 326 C250 362 192 362 144 326 Z'),q=P('M246 330 L292 318 L304 470 L252 474 Z');[p,q].forEach(function(r,n){x.lineWidth=12;x.strokeStyle=BO;x.stroke(r);x.fillStyle=a;x.fill(r);x.save();x.clip(r);x.fillStyle=b;for(var i=0;i<6;i++)n?x.fillRect(236,330+i*50,80,25):x.fillRect(146+i*50,270,25,100);x.restore()})}}
 function v(o,e,f){return ps(Object.assign({s:.66},o,e||{},f?{extra:f}:{}))}
 function tre(o,f){return[v(o,{},f),v(o,{occhi:'gioia',bocca:'ride'},f),v(o,{occhi:'giu',bocca:'giu',sop:-1},f)]}
 B.rm=[tre({tipo:'giacca',c1:RS,c2:'#3a3044',c3:'#fdf6e6',crav:0,hair:'ricci',cap:'#2a1a12',pelle:1},sciarpa(GR,RS)),tre({tipo:'gonna',c1:GR,c2:RS,hair:'lunghi',cap:'#4a2a1a',pelle:0},sciarpa(RS,GR))];
 B.lz=[tre({tipo:'giacca',c1:AZ,c2:'#34405e',c3:'#fdf6e6',crav:0,hair:'corti',cap:'#6a4a2a',pelle:0},sciarpa(BI,'#4f9fd2')),tre({tipo:'gonna',c1:BI,c2:'#4f9fd2',hair:'frangia',cap:'#2a1a12',pelle:1},sciarpa('#4f9fd2',BI))];
 var L0={tipo:'giacca',c1:'#22304e',c2:'#4a4452',c3:'#fdf6e6',crav:'#1c1016',hair:'corti',cap:'#3a261c',pelle:3},fo=function(x){x.fillStyle='#fdf6e6';x.beginPath();x.moveTo(176,300);x.lineTo(222,330);x.lineTo(268,300);x.lineTo(272,276);x.quadraticCurveTo(222,308,170,276);x.fill();x.fillStyle='#1c1016';x.beginPath();x.moveTo(222,322);x.lineTo(178,300);x.lineTo(178,346);x.closePath();x.moveTo(222,322);x.lineTo(266,300);x.lineTo(266,346);x.closePath();x.fill()};
 B.leo=[v(L0,{},fo),v(L0,{occhi:'gioia'},fo)];
 B.art=v({tipo:'giacca',c1:'#3f7a5a',c2:'#3a3a4a',c3:'#fdf6e6',crav:0,hair:'corti',cap:'#2a1a12',pelle:1,hat:'coppola',hatc:'#d9643a',hatc2:'#a8482f'});
 var sa={tipo:'gonna',c1:'#d9574a',c2:'#fffaf0',hair:'lunghi',cap:'#6a3a20',pelle:0};B.sal=[v(sa,{occhi:'gioia'}),v(sa,{bocca:'o',sop:-1})];
 B.s1=S.sala(0,R1,545,HS,3);B.s2=S.sala(0,R2,545,HS,5);B.s3=S.sala(0,R3,545,HS,7)}
function scena(t){TT=t;tempo(t);g=C.K.g;g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);S.vista(CAM,t,function(){mondo(t)});sopra(t);S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:tMa2,prima:1,parla:tPag+.48-tMa2,max:21});
})();
