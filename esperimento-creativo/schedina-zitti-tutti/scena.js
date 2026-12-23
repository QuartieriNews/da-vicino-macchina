(function(){
var L=LAB,E=L.E,seg=L.seg,clamp=L.clamp,lerp=L.lerp,key=L.key,T=TT,DU=TT.du,PA=TT.pa,DUR=TT.dur,TAU=Math.PI*2;
var cv=document.getElementById('c'),G0=cv.getContext('2d'),g=G0;G0.imageSmoothingQuality='high';
var IN='#240d46',GI='#ffcf3f',RO='#dd2f45',CR='#fff4dc';
var IM={};document.querySelectorAll('#imgs img').forEach(function(i){IM[i.dataset.n]=i});
function mk(w,h){var c=document.createElement('canvas');c.width=w;c.height=h;return c}
function poly(p){g.beginPath();p.forEach(function(q,i){i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])});g.closePath()}
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function ell(x,y,a,b,r){g.beginPath();g.ellipse(x,y,a,b,r||0,0,TAU)}
function riga(c,w){g.strokeStyle=c||IN;g.lineWidth=w||5;g.lineJoin=g.lineCap='round';g.stroke()}
var TRA=null;function tratti(){if(TRA)return TRA;var c=mk(24,24),x=c.getContext('2d');x.strokeStyle='rgba(60,14,90,.62)';x.lineWidth=2.6;x.beginPath();for(var i=-1;i<3;i++){x.moveTo(-4,i*12+10);x.lineTo(28,i*12-6)}x.stroke();return TRA=g.createPattern(c,'repeat')}
function ombra(a){g.save();g.globalAlpha=a===undefined?.55:a;g.fillStyle=tratti();g.fill();g.restore()}

/* ================= pallone: icosaedro troncato vero ================= */
var FA=[];(function(){var f=(1+Math.sqrt(5))/2,V=[],s=[-1,1];function cic(a){V.push(a,[a[1],a[2],a[0]],[a[2],a[0],a[1]])}s.forEach(function(p){s.forEach(function(q){cic([0,p,q*3*f]);s.forEach(function(r){cic([p,q*(2+f),r*2*f]);cic([p*f,q*2,r*(2*f+1)])})})});V=V.map(function(v){var l=Math.hypot(v[0],v[1],v[2]);return[v[0]/l,v[1]/l,v[2]/l]});
  var C5=[],C6=[];s.forEach(function(p){s.forEach(function(q){C5.push([0,p,q*f],[p,q*f,0],[q*f,0,p]);C6.push([0,p*f,q/f],[p*f,q/f,0],[q/f,0,p*f]);s.forEach(function(r){C6.push([p,q,r])})})});
  function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]}[[C5,5],[C6,6]].forEach(function(w){w[0].forEach(function(c){var l=Math.hypot(c[0],c[1],c[2]);c=[c[0]/l,c[1]/l,c[2]/l];var P=V.slice().sort(function(a,b){return dot(b,c)-dot(a,c)}).slice(0,w[1]),u=P[0],k=dot(u,c),e1=[u[0]-k*c[0],u[1]-k*c[1],u[2]-k*c[2]],n=Math.hypot(e1[0],e1[1],e1[2]);e1=e1.map(function(q){return q/n});var e2=[c[1]*e1[2]-c[2]*e1[1],c[2]*e1[0]-c[0]*e1[2],c[0]*e1[1]-c[1]*e1[0]];P.sort(function(a,b){return Math.atan2(dot(a,e2),dot(a,e1))-Math.atan2(dot(b,e2),dot(b,e1))});FA.push({n:w[1],c:c,p:P})})})})();
function rot(v,a,b,c){var x=v[0],y=v[1],z=v[2],q;q=y*Math.cos(a)-z*Math.sin(a);z=y*Math.sin(a)+z*Math.cos(a);y=q;q=x*Math.cos(b)+z*Math.sin(b);z=-x*Math.sin(b)+z*Math.cos(b);x=q;q=x*Math.cos(c)-y*Math.sin(c);y=x*Math.sin(c)+y*Math.cos(c);return[q,y,z]}
function palla(x,y,r,a,b,c,sx,sy){g.save();g.translate(x,y);g.scale(sx||1,sy||1);ell(0,0,r,r);g.fillStyle='#fffaf0';g.fill();g.save();ell(0,0,r,r);g.clip();FA.forEach(function(f){var C=rot(f.c,a,b,c);if(C[2]<-.32)return;var P=[];for(var i=0;i<f.p.length;i++){var u=f.p[i],v=f.p[(i+1)%f.p.length];for(var k=0;k<4;k++){var m=k/4,w=[lerp(u[0],v[0],m),lerp(u[1],v[1],m),lerp(u[2],v[2],m)],l=Math.hypot(w[0],w[1],w[2]);w=rot([w[0]/l,w[1]/l,w[2]/l],a,b,c);if(w[2]<0){l=Math.hypot(w[0],w[1])||1;w=[w[0]/l*1.02,w[1]/l*1.02,0]}P.push([w[0]*r,w[1]*r])}}poly(P);if(f.n===5){g.fillStyle='#2b1748';g.fill()}riga(IN,Math.max(1.5,r*.020))});
  var q=g.createRadialGradient(-r*.35,-r*.42,r*.1,0,0,r*1.05);q.addColorStop(0,'rgba(255,255,255,.28)');q.addColorStop(.5,'rgba(255,255,255,0)');q.addColorStop(.8,'rgba(70,20,90,.22)');q.addColorStop(1,'rgba(40,8,70,.55)');g.fillStyle=q;g.fillRect(-r,-r,2*r,2*r);g.beginPath();g.arc(0,0,r*1.02,0,TAU);g.arc(-r*.30,-r*.32,r*1.02,0,TAU,true);g.save();g.globalAlpha=.55;g.fillStyle=tratti();g.fill();g.restore();g.restore();ell(0,0,r,r);riga(IN,Math.max(3,r*.030));g.restore()}

function urlo(R,x,y,w,h,t0,t1,c,r,sz,coda){return function(t){if(t<t0||t>t1+.16)return;var p=E.back(seg(t,t0,t0+.18))*(1-E.i(seg(t,t1,t1+.16)));if(p<=.01)return;var u=t-t0;g.save();g.translate(x,y);g.rotate((r||0)+Math.sin(u*40)*.03*Math.exp(-u*6));g.scale(p,p);var n=26;g.beginPath();for(var i=0;i<n*2;i++){var a=i/(n*2)*TAU,q=i%2?1:1.18+.10*Math.sin(i*2.7),X=Math.cos(a),Y=Math.sin(a),k=Math.pow(Math.pow(Math.abs(X),3.2)+Math.pow(Math.abs(Y),3.2),-1/3.2);g.lineTo(X*k*w*q,Y*k*h*q)}g.closePath();g.save();g.shadowColor='rgba(36,8,60,.4)';g.shadowBlur=24;g.shadowOffsetY=14;g.fillStyle='#fffdf5';g.fill();g.restore();riga(IN,9);if(coda){poly([[coda[0]-26,h*.86],[coda[0]+30,h*.86],[coda[1],coda[2]]]);g.fillStyle='#fffdf5';g.fill();g.beginPath();g.moveTo(coda[0]-26,h*.95);g.lineTo(coda[1],coda[2]);g.lineTo(coda[0]+30,h*.95);riga(IN,8)}
  g.textAlign='center';R.forEach(function(q,i){var s=q[1]||sz;g.font=s+'px Ban';g.letterSpacing='2px';var m=g.measureText(q[0]).width;if(m>w*1.86){s*=w*1.86/m;g.font=s+'px Ban'}g.lineJoin='round';g.strokeStyle=IN;g.lineWidth=q[3]?16:0;if(q[3])g.strokeText(q[0],0,q[2]);g.fillStyle=q[3]||c;g.fillText(q[0],0,q[2])});g.restore()}}
/* ================= tovaglia a quadri, foglio di carta ================= */
var FON=null,PAP=null,OX=160;
function tovaglia(){var c=mk(1400,2240),old=g;g=c.getContext('2d');g.translate(OX,OX);g.fillStyle='#fff3dd';g.fillRect(-OX,-OX,1400,2240);var q=92;
  g.fillStyle='rgba(222,54,76,.50)';for(var x=-2;x<14;x++)if((x+20)%2===0)g.fillRect(x*q,-OX,q,2240);for(var y=-2;y<24;y++)if((y+20)%2===0)g.fillRect(-OX,y*q,1400,q);
  g.strokeStyle='rgba(120,20,60,.13)';g.lineWidth=2;g.beginPath();for(x=-OX;x<1240;x+=7){g.moveTo(x,-OX);g.lineTo(x,2080)}g.stroke();
  var v=g.createLinearGradient(0,0,1080,1920);v.addColorStop(0,'rgba(255,214,120,.22)');v.addColorStop(.5,'rgba(255,214,120,0)');v.addColorStop(1,'rgba(60,10,90,.22)');g.fillStyle=v;g.fillRect(-OX,-OX,1400,2240);
  // briciole
  var R=L.rng(8);for(var i=0;i<46;i++){var bx=R()*1080,by=1190+R()*640,s=3+R()*7;g.save();g.translate(bx,by);g.rotate(R()*6);poly([[-s,-s*.5],[s*.7,-s*.8],[s,s*.4],[-s*.3,s*.8]]);g.fillStyle='#e9a94f';g.fill();riga('rgba(36,13,70,.75)',2);g.restore()}
  g=old;return c}
var PX=64,PW=940,PY=228,PH=948;
function foglioCarta(){var c=mk(1100,1100),old=g;g=c.getContext('2d');g.translate(80,60);var W=PW,H=PH,R=L.rng(4),P=[[0,4],[W*.4,0],[W,5]];for(var i=0;i<=30;i++)P.push([W-i*W/30,H-6+(i%2?7:-4)+R()*5]);
  g.save();g.shadowColor='rgba(36,8,60,.45)';g.shadowBlur=26;g.shadowOffsetY=12;g.shadowOffsetX=6;poly(P);g.fillStyle='#fffdf4';g.fill();g.restore();g.save();poly(P);g.clip();
  // pieghe della carta
  [[W*.5,0,W*.5,H],[0,H*.36,W,H*.36],[0,H*.70,W,H*.70]].forEach(function(l){var q=l[0]===l[2]?g.createLinearGradient(l[0]-26,0,l[0]+26,0):g.createLinearGradient(0,l[1]-26,0,l[1]+26);q.addColorStop(0,'rgba(120,90,160,0)');q.addColorStop(.48,'rgba(120,90,160,.16)');q.addColorStop(.5,'rgba(255,255,255,.95)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;if(l[0]===l[2])g.fillRect(l[0]-26,0,52,H);else g.fillRect(0,l[1]-26,W,52)});
  // macchie: vino e olio
  g.strokeStyle='rgba(176,24,70,.34)';g.lineWidth=13;g.beginPath();g.arc(W-96,H-74,66,.5,5.9);g.stroke();g.strokeStyle='rgba(176,24,70,.22)';g.lineWidth=5;g.beginPath();g.arc(W-90,H-70,76,2.2,4.6);g.stroke();g.fillStyle='rgba(176,24,70,.30)';[[W-190,H-50,8],[W-206,H-84,5],[W-20,H-168,6]].forEach(function(q){ell(q[0],q[1],q[2],q[2]);g.fill()});g.fillStyle='rgba(240,190,60,.20)';ell(44,H-60,40,32);g.fill();ell(92,H-34,14,11);g.fill();
  g.restore();poly(P);riga(IN,6);
  // testata stampata
  g.fillStyle='#d2293f';g.fillRect(34,34,W-68,72);g.font='700 53px Osw';g.letterSpacing='1.5px';g.textAlign='center';g.fillStyle='#fffdf4';g.fillText('LA SCHEDINA DEL QUARTIERE',W/2,89);g.letterSpacing='0px';g.font='700 27px Osw';g.fillStyle='#d2293f';g.letterSpacing='1.5px';g.fillText('MONTESACRO  ·  WEEKEND 27-30 NOVEMBRE',W/2,142);g.letterSpacing='0px';
  // righe
  for(i=0;i<13;i++){var y=RY(i)-PY;g.beginPath();g.moveTo(34,y+15);g.lineTo(W-34,y+15);g.strokeStyle='rgba(70,130,205,.42)';g.lineWidth=2.4;g.stroke();g.font='700 25px Osw';g.textAlign='center';g.fillStyle='#d2293f';g.fillText(i+1,50,y+1)}
  g.beginPath();[78,690,798].forEach(function(x){g.moveTo(x,RY(0)-PY-44);g.lineTo(x,RY(12)-PY+15)});g.strokeStyle='rgba(210,41,63,.38)';g.lineWidth=2.4;g.stroke();g=old;return c}
function RY(i){return 436+i*56.5}
var RI=[['Hermada','Futbol Montesacro','1-2','2','o'],['Santa Lucia','Bertoni','0-1','2','o'],['Civitellese','Atletico Nomentano','1-2','2','o'],['Liberi Nantes','Futbol Talenti','0-3','2','o'],['Gorilla','Cinquestellesport','2-2','X','co'],['La Sbofarda','Pineto United','3-0','1','c'],['Eventi Futsal','Santa Severa','5-6','2','c'],['Villalba','Ledesma Academy','2-2','X','o'],['Fidene','Grifone','1-1','X','c'],['Salaria','Real San Basilio','0-2','2','c'],['Albula','Tirreno Sansa','1-0','1','o'],['Real Mattei','T-Calcio','7-1','1','o'],['Italian Kick Off','Gesù Operaio','4-1','1','o']];
var XT=150,XS=PX+744,XC=PX+866;
function righe(t){RI.forEach(function(r,i){var a=T.righe[i][0],d=T.righe[i][1],u=seg(t,a,a+d);if(u<=0)return;var y=RY(i),xe=lerp(XT-8,XC+40,u);g.font='45px Cav';g.textAlign='left';var tx=r[0]+' – '+r[1],w=g.measureText(tx).width,k=Math.min(1,596/w);
  // evidenziatore sotto la squadra del quartiere
  var h=E.o(seg(t,a+d*.92,a+d*.92+.30));if(h>0){g.save();g.globalAlpha=.85;g.fillStyle='#ffd84a';var w0=g.measureText(r[0]).width*k,w1=g.measureText(r[0]+' – ').width*k;(r[4]==='co'?[[0,w*k]]:r[4]==='c'?[[0,w0]]:[[w1,w*k]]).forEach(function(z){var x0=XT+z[0]-7,x1=XT+z[1]+8;poly([[x0,y-33],[lerp(x0,x1,h),y-37],[lerp(x0,x1,h)-3,y+9],[x0+4,y+11]]);g.fill()});g.restore()}
  g.save();g.beginPath();g.rect(XT-20,y-60,xe-XT+20,90);g.clip();g.fillStyle='#24309c';g.save();g.translate(XT,y);g.scale(k,1);g.fillText(tx,0,0);g.restore();
  var su=E.back(seg(t,a+d*.80,a+d*.80+.2));g.textAlign='center';g.font='56px Cav';g.fillStyle='#d2293f';if(su>0){g.save();g.translate(XS,y-14);g.scale(lerp(1.9,1,Math.min(1,su)),lerp(1.9,1,Math.min(1,su)));g.fillText(r[2],0,17);g.restore()}g.restore();
  var sc=E.back(seg(t,a+d*.92,a+d*.92+.18));if(sc>0){g.save();g.translate(XC,y-13);g.scale(sc,sc);ell(0,0,25,25);g.fillStyle=r[3]==='X'?'#ffcf3f':r[4]==='co'||(r[4]==='c')===(r[3]==='1')?'#7fc58f':'#fffdf4';g.fill();riga(IN,4);g.font='700 32px Osw';g.textAlign='center';g.fillStyle=IN;g.fillText(r[3],0,11.5);g.restore()}})
  // timbro derby
  var z=T.righe[4][0]+T.righe[4][1]+.10,p=seg(t,z,z+.12);if(p>0){g.save();g.translate(682,RY(4)-14);g.rotate(-.13);var s=lerp(2.4,1,E.i(p));g.scale(s,s);g.globalAlpha=Math.min(1,p*1.4)*.92;g.font='700 34px Osw';g.letterSpacing='2px';g.textAlign='center';rr(-62,-25,124,50,8);riga('#d2293f',5);g.fillStyle='#d2293f';g.fillText('DERBY',1,13);g.letterSpacing='0px';g.restore()}}

/* ================= oggetti visti dall'alto ================= */
function salto(t,k){var u=t+.10;function b(u,d,h){return u<0||u>d?0:Math.sin(u/d*Math.PI)*h}return b(u-k*.02,.46,1)+b(u-k*.02-.46,.24,.28)}
function obj(x,y,h,r,f,om){g.save();g.translate(x,y);g.rotate(r||0);if(om!==0){g.save();g.translate(12+h*70,16+h*110);g.globalAlpha=.30/(1+h*.8);g.fillStyle='#3c0e5a';f(true);g.restore()}g.translate(0,-h*70);g.scale(1+h*.16,1+h*.16);f(false);g.restore()}
var HOT=null,ICE=null,NEV=null;
function rig(x,y,a,s,c){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);rr(-40,-15,80,30,9);g.fillStyle=c||'#f7b04a';g.fill();riga(IN,4.5);g.beginPath();[-9,-3,3,9].forEach(function(q){g.moveTo(-32,q);g.lineTo(26,q)});riga('rgba(150,60,30,.55)',2);ell(36,0,6,14);g.fillStyle='#8a2c2a';g.fill();riga(IN,3.5);g.restore()}
function cuociPasta(){var c=mk(560,560),old=g;g=c.getContext('2d');g.translate(280,280);ell(0,0,226,226);g.fillStyle='#fffaf0';g.fill();riga(IN,7);ell(0,0,208,208);riga('#3f7fc4',7);ell(0,0,164,164);g.fillStyle='#efe3cf';g.fill();riga('rgba(36,13,70,.35)',3);g.save();g.beginPath();g.arc(0,0,226,0,TAU);g.arc(-26,-30,214,0,TAU,true);g.globalAlpha=.4;g.fillStyle=tratti();g.fill();g.restore();
  g.beginPath();for(var i=0;i<=26;i++){var a=i/26*TAU,r=150+Math.sin(i*2.3)*9;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.fillStyle='#d23a2c';g.fill();riga(IN,5);var R=L.rng(12);for(i=0;i<30;i++){a=i*2.399;r=Math.sqrt(i/30)*118;rig(Math.cos(a)*r,Math.sin(a)*r,R()*6.28,.92+R()*.12,['#f7b04a','#f4a23c','#fbc063'][i%3])}
  g.fillStyle='rgba(214,52,40,.86)';[[-46,-28,44,30],[40,32,48,30],[14,-66,30,20],[-60,52,28,20]].forEach(function(q){ell(q[0],q[1],q[2],q[3],.4);g.fill()});for(i=0;i<34;i++){a=R()*TAU;r=R()*108;g.save();g.translate(Math.cos(a)*r,Math.sin(a)*r);g.rotate(R()*6);g.fillStyle='#fff3c8';g.fillRect(-9,-2.5,18,5);g.restore()}
  [[0,-6,.5],[22,8,2.4],[-20,12,-2.2]].forEach(function(q){g.save();g.translate(q[0],q[1]);g.rotate(q[2]);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(20,-28,52,0);g.quadraticCurveTo(20,28,0,0);g.fillStyle='#3fa35f';g.fill();riga(IN,4);g.beginPath();g.moveTo(4,0);g.lineTo(44,0);riga('#1f6a3c',3);g.restore()});g=old;return c}
function gelaPasta(){var c=mk(560,560),old=g;g=c.getContext('2d');g.translate(280,280);var R=L.rng(31),q=g.createRadialGradient(0,0,30,0,0,226);q.addColorStop(0,'rgba(150,214,255,.62)');q.addColorStop(.6,'rgba(120,196,250,.72)');q.addColorStop(1,'rgba(214,240,255,.88)');ell(0,0,226,226);g.fillStyle=q;g.fill();
  // schegge di ghiaccio attorno al bordo
  for(var i=0;i<34;i++){var a=i/34*TAU+R()*.1,r=196+R()*18,l=26+R()*34;poly([[Math.cos(a-.07)*r,Math.sin(a-.07)*r],[Math.cos(a+.02)*(r+l),Math.sin(a+.02)*(r+l)],[Math.cos(a+.08)*r,Math.sin(a+.08)*r]]);g.fillStyle=i%2?'#d9f1ff':'#a9dcfb';g.fill();riga(IN,4)}
  for(i=0;i<17;i++){a=R()*TAU;r=R()*140;var n=4+Math.floor(R()*3),s=20+R()*34,P=[];for(var k=0;k<n;k++){var b=k/n*TAU+R()*.5;P.push([Math.cos(a)*r+Math.cos(b)*s,Math.sin(a)*r+Math.sin(b)*s*.8])}poly(P);g.fillStyle=['rgba(236,249,255,.80)','rgba(160,216,250,.62)','rgba(255,255,255,.72)'][i%3];g.fill();riga('rgba(36,60,130,.75)',3)}
  g.beginPath();[[-120,-60,-40,20],[-40,20,-60,96],[-40,20,60,-10],[60,-10,130,40],[60,-10,40,-110]].forEach(function(l){g.moveTo(l[0],l[1]);g.lineTo(l[2],l[3])});riga('rgba(255,255,255,.95)',5);g=old;return c}
function nevica(){var c=mk(560,560),old=g;g=c.getContext('2d');g.translate(280,280);var R=L.rng(3);g.beginPath();for(var i=0;i<=22;i++){var a=i/22*TAU,r=112+Math.sin(i*1.9)*16+(i%2)*9;g.lineTo(Math.cos(a)*r,Math.sin(a)*r*.94)}g.closePath();g.fillStyle='#fdfeff';g.fill();riga(IN,5);g.save();g.clip();ell(34,44,120,104);g.fillStyle='rgba(150,205,245,.45)';g.beginPath();g.arc(0,0,170,0,TAU);g.arc(-22,-26,122,0,TAU,true);g.fill();g.restore();[[-150,60,30],[138,-74,26],[120,104,22],[-110,-116,20]].forEach(function(q){ell(q[0],q[1],q[2],q[2]*.8);g.fillStyle='#fdfeff';g.fill();riga(IN,4)});g=old;return c}
function pinguino(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.rotate(Math.sin(t*5)*.09);var al=Math.sin(t*14)*.25;ell(0,58,46,13);g.fillStyle='rgba(60,14,90,.25)';g.fill();[-1,1].forEach(function(d){ell(d*20,54,20,10);g.fillStyle='#ff9d2e';g.fill();riga(IN,5);g.save();g.translate(d*40,-6);g.rotate(d*(-.45-al));ell(0,22,11,32);g.fillStyle='#2b2f5e';g.fill();riga(IN,5);g.restore()});ell(0,0,46,58);g.fillStyle='#343a72';g.fill();riga(IN,6);ell(0,12,32,42);g.fillStyle='#fffdf5';g.fill();ell(-13,-24,14,16);g.fill();ell(13,-24,14,16);g.fill();[-1,1].forEach(function(d){ell(d*12,-24,5,6);g.fillStyle=IN;g.fill()});poly([[-10,-14],[10,-14],[0,2]]);g.fillStyle='#ff9d2e';g.fill();riga(IN,4);
  // sciarpetta
  rr(-40,2,80,15,7);g.fillStyle=RO;g.fill();riga(IN,4.5);rr(16,8,16,34,6);g.fillStyle=RO;g.fill();riga(IN,4.5);g.restore()}
function gelo(t){return clamp(.16*seg(t,T.r3,T.gorilla+.8)+.20*seg(t,T.r4,T.dorce+1)+.20*seg(t,T.r5,T.undici+.6)+.22*seg(t,T.r6,T.brave+.8)+.22*seg(t,T.r7,T.rifanno+.6),0,1)}
function piattoPasta(x,y,h,r,t){obj(x,y,h,r,function(om){if(om){ell(0,0,226,226);g.fill();return}g.drawImage(HOT,-280,-280);var f=gelo(t);if(f>0){g.save();g.beginPath();g.arc(0,0,300,0,TAU);g.arc(0,0,Math.max(.1,300*(1-Math.pow(f,.7))),0,TAU,true);g.clip();g.globalAlpha=Math.min(1,.25+f*1.2);g.drawImage(ICE,-280,-280);g.restore()}var n=E.back(seg(t,T.r7+.2,T.r7+.9));if(n>0){g.save();g.scale(n,n);g.drawImage(NEV,-280,-280);g.restore()}
  var p=E.back(seg(t,T.squadra+.32,T.squadra+.62));if(p>0){var j=t>T.toc?Math.abs(Math.sin((t-T.toc)*9))*60*Math.exp(-(t-T.toc)*2.4):0;pinguino(-20,-16-j,1.35*p,t)}});
  // vapore, poi fiocchi
  var v=(1-seg(t,T.r2,T.r3+.8));if(v>0&&t>T.fredda){g.save();g.globalAlpha=.75*v;for(var i=0;i<4;i++){var z=((t*.55+i/4)%1),sx=x-90+i*62;g.beginPath();for(var k=0;k<=12;k++){var yy=y-20-z*190-k*11,xx=sx+Math.sin(k*.7+t*4+i*2)*14;k?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.globalAlpha=.75*v*Math.sin(z*Math.PI);riga('#fff',13)}g.restore()}
  var nf=seg(t,T.r5,T.r7);if(nf>0){var R=L.rng(9);for(i=0;i<26;i++){var q=R(),w=R(),e=((t*(.32+.2*w)+q)%1),fx=x-230+R()*460+Math.sin(t*2+i)*16,fy=y-250+e*430;if(i/26>nf)continue;g.globalAlpha=Math.sin(e*Math.PI);ell(fx,fy,6+w*5,6+w*5);g.fillStyle='#fff';g.fill();riga('rgba(36,60,130,.65)',2.5)}g.globalAlpha=1}}
function radio(t,h){var pa=[['r1'],['r2'],['r3'],['r4'],['r5'],['r6'],['r7'],['att']].some(function(k){return t>=T[k[0]]-.05&&t<T[k[0]]+DU[k[0]]}),vb=pa?Math.sin(t*88)*2.4:0;
  obj(248+vb,1452,h,-.10+(pa?Math.sin(t*61)*.006:0),function(om){if(om){rr(-205,-128,410,256,30);g.fill();return}
    // antenna
    g.beginPath();g.moveTo(150,-120);g.lineTo(204,-214);riga(IN,15);g.beginPath();g.moveTo(150,-120);g.lineTo(204,-214);riga('#e9edf5',7);ell(205,-216,10,10);g.fillStyle='#e9edf5';g.fill();riga(IN,4);
    rr(-205,-128,410,256,30);g.fillStyle='#1f9a93';g.fill();riga(IN,8);g.save();g.clip();g.fillStyle='#17807f';g.fillRect(-205,86,410,60);g.beginPath();g.rect(120,-130,90,260);ombra(.45);g.restore();rr(-187,-110,374,186,20);g.fillStyle='#fff3dd';g.fill();riga(IN,5);
    // altoparlante
    var b=pa?1+.05*Math.abs(Math.sin(t*37)):1;g.save();g.translate(-98,-17);g.scale(b,b);ell(0,0,78,78);g.fillStyle='#3b2a5c';g.fill();riga(IN,5);g.fillStyle='#fff3dd';for(var i=-4;i<=4;i++)for(var j=-4;j<=4;j++)if(i*i+j*j<17){ell(i*15,j*15,4.6,4.6);g.fill()}g.restore();
    // scala parlante
    rr(6,-92,166,74,8);g.fillStyle='#ffe9a8';g.fill();riga(IN,4.5);g.beginPath();for(i=0;i<13;i++){g.moveTo(18+i*12,-80);g.lineTo(18+i*12,-80+(i%3?10:20))}riga(IN,3);g.font='700 19px Osw';g.textAlign='center';g.fillStyle='#d2293f';g.fillText('MONTESACRO',89,-32);var n=.5+.4*Math.sin([T.r1,T.r3,T.r5,T.att].reduce(function(s,q){return s+seg(t,q-.32,q+.1)*2.2},0)+.3);if(t<.1)n=.2;g.beginPath();g.moveTo(16+n*146,-90);g.lineTo(16+n*146,-20);riga(RO,6);
    [[46,26],[132,26]].forEach(function(q,k){ell(q[0],q[1],30,30);g.fillStyle='#e9edf5';g.fill();riga(IN,5);g.save();g.translate(q[0],q[1]);g.rotate(k?n*5:.6);g.beginPath();g.moveTo(0,-8);g.lineTo(0,-24);riga(IN,5);g.restore()});ell(-170,106,8,8);g.fillStyle=pa?'#ff3b4e':'#7a2a3a';g.fill();riga(IN,3.5)});
  if(pa){for(var i=0;i<3;i++){var z=((t*1.9+i/3)%1);g.save();g.globalAlpha=1-z;g.translate(160,1428);g.beginPath();g.arc(0,0,96+z*120,-2.5,-.75);riga(IN,15);g.beginPath();g.arc(0,0,96+z*120,-2.5,-.75);riga('#ffcf3f',8);g.restore()}}}
function bicchiere(x,y,h,r){obj(x,y,h,0,function(om){if(om){ell(0,0,r,r);g.fill();return}ell(0,0,r,r);g.fillStyle='rgba(255,255,255,.86)';g.fill();riga(IN,6);ell(0,0,r*.80,r*.80);g.fillStyle='#8f1436';g.fill();riga(IN,4);ell(-r*.24,-r*.28,r*.26,r*.15,-.6);g.fillStyle='rgba(255,255,255,.42)';g.fill();g.beginPath();g.arc(0,0,r*.90,3.6,4.9);riga('#fff',5)})}
function posata(x,y,h,a,ty){obj(x,y,h,a,function(om){var c=om?null:'#e9edf5';if(!om)g.fillStyle=c;if(ty==='f'){g.beginPath();g.roundRect(-9,-40,18,230,9);g.fill();if(!om)riga(IN,5);g.beginPath();g.moveTo(-26,-160);g.lineTo(-26,-86);g.quadraticCurveTo(-24,-40,0,-36);g.quadraticCurveTo(24,-40,26,-86);g.lineTo(26,-160);g.lineTo(17,-160);g.lineTo(15,-92);g.lineTo(6,-92);g.lineTo(5,-160);g.lineTo(-5,-160);g.lineTo(-6,-92);g.lineTo(-15,-92);g.lineTo(-17,-160);g.closePath();g.fill();if(!om)riga(IN,5)}else{g.beginPath();g.roundRect(-10,20,20,170,10);g.fill();if(!om)riga(IN,5);g.beginPath();g.moveTo(-12,24);g.lineTo(-12,-150);g.quadraticCurveTo(22,-120,14,24);g.closePath();g.fill();if(!om)riga(IN,5)}})}
function pane(x,y,h){obj(x,y,h,.2,function(om){if(om){ell(0,0,130,104);g.fill();return}ell(0,0,136,110);g.fillStyle='#b9763a';g.fill();riga(IN,7);g.beginPath();for(var i=0;i<14;i++){var a=i/14*TAU;g.moveTo(Math.cos(a)*112,Math.sin(a)*88);g.lineTo(Math.cos(a+.25)*134,Math.sin(a+.25)*108)}riga('rgba(36,13,70,.6)',4);[[-40,-22,.3],[34,-16,-.4],[-6,34,.9]].forEach(function(q){g.save();g.translate(q[0],q[1]);g.rotate(q[2]);rr(-56,-32,112,64,30);g.fillStyle='#f0b661';g.fill();riga(IN,5);rr(-42,-21,84,42,20);g.fillStyle='#fff0cf';g.fill();g.restore()})})}
function bottiglia(x,y,h){obj(x,y,h,0,function(om){if(om){ell(0,0,78,78);g.fill();return}ell(0,0,80,80);g.fillStyle='#2c6b45';g.fill();riga(IN,7);ell(-18,-20,40,34,-.6);g.fillStyle='rgba(255,255,255,.18)';g.fill();ell(0,0,32,32);g.fillStyle='#d9a066';g.fill();riga(IN,6);ell(0,0,15,15);riga('rgba(120,60,20,.7)',3)})}
function maritozzo(x,y,h,r){obj(x,y,h,r,function(om){if(om){ell(0,0,132,132);g.fill();return}ell(0,0,136,136);g.fillStyle='#fffaf0';g.fill();riga(IN,6);ell(0,0,118,118);riga('#e2495b',5);ell(0,2,106,68,-.25);g.fillStyle='#d98336';g.fill();riga(IN,6);ell(-14,-20,70,26,-.3);g.fillStyle='rgba(255,226,160,.6)';g.fill();g.save();g.rotate(-.25);g.beginPath();g.moveTo(-104,6);g.bezierCurveTo(-60,-34,60,-34,104,2);g.bezierCurveTo(70,34,-66,40,-104,6);g.closePath();g.fillStyle='#fffdf5';g.fill();riga(IN,5);g.beginPath();g.moveTo(-70,6);g.quadraticCurveTo(0,-10,74,4);riga('rgba(200,160,190,.8)',4);g.restore()})}
function braccio(im,x,y,u,r,op){var s=u/360,i=IM[im];g.save();g.globalAlpha=op===undefined?1:op;g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.save();g.shadowColor='rgba(36,8,60,.45)';g.shadowBlur=20;g.shadowOffsetX=14;g.shadowOffsetY=18;g.drawImage(i,-367,-547);g.restore();var H=i.naturalHeight,P=im==='nonna'?Math.round(.99*360):300;for(var k=1;k<5;k++)g.drawImage(i,0,H-P,655,P,-367,-547+H-3+(k-1)*(P-1),655,P);g.restore()}
function penna(x,y,u,r){ // la mano del nonno che scrive: (x,y) = punta della penna
  var a=.98*u,dx=-.40*u,c=Math.cos(r),s=Math.sin(r),px=x-(dx*c+a*s),py=y-(dx*s-a*c);g.save();g.translate(px,py);g.rotate(r);g.save();g.translate(-.33*u,-.28*u);g.rotate(-.10);var l=.70*u;rr(-.055*u,-l+.16*u,.11*u,l,.03*u);g.fillStyle='#ffcf3f';g.fill();riga(IN,5);poly([[-.055*u,-l+.17*u],[.055*u,-l+.17*u],[0,-l]]);g.fillStyle='#fff3dd';g.fill();riga(IN,4);ell(0,-l+3,3.5,3.5);g.fillStyle='#24309c';g.fill();g.restore();g.restore();braccio('nonno',px,py,u,r)}
function zampa(t){var a=T.r5+.55,b=T.r5+1.05,c=T.r5+1.55;if(t<a||t>c+.05)return null;var x=t<b?lerp(1400,900,E.back(seg(t,a,b))):lerp(900,1510,E.i(seg(t,b,c))),y=1022+Math.sin(t*20)*4;g.save();g.translate(x,y);g.rotate(-.10);function f(){g.beginPath();g.moveTo(620,-64);g.lineTo(40,-58);g.bezierCurveTo(-30,-66,-66,-34,-66,0);g.bezierCurveTo(-66,34,-30,66,40,60);g.lineTo(620,70);g.closePath()}g.save();g.shadowColor='rgba(36,8,60,.45)';g.shadowBlur=18;g.shadowOffsetY=16;f();g.fillStyle='#f59a48';g.fill();g.restore();g.save();f();g.clip();g.fillStyle='#d96a26';[150,250,350,450].forEach(function(q){g.beginPath();g.ellipse(q,-46,15,46,.2,0,TAU);g.fill()});g.fillStyle='#fff3e0';ell(-26,0,62,74);g.fill();g.restore();f();riga(IN,7);g.beginPath();[-24,0,24].forEach(function(q){g.moveTo(-62,q);g.lineTo(-24,q*1.1)});riga(IN,5);g.restore();return x}
/* ================= inquadratura ================= */
var W0=function(k,i){return T[k]+PA[k][i][1]};
// [tempo, x, y del punto guardato, altezza sullo schermo, ingrandimento]
var KA=[[0,540,960,960,1.0],[T.r1-.44,540,960,960,1.0],[T.r1+.04,543,RY(0),580,1.27],[T.r2-.05,543,RY(0)+14,590,1.27],[T.r2+.3,543,RY(1),600,1.27],[T.r2+3.0,543,RY(3),640,1.27],[T.quattro+.35,540,RY(2),590,1.14],[T.r3-.10,540,RY(2),590,1.14],[T.r3+.40,543,RY(4),640,1.28],[T.gorilla-.1,543,RY(4),640,1.28],[T.gorilla+.2,548,RY(5),670,1.15],[T.r4-.08,545,RY(5),650,1.15],[T.r4+.25,543,RY(5),640,1.28],[T.dorce,543,RY(5),640,1.28],[T.dorce+.45,555,RY(8),760,1.08],[T.r5+.35,555,RY(8),760,1.08],[T.r5+1.0,545,RY(7),700,1.18],[T.undici,543,RY(6),650,1.26],[T.r6-.05,543,RY(6),650,1.26],[T.r6+.45,543,RY(7),640,1.28],[T.brave+.1,543,RY(7),640,1.28],[T.r7-.1,543,RY(8),660,1.24],[T.r7+.35,543,RY(9),660,1.24],[T.r7+3.7,543,RY(11),680,1.24],[T.rifanno+.45,540,960,960,1.0],[T.magna-.02,540,960,960,1.0],[T.magna+.42,790,1420,1010,1.56],[T.att-.10,795,1420,1010,1.62],[T.att+.16,262,1430,960,1.95],[DUR,262,1420,960,2.12]];
function cam(t){var i=0;while(i<KA.length-2&&t>KA[i+1][0])i++;var a=KA[i],b=KA[i+1],p=seg(t,a[0],b[0]);p=p*p*(3-2*p);return[1,2,3,4].map(function(k){return lerp(a[k],b[k],p)})}

/* ================= fumetti ================= */
var URLI=[
 urlo([['ZITTI',226,-34,RO],['TUTTI!',226,176,RO]],540,700,405,238,-.2,T.parla+.02,RO,-.05),
 urlo([['PARLA',120,-66],['MONTESACRO!',190,100,GI]],540,690,440,205,T.parla+.04,T.fredda-.02,IN,.03),
 urlo([['MA SE FREDDA',112,-30],['’A PASTA!',150,102,RO]],430,1040,330,165,T.fredda,T.r1-.30,IN,-.03,0,[190,400,250]),
 urlo([['DAJE!',240,84,GI]],540,1040,300,150,T.daje-.02,T.r2-.02,IN,-.06),
 urlo([['4 VITTORIE',150,-26,GI],['FORI CASA!',118,100]],540,1000,380,180,T.quattro-.02,T.r3-.02,IN,.03),
 urlo([['ER GORILLA?',138,-24,RO],['E ’NDO STA?',112,96]],470,1090,360,170,T.gorilla-.02,T.r4+.02,IN,-.03,0,[210,440,240]),
 urlo([['’A SBOFARDA?',112,-22,RO],['E CH’È, ’N DORCE?',88,74]],338,800,300,140,T.dorce-.02,T.r5+.02,IN,-.03,0,[120,360,200]),
 urlo([['11 GOL!',215,76,RO]],540,1010,350,150,T.undici-.02,T.r6,IN,-.05),
 urlo([['BRAVE,',130,-26],['’E REGAZZE!',142,96,RO]],470,960,350,165,T.brave-.02,T.r7+.02,IN,.03,0,[200,430,230]),
 urlo([['’A PROSSIMA',122,-26],['SE RIFANNO!',132,92,GI]],540,1360,370,165,T.rifanno,T.squadra-.02,IN,-.03),
 urlo([['ALLORA, SE MAGNA?',128,44,RO]],540,400,420,115,T.magna-.02,T.att-.12,IN,-.03),
 urlo([['TOC!',190,66,GI]],250,690,185,115,T.toc+.01,T.att-.06,IN,-.12),
 urlo([['ATTENZIONE!',150,52,GI]],540,560,400,120,T.att+.02,DUR+1,IN,-.04)];
function domanda(t){var p=E.back(seg(t,T.squadra+.45,T.squadra+.72))*(1-E.i(seg(t,T.magna-.12,T.magna+.05)));if(p<=0)return;g.save();g.translate(540,1262);g.rotate(-.02);g.scale(p,p);rr(-440,-74,880,142,40);g.save();g.shadowColor='rgba(36,8,60,.4)';g.shadowBlur=22;g.shadowOffsetY=12;g.fillStyle=IN;g.fill();g.restore();g.textAlign='center';g.font='92px Ban';g.letterSpacing='2px';g.fillStyle='#ffcf3f';g.fillText('E ’A SQUADRA TUA?',0,8);g.font='800 34px Bri';g.letterSpacing='-.5px';g.fillStyle='#fffdf5';g.fillText('scrivi il risultato nei commenti',0,50);g.letterSpacing='0px';g.restore()}
function undiciPalle(t){var u=t-T.undici;if(u<-.05||u>1.35)return;for(var i=0;i<11;i++){var a=i/11*TAU+.3,p=E.back(seg(u,.02+i*.035,.22+i*.035))*(1-E.i(seg(u,1.0,1.3))),r=360+(i%3)*46;if(p<=0)continue;palla(540+Math.cos(a)*r*1.10,1030+Math.sin(a)*r*.62,46*p,t*3+i,i,t,1,1)}}
function botto(x,y,p,r0,r1,c){if(p<=0||p>=1)return;g.save();g.translate(x,y);g.beginPath();for(var i=0;i<44;i++){var a=i/44*TAU,r=lerp(r0,r1,p)*(i%2?1:.60);g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.globalAlpha=1-p*p;g.fillStyle=c;g.fill();riga(IN,7);g.restore()}

/* ================= tutto insieme ================= */
var pronto=false,GR,cap=L.didascalie(document.getElementById('cap'),PAROLE.map(function(w){return[w[0],w[1],w[2]]}),{max:17}),cE=document.getElementById('cap'),br=document.getElementById('brand'),inv=document.getElementById('invito');
function mondo(t){var d=function(i){return salto(t,i)};g.drawImage(FON,-OX,-OX);
  bottiglia(1002,120,d(2));pane(72,96,d(4));bicchiere(1010,1216,d(3),70);posata(486,1500,d(1),-.10,'f');posata(1008,1520,d(5),.09,'c');
  g.save();g.translate(540,702);g.rotate(-.010+Math.sin(Math.min(1,seg(t,0,.4))*Math.PI)*.012);g.translate(-540,-702);g.drawImage(PAP,PX-80,PY-60);righe(t);g.restore();
  radio(t,d(2));
  // la pasta: arriva sul foglio, il nonno la tira via
  var a=T.fredda-.26,b=T.fredda+.03,x,y,r=0,c=T.r1-.52,e=T.r1-.18;if(t>a){if(t<b){var p=E.o(seg(t,a,b));x=lerp(1520,560,p);y=lerp(1040,720,p);r=(1-p)*.5;piattoPasta(x,y,(1-p)*1.1,r,t)}else{var q=E.b?E.o(seg(t,c,e)):E.o(seg(t,c,e)),ds=t>T.toc?Math.exp(-(t-T.toc)*9)*Math.sin((t-T.toc)*70)*7:0;x=lerp(560,748,q)+ds;y=lerp(720,1462,q);piattoPasta(x,y,0,q*.35,t)}
    if(t<T.fredda+.62){var h=E.i(seg(t,T.fredda+.16,T.fredda+.60));braccio('nonna',lerp(x+250,1700,h),lerp(y+40,1100,h),300,-1.32)}
    if(t>c-.24&&t<e+.30){var k=E.o(seg(t,c-.24,c)),kv=E.i(seg(t,e+.02,e+.28));braccio('nonno',x-40,lerp(2300,y+236,k)+kv*1100,270,.02)}}
  // maritozzo e zampata
  var ma=T.dorce+PA.dorce[2][1]-.16,mb=ma+.26,zx=zampa.x;if(t>ma&&t<T.r5+1.6){var pp=E.o(seg(t,ma,mb)),mx=lerp(1500,790,pp),my=lerp(1180,1030,pp);if(t>T.r5+1.05)mx=lerp(790,1400,E.i(seg(t,T.r5+1.05,T.r5+1.55)));maritozzo(mx,my,(1-pp)*1.0,(1-pp)*.6);if(t<mb+.55){var hh=E.i(seg(t,mb+.10,mb+.50));braccio('nonna',lerp(mx+170,1700,hh),lerp(my+30,1320,hh),290,-1.30)}}
  zampa(t);
  // il nonno scrive
  scrive(t);
  // la nonna indica il Gorilla
  var ga=T.gorilla-.14,gb=T.r4-.02;if(t>ga&&t<gb+.3){var gh=E.back(seg(t,ga,ga+.28))*(1-E.i(seg(t,gb,gb+.26)));braccio('nonna',lerp(1750,800,gh),lerp(1150,RY(4)+92+Math.sin(t*16)*9,gh),250,-1.12+Math.sin(t*16)*.05)}
  // forchetta sul ghiaccio
  var fa=T.toc-.46;if(t>fa){var fh=E.o(seg(t,fa,T.toc-.20)),giu=t<T.toc-.10?0:t<T.toc?seg(t,T.toc-.10,T.toc):1-.40*E.o(seg(t,T.toc,T.toc+.10)),fx=lerp(1600,984,fh)+(1-giu)*46,fy=lerp(900,1262,fh)-(1-giu)*92,vib=t>T.toc?Math.sin((t-T.toc)*95)*.12*Math.exp(-(t-T.toc)*7):0;
    g.save();g.translate(fx,fy);g.rotate(.72+vib);g.scale(1.2,1.2);g.rotate(Math.PI);posata(0,0,0,0,'f');g.restore();braccio('nonna',fx+128,fy-128,240,-2.08+vib*.3);botto(858,1410,seg(t,T.toc,T.toc+.22),24,104,'#fffdf5')}
}
function scrive(t){var R0=T.righe,i=-1;for(var k=0;k<13;k++)if(t>=R0[k][0]-.42)i=k;if(i<0)return;var a=R0[i][0],d=R0[i][1],u=seg(t,a,a+d),x=lerp(XT-8,XC+10,u),y=RY(i)-14+Math.sin(t*46)*8*(u>0&&u<1?1:0),fine=a+d+.10,via=0,pre=i&&t<a?i-1:null;
  // da una riga all'altra
  if(t<a){var p=seg(t,Math.max(a-.42,i?R0[i-1][0]+R0[i-1][1]:0),a);p=p*p*(3-2*p);if(i&&a-(R0[i-1][0]+R0[i-1][1])<.9){x=lerp(XC+10,XT-8,p);y=lerp(RY(i-1)-14,RY(i)-14,p)-Math.sin(p*Math.PI)*26}else via=1-E.o(seg(t,i?a-.40:a-.02,i?a:a+.16))}
  var pr=i<12?R0[i+1][0]-.42:99;if(t>fine)via=pr-fine>.5||i===12?E.i(seg(t,fine+.05,fine+.42)):0;
  if(via>=1)return;penna(x+via*260,y+via*1500,232,-.50+via*.2)}
function paint(t){if(!pronto)return;t=clamp(t,0,DUR-.001);G0.setTransform(1,0,0,1,0,0);G0.globalAlpha=1;g=G0;var K=cam(t),Q=function(t0,a,f,v){return t<t0||t>t0+.9?0:Math.exp(-(t-t0)*(v||8))*Math.sin((t-t0+.012)*(f||62))*a};
  var sy=Q(-.03,46,58,7)+Q(T.daje+.03,14)+Q(T.righe[4][0]+T.righe[4][1]+.2,16)+Q(T.undici+.03,14)+Q(T.toc,24),sx=Q(-.03,26,75,7)+Q(T.toc,12,80),z=K[3]*(1+.09*Math.exp(-(t+.03)*6)*(t<1?1:0));
  g.save();g.translate(540+sx,K[2]+sy);g.scale(z,z);g.translate(-K[0],-K[1]);mondo(t);
  // il pugno che fa tremare il tavolo
  if(t<T.fredda-.3){var via=E.i(seg(t,T.parla-.10,T.parla+.34)),bz=Math.abs(Math.sin(Math.min(1,seg(t,T.parla-.55,T.parla-.2))*Math.PI))*0;botto(560,1240,seg(t,-.10,.22),230,820,'#ffcf3f');braccio('nonno',560,1290+via*1500,430*(1+.10*Math.exp(-(t+.02)*16)),-.05)}
  g.restore();
  var sc=seg(t,T.r2+.2,T.r2+.8)*(1-seg(t,T.rifanno+.05,T.rifanno+.4));if(sc>0){var sf=g.createLinearGradient(0,150,0,300);sf.addColorStop(0,'rgba(36,13,70,.96)');sf.addColorStop(.62,'rgba(36,13,70,.90)');sf.addColorStop(1,'rgba(36,13,70,0)');g.save();g.globalAlpha=sc;g.fillStyle=sf;g.fillRect(0,0,1080,300);g.restore()}
  undiciPalle(t);URLI.forEach(function(f){f(t)});domanda(t);
  var v=g.createRadialGradient(540,900,760,540,960,1300);v.addColorStop(0,'rgba(60,8,60,0)');v.addColorStop(1,'rgba(60,8,60,.36)');g.fillStyle=v;g.fillRect(0,0,1080,1920);g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.10;g.drawImage(GR,0,0,1080,1920);g.restore();
  var i0=T.quattro+.25,i1=T.r3+1.3,o=E.o(seg(t,i0,i0+.25))*(1-seg(t,i1,i1+.15)),nas=t>T.magna+.1||t<.22,do_=t>T.squadra+.40&&t<T.magna;inv.style.opacity=o;inv.style.transform='translateX(-50%) translateY('+(1-o)*-60+'px) rotate(-1deg)';br.style.opacity=nas?0:1-o;cE.style.opacity=do_?0:1;cE.style.top=(t<T.parla||t>T.rifanno-.05&&t<T.squadra?1500:t>T.magna?1650:1300)+'px';cap(t)}
window.PAINT=paint;
var s={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s.t)}});tl.to(s,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function avvia(){for(var k in IM)if(!IM[k].complete||!IM[k].naturalWidth)return setTimeout(avvia,30);FON=tovaglia();PAP=foglioCarta();HOT=cuociPasta();ICE=gelaPasta();NEV=nevica();GR=new Image();GR.onload=function(){pronto=true;paint(s.t)};GR.src='assets/grana.png'}
Promise.all(['40px Ban','40px Cav','700 40px Osw','800 40px Bri'].map(function(f){return document.fonts.load(f,'Aè1?’')})).then(avvia,avvia);
})();
