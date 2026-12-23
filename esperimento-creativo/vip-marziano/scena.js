(function(){
var L=LAB,E=L.E,key=L.key,seg=L.seg,clamp=L.clamp,lerp=L.lerp,DUR=49.2,TAU=Math.PI*2;
var cv=document.getElementById('c'),G=cv.getContext('2d'),g=G;G.imageSmoothingQuality='high';
function mk(w,h){var c=document.createElement('canvas');c.width=Math.round(w);c.height=Math.round(h);return c}
var A=function(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().indexOf(w)===0&&n--===0)return PAROLE[i][1];throw new Error('ancora '+w)};
var NO='#0c0820',VE='#c8ff3d',CO='#ff5a4e',CR='#fff1d0',VI='#3a2f7a',AZ='#59d7e8';
function mix(a,b,p){return[a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p]}
function rgb(c){return'rgb('+(c[0]|0)+','+(c[1]|0)+','+(c[2]|0)+')'}

/* ================= citta' in tre dimensioni (edifici veri, OpenStreetMap) ================= */
var CI=CITTA,NOTTE=[24,16,56],MC=CI.S.filter(function(s){return s.n==='Via Montecristo'})[0].p;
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
  CI.R.forEach(function(p){strada(p,26,'#2b5f9e')});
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

/* ================= tempi ================= */
var tRap=A('rapporto')-.05,tVia=A('via')-.1,tQui=A('qui.')-.1,tNome=A('nome')-.25,tMes=A('mestiere'),tArr=A('arriva')-.15,tTr=A('treno'),tMez=A('mezzo'),tFas=A('fascisti'),tCaso=A('per',0),tPrimo=A('primo')-.12,tScr=A('scrive')-.12,tFel=A('e',2),tAb=A('abita')-.15,tAnno=A("l'anno")-.05,tMe=A('me:'),tMar=A('un',1),tTut=A("all'inizio")-.12,tPoi=A('poi'),tNes=A('nessuno'),tAd=A('adesso')-.15,tTarga=A('targa'),tUm=A('umani'),tQue=A('quella'),tAnc=A('ancora?'),tFin=A('ancora?')+.62;
(function(){PAROLE.forEach(function(w){if(w[0]==='Per'&&w[1]>18)tCaso=w[1];if(w[0]==='E'&&w[1]>27&&w[1]<28)tFel=w[1]})})();
var tOtto=0;PAROLE.forEach(function(w){if(w[0]==='Otto')tOtto=w[1]});
var PIN={x:4,y:-18};

/* ================= scene dentro il fascio ================= */
function velo(a){g.fillStyle='rgba(14,9,38,'+a+')';g.fillRect(-60,-60,1200,2040)}
function pavimento(y,c){g.save();g.translate(540,y);g.scale(1,.23);var gr=g.createRadialGradient(0,0,0,0,0,560);gr.addColorStop(0,'rgba(200,255,61,.55)');gr.addColorStop(.8,'rgba(170,235,60,.30)');gr.addColorStop(1,'rgba(150,220,60,0)');g.fillStyle=c||gr;g.beginPath();g.arc(0,0,560,0,TAU);g.fill();g.restore()}
function scheda(t){var u=t-tNome,su=E.back(clamp(u/.5)),esce=E.i(seg(t,tArr-.2,tArr+.12)),im=document.querySelectorAll('#imgs img')[0],w=560,h=750,cy=lerp(1500,905,su)-esce*1300;g.save();g.translate(540,cy);g.rotate(-.025+Math.sin(t*1.4)*.008);g.scale(lerp(.3,1,su),lerp(.3,1,su));g.shadowColor='rgba(200,255,61,.55)';g.shadowBlur=70;g.fillStyle=CR;g.fillRect(-w/2-22,-h/2-22,w+44,h+44);g.shadowColor='transparent';
  g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.drawImage(im,-w/2,-h/2,w,w*1375/1025);var sc=seg(u,.35,1.25),yy=-h/2+h*sc;g.globalCompositeOperation='multiply';g.fillStyle='#b9ff3a';g.fillRect(-w/2,yy,w,h);g.globalCompositeOperation='source-over';if(sc>0&&sc<1){g.fillStyle=VE;g.shadowColor=VE;g.shadowBlur=40;g.fillRect(-w/2,yy-6,w,12);g.shadowColor='transparent'}for(var i=0;i<h;i+=8){g.fillStyle='rgba(12,8,32,'+(i>h*sc?.24:.05)+')';g.fillRect(-w/2,-h/2+i,w,3)}g.restore();
  // mirino
  g.strokeStyle=CO;g.lineWidth=9;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(function(q){var X=q[0]*(w/2-26),Y=q[1]*(h/2-26);g.beginPath();g.moveTo(X-q[0]*70,Y);g.lineTo(X,Y);g.lineTo(X,Y-q[1]*70);g.stroke()});g.restore();
  if(!esce){targhetta(330,1216,'NOME','ENNIO FLAIANO',seg(t,A('ennio')-.15,A('ennio')+1.0)*1.0,t,{sz:50});targhetta(720,1390-10,'MESTIERE','SCRITTORE',seg(t,tMes+.1,tMes+1.1),t,{sz:56,c:CO})}}
function treno(t){var u=t-tArr,x=lerp(1500,70,E.o(clamp(u/1.9))),y=1262;pavimento(1290);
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
  // la folla nera e un puntino rosso in mezzo
  var f=seg(t,tTr+.25,tFas+.1);if(f>0){for(var r=0;r<3;r++)for(i=0;i<9;i++){var k=clamp(f*2.1-((i*7+r*3)%9)/9),X=70+i*118+(r%2)*56,Y=1330+r*62;if(k<=0)continue;if(r===1&&i===4)continue;var hop=Math.abs(Math.sin(t*6.2+(i%2)*0))*8;pedina(X,Y+ (1-E.back(k))*240-hop,.92+r*.06,'#0b0716',{});if(r===1&&i===3){}}
    var km=E.back(seg(t,tMez-.05,tMez+.25));if(km>0){for(i=5;i<7;i++)pedina(70+i*118-60,1330+124,1.04,'#0b0716',{});g.save();g.shadowColor=CO;g.shadowBlur=50;pedina(570,1392+(1-km)*160-(t>tCaso?Math.abs(Math.sin((t-tCaso)*9))*46*Math.exp(-(t-tCaso)*2):0),1.32,CO,{occhi:'#fff',valigia:1});g.restore()}}
}
function pedinaBusto(x,y,i){g.fillStyle='#0b0716';g.beginPath();g.arc(x,y-56,17,0,TAU);g.fill();g.beginPath();g.ellipse(x,y-8,25,32,0,Math.PI,TAU);g.fill()}
function strega(t){var p=E.back(seg(t,tPrimo,tPrimo+.4)),es=E.i(seg(t,tScr-.12,tScr+.1));pavimento(1330);g.save();g.translate(540,850-es*1300);g.scale(p*.88,p*.88);g.save();g.rotate(t*.35);for(var i=0;i<18;i++){g.fillStyle=i%2?'rgba(255,241,208,.92)':'rgba(255,90,78,.95)';g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(i*TAU/18)*430,Math.sin(i*TAU/18)*430);g.lineTo(Math.cos((i+1)*TAU/18)*430,Math.sin((i+1)*TAU/18)*430);g.fill()}g.restore();
  g.fillStyle='#2a2160';g.beginPath();g.arc(0,0,330,0,TAU);g.fill();g.strokeStyle=VE;g.lineWidth=12;g.beginPath();g.arc(0,0,302,0,TAU);g.stroke();
  // libro aperto
  g.save();g.translate(0,176);g.fillStyle=CR;[-1,1].forEach(function(d){g.beginPath();g.moveTo(0,-26);g.quadraticCurveTo(d*90,-74,d*200,-40);g.lineTo(d*200,56);g.quadraticCurveTo(d*90,24,0,70);g.fill();g.strokeStyle='#8d7fc4';g.lineWidth=6;for(var k=0;k<3;k++){g.beginPath();g.moveTo(d*24,-14+k*24);g.quadraticCurveTo(d*96,-52+k*24,d*176,-22+k*24);g.stroke()}});g.restore();
  g.fillStyle=VE;g.textAlign='center';g.font='300px Rub';g.fillText('1°',10,70);g.restore();
  if(!es){g.fillStyle='rgba(12,8,32,'+.9*seg(t,A('premio')-.35,A('premio')-.1)+')';g.fillRect(90,1206,900,226);titR('PREMIO STREGA',1290,74,seg(t,A('premio')-.35,A('premio')+.35)*1.1,t);var pp=seg(t,A('strega')-.1,A('strega')+.4);if(pp>0)titR('1947',1402,92,pp*1.2,t,{c:CR})}}
function insegna(s,y,p,f,sz,c1,c2,t,rr){if(p<=0)return;var k=E.back(p);g.save();g.translate(540,y);g.rotate(rr||0);g.scale(k,k);g.font=sz+'px '+f;var w=Math.max(560,g.measureText(s).width+130),h=236;g.shadowColor='rgba(6,4,20,.6)';g.shadowBlur=40;g.shadowOffsetY=20;g.fillStyle=c1;g.beginPath();g.roundRect(-w/2,-h/2,w,h,26);g.fill();g.shadowColor='transparent';g.fillStyle=NO;g.beginPath();g.roundRect(-w/2+30,-h/2+30,w-60,h-60,10);g.fill();var n=Math.round(w/44);for(var i=0;i<=n;i++)[-1,1].forEach(function(d){var on=(i+Math.floor(t*9)+(d>0?1:0))%2;g.fillStyle=on?'#fffbe0':'#a07a3a';g.beginPath();g.arc(-w/2+15+(w-30)*i/n,d*(h/2-15),8.5,0,TAU);g.fill()});g.fillStyle=c2;g.textAlign='center';g.fillText(s,0,sz*.33);g.restore()}
function film(t){pavimento(1390);var e=E.i(seg(t,tFel-.25,tFel));g.save();g.translate(0,-e*1700);insegna('La strada',690,seg(t,A('la',0)-.12,A('la',0)+.16),'Shr',138,CO,CR,t,-.035);insegna('La dolce vita',960,seg(t,A('la',1)-.12,A('la',1)+.16),'Lim',128,'#ffcf4a','#ffcf4a',t,.025);insegna('8½',1230,seg(t,tOtto-.1,tOtto+.18),'Abr',210,AZ,'#fff',t,-.02);
  if(t<A('la',0)-.05){// proiettore: ciak
    var p=E.back(seg(t,tScr,tScr+.3));g.save();g.translate(540,950);g.scale(p,p);g.fillStyle=NO;g.beginPath();g.roundRect(-300,-90,600,360,20);g.fill();g.save();g.translate(-300,-96);g.rotate(-.32*(1-seg(t,A('film'),A('film')+.1))*1);g.fillStyle=CR;g.fillRect(0,-84,600,80);g.fillStyle=NO;for(var i=0;i<5;i++){g.beginPath();g.moveTo(30+i*122,-84);g.lineTo(90+i*122,-84);g.lineTo(50+i*122,-4);g.lineTo(-10+i*122,-4);g.fill()}g.restore();g.fillStyle=CR;g.font='700 66px Spm';g.textAlign='center';g.fillText('FLAIANO',0,60);g.fillStyle=VE;g.fillText('+ FELLINI',0,160);g.restore()}
  g.restore()}
function lungo(p,u){var L0=0,i,D=[];for(i=1;i<p.length;i++){var d=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);D.push(d);L0+=d}var r=clamp(u)*L0;for(i=0;i<D.length;i++){if(r<=D[i]||i===D.length-1){var k=r/D[i];return[lerp(p[i][0],p[i+1][0],k),lerp(p[i][1],p[i+1][1],k),Math.atan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0])]}r-=D[i]}}
function auto(q,c){ // automobile giocattolo a terra
  var s=q[2]*2.5;g.save();g.translate(q[0],q[1]);g.shadowColor='rgba(6,4,20,.6)';g.shadowBlur=14;g.shadowOffsetY=6;g.fillStyle=c;g.beginPath();g.roundRect(-3.4*s,-2.6*s,6.8*s,2.2*s,1*s);g.fill();g.beginPath();g.roundRect(-1.9*s,-4.1*s,3.8*s,2.2*s,1*s);g.fill();g.shadowColor='transparent';g.fillStyle='#bff6ff';g.fillRect(-1.4*s,-3.7*s,2.8*s,1.1*s);g.fillStyle=NO;[-2,2].forEach(function(d){g.beginPath();g.arc(d*s,-.4*s,.85*s,0,TAU);g.fill()});g.fillStyle='#fff6c0';g.beginPath();g.arc(3.3*s,-1.6*s,.5*s,0,TAU);g.fill();g.restore()}
function pagina(t){var p=E.back(seg(t,tAnno,tAnno+.45)),via=E.i(seg(t,tTut-.3,tTut));g.save();g.translate(540,970+(1-p)*1300+via*1500);g.rotate(-.03);g.shadowColor='rgba(6,4,20,.6)';g.shadowBlur=60;g.shadowOffsetY=30;g.fillStyle='#fff6e4';g.fillRect(-360,-440,720,900);g.shadowColor='transparent';g.fillStyle='rgba(60,45,110,.10)';for(var i=0;i<9;i++)g.fillRect(-290,60+i*44,[560,520,580,470,550,580,500,560,300][i],10);
  g.fillStyle='#2a2160';g.textAlign='center';g.font='58px Spe';g.fillText('1954',0,-350);var s1='UN MARZIANO',s2='A ROMA',k=Math.floor(clamp((t-tMar+.25)/1.35)*18);g.font='88px Spe';if(k>0)g.fillText(s1.slice(0,k),0,300-240+0);if(k>11)g.fillText(s2.slice(0,k-11),0,300-140);g.fillStyle='#fff6e4';g.fillStyle='rgba(60,45,110,.10)';
  // il disco disegnato a penna
  if(t<tMe+.02){var d=seg(t,tAnno+.35,tMe-.05);g.save();g.translate(0,-190);g.strokeStyle='#2a2160';g.lineWidth=7;g.lineCap='round';g.setLineDash([1500*d,3000]);g.beginPath();g.ellipse(0,20,210,48,0,0,TAU);g.stroke();g.beginPath();g.moveTo(-86,-8);g.bezierCurveTo(-84,-112,84,-112,86,-8);g.stroke();g.beginPath();g.arc(0,56,48,0,TAU);g.stroke();g.beginPath();g.arc(0,56,20,0,TAU);g.stroke();g.beginPath();g.moveTo(0,-86);g.lineTo(2,-128);g.stroke();g.setLineDash([]);g.restore()}
  g.restore()}
function folla(t){pavimento(1330);var via=E.i(seg(t,tPoi+.15,tNes+.4));var y=1400;for(var r=0;r<3;r++)for(var i=0;i<10;i++){var d=i<5?-1:1,X=60+i*106+(r%2)*40,Y=1290+r*66,h=((i*37+r*17)%10)/10,ent=E.back(seg(t,tTut+.05+h*.3,tTut+.35+h*.3));var pz=t<tPoi+.1,hop=pz?Math.abs(Math.sin(t*9+h*6))*34:Math.abs(Math.sin(t*7+h*6))*6;pedina(X+d*via*(620+h*300),Y+(1-ent)*330-hop,.95+r*.06,['#ff5a4e','#59d7e8','#ffcf4a','#d86bd0','#fff1d0'][(i+r*2)%5],pz?{su:.6+.6*Math.sin(t*11+h*9),occhi:NO}:{m:d<0,r:.05});
      if(pz&&((Math.floor(t*12)+i*3+r*5)%17===0)){g.save();g.globalCompositeOperation='lighter';var gr=g.createRadialGradient(X,Y-150,0,X,Y-150,190);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.2,'rgba(220,240,255,.6)');gr.addColorStop(1,'rgba(180,220,255,0)');g.fillStyle=gr;g.fillRect(X-190,Y-340,380,380);g.restore()}}}
function targaV(t){var im=document.querySelectorAll('#imgs img')[1],p=E.back(seg(t,tTarga-.18,tTarga+.25)),es=E.i(seg(t,tFin-.1,tFin+.25)),w=720,h=w*.93,cy=870-es*1500;if(p<=0)return;g.save();g.translate(540,cy);g.rotate(.02+scossa(t,tTarga+.05,.02));g.scale(p,p);g.shadowColor='rgba(200,255,61,.6)';g.shadowBlur=80;g.fillStyle='#5b4c9c';g.fillRect(-w/2-20,-h/2-20,w+40,h+40);g.shadowColor='transparent';g.drawImage(im,-w/2,-h/2,w,h);var a=.35+.35*(1-seg(t,tQue,tQue+.6));g.restore();
  // passano e non guardano
  for(var i=0;i<7;i++){var d=i%2?1:-1,v=190+i*23,X=d>0?((t-tTarga)*v+i*260)%1500-200:1280-(((t-tTarga)*v+i*310)%1500);pedina(X,1440+(i%3)*26-Math.abs(Math.sin(t*8+i))*9,1.12+(i%3)*.05,['#ff5a4e','#59d7e8','#ffcf4a','#d86bd0','#fff1d0'][i%5],{m:d<0,tel:1,r:.06})}}

/* ================= regia ================= */
var GR,pronto=false,CIF={'millenovecentoventidue.':'1922.','millenovecentocinquantatré.':'1953.','ventisette':'27','sei.':'6.'},DID=PAROLE.map(function(w){return[CIF[w[0]]||w[0],w[1],w[2]]});for(var z=0;z<DID.length-2;z++)if(DID[z][0]==='Otto'){DID[z]=['8½.',DID[z][1],DID[z+2][2]];DID.splice(z+1,2)}
var cap=L.didascalie(document.getElementById('cap'),DID,{max:19});
function paint(t){if(!pronto)return;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  var U={x:540,y:key([[0,800],[tRap-.1,790],[tRap+.55,520,'io'],[tVia,520],[tQui+.2,520],[tNome+.1,404,'io'],[tAnno-.1,404],[tAnno+.4,-300,'i'],[tMe-.02,-300],[tMe,778,'io'],[tMe+.75,404,'io'],[tTut-.15,404],[tTut+.35,900,'io'],[tAd,900],[tAd+.55,420,'io'],[tFin,404],[tFin+1.5,800,'io'],[DUR,800]],t),s:key([[0,1.12],[tRap-.1,1.12],[tRap+.55,.62,'io'],[tQui+.2,.62],[tNome+.1,.56],[tMe-.02,.52],[tMe,.55],[tMe+.35,.86,'o'],[tMe+.85,.6,'io'],[tTut-.15,.6],[tTut+.35,.95,'io'],[tAd,.95],[tAd+.55,.56,'io'],[tFin,.56],[tFin+1.5,1.12,'io'],[DUR,1.12]],t)};
  U.x+=Math.sin(TAU*t/DUR*14)*16;U.y+=Math.sin(TAU*t/DUR*22)*9;var sh=scossa(t,tQui+.05,14)+scossa(t,tMe,18)+scossa(t,tTarga+.02,12)+scossa(t,tPrimo+.15,10);g.save();g.translate(sh*.6,sh);
  // camera sulla citta'
  var az0=-.55,cam={D:key([[0,430],[tRap-.15,400,'sine'],[tVia-.1,720,'io'],[tQui+.1,250,'io'],[tNome+.4,330,'io'],[tFel-.35,420,'sine'],[tFel,170],[tAnno,150,'sine'],[tAd,420],[tAd+1.5,210,'io'],[tFin,190,'sine'],[DUR,430,'io']],t),pi:key([[0,.50],[tRap-.15,.52],[tVia-.1,1.08,'io'],[tQui+.1,.92,'io'],[tNome+.4,.62,'io'],[tFel-.35,.6],[tFel,.80],[tAnno,.74,'sine'],[tAd,.6],[tAd+1.5,.72,'io'],[tFin,.7],[DUR,.50,'io']],t),az:key([[0,az0],[tRap-.15,az0+.07,'sine'],[tVia-.1,az0+.55,'io'],[tQui+.1,az0+.25,'io'],[tFel-.35,az0+1.1,'sine'],[tFel,.15],[tAnno,-.05,'sine'],[tAd,az0-.5],[tAd+1.5,az0+.1,'io'],[tFin,az0+.2,'sine'],[DUR,az0,'io']],t),tx:key([[0,-10],[tVia-.1,40,'io'],[tQui+.1,2,'io'],[DUR,-10]],t),ty:key([[0,20],[tVia-.1,-20,'io'],[tQui+.1,-10,'io'],[DUR,20]],t)};
  var HY=key([[0,1180],[tRap-.1,1180],[tVia-.1,960,'io'],[tQui,960],[tFel-.35,1080],[tFel,960],[tAnno,960],[tAd,1100],[tAd+1.5,980,'io'],[tFin,980],[DUR,1180,'io']],t);
  camera(cam.tx,cam.ty,cam.D,cam.az,cam.pi,1500,HY);
  // luce che cerca
  var lx=key([[0,-60],[1.3,60,'sine'],[2.7,-40,'sine'],[4.2,170,'sine'],[5.4,-150,'sine'],[tVia+.25,-80,'io'],[tQui,PIN.x,'io'],[tFin,PIN.x],[DUR,-60,'io']],t),ly=key([[0,40],[1.3,10,'sine'],[2.7,60,'sine'],[4.2,-120,'sine'],[5.4,90,'sine'],[tVia+.25,-6,'io'],[tQui,PIN.y,'io'],[tFin,PIN.y],[DUR,40,'io']],t),lr=key([[0,58],[tRap,58],[tVia-.2,72],[tVia+.3,34,'io'],[tQui,26,'io'],[tQui+.25,40,'back'],[tFin,40],[DUR,58,'io']],t);
  var lu={x:lx,y:ly,r:lr,a:1},ex=null;
  if(t>tFel-.1&&t<tAnno+.4){ex=[];var pp=MC.slice();[[tFel,1.35,0,CO],[A('spesso')-.35,1.2,1,CO],[A('trovarlo')-.25,1.2,0,CO],[A('abita')-.1,9,2,'x']].forEach(function(q,i){if(i===3)return;var u=(t-q[0])/q[1];if(u<0||u>1.45)return;var uu=u<.75?E.o(u/.75)*.5:.5+E.i(clamp((u-.75)/.7))*.5;if(q[2])uu=1-uu;var c=lungo(pp,uu);ex.push({x:c[0],y:c[1],z:0,d:function(Q){auto(Q,q[3]);if(i===0||u<.8){g.font='700 34px Spm';g.textAlign='center';g.fillStyle=NO;var w=g.measureText('FELLINI').width+26;g.fillRect(Q[0]-w/2,Q[1]-5.4*Q[2]*2.5-52,w,46);g.fillStyle=VE;g.fillText('FELLINI',Q[0],Q[1]-5.4*Q[2]*2.5-18)}}})})}
  citta(t,lu,{via:t>tVia-.1&&t<tNome+.5?seg(t,tVia-.05,tVia+.5):(t>tFel-.1&&t<tAnno+.4)||(t>tAd&&t<tFin+.4)?1:0,extra:ex});
  var olo=(t>tNome&&t<tFel-.02)||(t>tAnno-.1&&t<tAd+.35)||(t>tTarga-.4&&t<tFin+.3),va=0;
  if(t>tNome&&t<tFel)va=.66*seg(t,tNome,tNome+.4)*(1-seg(t,tFel-.2,tFel));if(t>=tAnno-.1&&t<tAd+.5)va=.62*seg(t,tAnno-.1,tAnno+.3)*(1-seg(t,tAd,tAd+.5));if(t>tTarga-.5)va=.55*seg(t,tTarga-.5,tTarga)*(1-seg(t,tFin,tFin+.4));if(va>0)velo(va);
  // stelle e grandi numeri del radar
  var q=P3(lx,ly,0),fy=q?q[1]:1200,fx=q?q[0]:540,rr=q?lr*q[2]:200,spento=t>tNes+.1&&t<tAd+.2,fa=(spento?.12:1)*(U.y<-150?0:1);
  if(va>.2&&t<tFin+.1){fx=540;fy=t>tTut-.2&&t<tAd?1350:1330;rr=470;}
  if(!(t>tTut&&t<tAd+.1))fascio(U.x,U.y+100*U.s,U.s,fx,fy,rr,rr*(va>.2?.23:K.sp),fa*(va>.2?.9:1)*(t>tAnno&&t<tMe+.5?seg(t,tMe,tMe+.5):1));
  if(t>tNome-.05&&t<tArr+.15)scheda(t);if(t>tArr-.05&&t<tPrimo-.02){treno(t);if(t<tTr-.1)targhetta(540,730,'ARRIVO A ROMA','27.10.1922',seg(t,A('27'.length?'ventisette':'')-.1,A('ventisette')+.8),t,{sz:74});if(t>tFas-.05&&t<tCaso-.05)targhetta(540,730,'IN MEZZO ALLA','MARCIA SU ROMA',seg(t,tFas-.05,tFas+.7),t,{sz:62,c:CO});if(t>tCaso-.02)titR('PER CASO',790,120,seg(t,tCaso-.02,tCaso+.3)*1.3,t)}
  if(t>tPrimo-.05&&t<tScr+.12)strega(t);if(t>tScr-.02&&t<tFel)film(t);
  if(t>tAb&&t<tAnno){targhetta(540,730,'ABITA QUI DAL','1953',seg(t,A('dal')-.1,A('dal')+.6),t,{sz:120})}
  if(t>tAnno-.05&&t<tTut+.05)pagina(t);
  if(t>tTut&&t<tAd+.1)folla(t);
  if(t>tTarga-.25&&t<tFin+.3)targaV(t);
  // il disco
  var tri=t>tPoi&&t<tAd+.3?seg(t,tPoi+.1,tNes+.2)*(1-seg(t,tAd,tAd+.3)):0,ap=batte(t)*lerp(1,.62,tri),ex2=key([[0,-.3],[1,.5],[2,-.4],[2.6,0],[3.4,.6],[4.4,-.7],[5.4,.3],[6.2,-.5],[tQui,0],[tNome+.6,.1],[tArr+.4,.7],[tArr+1.9,-.4],[tMez,0],[tPrimo,0],[tFel,.6],[tFel+1.2,-.6],[tFel+2,.4],[tMe,0],[tTut+.4,-.6],[tTut+.9,.6],[tTut+1.4,-.5],[tPoi+.4,.6],[tNes,-.7],[tNes+.5,.7],[tAd,0],[tQue,0],[tAnc,0],[DUR,-.3]],t),ey=key([[0,.7],[tRap,.6],[tQui,.8],[tPrimo,.8],[tFel,.7],[tMe,0],[tMe+.8,-.1],[tTut+.4,.5],[tNes+.4,.35],[tAd+.6,.8],[tUm,.8],[tUm+.3,0],[tQue,.05],[tQue+.25,.85],[tAnc-.3,.8],[tAnc-.05,0],[DUR,.7]],t);
  if(U.y>-250&&!(t>tAnno+.4&&t<tMe-.02)){var sp=t>=tMe&&t<tMe+.3?1:0;ufo(U.x,U.y,U.s*(1+.02*Math.sin(t*3)),{t:t,ap:t<tMe+.12&&t>=tMe-.02?seg(t,tMe,tMe+.12):ap,ex:ex2,ey:ey,triste:tri>.4,spento:spento,r:Math.sin(TAU*t/DUR*9)*.035+(t>tMe&&t<tMe+.9?Math.sin((t-tMe)*14)*.10*Math.exp(-(t-tMe)*3):0),pup:t>tAnc-.05&&t<tFin+.3?1.25:1})}
  // mirino
  if(t>tRap&&t<tNome){var a=seg(t,tRap,tRap+.3)*(1-seg(t,tNome-.2,tNome)),lk=seg(t,tQui-.05,tQui+.12);g.save();g.globalAlpha=a;g.translate(fx,fy-10);g.rotate(lk<1?t*.8*(1-lk):0);var r=lerp(rr*1.12+30,rr*.95+18,E.back(lk));g.strokeStyle=lk>0?CO:VE;g.lineWidth=lk>0?12:8;for(var i=0;i<4;i++){g.beginPath();g.arc(0,0,r,i*TAU/4+.25,i*TAU/4+1.32);g.stroke()}g.restore();
    if(t<tVia-.15){targhetta(540,1260,'PIANETA TERRA','MONTESACRO',seg(t,A('montesacro',0)-.25,A('montesacro',0)+.55),t,{sz:82})}
    else{targhetta(540,1290,lk>0?'N. 6':'VIA','MONTECRISTO',seg(t,tVia+.1,tVia+.85),t,{sz:82,c:lk>0?CO:VE});if(lk>0){titR('È QUI',790,150,seg(t,tQui,tQui+.22)*1.3,t,{c:CR})}}}
  if(t>tRap&&t<tNome){g.globalAlpha=.8*seg(t,tRap,tRap+.3)*(1-seg(t,tNome-.2,tNome));g.fillStyle=CR;g.font='700 27px Spm';g.textAlign='center';g.fillText('Mappa: © OpenStreetMap',540,1628);g.globalAlpha=1}
  // titolo: aperto all'inizio e ricomposto alla fine
  var pt=t<tRap?1:0,av=t<tRap-.25?1:t<tRap?1-seg(t,tRap-.25,tRap):0;if(t>DUR-.85)av=1;
  if(av>0){var pd=t<1?1:t<tRap-.45?1:1-seg(t,tRap-.45,tRap-.1);if(t>tFin)pd=seg(t,DUR-.75,DUR-.08)*1.25;pd=t<tRap?pd*1.25:pd;g.globalAlpha=av;titR('CERCO L’UMANO',372,82,pd,t,{esce:t<tRap});titR('CHE MI HA',474,100,pd,t,{esce:t<tRap,c:CR});titR('INVENTATO',590,118,pd,t,{esce:t<tRap});g.globalAlpha=1}
  if(t>tFin+.25&&t<DUR-.8)targhetta(540,1270,'PROSSIMO RAPPORTO','UN ALTRO UMANO DI QUI',seg(t,tFin+.25,tFin+1.15)*(1),t,{sz:50});
  // domanda finale
  if(t>tQue-.05&&t<tFin+.05){g.fillStyle='rgba(12,8,32,'+.86*seg(t,tQue-.05,tQue+.15)+')';g.fillRect(60,1206,960,240);titR('LA GUARDATE',1300,92,seg(t,tQue,tQue+.5)*1.2,t);titR('ANCORA?',1416,120,seg(t,tAnc-.35,tAnc)*1.25,t,{c:CR})}
  g.restore();
  // lampo quando esce dal foglio
  if(t>tMe-.02&&t<tMe+.22){g.fillStyle='rgba(255,250,225,'+.8*(1-seg(t,tMe,tMe+.22))+')';g.fillRect(0,0,1080,1920)}
  var v=g.createRadialGradient(540,940,640,540,960,1240);v.addColorStop(0,'rgba(8,4,26,0)');v.addColorStop(1,'rgba(8,4,26,.62)');g.fillStyle=v;g.fillRect(0,0,1080,1920);g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.22;g.drawImage(GR,0,0,1080,1920);g.restore();
  cap(t)}
window.PAINT=paint;
var s={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s.t)}});tl.to(s,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function avvia(){var ok=true;document.querySelectorAll('#imgs img').forEach(function(i){if(!i.complete||!i.naturalWidth)ok=false});if(!ok)return setTimeout(avvia,30);GR=new Image();GR.onload=function(){pronto=true;paint(s.t)};GR.src='assets/grana.png'}
Promise.all(['40px Rub','700 40px Spm','40px Spe','40px Lim','40px Shr','40px Abr'].map(function(f){return document.fonts.load(f,'Aè1?½')})).then(avvia,avvia);
})();
