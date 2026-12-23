(function(){
var L=LAB,E=L.E,seg=L.seg,clamp=L.clamp,lerp=L.lerp,key=L.key,T=TT,DU=TT.du,PA=TT.pa,DUR=TT.dur,TAU=Math.PI*2,FPS=30;
var cv=document.getElementById('c'),g=cv.getContext('2d');g.imageSmoothingQuality='high';
var IN='#1c0a3a',CR='#fae5c0',GI='#ffcf3f',RO='#e5303f',VI='#5b34a8',VI2='#6b43bd',BL='#4e5cbe',PK='#ec4878',VE='#1f9d6b';
var IM={};document.querySelectorAll('#imgs img').forEach(function(i){IM[i.dataset.n]=i});
var U=481,LIV={0:[0,.1,.2,.3,.42,.55,.7,.85,1],1:[0,.3,.55,.7,.85],2:[0,.2,.4,.6,.8],3:[0,.15,.4,.7,1]},SOS=[0,.75,.45,0];
function voce(t){var i=t*FPS,a=Math.floor(i),u=i-a;return lerp(VOCE[a]||0,VOCE[a+1]||0,u)}
function fine(n){return T[n]+DU[n]}
var MANI=[null,{e:T.e1,v:'h1',f:T.e2-.05,r:T.r1,rv:'vero1',rf:T.vero1+.62},{e:T.e2,v:'h2',f:T.e3-.05,r:T.r2},{e:T.e3,v:'h3',f:T.dom-.05,r:T.r3,rv:'vero2',rf:T.vero2+.62}];
var schiocco=fine('mordo')-.30;

/* ---------- la faccia: espressione, apertura ---------- */
function dentro(t){var q=0;for(var k=1;k<4;k++){var m=MANI[k];if(t>m.e-.05&&t<m.f+.05)q=k;if(t>m.r-.05&&t<(m.rf||T.fuori))q=k}return q}
function espr(t){if(t<.3||t>T.zoom)return 3;if(t>=T.mente&&t<T.mordo)return 1;if(t>=T.mordo&&t<T.e1-.1)return 3;
  if(t>T.mmh-.05&&t<T.e2-.05||t>T.mmh3-.05&&t<T.dom)return 1;if(t>T.bugia2+.1&&t<T.e3-.05)return 1;if(t>=T.dom&&t<T.r1)return 1;
  if(t>=T.vero1-.02&&t<T.r3-.08||t>=T.vero2-.02&&t<T.r2-.08)return 2;if(t>=T.papi&&t<T.fin-.05)return 3;if(t>=T.fin-.05)return 1;return 0}
function apre(t){var v=voce(t);if(t<.17)return 1;if(t<.24)return .5;if(t<.34)return 0;
  if(t>schiocco-.22&&t<schiocco+.32)return t<schiocco?1:0;
  if(t>T.zoom-.28)return lerp(.1,1,E.o(seg(t,T.zoom-.28,T.zoom-.05)));
  if(t>=T.tre-.02&&t<T.r1-.05){var n=[T.tre,T.due,T.uno],b=0;n.forEach(function(q){if(t>=q)b=t-q});return .78+.22*Math.exp(-b*9)}
  if(t>=T.morso-.12&&t<T.fuori+.25){if(t<T.morso)return lerp(.6,1,seg(t,T.morso-.12,T.morso-.03));var u=t-T.morso;if(t>T.fuori-.06)return t<T.fuori+.08?.8:.2;return u<.42?.13:u<.52?.36:u<.72?.13:u<.80?.3:.13}
  var d=dentro(t);if(d){var m=MANI[d],a=t<m.f+.06?m.e:m.r,b=t<m.f+.06?m.f:m.rf||T.morso,o=E.o(seg(t,a-.05,a+.14)),c=seg(t,b-.02,b+.05);return lerp(lerp(.1,.62,o)+.2*(1-Math.abs(seg(t,a,a+.3)*2-1))*o+v*.14,.08,c)}
  return .06+.80*v}
function stato(t){var e=espr(t),a=apre(t),l=LIV[e],b=l[0];l.forEach(function(q){if(Math.abs(q-a)<Math.abs(b-a))b=q});return{e:e,m:b,img:IM['b'+e+'_'+String(b).replace('0.','p')]||IM['b'+e+'_'+b]}}
function posto(t){ // centro e scala della maschera
  var q=E.io(seg(t,T.giurano-.12,T.giurano+.2))*(1-E.io(seg(t,schiocco,schiocco+.30))),d=E.io(seg(t,T.dom-.08,T.dom+.25))*(1-E.io(seg(t,T.r1-.1,T.r1+.2))),k=Math.max(q,d);
  return{x:540,y:lerp(930,770,k),s:lerp(1,.80,k),k:k}}
function buco(m){var gi=.175*m,su=.045*m;return{yc:.355+(gi-su)/2,hh:.020+(gi+su)/2,hw:.265+.02*m,lab:.355+gi}}
function ell(x,y,a,b){g.beginPath();g.ellipse(x,y,a,b,0,0,TAU)}

/* ---------- occhi: braci che guardano ---------- */
function rosso(t){var a=.85*seg(t,T.bugia,T.bugia+.05)*(1-seg(t,T.bugia+.22,T.bugia+.30));
  var b=seg(t,T.mente,T.mente+.12)*(1-seg(t,T.mordo-.05,T.mordo+.05))*.0;var c=t>T.morso-.3&&t<T.fuori?1:0,d=t>T.sapevo-.05?(1-seg(t,T.zoom+.05,DUR-.04))*(.35+.65*seg(t,T.occhi+.30,T.occhi+.5)*(.75+.25*Math.sin((t-T.occhi)*22))):0;return Math.max(a,b,c,d)}
function occhi(t,p,st){var R=U*p.s,s=SOS[st.e],ap=lerp(.058,.022,s)*.86*R,ax=.092*.86*R,ro=rosso(t),d=dentro(t);
  var lx=0,ly=0;if(d){ly=.55;lx=Math.sin(t*1.7)*.12}else if(t>T.giurano-.1&&t<T.mente)lx=key([[T.giurano,-.7],[T.giurano+.45,-.7],[T.giurano+.6,0],[T.giurano+.8,0],[T.giurano+.95,.7]],t),ly=.6;else if(t>T.dom&&t<T.r1){lx=Math.sin((t-T.dom)*4.6)*.75;ly=.6}else if(t>T.mente&&t<T.mordo){lx=0;ly=0}
  var bl=0;[1.2,5.2,8.6,18.4,29.3,33.0,39.6,42.0].forEach(function(b){if(t>b&&t<b+.1)bl=1});if(bl)return;
  [-1,1].forEach(function(q){var X=p.x+q*.235*R,Y=p.y-.115*R;g.save();ell(X,Y,ax,ap);g.clip();var px=X+lx*ax*.5,py=Y+ly*ap*.45,r=.040*R*(1+ro*.35),c=ro>.05?'255,'+Math.round(lerp(190,46,ro))+','+Math.round(lerp(60,40,ro)):'255,190,60';
      var gr=g.createRadialGradient(px,py,0,px,py,r*2.3);gr.addColorStop(0,'rgba(255,250,225,1)');gr.addColorStop(.28,'rgba('+c+',1)');gr.addColorStop(.5,'rgba('+c+',.55)');gr.addColorStop(1,'rgba('+c+',0)');g.fillStyle=gr;g.fillRect(X-ax,Y-ax,ax*2,ax*2);g.fillStyle='rgba(38,8,30,.92)';ell(px,py,.0125*R,.0165*R);g.fill();g.restore();
      if(ro>.02&&t>T.r2){g.save();g.globalCompositeOperation='screen';var R2=R*(t>T.sapevo-.05?.30:.15),h=g.createRadialGradient(X,Y,0,X,Y,R2);h.addColorStop(0,'rgba(255,40,40,'+.75*ro+')');h.addColorStop(1,'rgba(255,40,40,0)');g.fillStyle=h;g.fillRect(X-R2,Y-R2,R2*2,R2*2);g.restore()}})}

/* ---------- mani ---------- */
var OM=[];function prepara(){[['m1',1],['m2',2],['m3',3],['m2g',4]].forEach(function(q){var i=IM[q[0]],c=document.createElement('canvas');c.width=i.naturalWidth+120;c.height=i.naturalHeight+60;var x=c.getContext('2d');x.save();x.shadowColor='rgba(20,4,50,.55)';x.shadowBlur=26;x.shadowOffsetX=20;x.shadowOffsetY=22;x.drawImage(i,40,20);x.restore();OM[q[1]]=c})}
function mano(k,x,y,u,rot,num){var s=u/360;g.save();g.translate(x,y);if(rot)g.rotate(rot);g.scale(s,s);g.drawImage(OM[k],-367-40,-547-20);if(num)medaglia(num,10,0,1.0);g.restore()}
function medaglia(n,x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=IN;ell(0,0,88,88);g.fill();g.fillStyle=n==='X'?RO:GI;ell(0,0,76,76);g.fill();g.strokeStyle=IN;g.lineWidth=4;ell(0,0,64,64);g.stroke();g.font='96px Bow';g.textAlign='center';g.fillStyle=IN;g.fillText(n,0,34);g.restore()}
function goccia(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.beginPath();g.moveTo(0,-30);g.bezierCurveTo(6,-10,20,2,20,16);g.arc(0,16,20,0,Math.PI);g.bezierCurveTo(-20,2,-6,-10,0,-30);g.fillStyle='#8fe3ff';g.fill();g.lineWidth=6;g.strokeStyle=IN;g.stroke();g.fillStyle='#fff';ell(-7,14,5,8);g.fill();g.restore()}
function infila(t,p,st,k){ // la mano nella bocca, ritagliata sul foro
  var m=MANI[k],pr=t<m.f+.06,a=pr?m.e:m.r,b=pr?m.f:(m.rf||1e9),b0=buco(st.m),R=U*p.s,u=268,yl=p.y+buco(.62).lab*R,q=E.o(seg(t,a-.02,a+.26)),e=E.i(seg(t,b-.16,b+.12)),yin=yl+.43*u;
  var y=lerp(2560,yin,q)+e*1300,tr=0,x=p.x;if(pr&&k===2&&t>T.bugia-.1)tr=1;if(!pr&&k===2)tr=seg(t,T.papi,T.papi+.5)*1.6;x+=Math.sin(t*2.1+k)*3+tr*Math.sin(t*61)*3.2;y+=Math.sin(t*3.1)*4+tr*Math.sin(t*53)*2.5;
  y-=6*Math.max(0,Math.sin(seg(t,a+.2,a+.42)*Math.PI))*4;
  if(!pr&&k===2&&t>=T.morso){var w=t-T.morso;x+=Math.sin(w*46)*16*(1-seg(w,.9,1.25)*.4);y+=Math.abs(Math.sin(w*23))*14+E.i(seg(w,.55,1.2))*40;if(t>T.fuori-.02)return}
  g.save();g.beginPath();g.ellipse(p.x,p.y+b0.yc*R,b0.hw*.97*R,b0.hh*.96*R,0,0,TAU);g.rect(-200,p.y+b0.yc*R+ (b0.hh*.35)*R,1480,2400);g.clip();mano(k,x,y,u,Math.sin(t*1.3+k)*.012,k);
  if(k===2&&pr){[[2.6,.27,-.02],[3.7,-.24,.12]].forEach(function(o,i){var w=t-(T.h2+o[0]);if(w>0&&w<1.5)goccia(x+o[1]*u,y+(o[2]+w*w*.22)*u,.95*E.back(seg(w,0,.2)))})}
  g.restore();
  g.save();ell(p.x,p.y+b0.yc*R,b0.hw*R,b0.hh*R);g.clip();var gr=g.createLinearGradient(0,p.y+(b0.yc-b0.hh)*R,0,p.y+(b0.yc+b0.hh)*R);gr.addColorStop(0,'rgba(16,5,34,1)');gr.addColorStop(.35,'rgba(16,5,34,.82)');gr.addColorStop(1,'rgba(16,5,34,.05)');g.fillStyle=gr;g.fillRect(p.x-300,p.y,600,700);g.restore()}
function fila(t,p){var a,b,X=[196,540,884];if(t<T.e1){a=T.giurano;b=schiocco}else{a=T.dom;b=T.r1-.10}if(t<a-.1||t>b+.3)return;
  [1,2,3].forEach(function(k,i){var q=E.back(seg(t,a+.02+i*.11,a+.32+i*.11)),e=t<T.e1?E.o(seg(t,b,b+.16)):E.i(seg(t,b-.05,b+.25)),y=lerp(2500,1395+(i===1?26:0),q)+e*1200,sel=0;if(t>T.dom&&t<T.r1){var w=(t-T.dom)*4.6;sel=Math.max(0,Math.sin(t*5+i*2.1))*14}
    mano(k,X[i]+Math.sin(t*2+i)*4,y-sel+Math.sin(t*3+i*2)*5,250,(i-1)*.07+Math.sin(t*2.3+i)*.02,k)})}

/* ---------- lapide ---------- */
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
var LAP=[
 {a:T.centocelle-.06,b:T.giurano-.06,r:[['CENTOCELLE',T.centocelle]],h:190},
 {a:T.giurano-.06,b:T.mente-.06,r:[['IN TRE',T.giurano],['GIURANO',T.giurano+.35]],h:250},
 {a:T.mente-.06,b:T.mordo-.06,r:[['UNO MENTE',T.mente]],h:190,c:RO},
 {a:T.mordo-.06,b:T.e1-.02,r:[['E AL BUGIARDO',T.mordo],['MORDO LA MANO',T.mordo+PA.mordo[3][1]]],h:250},
 {a:T.h1-.18,b:T.e2-.04,n:1,r:[['CENTOCELLE',W('h1',0)],['IN LATINO VUOL DIRE',W('h1',1)],['CENTO STANZE',W('h1',5)]]},
 {a:T.h2-.18,b:T.e3-.04,n:2,r:[['IL FORTE PRENESTINO',W('h2',0)],['L’HANNO FATTO I PAPI',W('h2',3)],['CONTRO I SARACENI',W('h2',7)]]},
 {a:T.h3-.18,b:T.dom-.04,n:3,r:[['FELLINI GIRA QUI',W('h3',0)],['UNA SCENA DE',W('h3',7)],['«LA DOLCE VITA»',W('h3',9)]]},
 {a:T.dom-.04,b:T.r1-.04,r:[['CHI MENTE?',T.chi]],h:200,c:RO},
 {a:T.r1-.04,b:T.cellae-.02,n:1,r:[['CENTOCELLE',0],['IN LATINO VUOL DIRE',0],['CENTO STANZE',0]],v:T.vero1},
 {a:T.cellae-.02,b:T.r3-.04,r:[['CENTUM CELLAE',T.cellae],['FORSE UNA VILLA',T.cellae+PA.cellae[2][1]],['ROMANA, ENORME',T.cellae+PA.cellae[5][1]]],k:VE},
 {a:T.r3-.04,b:T.esterno-.02,n:3,r:[['FELLINI GIRA QUI',0],['UNA SCENA DE',0],['«LA DOLCE VITA»',0]],v:T.vero2},
 {a:T.esterno-.02,b:T.r2-.04,r:[['L’ESTERNO DI UNA',T.esterno],['CASA DEL FILM',T.esterno+PA.esterno[3][1]],['È QUI',T.esterno+PA.esterno[6][1]]],k:VE},
 {a:T.r2-.04,b:T.forte-.02,n:2,r:[['IL FORTE PRENESTINO',0],['L’HANNO FATTO I PAPI',0],['CONTRO I SARACENI',0]],f:T.morso+.06},
 {a:T.forte-.02,b:T.mille-.02,r:[['IL FORTE È DEL',T.forte],['1884',T.forte+PA.forte[4][1]]],h:290,g:1},
 {a:T.mille-.02,b:T.fin-.02,r:[['I SARACENI?',T.mille],['MILLE ANNI PRIMA',T.mille+PA.mille[4][1]]],h:250}];
function W(n,i){return T[n]+PA[n][i][1]}
var GRN=null;
function lapide(t){LAP.forEach(function(q){if(t<q.a||t>=q.b)return;var h=q.h||300,p=E.back(seg(t,q.a,q.a+.2)),y0=246,e=1-seg(t,q.b-.07,q.b),sc=t>T.morso&&q.f?Math.exp(-(t-T.morso)*5)*Math.sin((t-T.morso)*60)*14:0;
  g.save();g.translate(540+sc,y0+h/2);g.scale(1,Math.max(.02,p*e));g.rotate(-.008);g.save();g.shadowColor='rgba(20,4,50,.5)';g.shadowBlur=30;g.shadowOffsetY=18;g.fillStyle=IN;rr(-470,-h/2,940,h,14);g.fill();g.restore();
  g.fillStyle=q.k?'#dff3df':'#fbeed3';rr(-462,-h/2+8,924,h-16,9);g.fill();g.save();rr(-462,-h/2+8,924,h-16,9);g.clip();g.fillStyle='rgba(91,52,168,.22)';g.fillRect(-462,h/2-26,924,20);g.fillStyle='rgba(255,255,255,.7)';g.fillRect(-462,-h/2+8,924,8);g.strokeStyle='rgba(91,52,168,.16)';g.lineWidth=3;for(var i=0;i<9;i++){g.beginPath();var yy=-h/2+20+i*h/8.6;g.moveTo(-470,yy);g.bezierCurveTo(-200,yy+12*Math.sin(i*2.1),150,yy-14*Math.cos(i*1.3),470,yy+8*Math.sin(i));g.stroke()}g.restore();
  g.strokeStyle=IN;g.lineWidth=4;rr(-446,-h/2+24,892,h-48,4);g.stroke();[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(function(c){g.fillStyle=IN;ell(c[0]*446,c[1]*(h/2-24),13,13);g.fill();g.fillStyle='#b9a2dd';ell(c[0]*446-3,c[1]*(h/2-24)-3,5,5);g.fill()});
  var n=q.r.length,ri=n===1?[0]:n===2?(q.g?[-72,48]:[-46,56]):[-76,2,80],sz=n===1?118:n===2?(q.g?[64,150]:[84,84]):[62,62,74];
  q.r.forEach(function(r,i){var s=Array.isArray(sz)?sz[i]:sz,mx=(q.n?690:820);g.font='900 '+s+'px Cin';g.letterSpacing='1px';var w=g.measureText(r[0]).width;if(w>mx){s*=mx/w;g.font='900 '+s+'px Cin';w=mx}var x0=(q.n?72:0)-w/2,y=ri[i]+s*.35,big=(i===n-1)||n===1,co=q.c||(q.n&&i===2?'#7a1fa8':IN);g.textAlign='left';
    var X=x0;for(var j=0;j<r[0].length;j++){var ch=r[0][j],wd=g.measureText(ch).width,u=r[1]===0?1:seg(t,r[1]+j*.020,r[1]+j*.020+.07);if(u>0){g.globalAlpha=u;g.fillStyle='rgba(255,255,255,.9)';g.fillText(ch,X+2.5,y+3);g.fillStyle=co;g.fillText(ch,X,y+(1-u)*-10)}X+=wd}g.globalAlpha=1});
  if(q.n)medaglia(String(q.n),-388,0,.86);
  if(q.v&&t>q.v-.02)timbro('VERO',VE,t-q.v,250,10);if(q.f&&t>q.f){timbro('FALSO',RO,t-q.f,236,6);g.strokeStyle=IN;g.lineWidth=5;g.lineJoin='round';var z=E.o(seg(t,q.f,q.f+.12));[[-120,-1,[20,-46,30,-20]],[60,1,[-24,40,-10,52]]].forEach(function(c){g.beginPath();g.moveTo(c[0],c[1]*h/2);c[2].forEach(function(d,i){g.lineTo(c[0]+d,c[1]*(h/2-(i+1)*34*z))});g.stroke()})}
  g.restore()})}
function timbro(s,c,u,x,y){var k=u<.09?lerp(2.4,1,u/.09):1+.05*Math.exp(-u*12)*Math.sin(u*50);g.save();g.translate(x,y);g.rotate(-.16);g.scale(k,k);g.globalAlpha=Math.min(1,u/.05);g.font='118px Bow';g.letterSpacing='2px';var w=g.measureText(s).width;g.fillStyle='rgba(255,250,240,.94)';rr(-w/2-34,-78,w+68,156,18);g.fill();g.strokeStyle=c;g.lineWidth=13;rr(-w/2-26,-70,w+52,140,13);g.stroke();g.fillStyle=c;g.textAlign='center';g.fillText(s,0,42);g.restore()}

/* ---------- fondo, polvere, stelle ---------- */
function sfondo(t,p){var bi=t>=T.morso&&t<T.forte-.05,c1=VI,c2=VI2,al=null,k=dentro(t);if(bi){c1='#d6243a';c2='#f0483f'}
  g.fillStyle=c1;g.fillRect(-900,-900,2900,3800);g.save();g.translate(p.x,p.y);g.rotate(t*.05*(bi?8:1));g.fillStyle=c2;var n=bi?28:18;for(var i=0;i<n;i++){g.beginPath();g.moveTo(0,0);g.arc(0,0,2300,i*TAU/n,(i+.5)*TAU/n);g.fill()}g.restore();
  var col=null,u=0;[[MANI[1].e,MANI[1].f,GI],[MANI[2].e,MANI[2].f,'#7f8cf0'],[MANI[3].e,MANI[3].f,PK],[MANI[1].r,T.r3,GI],[T.r3,T.r2,PK],[T.r2,T.morso,'#7f8cf0']].forEach(function(q){if(t>q[0]&&t<q[1]+.2){col=q[2];u=E.o(seg(t,q[0],q[0]+.3))*(1-seg(t,q[1],q[1]+.2))}});
  if(col&&u>0){g.fillStyle=col;ell(p.x,p.y,U*1.13*p.s*u,U*1.13*p.s*u);g.fill();g.strokeStyle=IN;g.lineWidth=6;ell(p.x,p.y,U*1.13*p.s*u,U*1.13*p.s*u);g.stroke()}}
var BOT=[[.20,1.2],[schiocco,1],[T.morso,2.2],[T.morso+.52,.8],[T.e1+.05,.35],[T.e2+.05,.35],[T.e3+.05,.35],[T.r1+.05,.3],[T.r3+.05,.3],[T.r2+.05,.3],[T.fuori,.8]];
function polvere(t,p){BOT.forEach(function(b,bi){var u=t-b[0];if(u<0||u>1.5)return;var R=L.rng(31+bi*7),n=Math.round(26*b[1]);for(var i=0;i<n;i++){var a=(R()<.5?0:Math.PI)+(R()-.5)*1.7,v=(180+R()*620)*Math.min(1.3,b[1]),k=u*Math.exp(-u*.9),x=p.x+(a>1.6?-1:1)*110+Math.cos(a)*v*k,y=p.y+.40*U*p.s+Math.sin(a)*v*k*.7+1100*u*u*(.4+R()*.6),r=(3+R()*13)*(1-u/1.7);g.fillStyle=R()<.75?CR:IN;g.save();g.translate(x,y);g.rotate(R()*6+u*8*(R()-.5));g.beginPath();g.moveTo(-r,-r*.6);g.lineTo(r*.7,-r);g.lineTo(r,r*.5);g.lineTo(-r*.4,r);g.fill();g.restore()}});}
function stella(x,y,r,a,c){g.save();g.translate(x,y);g.rotate(a);g.beginPath();for(var i=0;i<10;i++){var q=i%2?r*.46:r;g.lineTo(Math.cos(i*TAU/10)*q,Math.sin(i*TAU/10)*q)}g.closePath();g.fillStyle=c;g.fill();g.lineWidth=5;g.lineJoin='round';g.strokeStyle=IN;g.stroke();g.restore()}
function dolore(t,p){if(t<T.fuori-.02||t>T.mille+.6)return;var u=t-T.fuori,o=E.o(seg(t,T.fuori-.02,T.fuori+.16)),e=E.i(seg(t,T.mille+.0,T.mille+.5)),x=540+Math.sin(u*30)*22*Math.exp(-u*1.1),y=lerp(1480,1420,o)+Math.sin(u*9)*10+e*1300,sc=268*(1+.14*Math.exp(-u*5)*Math.cos(u*24));
  mano(4,x,y,sc,Math.sin(u*19)*.10*Math.exp(-u*.7),2);for(var i=0;i<5;i++){var a=u*3.4+i*TAU/5;stella(x+Math.cos(a)*250,y-300+Math.sin(a)*84,44+8*Math.sin(u*9+i),a,i%2?'#fff':GI)}}
function linee(t){var u=t-T.morso;if(u<0||u>.5)return;var R=L.rng(4);g.save();g.translate(540,1130);g.fillStyle=IN;for(var i=0;i<34;i++){var a=i/34*TAU+R()*.1,r=520+R()*260+u*300,w=.018+R()*.03;g.beginPath();g.moveTo(Math.cos(a)*r,Math.sin(a)*r);g.lineTo(Math.cos(a-w)*2000,Math.sin(a-w)*2000);g.lineTo(Math.cos(a+w)*2000,Math.sin(a+w)*2000);g.fill()}g.restore()}
function camera(t){var ym=930+.42*U,z=1,x=540,y=960;if(t<.7){var q=E.o(seg(t,.0,.50));z=lerp(2.7,1,q);y=lerp(ym,960,q)}
  for(var k=1;k<4;k++){var m=MANI[k],a=m.e,b=m.f;if(t>a&&t<b){z=lerp(1,1.09,E.sine(seg(t,a,b)));y=lerp(960,1010,seg(t,a,b))}}
  if(t>=T.r2&&t<T.morso){var u=E.sine(seg(t,T.r2,T.morso));z=lerp(1,1.22,u);y=lerp(960,1090,u)}if(t>=T.morso&&t<T.forte){u=t-T.morso;var f=E.io(seg(t,T.fuori-.1,T.fuori+.25));z=lerp(1.32+.16*Math.exp(-u*8),1,f);y=lerp(1100,960,f)}
  if(t>=T.fin){var c=E.io(seg(t,T.fin,T.occhi+.25)),d=E.i(seg(t,T.zoom-.22,DUR-.034));z=lerp(1,2.0,c);y=lerp(960,930-.10*U,c);z=lerp(z,2.7,d);y=lerp(y,ym,d)}
  return{x:x,y:y,z:z}}
function scossa(t,t0,a,f){return t<t0||t>t0+1?0:Math.exp(-(t-t0)*7)*Math.sin((t-t0)*(f||58))*a}

var pronto=false,GR,DID=[];PAROLE.forEach(function(w){var ur=w[1]>=T.ahi-.02&&w[1]<T.ahi+DU.ahi&&/^(Aaaah|La|mano)/.test(w[0]);if(ur&&w[1]>T.forte-.12)return;if(ur&&w[2]>T.forte-.05)w=[w[0],w[1],T.forte-.05];DID.push([w[0],w[1],w[2]])});DID.sort(function(a,b){return a[1]-b[1]});
var cap=L.didascalie(document.getElementById('cap'),DID,{max:18}),br=document.getElementById('brand'),inv=document.getElementById('invito');
function paint(t){if(!pronto)return;t=clamp(t,0,DUR-.001);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;var p=posto(t),c=camera(t),st=stato(t),sy=scossa(t,.2,26)+scossa(t,schiocco,22)+scossa(t,T.morso,46)+scossa(t,T.morso+.52,18)+scossa(t,T.vero1,10)+scossa(t,T.vero2,10)+scossa(t,T.tre,8)+scossa(t,T.due,10)+scossa(t,T.uno,12),sx=scossa(t,T.morso,34,71);
  g.save();g.translate(540,960);g.scale(c.z,c.z);g.translate(-c.x+sx,-c.y+sy);sfondo(t,p);
  // ombra e maschera
  g.save();g.fillStyle='rgba(20,4,50,.45)';ell(p.x+16,p.y+26,U*p.s*1.005,U*p.s*1.005);g.fill();g.restore();var D=1010*p.s,ro=Math.sin(t*.9)*.006+(t>T.morso&&t<T.fuori?Math.sin((t-T.morso)*46)*.018:0),ch=t>T.mmh-.02&&t<T.mmh+.4||t>T.mmh3-.02&&t<T.mmh3+.4||t>T.mmmh-.02&&t<T.mmmh+.55?Math.sin(t*70)*2.4:0;
  g.save();g.translate(p.x+ch,p.y);g.rotate(ro);g.drawImage(st.img,-D/2,-D/2,D,D);g.restore();if(t>T.occhi){g.fillStyle='rgba(20,4,50,'+.58*seg(t,T.occhi+.1,T.occhi+.45)*(1-seg(t,T.zoom-.1,DUR-.05))+')';g.fillRect(-900,-900,2900,3800)}occhi(t,p,st);
  if(t>=T.tre-.02&&t<T.r1-.04){var n=t<T.due-.02?['3',T.tre]:t<T.uno-.02?['2',T.due]:['1',T.uno],b=buco(st.m),q=seg(t,n[1]-.02,n[1]+.14),k=E.back(q)*(1-.10*seg(t,n[1]+.2,n[1]+.6)),fu=1-E.i(seg(t,n[1]+.54,n[1]+.68));g.save();g.translate(p.x,p.y+b.yc*U*p.s+14*(1-q));g.scale(k*fu,k*fu);g.rotate((n[0]-2)*.06);g.font='330px Bow';g.textAlign='center';g.lineJoin='round';g.strokeStyle=IN;g.lineWidth=44;g.strokeText(n[0],0,118);g.fillStyle=GI;g.fillText(n[0],0,118);g.restore()}
  var d=dentro(t);if(d)infila(t,p,st,d);fila(t,p);dolore(t,p);linee(t);polvere(t,p);g.restore();
  if(t<T.fin-.02)lapide(t);
  var v=g.createRadialGradient(540,960,720,540,960,1260);v.addColorStop(0,'rgba(20,4,50,0)');v.addColorStop(1,'rgba(20,4,50,.42)');g.fillStyle=v;g.fillRect(0,0,1080,1920);g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.12;g.drawImage(GR,0,0,1080,1920);g.restore();
  if(t>=T.morso&&t<T.morso+.07){g.fillStyle='rgba(255,250,235,.85)';g.fillRect(0,0,1080,1920)}
  var i0=T.forte+.25,i1=T.fin-.02,o=E.o(seg(t,i0,i0+.25))*(1-seg(t,i1,i1+.15));inv.style.opacity=o;inv.style.transform='translateX(-50%) translateY('+(1-o)*-60+'px) rotate(-1deg)';br.style.opacity=1-o;cap(t)}
window.PAINT=paint;
var s={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s.t)}});tl.to(s,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function avvia(){var ok=true;for(var k in IM)if(!IM[k].complete||!IM[k].naturalWidth)ok=false;if(!ok)return setTimeout(avvia,30);prepara();GR=new Image();GR.onload=function(){pronto=true;paint(s.t)};GR.src='assets/grana.png'}
Promise.all(['900 40px Cin','40px Bow','800 40px Bri'].map(function(f){return document.fonts.load(f,'Aè1?')})).then(avvia,avvia);
})();
