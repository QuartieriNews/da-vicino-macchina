(function(){
var L=LAB,E=L.E,key=L.key,seg=L.seg,clamp=L.clamp,lerp=L.lerp,DUR=50.4,TAU=Math.PI*2;
var TX=RADICI.TX,SG=RADICI.seg,GR=RADICI.sald,MAL=RADICI.MAL,BASE=RADICI.base;
var cv=document.getElementById('c'),g=cv.getContext('2d');g.imageSmoothingQuality='high';
function mk(w,h){var c=document.createElement('canvas');c.width=Math.round(w);c.height=Math.round(h);return c}
var A=function(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().indexOf(w)===0&&n--===0)return PAROLE[i][1];throw new Error('ancora '+w)};

/* ---------- albero ---------- */
var LV=['#17301f','#204227','#2c5a30','#3f7437','#5f923d','#8bb247','#b9cf62'];
function foglia(c,x,y,s,a,col){c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.fillStyle=col;c.beginPath();c.moveTo(0,.95);c.lineTo(-.18,.5);c.lineTo(-.85,.62);c.lineTo(-.62,.18);c.lineTo(-1,-.22);c.lineTo(-.46,-.26);c.lineTo(-.4,-.78);c.lineTo(-.1,-.55);c.lineTo(0,-1.05);c.lineTo(.1,-.55);c.lineTo(.4,-.78);c.lineTo(.46,-.26);c.lineTo(1,-.22);c.lineTo(.62,.18);c.lineTo(.85,.62);c.lineTo(.18,.5);c.closePath();c.fill();c.restore()}
function albero(seed,sc,nf){var R=L.rng(seed),W=1560,H=1960,c=mk(W*sc,H*sc),x=c.getContext('2d');x.scale(sc,sc);x.translate(W/2,H-60);
  // foglie dietro
  var CL=[];for(var i=0;i<34;i++){var a=R()*TAU,r=Math.sqrt(R());CL.push([Math.cos(a)*r*560,-1330+Math.sin(a)*r*430,130+R()*120])}CL.push([0,-1330,260],[-300,-1130,210],[300,-1150,210],[-190,-960,170],[230,-950,175],[-420,-985,150],[440,-1000,150],[0,-1010,150]);
  function chioma(n,smin,smax,o,scuro){var P=[];for(var i=0;i<n;i++){var k=CL[Math.floor(R()*CL.length)],a=R()*TAU,r=Math.sqrt(R())*k[2];P.push([k[0]+Math.cos(a)*r,k[1]+Math.sin(a)*r*.82,k])}
    P.sort(function(a,b){return b[1]-a[1]});P.forEach(function(p){var k=p[2],l=.5-.55*((p[1]-k[1])/k[2])-.22*((p[0]-k[0])/k[2])-.25*((p[1]+1330)/430)+(R()-.5)*.35;var ix=clamp(Math.round(l*6)-scuro,0,6);foglia(x,p[0],p[1],smin+R()*(smax-smin),R()*TAU,LV[ix])})}
  chioma(nf*.45,20,40,1,3);
  // tronco e rami
  function ramo(x0,y0,a,l,w,d){var x1=x0+Math.cos(a)*l,y1=y0+Math.sin(a)*l,w1=w*.66,nx=-Math.sin(a),ny=Math.cos(a);x.fillStyle=d%2?'#c9bf9c':'#b8ad8a';x.beginPath();x.moveTo(x0+nx*w/2,y0+ny*w/2);x.lineTo(x1+nx*w1/2,y1+ny*w1/2);x.lineTo(x1-nx*w1/2,y1-ny*w1/2);x.lineTo(x0-nx*w/2,y0-ny*w/2);x.fill();x.beginPath();x.arc(x1,y1,w1/2,0,TAU);x.fill();
    if(d<5){ramo(x1,y1,a-.32-R()*.3,l*(.72+R()*.15),w1*.82,d+1);ramo(x1,y1,a+.3+R()*.32,l*(.72+R()*.15),w1*.82,d+1);if(R()<.3)ramo(x1,y1,a+(R()-.5)*.3,l*.8,w1*.7,d+1)}}
  ramo(-26,-900,-1.95,230,92,0);ramo(28,-905,-1.18,235,96,0);ramo(0,-930,-1.55,250,84,0);
  x.save();x.beginPath();x.moveTo(-190,26);x.bezierCurveTo(-120,-10,-108,-120,-100,-300);x.bezierCurveTo(-92,-560,-84,-760,-78,-960);x.lineTo(80,-960);x.bezierCurveTo(86,-740,92,-520,102,-300);x.bezierCurveTo(110,-120,124,-8,196,26);x.closePath();x.fillStyle='#d9cfac';x.fill();x.clip();
  var PC=['#efe8cd','#aeb48f','#7f8763','#c4b792','#96a07c','#f6f0da','#6c7455'];
  for(var i=0;i<210;i++){var bx=(R()-.5)*300,by=40-R()*1010,bw=16+R()*46,bh=26+R()*80,n=9,q=[];for(var j=0;j<n;j++){var a=j/n*TAU,r=.72+R()*.42;q.push([bx+Math.cos(a)*bw*r,by+Math.sin(a)*bh*r])}
    x.fillStyle=PC[Math.floor(R()*PC.length)];x.beginPath();q.forEach(function(p,j){var m=q[(j+1)%n],mx=(p[0]+m[0])/2,my=(p[1]+m[1])/2;if(!j)x.moveTo(mx,my);else x.quadraticCurveTo(p[0],p[1],mx,my)});var p=q[0],m=q[1];x.quadraticCurveTo(p[0],p[1],(p[0]+m[0])/2,(p[1]+m[1])/2);x.fill()}
  var gr=x.createLinearGradient(-120,0,130,0);gr.addColorStop(0,'rgba(255,240,190,.30)');gr.addColorStop(.35,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(38,24,40,.62)');x.fillStyle=gr;x.fillRect(-220,-980,440,1020);
  gr=x.createLinearGradient(0,-980,0,-640);gr.addColorStop(0,'rgba(20,30,22,.75)');gr.addColorStop(1,'rgba(20,30,22,0)');x.fillStyle=gr;x.fillRect(-220,-980,440,360);x.restore();
  chioma(nf*.62,18,38,1,0);
  return{c:c,sc:sc,W:W,H:H}}
var TREE=[albero(7,1.55,5200),albero(23,.72,3000),albero(61,.72,3000)];
function disAlbero(i,x,o){o=o||{};var T=i===2?TREE[0]:TREE[1+i%2],s=o.s||1;g.save();g.translate(x,0);if(o.rot)g.rotate(o.rot);if(o.mir)g.scale(-1,1);g.transform(1,0,(o.sway||0),1,0,0);g.globalAlpha=o.a===undefined?1:o.a;g.drawImage(T.c,-T.W/2*s,-(T.H-60)*s,T.W*s,T.H*s);g.restore()}

/* ---------- fondali ---------- */
var CASE=(function(){var c=mk(2600,1100),x=c.getContext('2d'),R=L.rng(5);[['#e3ae45',.0,520],['#d18a37',1,360]].forEach(function(z){var px=-60;while(px<2600){var w=190+R()*190,h=z[2]+R()*230;x.fillStyle=z[0];x.fillRect(px,1100-h,w,h);x.fillStyle=z[1]?'#b87030':'#d39b39';x.fillRect(px+w-26,1100-h,26,h);x.fillStyle=z[1]?'#f6d079':'#f0c767';for(var yy=1100-h+34;yy<1060;yy+=66)for(var xx=px+24;xx<px+w-54;xx+=52)if(R()<.82)x.fillRect(xx,yy,24,34);if(R()<.5){x.fillStyle=z[0];x.fillRect(px+w*.3,1100-h-34,46,34)}px+=w+8+R()*40}});return c})();
var SX=-2400,SW=5500,SS=.8,SUOLO=(function(){var c=mk(SW*SS,2700*SS),x=c.getContext('2d'),R=L.rng(9);x.scale(SS,SS);x.translate(-SX,0);
  var q=x.createLinearGradient(0,0,0,2700);q.addColorStop(0,'#4a2c36');q.addColorStop(.12,'#3a2230');q.addColorStop(.35,'#21141f');q.addColorStop(.6,'#140d16');q.addColorStop(1,'#0c0810');x.fillStyle=q;x.fillRect(SX,0,SW,2700);
  for(var i=0;i<1500;i++){var y=140+Math.pow(R(),1.4)*2500,s=3+R()*R()*30,d=1-y/2900;x.fillStyle='rgba('+[150,108,100].map(function(v){return Math.round(v*d)})+','+(.12+R()*.4)+')';x.beginPath();x.ellipse(SX+R()*SW,y,s*1.3,s*.8,R()*3,0,TAU);x.fill()}
  for(var i=0;i<14;i++){x.strokeStyle='rgba(255,220,170,.035)';x.lineWidth=20+R()*60;x.beginPath();var y0=220+R()*2300;x.moveTo(SX,y0);for(var k=0;k<=12;k++)x.lineTo(SX+k*SW/12,y0+Math.sin(k*1.3+i)*46);x.stroke()}
  // marciapiede, asfalto, massicciata
  x.fillStyle='#2b2530';x.fillRect(SX,22,SW,54);x.fillStyle='#4b4450';for(var i=0;i<2600;i++)x.fillRect(SX+R()*SW,24+R()*50,2+R()*4,2+R()*3);
  x.fillStyle='#5a4a48';x.fillRect(SX,76,SW,62);for(var i=0;i<1700;i++){x.fillStyle=['#7a6660','#8c7a70','#4c3d3d'][i%3];x.beginPath();x.ellipse(SX+R()*SW,82+R()*52,5+R()*9,4+R()*6,R()*3,0,TAU);x.fill()}
  x.fillStyle='#e9dcc0';x.fillRect(SX,0,SW,24);x.fillStyle='#b7a88c';x.fillRect(SX,20,SW,6);for(var k=SX;k<SX+SW;k+=120){x.fillStyle='#c4b699';x.fillRect(k,0,4,22)}
  // tubo, cavo, anfora
  x.fillStyle='#5b6b78';x.fillRect(SX,1010,900,40);x.fillStyle='#7f93a1';x.fillRect(SX,1016,900,8);
  x.save();x.translate(-560,1010);x.rotate(.5);x.fillStyle='#b8653c';x.beginPath();x.moveTo(-18,-120);x.lineTo(18,-120);x.lineTo(14,-86);x.bezierCurveTo(70,-60,62,40,8,120);x.lineTo(-8,120);x.bezierCurveTo(-62,40,-70,-60,-14,-86);x.closePath();x.fill();x.strokeStyle='#b8653c';x.lineWidth=11;x.beginPath();x.arc(-28,-74,26,1.6,4.6);x.stroke();x.beginPath();x.arc(28,-74,26,-1.5,1.5);x.stroke();x.restore();
  return c})();

/* ---------- radici: tele che si riempiono in ordine di distanza ---------- */
var RY=-20,RH=1420;
function tela(ord,stile){var C=[0,1,2].map(function(){var c=mk(SW,RH),x=c.getContext('2d');x.lineCap='round';x.translate(-SX,-RY);return x}),n=0,V=ord.i;
  return{d:function(){C.forEach(function(x){g.drawImage(x.canvas,SX,RY)})},a:function(d){if(n>0&&ord.k(V[n-1])>d+.01){C.forEach(function(x){x.save();x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,SW,RH);x.restore()});n=0}while(n<V.length&&ord.k(V[n])<=d)stile(C,V[n++])}}}
function line(x,s,w,col,oy){x.strokeStyle=col;x.lineWidth=w;x.beginPath();x.moveTo(s[0],s[1]+(oy||0));x.lineTo(s[2],s[3]+(oy||0));x.stroke()}
function ambra(C,s){var d=clamp(s[1]/1200);line(C[0],s,s[4]+6,'#150c14');line(C[1],s,s[4],'rgb('+[lerp(250,196,d),lerp(196,104,d),lerp(92,58,d)].map(Math.round)+')');if(s[4]>4)line(C[2],s,s[4]*.26,'#ffeec0',-s[4]*.2)}
function rosa(C,s){line(C[0],s,s[4]+8,'#3a0728');line(C[1],s,s[4]+1.5,'#d3176f');if(s[4]>3)line(C[2],s,s[4]*.32,'#ff9fd0',-s[4]*.15)}
var ALL=SG.concat(GR.map(function(q){var a=Math.min(Math.abs(q.x1-TX[q.t]),600);return[q.x1,q.y1,q.x2,q.y2,q.w,q.t,900,q.d]}));
var oOwn={i:ALL.slice().sort(function(a,b){return a[6]-b[6]}),k:function(s){return s[6]}},oMal={i:ALL.slice().sort(function(a,b){return a[7]-b[7]}),k:function(s){return s[7]}};
var tA=tela(oOwn,ambra),tM=tela(oMal,rosa),MAXO=oOwn.i[oOwn.i.length-1][6],MAXM=oMal.i[oMal.i.length-1][7];
var tV=(function(){var f=SG.filter(function(s){return s[5]===2&&s[6]<560});var o={i:f.sort(function(a,b){return a[6]-b[6]}),k:function(s){return s[6]}};return tela(o,function(C,s){var w=s[4]*.42+1;line(C[0],s,w+4,'#0c1a10');line(C[1],s,w,'#7be08a');if(w>4)line(C[2],s,w*.3,'#e4ffd9',-w*.2)})})();
var glow=mk(270,480),gx=glow.getContext('2d'),gl2=mk(270,480),gy=gl2.getContext('2d');
var tX=A('eppure'),tSot=A('sotto.'),tSiamo=A('siamo'),tInc=A('incontrano'),tSal=A('saldano'),tCosa=A('una',0),tAmm=A('ammala'),tChi=A('si',3),tVia=A('viaggia'),tNess=A('nessuno'),tNov=A('novembre'),tArea=A('aree'),tPer=A('per',1),tPrima=A('prima'),tSani=A('quelli'),tMal=A("l'albero"),tUlt=A('ultimo'),tRad,tPosto=A('al',1),tVal=A('vallis'),tRes=A('resiste'),tMon=A('montesacro',1),tOgni=A('ogni'),tE=A('adesso')-.1;
tRad=A('poi,');tCosa=A('diventano');tPosto=A('posto')-.2;tPer=A('fermare')-.1;
var C1=L.rng(77),SPORE=[];for(var i=0;i<260;i++)SPORE.push([C1(),C1(),C1(),C1()]);
var DOM={};['tit','cartello','k1','k2','vc','segui','brand','cap'].forEach(function(k){DOM[k]=document.getElementById(k)});
var cap=L.didascalie(DOM.cap,PAROLE,{max:19});
function on(el,p,tr){el.style.opacity=p<=0?0:Math.min(1,p*1.6);el.style.transform=tr}

/* ---------- camera ---------- */
var CAM=[[0,[0,-700,1.30]],[tX+.2,[0,-660,1.40],'sine'],[A('comincerebbero')-.1,[0,-640,1.44],'sine'],[A('proprio')+.25,[0,-395,2.05],'o5'],[tSot-.32,[0,-380,2.12],'sine'],[tSot+.75,[0,470,1.30],'io'],
 [tSiamo+.1,[0,430,1.15],'sine'],[tSiamo+1.15,[0,20,.60],'io'],[A('lungo')-.1,[0,20,.61],'sine'],[A('radici')-.1,[250,300,.98],'io'],[tInc,[420,300,1.34],'io'],[tSal-.05,[455,290,1.75],'io'],[tCosa,[455,285,1.86],'sine'],[tCosa+1.0,[410,190,.415],'io'],[tAmm-1.0,[410,190,.40],'sine'],
 [tAmm+.05,[820,-40,1.25],'io'],[tChi-.1,[820,-10,1.42],'sine'],[tChi+1.9,[700,260,1.12],'io'],[tVia,[560,300,1.25],'sine'],[tVia+1.7,[150,330,1.28],'io'],[tNess-.15,[0,190,1.0],'io'],[tNess+.9,[0,-90,.60],'io'],
 [tNov-.15,[0,-90,.59],'sine'],[tNov+1.2,[410,120,.40],'io'],[tPer-.2,[410,120,.39],'sine'],[tPer+1.4,[820,20,.485],'io'],[tRad-.1,[820,40,.49],'sine'],[tRad+.9,[820,300,.55],'io'],[tPosto-.1,[820,300,.55],'sine'],
 [tPosto+1.1,[0,-40,1.05],'io'],[tMon-.25,[0,-50,1.12],'sine'],[tMon+1.2,[0,1050,.95],'io'],[tE-.35,[0,2050,.95],'sine'],[tE+1.0,[0,-700,1.30],'io'],[DUR,[0,-700,1.30]]];
var SEPOLTI=[[-250,1250,'senza tram?',-5],[270,1420,"alla fonte?",4],[-210,1600,"l'aria?",3],[230,1790,'i nomi dei monti?',-4],[-260,1960,'si ferma a Jonio?',5],[240,2140,'le nutrie?',-3]];

function paint(t){t=clamp(t,0,DUR-.0001);
  var K=key(CAM,t),cx=K[0],cy=K[1],z=K[2];
  var sh=0;[[A('tagliarlo')-.05,9],[tSot+.35,16],[tPrima+.95,14],[tPrima+1.4,14],[tUlt+.42,20]].forEach(function(q){var d=t-q[0];if(d>0&&d<.5)sh+=q[1]*Math.exp(-d*9)});
  cx+=sh*(L.noise1(t*31,1)-.5)*2/z;cy+=sh*(L.noise1(t*31,2)-.5)*2/z;
  var fine=t>tE+.15; // stato iniziale ripristinato per il giro continuo
  g.setTransform(1,0,0,1,0,0);var hor=(0-cy)*z+960;
  // cielo
  if(hor>-50){var q=g.createLinearGradient(0,Math.min(0,hor-1700),0,hor);q.addColorStop(0,'#f6cf63');q.addColorStop(.55,'#f7dd93');q.addColorStop(1,'#fbeec6');g.fillStyle=q;g.fillRect(0,0,1080,1920);
    g.fillStyle='rgba(255,250,226,.85)';g.beginPath();g.arc(760-cx*z*.05,hor-820*Math.pow(z,.6),190*Math.pow(z,.5),0,TAU);g.fill();
    var bz=Math.pow(z,.75);for(var k=-1;k<2;k++)g.drawImage(CASE,540-1300*bz-cx*z*.45+k*2560*bz,hor-1000*bz,2600*bz,1010*bz)}else{g.fillStyle='#0c0810';g.fillRect(0,0,1080,1920)}
  g.setTransform(z,0,0,z,540-cx*z,960-cy*z);
  g.drawImage(SUOLO,SX,0,SW,2700);g.fillStyle='#0c0810';g.fillRect(SX,2695,SW,900);
  // buio sotto quando si guarda in superficie
  // radici
  var gOwn=fine?0:key([[tSot-.15,0],[tSiamo+.9,MAXO+5,'sine']],t);
  var tolte=seg(t,tRad+.1,tRad+1.35),wide=seg(t,tCosa,tCosa+.7)*(1-seg(t,tAmm-1,tAmm-.2));
  var fr=fine?0:key([[tAmm-.05,0],[tChi+.2,170,'sine'],[tChi+2,560,'sine'],[tVia,760,'sine'],[tNess-.1,1500,'sine'],[tNov+1.8,MAXM*.92,'sine']],t);
  function strato(T,clipT){ // disegna una tela di radici, togliendo gli alberi abbattuti dal basso
    if(tolte<=0||t<tRad){T.d();return}
    if(tolte>=1){return}
    g.save();var yy=lerp(1400,-20,E.i(tolte));g.beginPath();g.rect(SX,RY,SW,Math.max(1,yy-RY));g.clip();T.d();g.restore()}
  if(gOwn>0&&t<tMon+1.5){tA.a(gOwn);if(t<tPosto+.2)strato(tA);if(fr>0&&t<tPosto){tM.a(fr);strato(tM)}}
  // saldature
  if(gOwn>0&&t<tRad)GR.forEach(function(s,i){var p=seg(t,tSal-.15+(i%4)*.09,tSal+.35+(i%4)*.09);if(p<=0)return;var inf=fr>s.d;g.fillStyle=inf?'#ff9fd0':'#fff3cf';g.beginPath();g.arc(s.x,s.y,(s.w*.8+4)*E.back(p),0,TAU);g.fill();var u=seg(t,tSal-.1+(i%4)*.09,tSal+.75+(i%4)*.09);if(u>0&&u<1){g.strokeStyle='rgba(255,243,207,'+(1-u)+')';g.lineWidth=7*(1-u)+1;g.beginPath();g.arc(s.x,s.y,20+90*E.o(u),0,TAU);g.stroke()}});
  // bagliore: impulsi ambra e fronte del fungo
  if(t>tSot&&t<tPosto&&cy>-300){gx.setTransform(1,0,0,1,0,0);gx.globalCompositeOperation='source-over';gx.clearRect(0,0,270,480);var k=.25;gx.setTransform(z*k,0,0,z*k,(540-cx*z)*k,(960-cy*z)*k);gx.lineCap='round';
    var a=(540)/z+60,x0=cx-a,x1=cx+a;
    if(fr>0){for(var i=0;i<oMal.i.length;i++){var s=oMal.i[i],d=fr-s[7];if(d<0)break;if(s[0]<x0||s[0]>x1||tolte>0)continue;var h=d<150?1-d/150:0;var b=.20+.14*Math.sin(s[7]*.02-t*7);gx.globalAlpha=Math.min(1,h*1.1+b);gx.strokeStyle=h>.45?'#ffd9ee':'#ff2e88';gx.lineWidth=s[4]*1.2+(h>0?9*h:2)+2/z;gx.beginPath();gx.moveTo(s[0],s[1]);gx.lineTo(s[2],s[3]);gx.stroke()}}
    var pw=Math.max(seg(t,tSot,tSot+.5)*(1-seg(t,tSiamo+.6,tSiamo+1.6))*.9,wide,.25*(1-seg(t,tAmm-.6,tAmm)));
    if(pw>.01){var ph=((t-tSot)*900);oOwn.i.forEach(function(s){if(s[0]<x0||s[0]>x1||s[6]>gOwn)return;var e=((s[6]-ph)%620+620)%620;var h=e>470?(e-470)/150:0;var v=(.10+h*.9)*pw;if(v<.05)return;gx.globalAlpha=v;gx.strokeStyle='#ffc94d';gx.lineWidth=s[4]+5*h+2/z;gx.beginPath();gx.moveTo(s[0],s[1]);gx.lineTo(s[2],s[3]);gx.stroke()})}
    gy.clearRect(0,0,270,480);gy.filter='blur(5px)';gy.globalAlpha=1;gy.drawImage(glow,0,0);gy.filter='none';gx.globalAlpha=1;
    g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='lighter';g.globalAlpha=.95;g.drawImage(gl2,0,0,1080,1920);g.globalAlpha=.5;g.drawImage(glow,0,0,1080,1920);g.restore()}
  // spore
  if(fr>0&&t<tRad+.8){SPORE.forEach(function(p,i){var s=oMal.i[Math.floor(p[0]*oMal.i.length)];if(s[7]>fr)return;var u=(t*.35+p[1])%1;g.fillStyle='rgba(255,150,205,'+(.75*Math.sin(u*Math.PI))+')';g.beginPath();g.arc(s[0]+(p[2]-.5)*50+Math.sin(t*2+i)*8,s[1]+(p[3]-.5)*60-u*30,1.8+p[3]*2.6,0,TAU);g.fill()})}
  // alberi
  TX.forEach(function(x,i){var o={sway:Math.sin(t*1.1+i*1.7)*.006,mir:i%3===1};var cade=null;if(!fine){if(i===2)cade=[tPrima+.25,-1];if(i===4)cade=[tPrima+.7,1];if(i===3)cade=[tUlt-.25,1]}
    if(t>tRad+.3&&!fine&&(i===2||i===3||i===4)){var su=1-E.i(seg(t,tRad+.35,tRad+1.1));if(su>0){g.save();g.globalAlpha=su;g.translate(0,60*(1-su));moncone(x,i,1);g.restore()}return}
    if(cade&&t>cade[0]){var p=seg(t,cade[0],cade[0]+.72);o.rot=cade[1]*1.45*E.i(p);o.a=1-seg(t,cade[0]+.72,cade[0]+1.05);moncone(x,i,seg(t,cade[0],cade[0]+.1));if(o.a<=0)return;
      if(p>.9){for(var k=0;k<22;k++){var u=seg(t,cade[0]+.66,cade[0]+1.3),r=L.rng(k+i*50);g.fillStyle='rgba(233,220,192,'+(.7*(1-u))+')';g.beginPath();g.arc(x+cade[1]*(100+r()*1500),-10-r()*160*u,(20+r()*60)*(.4+u),0,TAU);g.fill()}}}
    disAlbero(i,x,o);
    // lesione visibile alla base del malato: macchie a fiamma
    if(i===3&&fr>0&&!(cade&&t>cade[0])){var u=E.o(seg(t,tAmm-.05,tChi+.6));[[-34,230,34],[8,300,40],[44,190,28],[-70,110,22],[76,100,20]].forEach(function(m,k){var R=L.rng(k+5),h=m[1]*u,w=m[2]*u,q=[],n=7;for(var j=0;j<=n;j++){var v=j/n;q.push([x+m[0]*(1-.35*v)-w*(1-v)*(.8+R()*.5),22-h*v])}for(var j=n;j>=0;j--){var v=j/n;q.push([x+m[0]*(1-.35*v)+w*(1-v)*(.8+R()*.5),22-h*v])}
      g.fillStyle='#6d1048';g.beginPath();q.forEach(function(p,j){var r=q[(j+1)%q.length];if(!j)g.moveTo((p[0]+r[0])/2,(p[1]+r[1])/2);else g.quadraticCurveTo(p[0],p[1],(p[0]+r[0])/2,(p[1]+r[1])/2)});g.closePath();g.fill();g.lineWidth=4;g.strokeStyle='#d3176f';g.stroke()})}
  });
  function moncone(x,i,p){g.fillStyle='#b8ad8a';g.beginPath();g.moveTo(x-150,24);g.quadraticCurveTo(x-112,0,x-104,-54);g.lineTo(x+104,-54);g.quadraticCurveTo(x+116,0,x+154,24);g.fill();g.fillStyle='#f2e2b4';g.beginPath();g.ellipse(x,-54,104,20,0,0,TAU);g.fill();g.strokeStyle='#cba86a';g.lineWidth=4;[74,44,16].forEach(function(r){g.beginPath();g.ellipse(x,-54,r,r*.19,0,0,TAU);g.stroke()});if(i===3){g.fillStyle='#8a1a5a';g.beginPath();g.ellipse(x+26,-54,46,9,0,0,TAU);g.fill()}}
  // numeri d'ordine
  if(t>tPrima-.35&&t<tRad+.4)[[2,'1',tPrima-.3],[4,'1',tPrima-.15],[3,'2',tMal-.05]].forEach(function(q){var p=seg(t,q[2],q[2]+.3);if(p<=0)return;var a=1-seg(t,tRad,tRad+.3);g.save();g.globalAlpha=a;g.translate(TX[q[0]],-360);g.scale(E.back(p),E.back(p));g.fillStyle=q[1]==='1'?'#e4322b':'#8a1a5a';g.beginPath();g.arc(0,0,150,0,TAU);g.fill();g.lineWidth=16;g.strokeStyle='#fff6dc';g.stroke();g.fillStyle='#fff6dc';g.font='700 200px Osw';g.textAlign='center';g.textBaseline='middle';g.fillText(q[1],0,14);g.restore()});
  // nastro dell'area delimitata
  var na=seg(t,tArea-.1,tArea+.55)*(1-seg(t,tPer+.6,tPer+1.1));if(na>0){g.save();g.beginPath();g.rect(-2300,-330,5200*E.o(na),130);g.clip();for(var k=-2400;k<3000;k+=90){g.fillStyle=(Math.round(k/90)%2)?'#e4322b':'#fff6dc';g.beginPath();g.moveTo(k,-315);g.lineTo(k+91,-315);g.lineTo(k+51,-215);g.lineTo(k-40,-215);g.fill()}g.restore()}
  // croce di vernice sul tronco
  if(t<tE-.2){croce(0.45,.62,[[-92,-585],[92,-395]]);croce(.98,1.42,[[92,-590],[-92,-398]])}
  function croce(a,b,P){var p=seg(t,a,b);if(p<=0||(t>tPrima+.25&&true))return;var R=L.rng(P[0][0]>0?3:4),x0=P[0][0],y0=P[0][1],x1=P[1][0],y1=P[1][1],n=26;g.fillStyle='#e4322b';for(var i=0;i<=n*p;i++){var u=i/n,x=lerp(x0,x1,u)+(R()-.5)*7,y=lerp(y0,y1,u)+(R()-.5)*7;g.globalAlpha=1;g.beginPath();g.arc(x,y,17+R()*7,0,TAU);g.fill();for(var k=0;k<5;k++){var a2=R()*TAU,r=24+R()*26;g.globalAlpha=.7;g.beginPath();g.arc(x+Math.cos(a2)*r,y+Math.sin(a2)*r,1+R()*3.4,0,TAU);g.fill()}
      if(i%8===3){var c=clamp((t-a-.2)/1.8)*(40+R()*80);g.globalAlpha=1;g.fillRect(x-3.5,y,7,c);g.beginPath();g.arc(x,y+c,5.5,0,TAU);g.fill()}else R()}g.globalAlpha=1}
  // alberello Vallis Clausa
  if(t>tPosto&&t<tE){var p=E.o(seg(t,tPosto+.35,tVal+.4)),h=720*p;tV.a(540*E.sine(seg(t,tPosto+.5,tRes+.2)));tV.d();g.save();g.strokeStyle='#cdbf95';g.lineCap='round';g.fillStyle='#cdbf95';g.beginPath();g.moveTo(-50*p,24);g.quadraticCurveTo(-18*p,6,-15*p,-90*p);g.lineTo(15*p,-90*p);g.quadraticCurveTo(18*p,6,50*p,24);g.fill();g.lineWidth=34*p+2;g.beginPath();g.moveTo(0,-20*p);g.quadraticCurveTo(-14,-h*.5,0,-h);g.stroke();g.strokeStyle='#8e9a6c';g.lineWidth=9*p;g.setLineDash([46,60]);g.beginPath();g.moveTo(5,-50);g.quadraticCurveTo(-8,-h*.5,5,-h);g.stroke();g.setLineDash([]);
    var R=L.rng(90);for(var i=0;i<230;i++){var a=R()*TAU,r=Math.sqrt(R()),u=clamp((p-.35-R()*.4)/.25),x=Math.cos(a)*r*240*p,y=-h-40+Math.sin(a)*r*200*p,s=(17+R()*20)*E.back(u),q=R(),b=R()*TAU;if(u>0)foglia(g,x,y,s,b+Math.sin(t*2+i)*.1,['#2c7a3c','#46a04c','#7be08a','#b6f2a0'][Math.floor(q*4)])}
    var u=seg(t,tRes-.1,tRes+.9);if(u>0&&u<1){g.strokeStyle='rgba(180,255,170,'+(1-u)+')';g.lineWidth=26*(1-u);g.beginPath();g.arc(0,-200,200+900*E.o(u),0,TAU);g.stroke()}g.restore()}
  // perché sepolti (altre puntate vere di Montesacro)
  if(t>tMon-.2&&t<tE+.8){SEPOLTI.forEach(function(s,i){g.save();g.translate(s[0]+Math.sin(t*1.3+i)*8,s[1]);g.rotate(s[3]*Math.PI/180);g.textAlign='center';g.font='700 62px Osw';var a=g.measureText('PERCHÉ').width;g.font='italic 400 80px Ser';var b=g.measureText(s[2]).width,w=Math.max(a,b)+70;var sy=(s[1]-cy)*z+960,l=Math.exp(-Math.pow((sy-1000)/420,2));g.globalAlpha=clamp((sy-560)/130)*clamp((1500-sy)/160);g.shadowColor='#ffc94d';g.shadowBlur=60*l;g.fillStyle=l>.25?'#ffcf4a':'#6d5530';g.beginPath();g.roundRect(-w/2,-86,w,172,18);g.fill();g.shadowBlur=0;g.fillStyle='#1c1420';g.font='700 62px Osw';g.fillText('PERCHÉ',0,-22);g.font='italic 400 80px Ser';g.fillText(s[2],0,52);g.restore()})}
  // scie del tuffo e della risalita
  g.setTransform(1,0,0,1,0,0);[[tSot-.2,tSot+.7,1],[tE-.2,tE+.85,-1]].forEach(function(q){var p=seg(t,q[0],q[1]);if(p<=0||p>=1)return;var R=L.rng(8);g.globalAlpha=Math.sin(p*Math.PI)*.5;for(var i=0;i<46;i++){var x=R()*1080,h=200+R()*700,y=((R()*2600-q[2]*p*5200*(.5+R()))%2600+2600)%2600-500;g.fillStyle=i%3?'#fff3cf':'#1a0f18';g.fillRect(x,y,2+R()*5,h)}g.globalAlpha=1});
  // vignetta
  var v=g.createRadialGradient(540,900,520,540,960,1240);v.addColorStop(0,'rgba(18,10,20,0)');v.addColorStop(1,'rgba(18,10,20,.55)');g.fillStyle=v;g.fillRect(0,0,1080,1920);

  // testi
  var p0=t>DUR-.9?E.back(seg(t,DUR-.75,DUR-.42)):1,out=seg(t,A('proprio')-.15,A('proprio')+.15),tt=(t>DUR-1)?1:1-out;
  DOM.tit.style.opacity=(t<A('proprio')+.2||t>DUR-.75)?tt:0;DOM.tit.style.transform='translateY('+(t>DUR-1?0:-120*out)+'px) scale('+(t<3?1+.012*t:t>DUR-1?p0:1.036)+')';
  var a;a=seg(t,tSiamo+.45,tSiamo+.8)*(1-seg(t,A('lungo')-.2,A('lungo')+.05));on(DOM.cartello,a,'translateX(-50%) translateY('+(-90*(1-E.back(a)))+'px) rotate(-1.5deg)');
  a=seg(t,tNov-.05,tNov+.2)*(1-seg(t,tPer+.2,tPer+.45));on(DOM.k1,a,'scale('+(.6+.4*E.back(a))+') rotate(-3deg)');
  a=seg(t,tArea-.05,tArea+.2)*(1-seg(t,tPer+.2,tPer+.45));on(DOM.k2,a,'scale('+(.6+.4*E.back(a))+') rotate(2deg)');
  a=seg(t,tVal-.05,tVal+.3)*(1-seg(t,tMon-.2,tMon));on(DOM.vc,a,'translateX(-50%) translateY('+(60*(1-E.back(a)))+'px)');
  a=seg(t,tOgni-.1,tOgni+.25)*(1-seg(t,tE-.25,tE));on(DOM.segui,a,'translateX(-50%) scale('+(.7+.3*E.back(a))+')');
  cap(t);
}
var tl=gsap.timeline({paused:true,onUpdate:function(){paint(tl.time())}});tl.to({p:0},{p:1,duration:DUR,ease:'none'},0);
window.__timelines=window.__timelines||{};window.__timelines.main=tl;window.PAINT=paint;
paint(0);if(document.fonts&&document.fonts.ready)Promise.all(['700 60px Osw','italic 60px Ser','800 60px Int'].map(function(f){return document.fonts.load(f)})).then(function(){paint(tl.time())});
})();
