// scena.js: «Il rapporto del marziano», guidata da assets/piano.js (scritto da fai.py) e assets/citta.js. Non si ritocca a mano: si cambia la scheda.
(function(){
var L=LAB,E=L.E,key=L.key,seg=L.seg,clamp=L.clamp,lerp=L.lerp,P=PIANO,DUR=P.dur,TAU=Math.PI*2;
var cv=document.getElementById('c'),G=cv.getContext('2d'),g=G;G.imageSmoothingQuality='high';
var NO='#0c0820',VE='#c8ff3d',CO='#ff5a4e',CR='#fff1d0',VI='#3a2f7a',AZ='#59d7e8';
function mix(a,b,p){return[a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p]}
function rgb(c){return'rgb('+(c[0]|0)+','+(c[1]|0)+','+(c[2]|0)+')'}

/* ================= citta' in tre dimensioni (edifici veri, OpenStreetMap) ================= */
var CI=CITTA,NOTTE=[24,16,56],MC=CI.via||[];
CI.B.forEach(function(b,i){var R=L.rng(i*7+3);b.k=[[74,62,140],[88,66,142],[62,66,150],[98,70,138]][Math.floor(R()*4)];b.s=Math.floor(R()*1e6);b.r=0;b.p.forEach(function(p){b.r=Math.max(b.r,Math.hypot(p[0]-b.c[0],p[1]-b.c[1]))})});
var ALB=(function(){var R=L.rng(15),o=CI.T.map(function(t){return[t[0],t[1],3+R()*2.4]});CI.V.forEach(function(v){var a=1e9,b=-1e9,c=1e9,d=-1e9;v.forEach(function(p){a=Math.min(a,p[0]);b=Math.max(b,p[0]);c=Math.min(c,p[1]);d=Math.max(d,p[1])});var n=Math.min(130,(b-a)*(d-c)/190);for(var i=0;i<n;i++){var x=a+R()*(b-a),y=c+R()*(d-c),s=false;for(var j=0,k=v.length-1;j<v.length;k=j++)if((v[j][1]>y)!==(v[k][1]>y)&&x<(v[k][0]-v[j][0])*(y-v[j][1])/(v[k][1]-v[j][1])+v[j][0])s=!s;if(s)o.push([x,y,3+R()*3])}});return o})();
var K;// camera corrente
function camera(tx,ty,D,az,pi,F,HY){K={tx:tx,ty:ty,D:D,ca:Math.cos(az),sa:Math.sin(az),cp:Math.cos(pi),sp:Math.sin(pi),F:F||1500,HY:HY||1000};K.cy=D*K.cp;K.cz=D*K.sp}
function rot(x,y){x-=K.tx;y-=K.ty;return[x*K.ca-y*K.sa,x*K.sa+y*K.ca]}
function pr(xr,yr,z){var d=K.D-z*K.sp-yr*K.cp;if(d<6)return null;var s=K.F/d;return[540+xr*s,K.HY-(z*K.cp-yr*K.sp)*s,s,d]}
function P3(x,y,z){var r=rot(x,y);return pr(r[0],r[1],z||0)}
function strada(p,w,col,al){g.strokeStyle=col;g.lineJoin='round';g.lineCap='round';if(al!==undefined)g.globalAlpha=al;for(var i=1;i<p.length;i++){var a=P3(p[i-1][0],p[i-1][1]),b=P3(p[i][0],p[i][1]);if(!a||!b)continue;if((a[0]<-300&&b[0]<-300)||(a[0]>1380&&b[0]>1380)||(a[1]<-200&&b[1]<-200)||(a[1]>2200&&b[1]>2200))continue;g.lineWidth=Math.max(1,w*(a[2]+b[2])/2);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke()}g.globalAlpha=1}
// luce: {x,y,r,a} cerchio verde a terra
function citta(t,lu,o){o=o||{};var i,j;var sk=g.createLinearGradient(0,0,0,1920);sk.addColorStop(0,'#170f3a');sk.addColorStop(.5,'#241a55');sk.addColorStop(1,'#1a1240');g.fillStyle=sk;g.fillRect(0,0,1080,1920);
  // verde e fiume
  CI.V.forEach(function(v){g.beginPath();var ok=0;v.forEach(function(p){var q=P3(p[0],p[1]);if(!q)return;ok++;g.lineTo(q[0],q[1])});if(ok>2){g.fillStyle='#1f3a52';g.fill()}});
  CI.R.forEach(function(p){strada(p,CI.fiume||26,'#2b5f9e')});(CI.A||[]).forEach(function(v){g.beginPath();var ok=0;v.forEach(function(p){var q=P3(p[0],p[1]);if(!q)return;ok++;g.lineTo(q[0],q[1])});if(ok>2){g.fillStyle='#2b5f9e';g.fill()}});
  CI.S.forEach(function(s){strada(s.p,s.w+2,'#3d3380')});CI.S.forEach(function(s){strada(s.p,s.w*.16,'rgba(255,214,140,.28)')});
  if(lu&&lu.a>0){var c=P3(lu.x,lu.y);if(c){g.save();g.globalCompositeOperation='lighter';g.translate(c[0],c[1]);g.scale(1,K.sp);var R=lu.r*c[2],gr=g.createRadialGradient(0,0,0,0,0,R);gr.addColorStop(0,'rgba(200,255,61,'+.62*lu.a+')');gr.addColorStop(.86,'rgba(170,235,50,'+.40*lu.a+')');gr.addColorStop(1,'rgba(150,220,40,0)');g.fillStyle=gr;g.beginPath();g.arc(0,0,R,0,TAU);g.fill();g.restore()}}
  if(o.via>0){strada(MC,15,'rgba(200,255,61,.35)',o.via);strada(MC,8.5,VE,o.via)}
  // oggetti ordinati dal fondo
  var ob=[];CI.B.forEach(function(b){var r=rot(b.c[0],b.c[1]),q=pr(r[0],r[1],b.h/2);if(!q||q[3]<b.r+10)return;var m=(b.r+b.h)*q[2]+20;if(q[0]<-m||q[0]>1080+m||q[1]<-m||q[1]>1920+m)return;ob.push([q[3]+0,b,q[2]])});
  ALB.forEach(function(a){var q=P3(a[0],a[1],4);if(!q||q[0]<-60||q[0]>1140||q[1]<-60||q[1]>1980)return;ob.push([q[3],a,q[2],1])});
  if(o.extra)o.extra.forEach(function(e){var q=P3(e.x,e.y,e.z||0);if(q)ob.push([q[3],e,q[2],2,q])});
  ob.sort(function(a,b){return b[0]-a[0]});
  ob.forEach(function(e){var fog=clamp((e[0]-K.D*1.05)/(K.D*1.9+260))*.8;
    if(e[3]===2){e[1].d(e[4]);return}
    if(e[3]===1){var a=e[1],q=P3(a[0],a[1],4.6),q0=P3(a[0],a[1],0),l=lu&&lu.a>0?lu.a*clamp((lu.r-Math.hypot(a[0]-lu.x,a[1]-lu.y))/8+.5):0,s=e[2]*a[2];g.fillStyle=rgb(mix(mix([36,84,92],NOTTE,fog),[150,215,60],l*.75));g.beginPath();g.arc(q[0],q[1],s,0,TAU);g.fill();if(s>3){g.fillStyle=rgb(mix(mix([56,118,112],NOTTE,fog),[215,255,110],l*.8));g.beginPath();g.arc(q[0]-s*.25,q[1]-s*.28,s*.6,0,TAU);g.fill()}return}
    var b=e[1],P=b.p,n=P.length,l=lu&&lu.a>0?lu.a*clamp((lu.r-Math.hypot(b.c[0]-lu.x,b.c[1]-lu.y))/14+.5):0,h=b.h*(o.cresci?o.cresci(b):1),V=P.map(function(p){return rot(p[0],p[1])}),T=[],B=[],ok=true;
    for(i=0;i<n;i++){var tt=pr(V[i][0],V[i][1],h),bb=pr(V[i][0],V[i][1],0);if(!tt||!bb){ok=false;break}T.push(tt);B.push(bb)}if(!ok)return;
    var W=[];for(i=0;i<n;i++){j=(i+1)%n;var ex=V[j][0]-V[i][0],ey=V[j][1]-V[i][1],nx=ey,ny=-ex,ln=Math.hypot(nx,ny)||1;if(nx*(0-V[i][0])+ny*(K.cy-V[i][1])<=0)continue;W.push([i,j,nx/ln,ny/ln,ln,(V[i][1]+V[j][1])/2])}W.sort(function(a,b){return a[5]-b[5]});
    W.forEach(function(w){i=w[0];j=w[1];var sh=.42+.36*clamp(-w[2]*.8+.35)+.16*clamp(w[3]);var c=mix(b.k.map(function(v){return v*sh*1.05}),NOTTE,fog);if(l>0)c=mix(c,[150*sh*1.4,205*sh*1.3,55*sh*1.2],l*.82);g.fillStyle=rgb(c);g.beginPath();g.moveTo(T[i][0],T[i][1]);g.lineTo(T[j][0],T[j][1]);g.lineTo(B[j][0],B[j][1]);g.lineTo(B[i][0],B[i][1]);g.fill();
      var px=e[2]*3.2;if(px>7&&w[4]>4&&fog<.6){var nc=Math.max(1,Math.floor(w[4]/4.2)),nf=Math.max(1,Math.floor((b.h-1)/3.2));if(nc>14)nc=14;for(var f=0;f<nf;f++)for(var q=0;q<nc;q++){var hs=((b.s+i*131+f*37+q*91)*2654435761>>>0)/4294967296,on=hs<.36;var u0=(q+.3)/nc,u1=(q+.7)/nc,z0=(f*3.2+1.5)*h/b.h,z1=(f*3.2+3.1)*h/b.h,ax=V[i][0],ay=V[i][1],bx=V[j][0]-ax,by=V[j][1]-ay,a1=pr(ax+bx*u0,ay+by*u0,z1),a2=pr(ax+bx*u1,ay+by*u1,z1),a3=pr(ax+bx*u1,ay+by*u1,z0),a4=pr(ax+bx*u0,ay+by*u0,z0);if(!a1||!a2||!a3||!a4)continue;g.fillStyle=on?rgb(mix([255,196,96],NOTTE,fog)):rgb(mix(c,[10,6,30],.38));g.beginPath();g.moveTo(a1[0],a1[1]);g.lineTo(a2[0],a2[1]);g.lineTo(a3[0],a3[1]);g.lineTo(a4[0],a4[1]);g.fill()}}});
    var tc=mix(b.k.map(function(v){return Math.min(255,v*1.28+18)}),NOTTE,fog);if(l>0)tc=mix(tc,[214,255,104],l*.88);g.fillStyle=rgb(tc);g.beginPath();T.forEach(function(p,k){g[k?'lineTo':'moveTo'](p[0],p[1])});g.closePath();g.fill();if(e[2]>1.2){g.strokeStyle='rgba(255,241,208,'+(.10+.3*l)*(1-fog)+')';g.lineWidth=Math.min(3,e[2]*.35);g.stroke()}})}

/* ================= il disco volante con l'occhio ================= */
function ufo(x,y,s,o){o=o||{};var t=o.t||0;g.save();g.translate(x,y);g.rotate(o.r||0);g.scale(s,s);
  // antenna e cupola
  g.strokeStyle='#dfe6ff';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(0,-168);g.quadraticCurveTo(10,-205,2+Math.sin(t*5)*9,-236);g.stroke();g.fillStyle=CO;g.beginPath();g.arc(2+Math.sin(t*5)*9,-246,17,0,TAU);g.fill();
  var cu=g.createLinearGradient(-130,-170,130,-20);cu.addColorStop(0,'#bff6ff');cu.addColorStop(.5,'#59b7e0');cu.addColorStop(1,'#33489c');g.fillStyle=cu;g.beginPath();g.moveTo(-152,-28);g.bezierCurveTo(-150,-210,150,-210,152,-28);g.closePath();g.fill();g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.ellipse(-78,-108,16,44,.5,0,TAU);g.fill();
  // disco
  var d=g.createLinearGradient(0,-70,0,110);d.addColorStop(0,'#fff6e0');d.addColorStop(.45,'#d9cde6');d.addColorStop(.75,'#8d7fc4');d.addColorStop(1,'#41357f');g.fillStyle=d;g.beginPath();g.ellipse(0,10,390,92,0,0,TAU);g.fill();g.fillStyle='#ff5a4e';g.beginPath();g.ellipse(0,-14,322,50,0,0,TAU);g.fill();g.fillStyle='#fff6e0';g.beginPath();g.ellipse(0,-22,262,38,0,0,TAU);g.fill();g.fillStyle='rgba(60,45,110,.35)';g.beginPath();g.ellipse(0,-26,160,18,0,0,TAU);g.fill();
  // luci sul bordo
  for(var i=0;i<13;i++){var a=Math.PI*(.06+.88*i/12),lx=Math.cos(a)*346,ly=14+Math.sin(a)*66,on=((i+Math.floor(t*7))%3===0)&&!o.spento;g.fillStyle=on?VE:'#5b4c9c';if(on){g.shadowColor=VE;g.shadowBlur=26}g.beginPath();g.arc(lx,ly,14,0,TAU);g.fill();g.shadowColor='transparent';g.shadowBlur=0}
  // occhio
  var ap=o.ap===undefined?1:o.ap,ex=(o.ex||0),ey=(o.ey||0);g.fillStyle='#2a2160';g.beginPath();g.arc(0,78,104,0,TAU);g.fill();g.fillStyle='#fffaf0';g.beginPath();g.arc(0,78,86,0,TAU);g.fill();g.save();g.beginPath();g.arc(0,78,86,0,TAU);g.clip();var ix=ex*40,iy=78+ey*36;g.fillStyle=o.iride||'#ff5a4e';g.beginPath();g.arc(ix,iy,50,0,TAU);g.fill();g.strokeStyle='#c9302c';g.lineWidth=6;g.stroke();g.fillStyle=NO;g.beginPath();g.arc(ix,iy,(o.pup||1)*25,0,TAU);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(ix-17,iy-19,12,0,TAU);g.fill();
  // palpebre
  g.fillStyle='#8d7fc4';var alto=lerp(2,1,0)*0+(-94+(1-ap)*100);g.save();g.translate(0,78+alto);g.rotate(o.triste?-.0:0);if(o.triste){g.beginPath();g.moveTo(-120,-140);g.lineTo(120,-140);g.lineTo(120,28);g.quadraticCurveTo(0,-22,-120,28);g.fill()}else{g.fillRect(-120,-140,240,140)}g.restore();g.fillRect(-120,78+94-(1-ap)*92,240,140);g.restore();g.strokeStyle='#fff1d0';g.lineWidth=8;g.beginPath();g.arc(0,78,95,0,TAU);g.stroke();g.restore()}
function batte(t){var p=(t+.6)%3.4;return p<.16?Math.abs(p-.08)/.08:1}
function fascio(x,y,s,x2,y2,rx,ry,a){if(a<=0)return;g.save();g.globalCompositeOperation='lighter';var gr=g.createLinearGradient(0,y,0,y2);gr.addColorStop(0,'rgba(200,255,61,'+.55*a+')');gr.addColorStop(.6,'rgba(170,240,60,'+.20*a+')');gr.addColorStop(1,'rgba(160,230,60,'+.13*a+')');g.fillStyle=gr;[1,.62].forEach(function(k){g.beginPath();g.moveTo(x-80*s*k,y);g.lineTo(x+80*s*k,y);g.lineTo(x2+rx*k,y2);g.ellipse(x2,y2,rx*k,ry*k,0,0,Math.PI);g.closePath();g.fill()});g.restore()}

/* ================= caratteri marziani che si decifrano ================= */
var GLI=(function(){var R=L.rng(99),o=[];for(var i=0;i<18;i++){var p=new Path2D(),n=2+Math.floor(R()*3);var pt=function(){return[Math.floor(R()*3)*.36-.36,Math.floor(R()*4)*.27-.40]};var a=pt();p.moveTo(a[0],a[1]);for(var k=0;k<n;k++){var b=pt();if(R()<.3){p.arc(b[0],b[1],.10,0,TAU)}else p.lineTo(b[0],b[1])}if(R()<.6){var c=pt();p.moveTo(c[0]+.07,c[1]);p.arc(c[0],c[1],.07,0,TAU)}o.push(p)}return o})();
function dec(s,x,y,sz,p,o){o=o||{};var t=o.t||0,cw=sz*.86,X=x-(o.al==='left'?0:(s.length-1)*cw/2),n=s.length;g.save();g.textAlign='center';g.textBaseline='alphabetic';for(var i=0;i<n;i++){var c=s[i];if(c===' '){X+=cw*.62-cw;X+=cw;continue}var soglia=(i+.5)/n*.8+((i*37)%10)/50,q=clamp((p-soglia)/.03),vis=clamp((p-soglia+.42)/.1);if(o.esce)vis=1;if(vis<=0){X+=cw;continue}
    if(q>=1){g.font=sz+'px Rub';if(o.om!==0){g.fillStyle=o.o||CO;g.fillText(c,X+sz*.07,y+sz*.07)}g.fillStyle=o.c||VE;g.fillText(c,X,y)}
    else{g.save();g.translate(X,y-sz*.36);g.scale(sz,sz);g.lineWidth=.105;g.lineCap='round';g.lineJoin='round';g.strokeStyle=o.o||CO;var gl=GLI[(i*5+Math.floor(t*14)+((i*7)%3))%18];g.translate(.05,.05);g.stroke(gl);g.translate(-.05,-.05);g.strokeStyle=o.c||VE;g.stroke(gl);g.restore()}
    X+=cw}g.restore()}
function largh(s,sz){var w=0;for(var i=0;i<s.length;i++)w+=s[i]===' '?sz*.86*.62:sz*.86;return w}
function titR(s,y,sz,p,t,o){o=o||{};o.t=t;var w=largh(s,sz);o.al='left';dec(s,540-w/2+sz*.43,y,sz,p,o)}
function targhetta(x,y,a,b,p,t,o){if(p<=0)return;o=o||{};g.save();g.translate(x,y);var k=E.back(clamp(p*3));g.scale(k,k);g.font='700 40px Spm';var sz=o.sz||64,H=112+sz,w=Math.max(g.measureText(a).width,largh(b,sz))+56;g.fillStyle='rgba(12,8,32,.92)';g.fillRect(-w/2,-92,w,H);g.fillStyle=o.c||VE;g.fillRect(-w/2,-92,12,H);g.textAlign='left';g.fillStyle=CR;g.font='700 40px Spm';g.fillText(a,-w/2+34,-40);g.restore();if(p>.1){g.save();g.translate(x-w/2+34+(o.sz||64)*.43,y-14+(o.sz||64)*.98);dec(b,0,0,o.sz||64,clamp((p-.1)*1.6),{t:t,al:'left',c:o.c||VE,om:0});g.restore()}}

/* ================= pedine ================= */
function pedina(x,y,s,col,o){o=o||{};g.save();g.translate(x,y);g.scale(s*(o.m?-1:1),s);g.rotate(o.r||0);g.fillStyle=col;g.beginPath();g.moveTo(-34,0);g.bezierCurveTo(-34,-70,-26,-96,0,-98);g.bezierCurveTo(26,-96,34,-70,34,0);g.closePath();g.fill();g.beginPath();g.arc(0,-124,30,0,TAU);g.fill();
  if(o.su!==undefined){g.strokeStyle=col;g.lineWidth=13;g.lineCap='round';g.beginPath();g.moveTo(-24,-80);g.lineTo(-50,-80-o.su*52);g.moveTo(24,-80);g.lineTo(50,-80-o.su*52);g.stroke()}
  if(o.occhi){g.fillStyle=o.occhi;g.beginPath();g.arc(-10,-128,5,0,TAU);g.arc(12,-128,5,0,TAU);g.fill()}
  if(o.tel){g.fillStyle='#bff6ff';g.shadowColor='#bff6ff';g.shadowBlur=20;g.fillRect(24,-96,20,32);g.shadowColor='transparent'}
  if(o.valigia){g.fillStyle='#fff1d0';g.fillRect(34,-46,48,36);g.strokeStyle='#fff1d0';g.lineWidth=6;g.strokeRect(50,-56,16,12)}g.restore()}
function scossa(t,t0,a){return t<t0?0:Math.exp(-(t-t0)*8)*Math.sin((t-t0)*50)*a}

/* ================= tempi e dati ================= */
var T=P.T,SC=P.scene,N=SC.length,IMG={};document.querySelectorAll('#imgs img').forEach(function(i){IMG[i.dataset.n]=i});
var tRap=T.rapporto-.05,tVia=T.luogo-.1,tQui=T.qui-.05,tNome=T.persona-.25,t1=SC[0].t-.15,tAd=T.oggi-.15,tFoto=T.foto,tDom=T.domanda,tFin=T.prossimo-.25,PIN={x:0,y:0},FOL=['#ff5a4e','#59d7e8','#ffcf4a','#d86bd0','#fff1d0'];
function chi(t){for(var i=0;i<N;i++)if(t>=SC[i].t-.15&&t<(i<N-1?SC[i+1].t-.15:tAd))return SC[i];return null}
function fineS(s){var i=SC.indexOf(s);return i<N-1?SC[i+1].t-.15:tAd}

/* ================= pezzi delle scene ================= */
function velo(a){g.fillStyle='rgba(14,9,38,'+a+')';g.fillRect(-60,-60,1200,2040)}
function pavimento(y){g.save();g.translate(540,y);g.scale(1,.23);var gr=g.createRadialGradient(0,0,0,0,0,560);gr.addColorStop(0,'rgba(200,255,61,.55)');gr.addColorStop(.8,'rgba(170,235,60,.30)');gr.addColorStop(1,'rgba(150,220,60,0)');g.fillStyle=gr;g.beginPath();g.arc(0,0,560,0,TAU);g.fill();g.restore()}
function inquadra(im,w,h,f){var s=Math.max(w/im.naturalWidth,h/im.naturalHeight),a=im.naturalWidth*s,b=im.naturalHeight*s;f=f||[.5,.4];g.drawImage(im,-w/2-(a-w)*f[0],-h/2-(b-h)*f[1],a,b)}
function sagoma(w,h){var q=g.createLinearGradient(0,-h/2,0,h/2);q.addColorStop(0,'#3a2f7a');q.addColorStop(1,'#1c1444');g.fillStyle=q;g.fillRect(-w/2,-h/2,w,h);g.fillStyle='#0c0820';g.beginPath();g.arc(0,-h*.12,w*.19,0,TAU);g.fill();g.beginPath();g.moveTo(-w*.38,h/2);g.bezierCurveTo(-w*.38,h*.14,-w*.18,h*.10,0,h*.10);g.bezierCurveTo(w*.18,h*.10,w*.38,h*.14,w*.38,h/2);g.fill();g.fillStyle=VE;g.font=w*.30+'px Rub';g.textAlign='center';g.fillText('?',0,-h*.12+w*.10)}
// ologramma: immagine scandita dal raggio, con i mirini rossi negli angoli
function ologramma(im,cy,w,h,u,o){o=o||{};var su=E.back(clamp(u/.5));g.save();g.translate(540,cy);g.rotate(o.r===undefined?-.025:o.r);g.scale(lerp(.3,1,su),lerp(.3,1,su));g.shadowColor='rgba(200,255,61,.55)';g.shadowBlur=70;g.fillStyle=CR;g.fillRect(-w/2-18,-h/2-18,w+36,h+36);g.shadowColor='transparent';
  g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();if(im)inquadra(im,w,h,o.fuoco);else sagoma(w,h);var sc=seg(u,.35,1.25),yy=-h/2+h*sc;if(sc<1){g.globalCompositeOperation='multiply';g.fillStyle='#b9ff3a';g.fillRect(-w/2,yy,w,h);g.globalCompositeOperation='source-over'}if(sc>0&&sc<1){g.fillStyle=VE;g.shadowColor=VE;g.shadowBlur=40;g.fillRect(-w/2,yy-6,w,12);g.shadowColor='transparent'}for(var i=0;i<h;i+=8){g.fillStyle='rgba(12,8,32,'+(i>h*sc?.24:.05)+')';g.fillRect(-w/2,-h/2+i,w,3)}g.restore();
  g.strokeStyle=CO;g.lineWidth=8;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(function(q){var X=q[0]*(w/2-22),Y=q[1]*(h/2-22);g.beginPath();g.moveTo(X-q[0]*58,Y);g.lineTo(X,Y);g.lineTo(X,Y-q[1]*58);g.stroke()});g.restore()}
function due(s,t,y,o){o=o||{};if(!s.righe||!s.righe.length)return;var a=s.righe[0],b=s.righe[1];if(b)targhetta(540,y,a,b,seg(t,s.tr-.1,s.tr+.8),t,{sz:Math.min(o.sz||74,Math.floor(860/(Math.max(6,b.length)*.86))),c:s.rosso?CO:VE});else titR(a,y+40,Math.min(92,Math.floor(900/(a.length*.86))),seg(t,s.tr-.1,s.tr+.4)*1.2,t)}

function pedinaBusto(x,y,i){g.fillStyle='#0b0716';g.beginPath();g.arc(x,y-56,17,0,TAU);g.fill();g.beginPath();g.ellipse(x,y-8,25,32,0,Math.PI,TAU);g.fill()}
function treno(s,t,u){var i,x=lerp(1500,70,E.o(clamp(u/1.9))),y=1262;pavimento(1290);
  // binario
  g.fillStyle='#6d5aa8';g.fillRect(0,y+6,1080,10);for(var i=0;i<16;i++)g.fillRect(i*72-10,y+16,36,10);
  // vagoni verso destra
  g.save();g.translate(x,y);var tr=u<1.9?Math.sin(t*60)*1.5:0;g.translate(0,tr);
  [430,900].forEach(function(X,k){g.fillStyle='#ff5a4e';g.fillRect(X,-292,440,250);g.fillStyle='#c93c38';g.fillRect(X,-120,440,78);g.fillStyle=CR;g.fillRect(X-8,-308,456,22);for(var j=0;j<3;j++){g.fillStyle='#ffd98a';g.fillRect(X+34+j*138,-252,104,112);pedinaBusto(X+66+j*138,-140,j*2+k);pedinaBusto(X+104+j*138,-140,j+k*3)}g.fillStyle=NO;[80,360].forEach(function(q){g.beginPath();g.arc(X+q,-28,34,0,TAU);g.fill();g.fillStyle='#8d7fc4';g.beginPath();g.arc(X+q,-28,14,0,TAU);g.fill();g.fillStyle=NO})});
  // locomotiva
  g.fillStyle='#2a2160';g.fillRect(40,-226,300,176);g.beginPath();g.arc(48,-138,88,Math.PI/2,Math.PI*1.5);g.fill();g.fillRect(270,-330,140,280);g.fillStyle='#ffd98a';g.fillRect(300,-296,80,76);g.fillStyle='#2a2160';g.beginPath();g.moveTo(66,-226);g.lineTo(50,-330);g.lineTo(140,-330);g.lineTo(124,-226);g.fill();g.fillRect(190,-262,58,40);g.fillStyle=CO;g.fillRect(-20,-70,440,24);g.fillStyle=CR;g.beginPath();g.arc(-34,-140,24,0,TAU);g.fill();g.fillStyle=VE;g.beginPath();g.moveTo(-60,-46);g.lineTo(10,-46);g.lineTo(10,0);g.lineTo(-90,0);g.fill();[80,190,330].forEach(function(q,k){var r=k===2?34:52;g.save();g.translate(q,-r+6);g.fillStyle='#120d2a';g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.strokeStyle='#8d7fc4';g.lineWidth=8;g.rotate(-x/r);for(var s=0;s<4;s++){g.rotate(Math.PI/4);g.beginPath();g.moveTo(-r+8,0);g.lineTo(r-8,0);g.stroke()}g.restore()});
  g.restore();
  // fumo
  for(i=0;i<9;i++){var a=((t*1.1+i/9)%1),px=x+95+a*(u<1.9?420:90)+Math.sin(i*5)*20;g.fillStyle='rgba(255,241,208,'+(.75*(1-a))+')';g.beginPath();g.arc(px,y-345-a*260,24+a*66,0,TAU);g.fill()}
}
function insegna(s,y,p,f,sz,c1,c2,t,rr,sk){if(p<=0)return;var k=E.back(p)*(sk||1);g.save();g.translate(540,y);g.rotate(rr||0);g.scale(k,k);g.font=sz+'px '+f;var l0=g.measureText(s).width;if(l0>820){sz*=820/l0;g.font=sz+'px '+f}var w=Math.max(560,g.measureText(s).width+130),h=236;g.shadowColor='rgba(6,4,20,.6)';g.shadowBlur=40;g.shadowOffsetY=20;g.fillStyle=c1;g.beginPath();g.roundRect(-w/2,-h/2,w,h,26);g.fill();g.shadowColor='transparent';g.fillStyle=NO;g.beginPath();g.roundRect(-w/2+30,-h/2+30,w-60,h-60,10);g.fill();var n=Math.round(w/44);for(var i=0;i<=n;i++)[-1,1].forEach(function(d){var on=(i+Math.floor(t*9)+(d>0?1:0))%2;g.fillStyle=on?'#fffbe0':'#a07a3a';g.beginPath();g.arc(-w/2+15+(w-30)*i/n,d*(h/2-15),8.5,0,TAU);g.fill()});g.fillStyle=c2;g.textAlign='center';g.fillText(s,0,sz*.33);g.restore()}
function lungo(p,u){var L0=0,i,D=[];for(i=1;i<p.length;i++){var d=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);D.push(d);L0+=d}var r=clamp(u)*L0;for(i=0;i<D.length;i++){if(r<=D[i]||i===D.length-1){var k=r/D[i];return[lerp(p[i][0],p[i+1][0],k),lerp(p[i][1],p[i+1][1],k),Math.atan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0])]}r-=D[i]}}
function auto(q,c){ // automobile giocattolo a terra
  var s=q[2]*2.5;g.save();g.translate(q[0],q[1]);g.shadowColor='rgba(6,4,20,.6)';g.shadowBlur=14;g.shadowOffsetY=6;g.fillStyle=c;g.beginPath();g.roundRect(-3.4*s,-2.6*s,6.8*s,2.2*s,1*s);g.fill();g.beginPath();g.roundRect(-1.9*s,-4.1*s,3.8*s,2.2*s,1*s);g.fill();g.shadowColor='transparent';g.fillStyle='#bff6ff';g.fillRect(-1.4*s,-3.7*s,2.8*s,1.1*s);g.fillStyle=NO;[-2,2].forEach(function(d){g.beginPath();g.arc(d*s,-.4*s,.85*s,0,TAU);g.fill()});g.fillStyle='#fff6c0';g.beginPath();g.arc(3.3*s,-1.6*s,.5*s,0,TAU);g.fill();g.restore()}
/* ---- le scene: numero, foto, foglio, insegne, folla, arrivo, viavai, rialza, oggetti ---- */
var SCENE={
numero:function(s,t,u){var p=E.back(clamp(u/.4)),e=E.i(seg(t,fineS(s)-.18,fineS(s)+.05));pavimento(1330);g.save();g.translate(540,770-e*1300);g.scale(p*.72,p*.72);g.save();g.rotate(t*.35);for(var i=0;i<18;i++){g.fillStyle=i%2?'rgba(255,241,208,.92)':'rgba(255,90,78,.95)';g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(i*TAU/18)*470,Math.sin(i*TAU/18)*470);g.lineTo(Math.cos((i+1)*TAU/18)*470,Math.sin((i+1)*TAU/18)*470);g.fill()}g.restore();
  g.fillStyle='#2a2160';g.beginPath();g.arc(0,0,352,0,TAU);g.fill();g.strokeStyle=VE;g.lineWidth=12;g.beginPath();g.arc(0,0,322,0,TAU);g.stroke();var z=Math.min(300,Math.floor(585/(s.numero.length*.84)));dec(s.numero,0,z*.36,z,seg(t,s.tk-.35,s.tk+.15)*1.2,{t:t,om:1});g.restore();if(e<.02)due(s,t,1058)},
foto:function(s,t,u){var e=E.i(seg(t,fineS(s)-.18,fineS(s)+.05));g.save();g.translate(0,-e*1300);ologramma(IMG[s.foto],770,s.verticale?470:760,s.verticale?590:500,u,{r:.02,fuoco:s.fuoco});g.restore();if(e<.02)due(s,t,1064,{sz:62})},
foglio:function(s,t,u){var p=E.back(clamp(u/.45)),via=E.i(seg(t,fineS(s)-.2,fineS(s)+.05));pavimento(1330);g.save();g.translate(540,830+(1-p)*1300+via*1500);g.rotate(-.03);g.scale(.86,.86);g.shadowColor='rgba(6,4,20,.6)';g.shadowBlur=60;g.shadowOffsetY=30;g.fillStyle='#fff6e4';g.fillRect(-400,-350,800,690);g.shadowColor='transparent';g.fillStyle='rgba(60,45,110,.10)';[560,520,580,470].forEach(function(w,i){g.fillRect(-320,150+i*42,w+60,10)});
  g.fillStyle='#2a2160';g.textAlign='center';if(s.data){g.font='58px Spe';g.fillText(s.data,0,-255)}var tot=s.testo.join('').length,k=Math.floor(clamp((t-s.tk+.2)/Math.max(.7,s.scritto))*tot+.001),y=-140+(s.testo.length<3?40:0),m=Math.max.apply(0,s.testo.map(function(r){return r.length})),z=Math.min(100,Math.floor(700/(m*.56)));g.font=z+'px Spe';s.testo.forEach(function(r){if(k>0)g.fillText(r.slice(0,k),0,y);k-=r.length;y+=z*1.12});g.restore()},
insegne:function(s,t,u){pavimento(1390);var e=E.i(seg(t,fineS(s)-.25,fineS(s))),n=s.insegne.length,Y=n===1?[800]:n===2?[690,960]:[600,820,1040],ST=[['Shr',138,CO,CR,-.035],['Lim',128,'#ffcf4a','#ffcf4a',.025],['Abr',150,AZ,'#fff',-.02]];g.save();g.translate(0,-e*1700);s.insegne.forEach(function(r,i){insegna(r,Y[i],seg(t,s.tt[i]-.12,s.tt[i]+.16),ST[i][0],ST[i][1],ST[i][2],ST[i][3],t,ST[i][4],n>2?.80:.94)});g.restore();if(t<s.tt[0]-.12&&e===0){g.fillStyle=VE;[0,1,2].forEach(function(i){g.globalAlpha=.3+.7*(Math.floor(t*6)%3===i);g.fillRect(450+i*70,800,40,40)});g.globalAlpha=1}},
// folla: modo festa (salta), via (se ne vanno), nera (sagome scure e uno rosso in mezzo), fila (passano)
folla:function(s,t,u){var m=s.modo||'festa',tc=s.tk;pavimento(1330);if(m==='nera'){for(var r=0;r<3;r++)for(var i=0;i<9;i++){var k=clamp((t-s.t)*1.6*2.1-((i*7+r*3)%9)/9),X=70+i*118+(r%2)*56,Y=1330+r*62;if(k<=0||(r===1&&i===4))continue;pedina(X,Y+(1-E.back(k))*240-Math.abs(Math.sin(t*6.2))*8,.92+r*.06,'#0b0716',{})}var km=E.back(seg(t,tc-.05,tc+.25));if(km>0){g.save();g.shadowColor=CO;g.shadowBlur=50;pedina(570,1392+(1-km)*160,1.32,CO,{occhi:'#fff',valigia:1});g.restore()}due(s,t,760);return}
  var via=m==='festa'&&s.poi?E.i(seg(t,s.tpoi+.05,s.tpoi+1.3)):m==='via'?E.i(seg(t,tc,tc+1.5)):0;for(var r=0;r<3;r++)for(var i=0;i<10;i++){var d=i<5?-1:1,X=60+i*106+(r%2)*40,Y=1290+r*66,h=((i*37+r*17)%10)/10,ent=E.back(seg(t,s.t+.05+h*.3,s.t+.35+h*.3)),pz=m==='festa'&&via<=.01,hop=pz?Math.abs(Math.sin(t*9+h*6))*34:Math.abs(Math.sin(t*7+h*6))*6;pedina(X+d*via*(620+h*300),Y+(1-ent)*330-hop,.95+r*.06,FOL[(i+r*2)%5],pz?{su:.6+.6*Math.sin(t*11+h*9),occhi:NO}:{m:d<0,r:via?.05:0});
      if(pz&&((Math.floor(t*12)+i*3+r*5)%17===0)){g.save();g.globalCompositeOperation='lighter';var gr=g.createRadialGradient(X,Y-150,0,X,Y-150,190);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.2,'rgba(220,240,255,.6)');gr.addColorStop(1,'rgba(180,220,255,0)');g.fillStyle=gr;g.fillRect(X-190,Y-340,380,380);g.restore()}}due(s,t,760)},
arrivo:function(s,t,u){(s.mezzo==='nave'?nave:treno)(s,t,u);due(s,t,730)},
viavai:function(s,t,u){due(s,t,720)},
rialza:function(s,t,u){ // muri e archi che si ricompongono mattone per mattone
  pavimento(1330);var F=fineS(s),dur=Math.max(1.6,(F-s.t)*.66),col=['#e2603f','#cf4e36','#f0805a','#b8402f'],W0=760,bx=62,by=32,x0=540-W0/2,y0=1300,NR=19,R=L.rng(21),e=E.i(seg(t,F-.15,F+.1)),AR=[-250,0,250];
  var alto=function(x){var z=(x-x0)/W0;return s.intero?NR:z<.12?9:z<.28?14:z<.62?NR:z<.80?16:z<.92?12:8};g.save();g.translate(0,e*900);
  var foro=function(){AR.forEach(function(a){g.moveTo(540+a-78,y0+4);g.lineTo(540+a-78,y0-150);g.arc(540+a,y0-150,78,Math.PI,0);g.lineTo(540+a+78,y0+4);g.closePath();if(s.intero||a===0)g.rect(540+a-38,y0-478,76,120)})};
  var parte=function(vola){for(var r=0;r<NR;r++)for(var c=-1;c<13;c++){var X=x0+c*bx+(r%2)*bx/2+bx/2,k1=R(),k2=R(),k3=R(),l=Math.max(x0,X-bx/2),d=Math.min(x0+W0,X+bx/2);if(d-l<8||r>=alto(X))continue;var a=s.t+.05+dur*(r/NR)*.86+k1*.22,q=seg(t,a,a+.36),p=E.o(q),Y=y0-r*by-by/2,w=d-l,cx=(l+d)/2;
      if(vola===(q<1)){if(q<=0){if(r%2&&k3<.75)continue;g.save();g.translate(540+(k2-.5)*1000,1370+k3*220)}else{g.save();g.translate(lerp(540+(k2-.5)*1000,cx,p),lerp(1370+k3*220,Y,p)-Math.sin(q*Math.PI)*260)}g.rotate((1-p)*k1*6);g.fillStyle=col[(c+r*3+8)%4];g.fillRect(-w/2+1.5,-by/2+1.5,w-3,by-3);g.fillStyle='rgba(255,241,208,.22)';g.fillRect(-w/2+1.5,-by/2+1.5,w-3,6);g.restore()}}};
  g.save();g.beginPath();g.rect(-200,-200,1480,2400);foro();g.clip('evenodd');parte(false);g.restore();
  g.save();g.beginPath();foro();g.clip();var su=y0-NR*by*seg(t,s.t+.1,s.t+dur+.2);g.fillStyle='rgba(12,8,32,.80)';g.fillRect(x0,su,W0,y0-su);g.restore();R=L.rng(21);parte(true);
  AR.forEach(function(a,i){var k=E.back(seg(t,s.t+dur*.52+i*.12,s.t+dur*.52+i*.12+.3));if(k<=0)return;g.save();g.translate(540+a,y0-150);for(var j=0;j<9;j++){g.save();g.rotate(-Math.PI/2+(j-4)*Math.PI/9);g.fillStyle=j===4?VE:CR;g.fillRect(74,-15,34*k,30);g.strokeStyle=NO;g.lineWidth=3;g.strokeRect(74,-15,34*k,30);g.restore()}g.restore()});g.restore();if(e<.02)due(s,t,566,{sz:58})},
oggetti:function(s,t,u){ // oggetti che salgono nel raggio
  pavimento(1330);var F=OGG.TIPI[s.cose]||OGG.TIPI.festa,e=E.i(seg(t,fineS(s)-.2,fineS(s)+.05));for(var i=0;i<11;i++){var n=F[i%F.length],f=OGG.F[n]||[130,130,130],q=((t-s.t)*.28+i/11*.9)%1.15,pe=E.back(clamp((t-s.t-i*.06)/.4)),X=540+Math.sin(i*2.4+t*.7)*(300-150*q),Y=1300-q*760,a=clamp(q/.12)*clamp((1.12-q)/.2)*pe,z=lerp(1.35,.7,q)*pe;if(a<=0)continue;g.save();g.globalAlpha=a*(1-e);g.translate(X,Y);g.scale(z,z);OGG.disegna(g,n,0,0,Math.sin(t*1.3+i)*.5,f[0],f[2]||f[0],i);g.restore()}if(e<.02)due(s,t,1058)}
};
function nave(s,t,u){pavimento(1290);var x=lerp(1300,60,E.o(clamp(u/2.2))),y=1262+Math.sin(t*2)*8;g.save();g.translate(x,y);g.rotate(Math.sin(t*1.7)*.012);g.fillStyle='#c93c38';g.beginPath();g.moveTo(0,-150);g.lineTo(960,-150);g.lineTo(880,30);g.lineTo(90,30);g.fill();g.fillStyle=CR;g.fillRect(0,-176,960,34);g.fillRect(220,-290,560,118);g.fillRect(300,-380,390,92);[0,1].forEach(function(i){g.fillStyle='#2a2160';g.fillRect(380+i*150,-520,86,142);g.fillStyle=CO;g.fillRect(380+i*150,-490,86,34);for(var k=0;k<5;k++){var a=((t*.7+k/5)%1);g.fillStyle='rgba(255,241,208,'+.7*(1-a)+')';g.beginPath();g.arc(424+i*150+a*130,-540-a*210,26+a*58,0,TAU);g.fill()}});for(var j=0;j<9;j++){g.fillStyle='#ffd98a';g.beginPath();g.arc(100+j*92,-78,24,0,TAU);g.fill();g.strokeStyle=NO;g.lineWidth=6;g.stroke();if(j<6){g.fillStyle='#ffd98a';g.fillRect(250+j*88,-262,58,56);pedinaBusto(279+j*88,-204,j)}}g.restore();for(var r=0;r<3;r++){g.fillStyle=['#2b5f9e','#234f8a','#1c4176'][r];g.beginPath();g.moveTo(-20,1980);for(var X=-20;X<=1100;X+=20)g.lineTo(X,1282+r*46+Math.sin(X*.02+t*(3-r)+r*2)*13);g.lineTo(1100,1980);g.fill()}}
function oggi(t){var p=clamp((t-tFoto+.18)/.43),es=E.i(seg(t,tFin-.1,tFin+.25));if(p<=0)return;var im=IMG[P.oggi.foto];g.save();g.translate(0,-es*1500);if(im)ologramma(im,770,P.oggi.verticale?520:800,P.oggi.verticale?620:590,Math.max(.01,(t-tFoto+.18)*.9),{r:.02,fuoco:P.oggi.fuoco});g.restore();
  for(var i=0;i<7;i++){var d=i%2?1:-1,v=190+i*23,X=d>0?((t-tFoto)*v+i*260)%1500-200:1280-(((t-tFoto)*v+i*310)%1500);pedina(X,1440+(i%3)*26-Math.abs(Math.sin(t*8+i))*9,1.12+(i%3)*.05,FOL[i%5],{m:d<0,tel:1,r:.06})}}

/* ================= regia ================= */
var GR,pronto=false,cap=L.didascalie(document.getElementById('cap'),P.did,{max:20}),AZ0=-.55,DV=P.giro||1;
function paint(t){if(!pronto)return;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;var s=chi(t),i,u=s?t-s.t+.15:0;
  // il disco: posizione, grandezza e sguardo, scena per scena
  var Y=[[0,880],[tRap-.1,870],[tRap+.55,560,'io'],[tQui+.2,560],[tNome+.1,440,'io']],S=[[0,1.02],[tRap-.1,1.02],[tRap+.55,.60,'io'],[tQui+.2,.60],[tNome+.1,.44]],X=[[0,-.3],[1,.5],[2,-.4],[tRap,0],[tRap+.8,.6],[tVia,-.7],[tVia+.6,.3],[tQui,0],[tNome+.6,.1]],Z=[[0,.7],[tRap,.6],[tQui,.8]];
  SC.forEach(function(q){var a=q.t-.15,f=q.tipo,yy=f==='foglio'||f==='insegne'||f==='foto'||f==='numero'?434:f==='rialza'?430:470,ss=f==='folla'||f==='arrivo'||f==='viavai'?.52:.40;Y.push([a,Y[Y.length-1][1]],[a+.35,yy,'io']);S.push([a,S[S.length-1][1]],[a+.35,ss,'io']);X.push([a+.2,.7],[a+.9,-.5],[a+1.6,.4],[Math.max(a+1.7,fineS(q)-.3),0]);Z.push([a+.2,.8],[Math.max(a+.3,fineS(q)-.2),.65])});
  Y.push([tAd,Y[Y.length-1][1]],[tAd+.5,434,'io'],[tFin,434],[tFin+1.0,690,'io'],[DUR-.95,690],[DUR-.1,880,'io'],[DUR,880]);S.push([tAd,S[S.length-1][1]],[tAd+.5,.42,'io'],[tFin,.42],[tFin+1.0,.92,'io'],[DUR-.95,.92],[DUR-.1,1.02,'io'],[DUR,1.02]);X.push([tAd+.2,0],[tDom,0],[DUR,-.3]);Z.push([tAd+.3,.8],[tDom-.4,.8],[tDom,0],[tDom+.7,.8],[tFin,.1],[DUR,.7]);
  var U={x:540+Math.sin(TAU*t/DUR*14)*16,y:key(Y,t)+Math.sin(TAU*t/DUR*22)*9,s:key(S,t)},sh=scossa(t,tQui+.05,14)+scossa(t,tFoto+.02,12);SC.forEach(function(q){sh+=scossa(t,q.tk,8)});g.save();g.translate(sh*.6,sh);
  // la citta' vista dal disco
  var cD=[[0,430],[tRap-.15,400,'sine'],[tVia-.1,720,'io'],[tQui+.1,250,'io'],[tNome+.4,330,'io']],cP=[[0,.50],[tRap-.15,.52],[tVia-.1,1.08,'io'],[tQui+.1,.92,'io'],[tNome+.4,.62,'io']],cA=[[0,AZ0],[tRap-.15,AZ0+.07,'sine'],[tVia-.1,AZ0+.55,'io'],[tQui+.1,AZ0+.25,'io']],cH=[[0,1240],[tRap-.1,1240],[tVia-.1,980,'io'],[tQui,980]];
  SC.forEach(function(q,k){var a=q.t-.15,b=fineS(q),v=q.tipo==='viavai';cD.push([v?a+.4:a+1.2,v?190:lerp(330,420,(k+1)/N),'io']);cP.push([v?a+.4:a+1.2,v?.80:.60,'io']);cA.push([Math.max(a+1.3,b-.02),AZ0+.25+(k+1)*.28*DV,'sine']);cH.push([v?a+.4:a+1.2,v?1000:1080,'io'])});
  cD.push([tAd,420,'io'],[tAd+1.4,210,'io'],[tFin,190,'sine'],[DUR,430,'io']);cP.push([tAd,.6,'io'],[tAd+1.4,.72,'io'],[tFin,.70],[DUR,.50,'io']);cA.push([tAd+1.4,AZ0+.1,'io'],[tFin,AZ0+.2,'sine'],[DUR,AZ0,'io']);cH.push([tAd,1100,'io'],[tAd+1.4,1000,'io'],[tFin,1000],[DUR,1240,'io']);
  camera(key([[0,-10],[tVia-.1,40,'io'],[tQui+.1,0,'io'],[DUR,-10]],t),key([[0,20],[tVia-.1,-20,'io'],[tQui+.1,0,'io'],[DUR,20]],t),key(cD,t),key(cA,t),key(cP,t),1500,key(cH,t));
  var lx=key([[0,-60],[tRap*.5,60,'sine'],[tRap,-40,'sine'],[tRap+1.2,170,'sine'],[tVia-.15,-150,'sine'],[tVia+.35,-80,'io'],[tQui,PIN.x,'io'],[tFin,PIN.x],[DUR,-60,'io']],t),ly=key([[0,40],[tRap*.5,10,'sine'],[tRap,60,'sine'],[tRap+1.2,-120,'sine'],[tVia-.15,90,'sine'],[tVia+.35,-6,'io'],[tQui,PIN.y,'io'],[tFin,PIN.y],[DUR,40,'io']],t),lr=key([[0,58],[tRap,58],[tVia-.2,72],[tVia+.3,34,'io'],[tQui,26,'io'],[tQui+.25,40,'back'],[tFin,40],[DUR,58,'io']],t);
  var ex=null;if(s&&s.tipo==='viavai'){ex=[];for(i=0;i<4;i++)(function(i){var a=s.t+i*1.15,uu=(t-a)/1.25;if(uu<0||uu>1.4)return;var c=lungo(MC,(i%2)?1-clamp(uu/1.4):clamp(uu/1.4));ex.push({x:c[0],y:c[1],z:0,d:function(Q){auto(Q,CO);g.font='700 34px Spm';g.textAlign='center';g.fillStyle=NO;var w=g.measureText(s.chi).width+26;g.fillRect(Q[0]-w/2,Q[1]-5.4*Q[2]*2.5-52,w,46);g.fillStyle=VE;g.fillText(s.chi,Q[0],Q[1]-5.4*Q[2]*2.5-18)}})})(i)}
  citta(t,{x:lx,y:ly,r:lr,a:1},{via:MC.length>1?(t>tVia-.1&&t<tNome+.5?seg(t,tVia-.05,tVia+.5):(s&&s.tipo==='viavai')||(t>tAd&&t<tFin+.4)?1:0):0,extra:ex});
  // velo scuro dietro le scene
  var va=0;if(t>tNome&&t<t1+.3)va=.66*seg(t,tNome,tNome+.4);if(s)va=s.tipo==='viavai'?.62*(1-seg(u,0,.3)):Math.max(va,.62);if(t>=tAd&&t<tFoto-.4)va=.62*(1-seg(t,tAd,tAd+.3));if(t>tFoto-.5)va=.55*seg(t,tFoto-.5,tFoto)*(1-seg(t,tFin,tFin+.4));if(va>0)velo(va);
  var q=P3(lx,ly,0),fy=q?q[1]:1200,fx=q?q[0]:540,rr=q?lr*q[2]:200;if(va>.2&&t<tFin+.1){fx=540;fy=1330;rr=470}
  fascio(U.x,U.y+100*U.s,U.s,fx,fy,rr,rr*(va>.2?.23:K.sp),va>.2?.9:1);
  if(t>tNome-.05&&t<t1+.12){var us=E.i(seg(t,t1-.2,t1+.12));g.save();g.translate(0,-us*1300);ologramma(IMG.persona,800,430,540,t-tNome,{fuoco:P.persona.fuoco});g.restore();if(us<.02){targhetta(360,952,'NOME',P.persona.nome,seg(t,T.nome-.15,T.nome+.9),t,{sz:Math.min(56,Math.floor(560/(P.persona.nome.length*.86)))});targhetta(660,1090,'MESTIERE',P.persona.mestiere,seg(t,T.mestiere+.1,T.mestiere+1),t,{sz:Math.min(54,Math.floor(560/(P.persona.mestiere.length*.86))),c:CO})}}
  if(s)SCENE[s.tipo](s,t,u);
  if(t>tFoto-.25&&t<tFin+.3)oggi(t);
  ufo(U.x,U.y,U.s*(1+.02*Math.sin(t*3)),{t:t,ap:batte(t),ex:key(X,t),ey:key(Z,t),r:Math.sin(TAU*t/DUR*9)*.035,pup:t>tDom&&t<tFin?1.25:1});
  if(t>tRap&&t<tNome){var a=seg(t,tRap,tRap+.3)*(1-seg(t,tNome-.2,tNome)),lk=seg(t,tQui-.05,tQui+.12);g.save();g.globalAlpha=a;g.translate(fx,fy-10);g.rotate(lk<1?t*.8*(1-lk):0);var r=lerp(rr*1.12+30,rr*.95+18,E.back(lk));g.strokeStyle=lk>0?CO:VE;g.lineWidth=lk>0?12:8;for(i=0;i<4;i++){g.beginPath();g.arc(0,0,r,i*TAU/4+.25,i*TAU/4+1.32);g.stroke()}g.restore();
    if(t<tVia-.15)targhetta(540,1050,'PIANETA TERRA',P.q,seg(t,T.pianeta-.25,T.pianeta+.55),t,{sz:Math.min(82,Math.floor(860/(P.q.length*.86)))});
    else targhetta(540,1050,lk>0?(P.luogo.sotto||P.luogo.sopra):P.luogo.sopra,P.luogo.nome,seg(t,tVia+.1,tVia+.85),t,{sz:Math.min(82,Math.floor(860/(P.luogo.nome.length*.86))),c:lk>0?CO:VE});
    if(lk>0)titR('È QUI',800,150,seg(t,tQui,tQui+.22)*1.3,t,{c:CR})}
  if(t>tRap&&t<tNome){g.save();g.globalAlpha=.8*seg(t,tRap,tRap+.3)*(1-seg(t,tNome-.2,tNome));g.fillStyle=CR;g.font='700 24px Spm';g.textAlign='center';g.translate(46,840);g.rotate(-Math.PI/2);g.fillText('Mappa: © OpenStreetMap',0,0);g.restore()}
  // titolo: aperto all'inizio, si ricompone alla fine per il giro
  var av=t<tRap-.25?1:t<tRap?1-seg(t,tRap-.25,tRap):0;if(t>DUR-.85)av=1;
  if(av>0){var pd=t>tFin?seg(t,DUR-.75,DUR-.08)*1.25:(t<tRap-.45?1:1-seg(t,tRap-.45,tRap-.1))*1.25;g.globalAlpha=av;var ys=[450,556,676];P.titolo.forEach(function(r,i){titR(r,ys[i],Math.min([84,100,118][i],Math.floor(960/(r.replace(/ /g,'').length*.86+(r.split(' ').length-1)*.54))),pd,t,{esce:t<tRap,c:i===1?CR:VE})});g.globalAlpha=1}
  if(t>tFin+.25&&t<DUR-.8)targhetta(540,1050,'PROSSIMO RAPPORTO','UN ALTRO UMANO DI QUI',seg(t,tFin+.25,tFin+1.15),t,{sz:44});
  var dm=t>tDom-.05&&t<tFin+.05;if(dm){g.fillStyle='rgba(12,8,32,'+.88*seg(t,tDom-.05,tDom+.15)+')';g.fillRect(60,1000,960,236);P.domanda.forEach(function(r,i){titR(r,i?1210:1092,Math.min(i?104:84,Math.floor(900/(r.length*.84))),seg(t,T['d'+i]-.05,T['d'+i]+.4)*1.2,t,{c:i?CR:VE})})}
  g.restore();var v=g.createRadialGradient(540,940,640,540,960,1240);v.addColorStop(0,'rgba(8,4,26,0)');v.addColorStop(1,'rgba(8,4,26,.62)');g.fillStyle=v;g.fillRect(0,0,1080,1920);g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.22;g.drawImage(GR,0,0,1080,1920);g.restore();
  document.getElementById('cap').style.opacity=dm?0:1;cap(t);
  var inv=document.getElementById('invito'),br=document.getElementById('brand'),o=P.segui?E.o(seg(t,P.segui[0],P.segui[0]+.25))*(1-seg(t,P.segui[1],P.segui[1]+.2)):0;inv.style.opacity=o;inv.style.transform='translateX(-50%) translateY('+(1-o)*-40+'px)';br.style.opacity=1-o}
window.PAINT=paint;
var s0={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s0.t)}});tl.to(s0,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function avvia(){var ok=true;for(var k in IMG)if(!IMG[k].complete||!IMG[k].naturalWidth)ok=false;if(!ok)return setTimeout(avvia,30);GR=new Image();GR.onload=function(){pronto=true;paint(s0.t)};GR.src='assets/grana.png'}
Promise.all(['40px Rub','700 40px Spm','40px Spe','40px Lim','40px Shr','40px Abr'].map(function(f){return document.fonts.load(f,'Aè1?½')})).then(avvia,avvia);
})();
