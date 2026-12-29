/* Marconi, Perché…?: via Giannetto Valli, la strada sprofondata 10 volte. Sotto, un taglio solo della terra: la strada con le dieci voragini, il foro con la telecamera, le gallerie della cava, la rampa con il carrello, il treno per Civitavecchia, la cava che chiude e le case, il vuoto che sale dal soffitto alla strada, la buca del 2001, il riempimento, la domanda. */
(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,V=S.V,TAU=Math.PI*2,PI=Math.PI,g,B={},TT=0;
var {tempo,CR,INK,GI,BO,RO,VE,BL,cerchio,rr,poli,forma,pieno,linea,scritta,con,et,pinoGrande}=AT;
var DUR=59.9,AR='#e8862a';
function X(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().replace(/[.,:;?!«»"]/g,'')===w&&n--===0)return PAROLE[i][1];throw new Error('parola '+w)}
var tStr=X('strada'),tSpr=X('sprofondata'),t10=X('10'),tVol=X('volte'),t30=X('30'),tAnn=X('anni'),tVia=X('via'),tVic=X('vicino'),tMar=X('marconi'),tRip=X('riparano'),tCed=X('cede'),tNuo=X('nuovo'),tTec=X('tecnici'),tBuc=X('bucano'),tCal=X('calano'),tTel=X('telecamera'),tChe=X('che'),tSot=X('sotto'),tMa=X('ma'),tPag=X('pagina'),tGal=X('gallerie'),tVec=X('vecchia'),tGhi=X('ghiaia'),tTut=X('tutta'),tQue=X('quella'),tFin=X('finiva'),tSo1=X('sotto',1),tBin=X('binari'),tTre=X('treno'),tEle=X('elenco'),t87=X('1887'),tSer=X('serviva'),tFer=X('ferrovia'),tCiv=X('civitavecchia'),tPoi=X('poi'),tChi=X('chiude'),tSop=X('sopra'),tArr=X('arrivano'),tCas=X('case'),tMa1=X('ma',1),tSo2=X('sotto',2),tSof=X('soffitto'),tCad=X('cade'),tPo=X("po'"),tVo2=X('volta'),tPor=X('porta'),tGiu=X('giù',1),tSt2=X('strada',1),tNel=X('nel'),t01=X('2001'),tApr=X('apre'),tBu=X('buca'),tLar=X('larga'),t5=X('5'),tRie=X('riempiono'),tTra=X('tratto'),tMa2=X('ma',2),tTrn=X('terreno'),tCe1=X('cede',1),tAnc=X('ancora'),tDa=X('da'),tQua=X('qual'),tTor=X('torna');
var XF=700,XC=11000,XR=12350,XN=13350,XD=17600;   /* foro, casa del crollo, riempimento, buca nuova, mappa, domanda */
var CAM=[[0,[10,-150,.90]],[tStr,[30,-130,.80],'sine'],[tSpr+.05,[20,-120,.82],'sine'],[t10+.1,[50,-330,.335],'io'],[tAnn+.45,[50,-310,.35],'sine'],
 [tVia+.75,[30,-220,.80],'io'],[tMar+.4,[20,-210,.86],'sine'],[tRip+.1,[0,-170,.84]],[tCed-.05,[0,-160,.88],'sine'],[tNuo+.45,[10,-120,.82],'sine'],
 [tTec+.25,[XF,-190,.86],'io'],[tCal-.1,[XF,-170,.92],'sine'],[tTel+1.55,[XF,860,.90],'io'],[tSot+.35,[XF,1080,.90],'sine'],[tMa+1,[XF+10,1090,.94],'sine'],[tGal-.12,[XF,1080,.98],'sine'],
 [tGal+.55,[XF+330,1100,.74],'o'],[tGhi+.2,[1500,1115,.80],'sine'],[tQue-.1,[2400,1115,.84],'io'],[tFin-.1,[3130,1120,.90]],[tSo1+.35,[5500,-70,.72],'io'],[tBin+.25,[5900,-120,.78],'sine'],[tTre+.35,[6150,-190,.74]],
 [tEle+.2,[6350,-200,.74],'sine'],[tSer,[7150,-200,.74],'sine'],[tFer+.15,[7600,-200,.72],'sine'],[tCiv+.55,[9000,-210,.64],'io'],[tPoi-.12,[9060,-210,.66],'sine'],
 [tPoi+.45,[XC,1090,.78],'io'],[tChi+.3,[XC,1090,.84],'sine'],[tSop+.45,[XC,-180,.52],'io'],[tCas+.5,[XC,-190,.56],'sine'],[tSo2+.2,[XC,1040,.80],'io'],[tCad+.3,[XC,900,.76],'sine'],[tVo2+.2,[XC,640,.62],'io'],[tPor,[XC,535,.52],'sine'],[tSt2+.6,[XC,520,.56],'sine'],
 [t01-.1,[XC,-140,.78],'io'],[tLar+.1,[XC,-120,.84],'sine'],[tRie-.15,[XC,-115,.88],'sine'],[tRie+.5,[XR-60,505,.49],'io'],[tMa2-.05,[XR,505,.53],'sine'],[tTrn+.35,[XN,505,.51],'io'],[tAnc+.5,[XN,480,.57],'sine'],
 [tDa-.40,[XN,470,.60],'sine'],[tDa+.2,[XD,-190,.80],'io'],[DUR-.3,[XD+30,-190,.86],'sine'],[DUR,[XD+30,-190,.90],'sine']];
/* ---- luce ---- */
function luce(x,y,r,c,a){a=clamp(a===undefined?1:a);if(a<=0)return;g.save();g.globalAlpha*=a;var q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.replace(/,[^,]*\)$/,',0)'));g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
/* ---- vuoti sottoterra: tutti in un tracciato solo, cosi' si uniscono ---- */
function alto(x){var u=((x/760)%1+1)%1;return 1000+130*Math.pow(Math.abs(2*u-1),3)}
function galPoly(a,b){var p=new Path2D(),x;p.moveTo(a,basso(a));for(x=a;x<=b;x+=34)p.lineTo(x,alto(x)-2);p.lineTo(b,basso(b)+6);p.lineTo(a,basso(a)+6);p.closePath();return p}
function basso(x){return 1470+Math.sin(x/140)*8}
var GAL=[[-3200,4000],[9900,16400]];
function buca(p,x,w,d,o){if(o<=0)return;w*=Math.pow(o,.6);d*=o;var R=L.rng(Math.round(Math.abs(x))+3),a=[[-.5,-40],[-.47,d*.16],[-.40,d*.45],[-.37,d*.72],[-.24,d*.94],[0,d],[.22,d*.95],[.36,d*.74],[.41,d*.42],[.48,d*.14],[.5,-40]];p.moveTo(x-w*.5,-40);a.forEach(function(q){p.lineTo(x+w*(q[0]+(R()-.5)*.05),q[1]+(q[1]>0?(R()-.5)*d*.08:0))});p.closePath()}
function pozzo(p,x,w,y0){var R=L.rng(Math.round(x)+9),n=9,i,y1=1120;p.moveTo(x-w*.62,y1);for(i=n;i>=0;i--){var y=lerp(y0,y1,i/n);p.lineTo(x-w*.5*(i===0?.66:1)+(R()-.5)*44,y)}p.quadraticCurveTo(x,y0-w*.22,x+w*.33,y0);for(i=1;i<=n;i++){y=lerp(y0,y1,i/n);p.lineTo(x+w*.5+(R()-.5)*44,y)}p.lineTo(x+w*.62,y1);p.closePath()}
var DIECI=[-1270,-1010,-750,-480,0,430,690,950,1200,1420];
function aperta0(t){return t<tRip?E.o(seg(t,-.22,.55)):t<tCed?1-seg(t,tRip+.16,tRip+.24):E.o(seg(t,tCed-.04,tCed+.36))}
function cima(t){/* quanto e' salito il vuoto sotto XC */return key([[tCad-.04,1010],[tCad+.22,800,'i'],[tPo,790],[tPo+.24,560,'i'],[tVo2-.02,545],[tVo2+.26,300,'i'],[tPor,280],[tPor+.35,110,'i'],[tGiu-.02,90],[tGiu+.18,-60,'i']],t)}
function cima2(t){return key([[tTrn,1010],[tTrn+.45,560,'i'],[tCe1-.12,300,'i'],[tCe1+.14,-60,'i']],t)}
function vuoti(t){var p=new Path2D(),x,riv=t>tCal;
 if(riv)GAL.forEach(function(q){var a=Math.max(q[0],Math.floor((V.x0-200)/38)*38),b=Math.min(q[1],V.x1+200);if(a>=b)return;p.moveTo(a,basso(a));for(x=a;x<=b;x+=38)p.lineTo(x,alto(x));p.lineTo(b,basso(b));for(x=b;x>=a;x-=38)p.lineTo(x,basso(x));p.closePath()});
 if(t<tVia+.8)DIECI.forEach(function(x,i){if(i===4)return;buca(p,x,180+(i*37)%60,170+(i*53)%80,E.back(seg(t,quando(i),quando(i)+.26)))});
 if(V.x0<900&&t<tGal)buca(p,0,540,330,aperta0(t));
 if(V.x0<XF+100&&V.x1>XF-100){var f=E.io(seg(t,tBuc,tCal-.05));if(f>0)p.rect(XF-34,-40,68,40+f*1120)}
 if(V.x1>3500&&V.x0<6000&&t>tGal){p.moveTo(3700,1470);p.lineTo(4000,1000);p.lineTo(5480,-60);p.lineTo(5960,-60);p.lineTo(4180,1470);p.closePath()}
 if(V.x1>XC-500&&V.x0<XC+500&&t>tMa1-.2){if(t<tNel-.05){var y=cima(t);if(y<1000)pozzo(p,XC,330,y)}else buca(p,XC,lerp(330,640,E.back(seg(t,tApr-.1,tApr+.35))),lerp(250,320,seg(t,tApr,tApr+.3)),1)}
 if(V.x1>XR-200&&t>tNel){p.rect(XR-30,-40,60,1100);var y2=cima2(t);if(y2<1000)pozzo(p,XN,360,y2)}
 if(V.x1>XD-900)buca(p,XD,330,92,1);
 return p}
function quando(i){var o=[4,5,3,6,2,7,1,8,0,9].indexOf(i);return tSpr+.42+o*(tAnn-tSpr-.35)/10}
/* ---- pezzi ---- */
function sasso(x,y,r,c,a){con(x,y,{r:a||0},function(){forma(P('M'+(-r)+' '+(r*.2)+' C'+(-r)+' '+(-r*.8)+' '+(r*.5)+' '+(-r)+' '+r+' '+(-r*.2)+' C'+(r*1.1)+' '+(r*.7)+' '+(-r*.4)+' '+r+' '+(-r)+' '+(r*.2)+' Z'),c,Math.max(4,r*.22),0)})}
var GH=['#d9c3a0','#b79a7c','#c9ab8c','#a08a7c','#e6d6ba','#8f7a70'];
function mucchio(x,y,w,h,n,se){var R=L.rng(se||4),p=P('M'+(x-w/2)+' '+y+' Q'+(x-w*.2)+' '+(y-h*1.05)+' '+x+' '+(y-h)+' Q'+(x+w*.22)+' '+(y-h*.95)+' '+(x+w/2)+' '+y+' Z');forma(p,'#a58a6c',10,0);g.save();g.clip(p);for(var i=0;i<(n||26);i++)pieno(cerchio(x+(R()-.5)*w,y-R()*h,10+R()*15,8+R()*10,R()*3),GH[i%6]);g.restore()}
function polvere(x,y,u,n,k,c){if(u<=0||u>=1)return;var R=L.rng(Math.round(Math.abs(x))+n);u=E.o(u)*.92+.08;for(var i=0;i<n;i++){var a=-PI*(i+.5+(R()-.5)*.9)/n,d=.55+R()*.75,q=.6+R()*.8;g.save();g.globalAlpha=(1-u)*(.45+R()*.4);pieno(cerchio(x+Math.cos(a)*(50+u*400)*k*d,y+Math.sin(a)*(24+u*270)*k*d,(26+u*64)*k*q,(24+u*56)*k*q),(c||['#d9c0a0','#c4a684','#efe0c4'])[i%3]);g.restore()}}
function lastre(x,y,w,t0,t,n,fondo,se){var u=t-t0;if(u<0)return;var R=L.rng(se||8);for(var i=0;i<n;i++){var dx=(i+.5)/n-.5,v=.04*i%0.14,uu=Math.max(0,u-v),Y=Math.min(fondo-20-R()*40,y+uu*uu*1500),q=Y>=fondo-62?1:0,ro=(R()-.5)*Math.min(uu*7,2.4);con(x+dx*w*.82,Y,{r:ro},function(){forma(poli([-w/n*.5,-20,w/n*.42,-24,w/n*.5,16,-w/n*.4,22]),'#5b5868',9,0);pieno(rr(-w/n*.4,-20,w/n*.8,7),'rgba(255,255,255,.22)')})}}
function cono(x,y,k,r,a){con(x,y,{k:k,r:r||0,a:a},function(){forma(poli([-26,-10,-8,-128,8,-128,26,-10]),RO,11);pieno(poli([-20,-48,-15,-78,15,-78,20,-48]),'#fff6e6');forma(rr(-46,-14,92,16,4),'#c2281c',8,0)})}
function badge(n,x,y,k){con(x,y,{k:k,r:Math.sin(TT*3+n)*.06},function(){forma(cerchio(0,0,104),RO,16);scritta(String(n),0,n>9?46:50,(n>9?126:146)+'px Abr',CR)})}
function gente(x,y,h,S_,o){o=o||{};var t=TT;C.attore(S_,x,y-Math.abs(Math.sin(t*(o.v||4)+x))*(o.s===undefined?7:o.s),h,{b1:o.b1===undefined?2.0+Math.sin(t*3+x)*.08:o.b1,b2:o.b2===undefined?1.1+Math.sin(t*3+x+1)*.08:o.b2,l:o.l||165,mir:o.mir,r:Math.sin(t*2.2+x)*.03,mano:o.mano})}
function auto(x,k,c,o){o=o||{};con(x,-22,{k:k,sx:o.mir?-1:1,r:o.r||0},function(){C.put(B[c],0,0,{})})}
function trivella(x,t){var giu=seg(t,tBuc,tCal-.15),vib=t>tBuc&&t<tCal-.1?Math.sin(t*70)*5:0,su=E.io(seg(t,tCal-.2,tCal+.25));con(x+vib,0,{},function(){
  [[-190,0],[190,0]].forEach(function(q){linea([0,-560,q[0],-6],BO,34);linea([0,-560,q[0],-6],'#5a6470',20)});
  if(su<1){g.save();g.beginPath();g.rect(-90,-700,180,700);g.clip();var y=-430+giu*300-su*500;linea([0,y-200,0,y+440],BO,50);linea([0,y-200,0,y+440],'#8a94a4',34);for(var i=0;i<16;i++){var Y=y-200+((i*46+t*(giu>0&&giu<1?900:0))%700);linea([-26,Y+16,26,Y-12],'#3f4a5a',11)}g.restore();forma(rr(-78,-460+giu*250-su*300,156,130,14),AR,13);scritta('↓',0,-372+giu*250-su*300,'80px Abr',CR)}
  forma(rr(-60,-600,120,52,10),'#3f4a5a',11);
  if(su>0){forma(cerchio(0,-540,46),'#3f6f9a',10);pieno(cerchio(0,-540,14),CR)}});
 if(t>tBuc&&t<tCal)for(var i=0;i<14;i++){var u=(t*2.3+i/14)%1,a=(i%2?1:-1)*(.3+((i*37)%50)/50);sasso(x+a*230*u,-10-Math.sin(u*PI)*(150+(i*53)%130),11+(i%3)*5,['#5b5868','#8a5034','#a5683c'][i%3],u*8)}}
function sondaY(t){return key([[tCal-.05,-330],[tCal+.25,-250],[tTel+1.6,900,'io'],[tSot+.30,1120,'sine'],[tGal,1160,'sine'],[tGal+3,1150]],t)}
function sonda(t){var y=sondaY(t),dx=y>1030?Math.sin(t*1.9)*26:0;if(t<tCal-.05||t>tQue)return;linea([XF,-540,XF,Math.min(y-70,1000),XF+dx*.7,y-70],INK,13);linea([XF,-540,XF,Math.min(y-70,1000),XF+dx*.7,y-70],GI,6);
 con(XF+dx,y,{r:-dx*.006},function(){forma(rr(-28,-78,56,120,14),'#9aa6b6',11);pieno(rr(-28,-48,56,16),RO);pieno(rr(-18,-70,9,104,4),'rgba(255,255,255,.6)');forma(rr(-22,38,44,22,6),'#3f4a5a',7,0);pieno(cerchio(0,62,17),'#fff3b0')});
 return[XF+dx,y+60]}
function locomotiva(x,t){con(x,-84,{},function(){var a=t*7;
  /* vagoni */[[-640,'#a8402c'],[-1130,'#c2653a'],[-1620,'#a8402c']].forEach(function(q){con(q[0],0,{},function(){forma(rr(-222,-262,444,196,10),q[1],14);forma(rr(-238,-284,476,34,10),'#5a3a34',11);for(var i=0;i<4;i++){forma(rr(-196+i*102,-228,78,84,6),'#fff1cf',7,0);pieno(rr(-188+i*102,-220,62,68),'#8ec3cf')}pieno(rr(-222,-120,444,14),GI);[-140,140].forEach(function(z){PZ.ruota(z,-40,40,a,'#3a3440')});linea([-240,-66,240,-66],'#2a2430',14)})});
  linea([-420,-66,-300,-66],'#2a2430',16);
  forma(rr(-190,-236,400,140,[20,60,60,20]),'#2f6a54',15);forma(rr(120,-252,96,164,16),'#24453c',12);for(var i=0;i<3;i++)pieno(rr(-150+i*92,-236,12,140),GI);
  forma(P('M136 -250 L148 -360 L124 -388 L212 -388 L188 -360 L200 -250 Z'),'#24453c',12);forma(P('M-30 -236 C-30 -300 50 -300 50 -236 Z'),GI,11);
  forma(rr(-316,-330,160,250,8),'#2f6a54',14);forma(rr(-344,-362,214,42,12),'#8a2a22',12);forma(rr(-286,-296,98,92,8),'#fff1cf',8,0);pieno(rr(-278,-288,82,76),'#7fb8c6');C.attore(B.uo[1][0],-236,-62,300,{});pieno(rr(-306,-206,140,120),'#2f6a54');scritta('ROMA',-236,-132,'44px Abr',GI);
  forma(cerchio(222,-196,28),GI,10);linea([-330,-74,236,-74],'#2a2430',20);
  [[-226,54],[-96,54],[34,54],[164,36]].forEach(function(q){PZ.ruota(q[0],-q[1],q[1],a,RO)});var b=Math.cos(a)*26,c=Math.sin(a)*26;linea([-226+b,-54+c,34+b,-54+c],BO,24);linea([-226+b,-54+c,34+b,-54+c],'#8a94a4',13);
  forma(poli([216,-70,292,-4,216,-4]),'#8a2a22',11);
  for(i=0;i<9;i++){var u=(t*.75+i/9)%1;g.save();g.globalAlpha=(1-u)*.92;forma(cerchio(168-u*560,-400-Math.sin(u*1.7)*210,34+u*86),'#fff6e6',0,0);pieno(cerchio(150-u*560,-412-Math.sin(u*1.7)*210,22+u*50),'#e6dccc');g.restore()}})}
/* ---- sopra la terra ---- */
function cielo(){var q=g.createLinearGradient(0,-1500,0,40),se=seg(V.c[0],4300,5600)*(1-seg(V.c[0],9300,10600));q.addColorStop(0,se>.5?'#e8a86a':'#6fb8d6');q.addColorStop(.6,se>.5?'#f6d49a':'#bfe3df');q.addColorStop(1,'#ffeec6');g.fillStyle=q;g.fillRect(V.x0-30,V.y0-30,V.x1-V.x0+60,Math.max(0,70-V.y0));luce(V.c[0]+260,-900,400,'rgba(255,246,206,.95)',.9);for(var i=0;i<4;i++){var W=(V.x1-V.x0)+900,x=(((i*640+TT*40-V.c[0]*.2)%W)+W)%W+V.x0-450;C.put(B.nuv,x,-860+(i%2)*200-(1/V.z-1)*260,{k:.95/Math.sqrt(V.z)})}}
function palazzi(a,b,c0){var d=(V.c[0]-c0)*.16;for(var i=Math.floor(a/330);i*330<b;i++){var x=i*330+d;if(x<V.x0-250||x>V.x1+250)continue;var j=((i%4)+4)%4;C.put(B.pal[j],x,0,{k:1})}}
function campagna(){var d=V.c[0]*.35;C.striscia(V.x0-40,V.x1+40,-150,240,'#a8bf72',function(x){return Math.sin((x-d)/420)*70+Math.sin((x-d)/190)*22},{om:.1,bordo:7});d=V.c[0]*.18;for(var i=Math.floor((V.x0-d-300)/620);i*620+d<V.x1+300;i++)pinoGrande(i*620+d,-60,.62+((i%2)+2)%2*.14,i);C.striscia(V.x0-40,V.x1+40,-46,120,'#8fae58',function(x){return Math.sin(x/300)*16},{om:.1,bordo:7})}
function strada(){var X1=V.x0<2300?Math.min(V.x1+40,2300):V.x1+40;pieno(rr(V.x0-40,-14,X1-V.x0+40,58),'#5b5868');pieno(rr(V.x0-40,-18,X1-V.x0+40,10),'#8d8a9a');for(var x=Math.floor(V.x0/170)*170;x<X1-120;x+=170)pieno(rr(x,8,92,9),'rgba(255,246,220,.75)')}
function mare(){var p=new Path2D(),b=V.x1+80;p.moveTo(9010,-60);p.lineTo(9030,60);p.quadraticCurveTo(9090,420,9330,1000);p.lineTo(9800,3000);p.lineTo(b,3000);p.lineTo(b,-60);p.closePath();g.save();g.clip(p);C.striscia(8900,b,-34,3000,'#2f86ae',C.festone(150,22,TT*60),{om:.14});C.striscia(8900,b,46,3000,'#2a7599',C.festone(170,22,-TT*80),{om:.14});C.striscia(8900,b,330,3000,'#215f82',C.festone(230,26,TT*40),{om:.14,bordo:4});for(var i=0;i<6;i++){var x=9250+((i*173+TT*(i%2?70:-60))%700+700)%700;con(x,190+(i*97)%420,{k:.8+(i%3)*.2,sx:i%2?1:-1},function(){forma(poli([-46,0,-84,-28,-84,28]),[GI,'#e2503a',CR][i%3],8,0);forma(cerchio(0,0,54,28),[GI,'#e2503a',CR][i%3],8,0);pieno(cerchio(30,-6,5),INK)})}g.restore();g.save();g.lineCap='round';g.strokeStyle='#e2b98a';g.lineWidth=18;g.beginPath();g.moveTo(9010,-2);g.lineTo(9030,60);g.quadraticCurveTo(9090,420,9330,1000);g.stroke();g.restore()}
/* ---- il mondo ---- */
function mondo(t){var x,i;
 if(V.y0<60){cielo();
  if(V.x0<4300)palazzi(-3000,2300,0);
  if(V.x1>2300&&V.x0<9900){g.save();g.beginPath();g.rect(2300,V.y0-50,20000,V.y1-V.y0+100);g.clip();campagna();g.restore()}
  if(V.x1>9900&&V.x0<16500){if(t<tArr+1.2)campagna();case_(t)}
  if(V.x1>16500)palazzi(16400,19000,XD)}
 S.suolo(0,2900,[[0,'#a5683c'],[.16,'#8a5034'],[.34,'#6f4434'],[1,'#33203a']],function(x){return Math.sin(x/190)*5},{st:300});
 /* lo strato di ghiaia */if(V.y1>860){var p=new Path2D(),a=Math.floor((V.x0-80)/60)*60,b=V.x1+80;for(x=a;x<=b;x+=60)p.lineTo(x,890+Math.sin(x/230)*20);for(x=b;x>=a;x-=60)p.lineTo(x,1600+Math.sin(x/260)*24);p.closePath();g.save();g.strokeStyle='rgba(20,6,10,.35)';g.lineWidth=22;g.stroke(p);g.clip(p);for(i=Math.floor(V.x0/1200);i*1200<V.x1;i++)g.drawImage(B.gh,i*1200,860);g.restore()}
 for(i=Math.floor((V.x0-200)/430);i*430<V.x1+200;i++){var h=Math.abs((i*7919)%97)/97,rx=i*430+h*150;if(Math.abs(rx-XF)<130||Math.abs(rx)<330||Math.abs(rx-XC)<300||Math.abs(rx-XN)<290||Math.abs(rx-XR)<120||(rx>3900&&rx<6000)||Math.abs(rx-XD)<230)continue;VIAGGIO.reperto(['osso','vaso','conchiglia','lisca','vaso','stivale'][((i%6)+6)%6],rx,420+h*330,.9+h*.5,(h-.5)*1.4)}
 var cit=V.x0<4400||(V.x1>9900&&t>tArr)||V.x1>16500;if(V.y0<80&&cit&&(V.x0<2300||V.x0>9600))strada();
 if(V.x1>5400&&V.x0<9900&&V.y0<80)ferrovia(t);
 /* vuoti */var p2=vuoti(t);g.save();g.beginPath();g.rect(V.x0-50,-16,V.x1-V.x0+100,3000);g.clip();g.lineJoin='round';g.strokeStyle='rgba(16,5,10,.62)';g.lineWidth=46;g.stroke(p2);g.strokeStyle='#e2b98a';g.lineWidth=18;g.stroke(p2);var q=g.createLinearGradient(0,0,0,1500);q.addColorStop(0,'#7a4e3a');q.addColorStop(.22,'#4a2c2a');q.addColorStop(.64,'#5a3b30');q.addColorStop(1,'#7a5442');g.fillStyle=q;g.fill(p2);g.save();g.clip(p2);if(V.y1>950)interno(t);g.restore();g.restore();
 if(V.y1>950)dentro(t);
 sopraTerra(t)}
/* ---- le gallerie ---- */
function interno(t){var i,x,d=V.c[0]*.22;
 for(i=Math.floor((V.x0-d-400)/520);i*520+d<V.x1+400;i++){x=i*520+d;if(x>4300&&x<9900)continue;pieno(P('M'+(x-150)+' 1480 L'+(x-150)+' 1260 C'+(x-150)+' 1090 '+(x+150)+' 1090 '+(x+150)+' 1260 L'+(x+150)+' 1480 Z'),'#2e1a20');pieno(P('M'+(x-90)+' 1480 L'+(x-90)+' 1300 C'+(x-90)+' 1180 '+(x+90)+' 1180 '+(x+90)+' 1300 L'+(x+90)+' 1480 Z'),'#1d1016')}
 for(i=Math.floor((V.x0-200)/760);i*760<V.x1+200;i++){x=i*760;if(x>3500&&x<10000)continue;if(Math.abs(x-XC)<220||Math.abs(x-XN)<240)continue;var pi=P('M'+(x-120)+' 1000 C'+(x-60)+' 1120 '+(x-62)+' 1330 '+(x-110)+' 1490 L'+(x+110)+' 1490 C'+(x+62)+' 1330 '+(x+60)+' 1120 '+(x+120)+' 1000 Z');g.strokeStyle='#e2b98a';g.lineWidth=12;g.stroke(pi);g.save();g.clip(pi);g.drawImage(B.gh,x-600,900);pieno(rr(x+10,980,130,520),'rgba(30,10,20,.32)');g.restore()}
 /* il fondo di ghiaia */C.striscia(V.x0-40,V.x1+40,1450,90,'#b79a7c',function(x){return Math.sin(x/90)*7},{om:.2,bordo:6});for(i=Math.floor(V.x0/64);i*64<V.x1;i++)pieno(cerchio(i*64+((i*31)%40+40)%40,1468+((i*17)%14),15+((i%3)+3)%3*5,9),GH[((i%6)+6)%6])}
function lampada(x,t,a){if(a<=0)return;var y=alto(x)-6;con(x,y,{r:Math.sin(t*1.8+x)*.07},function(){linea([0,0,0,120],INK,6);luce(0,170,430,'rgba(255,214,120,.85)',a*(.75+.12*Math.sin(t*9+x)));forma(rr(-30,120,60,76,10),'#5a4636',8,0);pieno(rr(-20,134,40,50,6),'#fff0a8');forma(P('M-36 122 Q0 84 36 122 Z'),'#5a4636',7,0)})}
function dentro(t){var i;
 if(V.x0<4300){/* buio finche' non si accende */var ac=E.o(seg(t,tGal-.06,tGal+.45)),sp=sonda(t)||[XF,0];
  if(V.x1>1000&&t>tGal-.05){[[1130,1],[2660,0],[3420,1]].forEach(function(q){lampada(q[0],t,ac)});
   mucchio(1330,1472,330,150,30,3);mucchio(2080,1474,420,190,36,5);carrello(1730,1466,1,0);
   [[980,.4],[2360,-.5],[2440,.2]].forEach(function(q){con(q[0],1452,{r:q[1]-1.2},function(){AT.piccone(g,[-70,0],0)})});
   [1520,2280,3040].forEach(function(x){forma(rr(x-150,1060,300,34,4),'#8a5a34',9,0);forma(rr(x-140,1080,30,390,3),'#7a4c2a',9,0);forma(rr(x+110,1080,30,390,3),'#7a4c2a',9,0)});
   if(t>tVec-.6)cavatori(t)}
  if(ac<1&&t>tCal){g.save();g.globalAlpha=1-ac;g.fillStyle='#120a14';var p=new Path2D(),a=V.x0-60,b=V.x1+60,x;p.moveTo(a,1500);for(x=a;x<=b;x+=30)p.lineTo(x,alto(x)-4);p.lineTo(b,1500);p.closePath();g.fill(p);g.restore();
   if(sp[1]>980){g.save();g.globalAlpha=(1-ac);g.beginPath();g.moveTo(sp[0]-14,sp[1]);g.lineTo(sp[0]+14,sp[1]);var w=Math.sin(t*1.9)*90;g.lineTo(sp[0]+210+w,1500);g.lineTo(sp[0]-210+w,1500);g.closePath();g.save();g.clip();C.striscia(V.x0-40,V.x1+40,1440,90,'#d9b98a',function(x){return Math.sin(x/90)*7},{om:0,bordo:5});for(i=-7;i<8;i++)pieno(cerchio(XF+i*60,1462+(i*i*7)%16,24,14),GH[(i+12)%6]);g.restore();var q=g.createLinearGradient(0,sp[1],0,1500);q.addColorStop(0,'rgba(255,240,170,.85)');q.addColorStop(1,'rgba(255,230,140,.22)');g.fillStyle=q;g.fill();g.restore();
    for(i=0;i<3;i++)con(XF+[-330,340,-150][i],[1190,1230,1380][i]+Math.sin(t*2.4+i)*14,{k:[.8,.95,.6][i]*E.back(seg(t,tSot+.2+i*.16,tSot+.5+i*.16)),r:Math.sin(t*2+i)*.15,a:1-ac},function(){AT.domanda(1,0,0,0)})}}
  sonda(t);if(t>tFin-.6&&t<tBin+.6)salita(t)}
 if(V.x1>9900){/* la cava chiusa */var lu=1-seg(t,tChi+.05,tChi+.2);if(t<tSop+.6){lampada(XC-380,t,lu);lampada(XC+380,t,lu);mucchio(XC+520,1474,360,150,28,7)}
  if(t<tSop+.6)for(i=0;i<3;i++){var e=E.back(seg(t,tPoi+.35+i*.16,tPoi+.58+i*.16));if(e>0)con(XC+(i-1)*14,1130+i*130,{r:[-.10,.08,-.05][i],sx:e},function(){forma(rr(-330,-38,660,76,4),['#a5683c','#8a5230','#b57a48'][i],13);linea([-290,-10,280,6],'rgba(60,20,20,.25)',5);[-290,290].forEach(function(q){pieno(cerchio(q,0,9),'#4a4550')});if(i===1)scritta('CHIUSO',0,26,'76px Abr',CR)})}
  if(lu<1&&V.x0<16300){g.save();g.globalAlpha=(1-lu)*.34;g.fillStyle='#120a14';g.fill(galPoly(Math.max(9900,V.x0-60),Math.min(16400,V.x1+60)));g.restore()}
  crollo(t);if(V.x1>XR-900)riempi(t);}}
function carrello(x,y,k,r,o){o=o||{};con(x,y,{k:k,r:r},function(){mucchio(0,-150,230,70,16,9);forma(poli([-140,-170,140,-170,104,-50,-104,-50]),'#6a5a50',13);pieno(poli([-128,-158,128,-158,122,-136,-122,-136]),'rgba(255,255,255,.20)');[-66,66].forEach(function(q){PZ.ruota(q,-30,30,(o.f||0),'#3a3440')})})}
function cavatori(t){if(V.x1<2500)return;[[2870,0,0],[3330,1,1]].forEach(function(z,i){var h=Math.sin(t*6.4+i*2),e=E.back(seg(t,tQue-.75+i*.1,tQue-.35+i*.1));if(e<=0)return;C.attore(B.uo[i][0],z[0],1462+(1-e)*400,400,{mir:z[2]===1,b1:-.5+h*.5,b2:-.2+h*.55,l:180,r:h*.05,mano:function(gg,m1,m2){AT.piccone(gg,[(m1[0]+m2[0])/2,(m1[1]+m2[1])/2],-.35+h*.5)}})});
 var H=Math.max(0,Math.sin(t*6.4));for(var i=0;i<9;i++){var u=(t*1.02*1+i/9)%1;sasso(3110+(i%2?1:-1)*u*110,1330+u*u*140-Math.sin(u*PI)*60,11+(i%3)*4,GH[i%6],u*6)}}
/* il carrello sale dalla cava ai binari */
function rampa(u){return[lerp(3760,5700,u),lerp(1462,0,u)]}
function salita(t){var u=E.sine(seg(t,tFin-.12,tSo1+.38)),a=rampa(u),r=Math.atan2(-1462,1940)*(1-seg(u,.93,1));linea([3700,1494,5760,-60],BO,20);linea([3700,1494,5760,-60],'#6a6470',11);carrello(a[0],a[1],1.05,r,{f:u*40})}
function ferrovia(t){var y=-70,fr=E.sine(seg(t,tSo1+.2,tTre+.1)),x1=5750+3050*fr;
 if(fr>0){var p=P('M5700 6 L5760 '+y+' L'+(x1-60)+' '+y+' L'+x1+' 6 Z');g.save();g.strokeStyle=BO;g.lineWidth=13;g.stroke(p);g.clip(p);for(var i=Math.floor(V.x0/1200);i*1200<V.x1;i++)g.drawImage(B.gh,i*1200,-420);g.restore();
  if(fr<1)for(i=0;i<20;i++){var u=(t*2.4+i/20)%1;sasso(x1-150+u*190+(i%4)*22,y-110+u*150-Math.sin(u*PI)*90,12+(i%3)*5,GH[i%6],u*7)}}
 for(var X=Math.max(5740,Math.floor(V.x0/84)*84);X<Math.min(V.x1,8850);X+=84)forma(rr(X-25,y-14,50,20,3),'#7a4c2a',6,0);linea([5720,y-20,8860,y-20],BO,22);linea([5720,y-20,8860,y-20],'#6a6470',12);
 if(V.x1>8700){mare();forma(P('M9120 60 L9150 10 L9520 6 L9570 66 L9500 120 L9190 124 Z'),'#8a7a6c',12);
  /* un porto: torre, faro, barca */con(9340,30,{},function(){forma(rr(-160,-270,320,300,4),'#e6c79a',15);[-160,160].forEach(function(q){forma(rr(q-62,-340,124,370,[20,20,0,0]),'#d9b07a',14);for(var i=0;i<3;i++)pieno(rr(q-50+i*38,-366,24,30),'#d9b07a')});pieno(rr(-34,-150,68,180,[34,34,0,0]),'#6a4030')});
  con(8900,4,{k:.95},function(){forma(poli([-40,0,-28,-330,28,-330,40,0]),CR,13);[-250,-130].forEach(function(q){pieno(rr(-32,q,64,52),RO)});forma(rr(-38,-386,76,56,8),GI,10);forma(poli([-46,-386,0,-430,46,-386]),RO,10);luce(0,-358,240,'rgba(255,236,140,.9)',.6+.3*Math.sin(t*5))});
  con(9690+Math.sin(t)*20,0,{r:Math.sin(t*2)*.05},function(){forma(P('M-120 -30 L120 -30 L84 40 L-90 40 Z'),'#a8402c',12);linea([0,-30,0,-250],BO,20);linea([0,-30,0,-250],'#6a4a30',10);forma(P('M12 -240 L120 -60 L12 -60 Z'),CR,10)});PZ.uccelli(5,9080,-560,t)}
 if(t>tTre-1.2){var xx=key([[tTre-1.1,4700],[tTre+.35,6170,'o'],[tSer,7230,'sine'],[tFer+.15,7640,'sine'],[tCiv+.7,8520,'io'],[tPoi+1,8560]],t);locomotiva(xx,t)}}
/* ---- le case sopra la cava ---- */
function case_(t){for(var i=0;i<20;i++){var x=9900+i*340,o=Math.abs(x-XC)/900,e=E.back(seg(t,tArr-.12+o*.42,tArr+.22+o*.42));if(x<V.x0-250||x>V.x1+250||e<=0)continue;C.put(B.pal[(i*3)%4],x+(V.c[0]-XC)*.05,0,{k:1.02,sy:e})}
 if(t<tArr+.6){con(XC-430,0,{a:1-seg(t,tArr-.1,tArr+.2)},function(){for(var i=0;i<4;i++)con(i*230,-8+Math.abs(Math.sin(t*4+i))*-9,{k:.9},function(){[-40,40].forEach(function(q){linea([q,-40,q,0],INK,12)});forma(P('M-80 -60 C-110 -120 -50 -150 0 -140 C60 -152 100 -110 78 -58 C40 -30 -50 -30 -80 -60 Z'),'#fffaf0',11);forma(cerchio(-92,-118,28,24),'#4a3a34',8,0);pieno(cerchio(-100,-122,4),'#fff')})})}}
/* ---- il soffitto che cade ---- */
function crollo(t){if(t<tMa1-.2||V.x0>XC+900)return;var K=[tCad,tPo,tVo2,tPor],i,j,y=[1010,790,545,280];
 var mh=[0,90,150,200,250][K.filter(function(k){return t>k+.35}).length];if(t>tNel)mh=250;if(mh)mucchio(XC,1476,420+mh*1.3,mh,30+mh/6,11);
 K.forEach(function(k,i){for(j=0;j<7;j++){var u=t-k-.02-j*.02;if(u<0||u>.9)continue;var Y=Math.min(1440-j*8,y[i]-60+(j%3)*30+u*u*2300);if(u>.62)continue;sasso(XC+(j-3)*38,Y,26+(j%3)*12,j%2?'#a5683c':GH[(j+i)%6],u*5*(j%2?1:-1))}polvere(XC,1430,seg(t,k+.38,k+1.1),9,.9)});
 if(t>tGiu&&t<t01){lastre(XC,-6,330,tGiu+.08,t,5,1330,5);polvere(XC,0,seg(t,tGiu+.08,tGiu+1),13,1.5)}
 if(t>tSo2&&t<tGiu)for(i=0;i<10;i++){var u=(t*1.4+i/10)%1;pieno(cerchio(XC-130+((i*83)%260),lerp(cima(t)+20,1440,u*u),4+(i%3)*3),'rgba(226,185,138,'+(1-u)+')')}}
/* ---- il riempimento e la buca nuova ---- */
function riempi(t){if(t<tNel)return;var u=E.sine(seg(t,tRie+.35,tMa2+.1)),i,x,a=XR-430,b=XR+430,p=new Path2D();[a-40,b+40].forEach(function(X,m){var e=E.back(seg(t,tRie+.05+m*.1,tRie+.4+m*.1));for(i=0;i<8;i++){var w=i%2;con(X+(w?24:-24),1450-i*56*e,{sx:1},function(){forma(rr(-62,-30,124,56,24),['#d9c49a','#c9b083'][i%2],9,0);linea([-40,-14,30,-10],'rgba(80,50,30,.3)',4)})}});
 if(u>0){for(x=a;x<=b;x+=30){var yy=lerp(1474,alto(x)+4,u)+Math.sin(x/70+t*5)*7*(1-u);p.lineTo(x,Math.max(yy,alto(x)+4))}p.lineTo(b,1476);p.lineTo(a,1476);p.closePath();g.strokeStyle=BO;g.lineWidth=10;g.stroke(p);pieno(p,'#b9c0c6');g.save();g.clip(p);for(i=0;i<16;i++)pieno(cerchio(a+i*58,1440-((i*97)%360),20,9),'rgba(255,255,255,.28)');g.restore()}
 if(u>0&&u<1){linea([XR,-40,XR,lerp(1450,1040,u)],'#b9c0c6',44);linea([XR-9,-40,XR-9,lerp(1450,1040,u)],'rgba(255,255,255,.5)',8)}
 var y=cima2(t);if(t>tTrn){for(i=0;i<9;i++){var k=t-tTrn-i*.07;if(k<0||k>.62)continue;sasso(XN+(i-4)*36,Math.min(1440,920-i*70+k*k*2600),28+(i%3)*12,i%2?'#a5683c':GH[i%6],k*6)}if(t>tTrn+.5)mucchio(XN,1476,560,190,40,13);polvere(XN,1430,seg(t,tTrn+.4,tTrn+1.1),9,1);if(t>tCe1){lastre(XN,-6,360,tCe1+.02,t,5,1300,7);polvere(XN,0,seg(t,tCe1,tCe1+1),13,1.6)}}}
/* ---- sopra la strada: le persone, le auto, le buche ---- */
function sopraTerra(t){if(V.y0>60)return;var i;
 if(V.x0<4300&&t<tQue){
  if(t<tVia+.6){lastre(0,-6,520,-.18,t,6,330,4);polvere(0,-10,seg(t,-.12,1.1),14,1.5);var f=Math.sin(t*3.4)*.035;con(400,-22,{},function(){con(-0,0,{r:-.16+f},function(){C.put(B.au1,0,0,{k:1.3})})});var kc=seg(t,.75,1.45);cono(lerp(-330,-150,kc),kc*kc*300-8,1.25,-kc*2.4,1);
   gente(-415,-8,440,B.am[0][1],{b1:-2.4+Math.sin(t*9)*.15,b2:-.7+Math.sin(t*9+1)*.15,s:14});
   DIECI.forEach(function(x,i){var q=quando(i);if(i!==4){polvere(x,-10,seg(t,q,q+.7),8,1)}});var or=[4,5,3,6,2,7,1,8,0,9];or.forEach(function(j,n){var q=quando(j);if(t>tSpr+.3)badge(n+1,DIECI[j],-330-(n%2)*190,E.back(seg(t,q,q+.24))*1.15)});
   if(t>tSpr)[[-1330,'au2'],[1250,'au3'],[640,'au2']].forEach(function(q){auto(q[0],1.0,q[1])})}
  else if(t<tTec+.12){var cg=t>tCed;[[-440,0,0],[450,1,1]].forEach(function(z,i){var e=E.back(seg(t,tVia+.45+i*.12,tVia+.85+i*.12)); var zx=z[2]?lerp(450,XF+340,E.io(seg(t,tTec-.50,tTec+.10))):z[0];C.attore(B.te[z[1]][cg?2:t>tRip+.2?1:0],zx,-8+(1-e)*300-(cg?Math.abs(Math.sin((t-tCed)*8))*34*(1-seg(t,tCed,tCed+1)):0),450,{mir:z[2]===1,b1:cg?-2.5+Math.sin(t*16)*.12:t>tRip+.2?-2.0:1.9,b2:cg?-.6+Math.sin(t*16+1)*.12:t>tRip+.2?-1.1:.5,l:170})});
   /* il cartello della via */var s=E.back(seg(t,tVia-.12,tVia+.25))*(1-E.i(seg(t,tRip-.55,tRip-.25)));if(s>0)con(0,-560,{k:s,r:Math.sin(t*2.2)*.02},function(){linea([-250,90,-250,560],BO,34);linea([-250,90,-250,560],'#5a6470',19);linea([250,90,250,560],BO,34);linea([250,90,250,560],'#5a6470',19);forma(rr(-400,-120,800,220,6),'#f3efe6',17);g.strokeStyle='#4a4550';g.lineWidth=6;g.strokeRect(-380,-100,760,180);scritta('VIA',0,-34,'54px Fel','#2a2430');scritta('GIANNETTO VALLI',0,48,'82px Abr','#2a2430')});
   /* la toppa */if(t>tRip-.3&&t<tCed){var d=E.i(seg(t,tRip-.25,tRip+.16));forma(rr(-292,-420+d*400-22,584,60,8),'#3f3c4a',13);polvere(0,-20,seg(t,tRip+.16,tRip+.9),12,1.2)}
   if(t>tCed){lastre(0,-6,560,tCed-.02,t,6,330,6);polvere(0,-10,seg(t,tCed,tCed+1.1),14,1.5)}var k2=seg(t,tCed+.1,tCed+.7);if(t>tRip+.25)cono(lerp(210,130,k2),-14+k2*k2*300,1.15,k2*2.2,E.back(seg(t,tRip+.25,tRip+.5)))}
  if(t>tTec-.30&&t<tGal){var ev=E.back(seg(t,tTec-.30,tTec+.10));[[-290,0,0],[300,1,1]].forEach(function(z,i){if(i&&t<tTec+.12)return;C.attore(B.te[z[1]][t>tCal?1:0],XF+z[0]+(i?40:-40),-8,450*(i?1:Math.max(.01,ev)),{mir:z[2]===1,b1:1.7,b2:-.1+(t>tBuc&&t<tCal?Math.sin(t*60)*.03:Math.sin(t*3)*.06),l:180})});g.save();g.translate(0,0);g.scale(1,Math.max(.01,ev));trivella(XF,t);g.restore();if(sondaY(t)<100)sonda(t);cono(XF-560,-8,1.1,0,1);cono(XF+580,-8,1.1,0,1)}}
 if(V.x1>9900&&V.x0<16400){
  if(t>tCas-.2&&t<t01-.15){var sc=t>tGiu;[[-560,'au1',0],[600,'au3',1]].forEach(function(q){auto(XC+q[0],1.2,q[1],{mir:q[2]===1,r:sc?Math.sin(t*20)*.02:0})});gente(XC+330,-10,330,B.am[1][sc?1:0],{mir:true})}
  if(t>tNel-.3&&t<tRie+.5){/* in scala: 640 = 5 metri, una persona 1,70 = 220 */lastre(XC,-6,600,tApr-.06,t,7,320,9);polvere(XC,0,seg(t,tApr-.06,tApr+1),14,1.5);auto(XC+600,1.68,'au2',{r:t<tBu?Math.sin(t*22)*.01:0});[[-420,0],[-500,2],[-590,3]].forEach(function(q,i){gente(XC+q[0],-12,225,B.am[q[1]][t>tApr?1:0],{b1:t>tApr?-2.3+Math.sin(t*8+i)*.15:undefined,s:4})});
   var m=E.o(seg(t,tLar-.15,t5+.1));if(m>0){linea([XC-320,-70,XC-320+640*m,-70],BO,58);linea([XC-320,-70,XC-320+640*m,-70],GI,40);for(i=0;i<=50*m;i++)linea([XC-318+i*12.7,-88,XC-318+i*12.7,i%10===0?-58:-74],INK,i%10===0?6:3);forma(rr(XC-390+640*m,-116,90,92,18),RO,11);[-320,320].forEach(function(q,j){if(j===0||m>.98)linea([XC+q,-30,XC+q,6],INK,7)})}}
  if(t>tRie-.4&&t<tDa+.3){/* l'autobetoniera */con(XR+210,-20,{k:1.1},function(){forma(rr(-250,-96,480,40,6),'#4a4550',11);forma(P('M150 -100 L150 -250 L226 -250 L262 -170 L262 -60 L150 -60 Z'),AR,13);pieno(poli([170,-232,216,-232,240,-172,170,-172]),'#bfe0e6');con(-60,-190,{r:-.16},function(){forma(P('M-190 -30 L-110 -96 L100 -96 L150 -40 L150 40 L100 92 L-110 92 L-190 30 Z'),CR,14);g.save();g.clip(P('M-190 -30 L-110 -96 L100 -96 L150 -40 L150 40 L100 92 L-110 92 L-190 30 Z'));for(var i=-4;i<5;i++)linea([i*90+(t*120)%90-60,-110,i*90+(t*120)%90+40,110],RO,24);g.restore()});[-180,-80,190].forEach(function(q){PZ.ruota(q,-34,42,0,'#2a2430')});linea([-240,-150,-191,-40],BO,42);linea([-240,-150,-191,-40],'#8a94a4',26)});gente(XR-330,-10,360,B.te[0][1],{b2:-.4+Math.sin(t*4)*.15});
   if(t>tMa2-.5){var ca=t>tCe1;gente(XN+430,-10,360,B.te[1][ca?2:0],{mir:true,b1:ca?-2.4+Math.sin(t*14)*.15:undefined,b2:ca?-.7+Math.sin(t*14)*.15:undefined,s:ca?16:6});var k3=seg(t,tCe1+.02,tCe1+.7);cono(XN-60+k3*20,-8+k3*k3*900,1.5,k3*3,1);auto(XN-560,1.2,'au1')}}}
 if(V.x1>16500){/* la domanda */var u=E.back(seg(t,tTor-.12,tTor+.2));con(XD,22,{},function(){pieno(cerchio(0,30,128,20),'#6fa8c4');pieno(cerchio(-30,26,46,6),'rgba(255,255,255,.55)');for(var i=0;i<4;i++){var q=(t*.9+i/4)%1;g.save();g.globalAlpha=1-q;g.strokeStyle='#e6f6fa';g.lineWidth=5;g.stroke(cerchio(0,30,20+q*100,3+q*15));g.restore()}});
  cono(XD+40,34,1.5,.10+Math.sin(t*2)*.03,1);[[-450,0,0],[-250,3,0],[270,2,1],[470,1,1]].forEach(function(z,i){gente(XD+z[0],-8,440,B.am[z[1]][(t*1.4+i*.3)%1<.5?0:2],{mir:z[2]===1,b2:.25+Math.sin(t*4+i)*.12,b1:t>tTor?-2.2+Math.sin(t*5+i)*.2:undefined,v:4,s:10})});
  for(i=0;i<5;i++){var a=(t-tDa)*.4+i/5;if(t>tDa)con(XD-420+i*210,-520-((a%1)*200),{k:.5+(a%1)*.2,a:1-(a%1),r:Math.sin(t*2+i)*.2},function(){AT.domanda(1,0,0,0)})}}}
/* ---- scritte ---- */
function sopra(t){
 if(t<tSpr+.40){C.lettere('SPROFONDA!',540,490,196,[RO,BL,RO,'#b5361f'],{max:900,t:t,balla:1});C.strip('sempre la stessa strada',540,606,80,{r:-.014,bg:INK,c:CR,a:1})}
 et('10 voragini',t10-.10,t30-.12,{z:140,y:440,bg:RO,c:CR});et('in 30 anni!',t30-.04,tVia-.12,{z:140,y:440,bg:GI});
 et('vicino a Marconi',tVic-.10,tRip-.35,{z:100,y:436,bg:GI});et('la riparano…',tRip-.22,tCed-.08,{z:120,y:446});et('e cede di nuovo!',tCed-.02,tTec-.20,{z:114,y:446,bg:RO,c:CR});
 et("un buco nell'asfalto",tBuc-.12,tCal-.12,{z:96,y:446});et('giù la telecamera!',tCal,tChe-.12,{z:106,y:446,bg:GI});et("che cosa c'è là sotto?",tChe-.04,tGal-.1,{z:92,y:446,bg:BL,c:CR});
 et('Gallerie!',tGal-.06,tVec-.12,{z:180,y:466,bg:RO,c:CR});et('una cava di ghiaia',tVec-.04,tTut-.10,{z:104,y:446,bg:GI});et('tutta sottoterra',tTut-.02,tQue-.15,{z:112,y:446});
 et('e la ghiaia?',tQue-.02,tSo1-.10,{z:130,y:446});et('sotto i binari!',tSo1,tEle-.30,{z:124,y:446,bg:RO,c:CR});
 /* l'elenco del 1887 */var e=E.back(seg(t,tEle-.12,tEle+.25))*(1-E.i(seg(t,tFer-.30,tFer-.02)));if(e>0)con(540,560+(1-e)*-90,{k:e,r:-.02+Math.sin(t*1.7)*.008},function(){forma(rr(-370,-215,740,430,6),'#fff6dc',17);pieno(rr(-370,-215,740,24),'rgba(150,100,60,.16)');scritta('ELENCO DELLE CAVE',0,-118,'68px Abr',INK);scritta('nei dintorni di Roma',0,-62,'italic 50px Fel','#5a3626');var n=E.back(seg(t,t87-.10,t87+.2));if(n>0)con(0,24,{k:n},function(){pieno(rr(-130,-52,260,104,10),RO);scritta('1887',0,34,'98px Abr',CR)});linea([-320,98,320,98],'rgba(90,54,38,.25)',4);var s=seg(t,tSer-.1,tSer+.45);pieno(rr(-330,112,660*s,72,8),'rgba(243,183,59,.75)');scritta('cava 124: ghiaia per la ferrovia',0,163,'46px Abr',INK)});
 et('per Civitavecchia!',tFer+.08,tPoi-.15,{z:98,y:446,bg:BL,c:CR});
 et('la cava chiude',tPoi+.10,tSop-.10,{z:116,y:446});et('sopra, le case!',tSop,tMa1-.12,{z:120,y:446,bg:GI});et('ma là sotto…',tMa1-.04,tSof-.10,{z:124,y:446,bg:INK,c:CR});et('il soffitto cade',tSof-.02,tPor-.28,{z:112,y:446,bg:RO,c:CR});et('e giù la strada!',tPor-.10,tNel-.12,{z:114,y:446,bg:RO,c:CR});
 et('2001',t01-.14,tLar-.12,{z:190,y:470,bg:RO,c:CR});et('larga 5 metri!',tLar-.04,tRie-.14,{z:124,y:446,bg:GI});
 et('riempiono un tratto…',tRie,tMa2-.10,{z:88,y:446});et('ma cede ancora!',tMa2,tDa-.40,{z:114,y:446,bg:RO,c:CR});
 if(t<DUR-.34&&t>tDa-.3){C.strip('E da te, qual è',540,430,96,{a:seg(t,tDa-.12,tDa+.12),r:-.014});C.strip('la buca che torna sempre?',540,540,71,{a:seg(t,X('buca',1)-.25,X('buca',1)),r:.010,bg:GI});C.strip('Scrivilo nei commenti',540,644,72,{a:seg(t,tTor+.45,tTor+.7),bg:INK,c:CR,r:-.008})}}
/* ---- burattini e sagome ---- */
function prepara(){g=C.K.g;tempo(0);S.terra(5);var ps=C.persona;B.nuv=C.nuvola();B.au1=AT.auto('#e2503a');B.au2=AT.auto('#f3e2b8');B.au3=AT.auto('#3a8a9a');
 var c=C.mk(1200,780),x=c.getContext('2d'),R=L.rng(21),i;x.fillStyle='#8f7460';x.fillRect(0,0,1200,780);for(i=0;i<950;i++){var X0=R()*1200,Y=R()*780,r=11+R()*19;x.fillStyle='rgba(40,18,20,.35)';x.beginPath();x.ellipse(X0+3,Y+5,r*1.2,r*.85,R()*3,0,TAU);x.fill();x.fillStyle=GH[i%6];x.beginPath();x.ellipse(X0,Y,r*1.2,r*.82,R()*3,0,TAU);x.fill();x.fillStyle='rgba(255,255,255,.22)';x.beginPath();x.ellipse(X0-r*.3,Y-r*.3,r*.45,r*.2,-.4,0,TAU);x.fill()}B.gh=c;
 B.pal=[['#f0c890','#b8694a',3,5,700],['#e09a7a','#8a4a34',3,4,600],['#d8d0a8','#5a7a6a',3,5,680],['#c9b8c4','#7a4a5a',3,6,760]].map(function(q){return C.palazzo({w:310,h:q[4],c:q[0],tetto:q[1],n:q[2],piani:q[3],piatto:1})});
 var urlo=function(x){x.fillStyle='#5a1420';x.beginPath();x.ellipse(221,252,24,25,0,0,TAU);x.fill();x.fillStyle='#e0707a';x.beginPath();x.ellipse(221,266,14,8,0,0,TAU);x.fill()};
 function v(o,e,f){return ps(Object.assign({s:.66},o,e||{},f?{extra:f}:{}))}
 var A=[{tipo:'giacca',c1:'#3a7ab0',c2:'#4a3a34',c3:'#fdf6e6',crav:0,hair:'ricci',cap:'#2a1a12',pelle:1},{tipo:'giacca',c1:'#8a6a4a',c2:'#3a4a6a',c3:'#fdf6e6',crav:0,hat:'coppola',hair:'corti',cap:'#cfc8bc',pelle:0},{tipo:'gonna',c1:'#c2408a',c2:GI,hair:'frangia',cap:'#1c1218',pelle:2},{tipo:'gonna',c1:'#d9643a',c2:'#fffaf0',hair:'lunghi',cap:'#c98a3a',pelle:3}];B.am=A.map(function(o){return[v(o),v(o,{},urlo),v(o,{occhi:'gioia',bocca:'ride'})]});
 function casco(f){return function(x){x.fillStyle='#fdf6e6';x.beginPath();x.ellipse(222,104,112,74,0,PI,TAU);x.fill();x.fillStyle=GI;x.beginPath();x.ellipse(222,102,98,62,0,PI,TAU);x.fill();x.fillRect(112,98,220,16);x.fillStyle='#fff6e6';x.fillRect(126,470,190,20);if(f)f(x)}}
 B.te=[{tipo:'giacca',c1:AR,c2:'#2a3a5a',c3:'#fdf6e6',crav:0,hair:'corti',cap:'#3a241c',pelle:1},{tipo:'giacca',c1:AR,c2:'#2a3a5a',c3:'#fdf6e6',crav:0,hair:'lunghi',cap:'#5a3420',pelle:0}].map(function(o){return[v(o,{},casco()),v(o,{occhi:'gioia',bocca:'ride'},casco()),v(o,{},casco(urlo))]});
 B.uo=[{tipo:'canotta',c1:'#e6d8b8',c2:'#6a5040',hat:'coppola',hatc:'#6a4a3a',hatc2:'#4a3228',hair:'corti',cap:'#2a1a12',pelle:1},{tipo:'giacca',c1:'#6a5a48',c2:'#4a3a34',c3:'#e6d8b8',crav:0,hat:'coppola',hatc:'#4a4a52',hair:'corti',cap:'#5a3a24',barba:'#5a3a24',pelle:0}].map(function(o){return[v(o)]})}
function scena(t){TT=t;tempo(t);g=C.K.g;g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);S.vista(CAM,t,function(){mondo(t)});sopra(t);S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:tMa,prima:1,parla:tPag+.48-tMa,max:21});
})();
