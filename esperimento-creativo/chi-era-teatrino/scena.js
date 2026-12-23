(function(){
var L=LAB,E=L.E,key=L.key,seg=L.seg,clamp=L.clamp,lerp=L.lerp,DUR=39.6,TAU=Math.PI*2;
var cv=document.getElementById('c'),G=cv.getContext('2d'),g=G;G.imageSmoothingQuality='high';
function mk(w,h){var c=document.createElement('canvas');c.width=Math.round(w);c.height=Math.round(h);return c}
var A=function(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().indexOf(w)===0&&n--===0)return PAROLE[i][1];throw new Error('ancora '+w)};
var BEAT=[.27,.78,1.29,1.78,2.29,2.78,3.29,3.78,4.29,4.8,5.31,5.8,6.29,6.77,7.28,7.79,8.28,8.79,9.3,9.79,10.3,10.79,11.3,11.79,12.3,12.79,13.3,13.79,14.3,14.78,15.29,15.78,16.29,16.78,17.29,17.78,18.29,18.8,19.29,19.8,20.29,20.8,21.29,21.8,22.28,22.79,23.28,23.79,24.28,24.79,25.28,25.79,26.28,26.79,27.28,27.79,28.27,28.79,29.27,29.81,30.29,30.81,31.29,31.8,32.29,32.8,33.29,33.8,34.29,34.8,35.29,35.77,36.29,36.8,37.28,37.79,38.28,38.77,39.28,39.79];
function batt(t){var b=0;for(var i=0;i<BEAT.length;i++)if(BEAT[i]<=t)b=t-BEAT[i];return Math.exp(-b*7)}
function bi(t){for(var i=0;i<BEAT.length;i++)if(BEAT[i]>t)return i;return BEAT.length}
var INK='#2a1a2c',CR='#fbf1da',RO='#d42a1e',VE='#2f6b3a',GI='#f3b73b',ROSA='#f0a190';
var IMG={},SP={},MINI={},pronto=false;
function carica(){var ok=true;document.querySelectorAll('#imgs img').forEach(function(i){var n=i.getAttribute('src').split('/').pop().replace(/\.\w+$/,'');IMG[n]=i;if(!i.complete||!i.naturalWidth)ok=false});return ok}
var PN=['papavero','edera','cardo','malva','rosa','celidonia','capelvenere','violacciocca','vilucchio','parietaria','rovo','clematide','verbasco','cimbalaria','cimbalaria2'];
function ombra(im,w,h,b,dx,dy,a){var m=60,c=mk(w+2*m,h+2*m),x=c.getContext('2d');x.imageSmoothingQuality='high';x.shadowColor='rgba(30,12,30,'+(a||.42)+')';x.shadowBlur=b;x.shadowOffsetX=dx;x.shadowOffsetY=dy;x.drawImage(im,m,m,w,h);c.m=m;c.w0=w;c.h0=h;return c}
function prepara(){PN.forEach(function(n){var i=IMG[n];SP[n]=ombra(i,i.naturalWidth,i.naturalHeight,16,10,16);var k=190/Math.max(i.naturalWidth,i.naturalHeight),c=mk(i.naturalWidth*k,i.naturalHeight*k),x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(i,0,0,c.width,c.height);MINI[n]=c});
  SP.facciata=ombra(IMG.facciata,3080,1854,40,0,26,.5);SP.papa=ombra(IMG.papa,IMG.papa.naturalWidth,IMG.papa.naturalHeight,26,16,20);
  SP.medico=ombra(medicoC(),700,1160,20,12,16);SP.ladro=[0,1,2].map(function(i){return ombra(ladroC(i),420,640,18,10,14)});SP.casa=[0,1,2,3,4].map(function(i){return ombra(casaC(i),300,380,12,7,8)});
  CARTA=carta();foglio0=null;pronto=true}

/* ---------- pianta con la base in basso ---------- */
function pianta(n,x,y,h,o){o=o||{};var s=SP[n],k=h/s.h0*(o.g===undefined?1:o.g);if(k<=0.002)return;g.save();g.translate(x,y);g.rotate((o.r||0));g.transform(1,0,o.k||0,1,0,0);g.scale(o.m?-k:k,k*(o.sy||1));g.drawImage(s,-s.w0/2-s.m,-s.h0-s.m+14);g.restore()}
var osc=function(t,i,k){return Math.sin(TAU*((k||9)*t/DUR+i*.37))};   // periodi interi: il giro si chiude

/* ---------- carta di fondo ---------- */
var CARTA;function carta(){var c=mk(1080,1920),x=c.getContext('2d'),R=L.rng(4);x.fillStyle='#fff';x.fillRect(0,0,1080,1920);for(var i=0;i<9000;i++){x.strokeStyle='rgba('+(R()<.5?'60,30,50':'255,255,255')+','+(R()*.10)+')';x.lineWidth=.8+R();var a=R()*TAU,l=5+R()*22,X=R()*1080,Y=R()*1920;x.beginPath();x.moveTo(X,Y);x.quadraticCurveTo(X+Math.cos(a)*l,Y+Math.sin(a)*l,X+Math.cos(a+.5)*l*1.6,Y+Math.sin(a+.5)*l*1.6);x.stroke()}
  for(i=0;i<5200;i++){x.fillStyle='rgba(50,25,45,'+R()*.09+')';x.fillRect(R()*1080,R()*1920,1+R()*2,1+R()*2)}return c}
function grana(a){g.save();g.globalCompositeOperation='multiply';g.globalAlpha=a||.8;g.drawImage(CARTA,0,0);g.restore();var v=g.createRadialGradient(540,900,620,540,960,1250);v.addColorStop(0,'rgba(42,18,44,0)');v.addColorStop(1,'rgba(42,18,44,.42)');g.fillStyle=v;g.fillRect(0,0,1080,1920)}
function raggi(c1,c2,cx,cy,rot,n){g.fillStyle=c1;g.fillRect(0,0,1080,1920);g.fillStyle=c2;n=n||16;for(var i=0;i<n;i++){var a=rot+i*TAU/n;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+Math.cos(a)*2400,cy+Math.sin(a)*2400);g.lineTo(cx+Math.cos(a+Math.PI/n)*2400,cy+Math.sin(a+Math.PI/n)*2400);g.fill()}}
function bordoCarta(c,path,fill,b){c.lineJoin='round';c.strokeStyle='#fbf3e2';c.lineWidth=b||15;c.stroke(path);c.fillStyle=fill;c.fill(path)}
function P(d){return new Path2D(d)}

/* ---------- burattini ---------- */
function medicoC(){var c=mk(700,1160),x=c.getContext('2d');
  // bacchetta
  x.fillStyle='#b98a55';x.fillRect(338,900,26,260);x.fillStyle='#8d6538';x.fillRect(356,900,8,260);
  var mant=P('M250 330 C150 370 112 520 96 700 C84 830 74 930 60 1010 L640 1010 C624 900 610 800 588 690 C560 520 540 380 450 330 Z'),
      capelli=P('M236 150 C190 220 196 330 232 392 C270 420 300 380 306 330 L440 330 C452 390 486 408 514 380 C534 320 520 210 476 150 Z'),
      viso=P('M286 150 C276 220 284 262 300 292 C318 330 352 352 380 350 C412 346 434 318 440 282 L470 262 C480 254 476 244 466 238 L446 214 C446 190 444 168 440 150 Z'),
      cappello=P('M150 172 C250 128 300 132 350 130 C420 130 500 134 580 178 C560 200 470 190 360 188 C250 188 180 204 150 172 Z M262 146 C258 80 270 36 300 26 C350 14 410 18 438 34 C462 54 462 100 460 146 C400 156 320 156 262 146 Z'),
      collo=P('M262 322 C300 350 420 352 462 322 L520 402 C470 432 400 424 364 404 C330 426 250 432 206 402 Z');
  [mant,capelli,viso,cappello,collo].forEach(function(p){x.lineJoin='round';x.strokeStyle='#fbf3e2';x.lineWidth=26;x.stroke(p)});
  x.fillStyle='#2f3a5c';x.fill(mant);x.save();x.clip(mant);x.fillStyle='#3f4f7d';x.beginPath();x.moveTo(300,360);x.quadraticCurveTo(210,650,190,1010);x.lineTo(60,1010);x.lineTo(80,500);x.fill();x.strokeStyle='#1f2740';x.lineWidth=7;[[330,410,300,1010],[420,410,470,1010],[500,470,560,1010]].forEach(function(l){x.beginPath();x.moveTo(l[0],l[1]);x.quadraticCurveTo((l[0]+l[2])/2+20,700,l[2],l[3]);x.stroke()});x.fillStyle=GI;for(var i=0;i<6;i++){x.beginPath();x.arc(366,470+i*78,11,0,TAU);x.fill()}
  x.fillStyle=RO;x.beginPath();x.moveTo(60,975);x.lineTo(660,975);x.lineTo(660,1010);x.lineTo(50,1010);x.fill();x.restore();
  x.fillStyle='#4a2c1f';x.fill(capelli);x.strokeStyle='#6d4430';x.lineWidth=7;[[236,200,222,370],[262,200,262,390],[470,200,498,374]].forEach(function(l){x.beginPath();x.moveTo(l[0],l[1]);x.quadraticCurveTo(l[0]-14,(l[1]+l[3])/2,l[2],l[3]);x.stroke()});
  x.fillStyle='#efc39b';x.fill(viso);x.fillStyle='#e39d7c';x.beginPath();x.arc(410,276,20,0,TAU);x.fill();
  x.fillStyle=INK;x.beginPath();x.ellipse(404,226,8,12,0,0,TAU);x.fill();x.strokeStyle=INK;x.lineWidth=8;x.lineCap='round';x.beginPath();x.moveTo(384,198);x.quadraticCurveTo(404,186,424,198);x.stroke();
  x.fillStyle='#4a2c1f';x.beginPath();x.moveTo(398,300);x.quadraticCurveTo(424,276,456,292);x.quadraticCurveTo(436,304,428,306);x.quadraticCurveTo(414,308,398,300);x.fill();x.beginPath();x.moveTo(384,336);x.lineTo(410,338);x.lineTo(396,378);x.fill();
  x.fillStyle='#fffaf0';x.fill(collo);x.strokeStyle='#d8c8ad';x.lineWidth=5;x.beginPath();x.moveTo(364,350);x.lineTo(364,404);x.stroke();
  x.fillStyle='#231a33';x.fill(cappello);x.fillStyle=RO;x.beginPath();x.moveTo(262,112);x.quadraticCurveTo(360,128,461,112);x.lineTo(460,146);x.quadraticCurveTo(360,160,262,146);x.fill();x.fillStyle=GI;x.fillRect(338,114,44,36);x.fillStyle=RO;x.fillRect(350,124,20,16);
  return c}
function braccio(x0,y0,a,l){g.save();g.translate(x0,y0);g.rotate(a);var p=P('M-30 -46 C60 -60 '+(l*.7)+' -52 '+l+' -34 L'+l+' 30 C'+(l*.6)+' 50 40 64 -30 46 Z');g.shadowColor='rgba(30,12,30,.4)';g.shadowBlur=14;g.shadowOffsetX=8;g.shadowOffsetY=12;bordoCarta(g,p,'#3f4f7d',24);g.shadowColor='transparent';g.fillStyle='#fffaf0';g.fillRect(l-14,-38,24,72);var m=P('M'+(l+8)+' -28 C'+(l+60)+' -44 '+(l+92)+' -24 '+(l+88)+' 2 C'+(l+80)+' 30 '+(l+40)+' 34 '+(l+8)+' 26 Z');bordoCarta(g,m,'#efc39b',12);g.restore()}
function medico(x,y,s,rot,o){o=o||{};var k=SP.medico;g.save();g.translate(x,y);g.rotate(rot||0);g.scale(s*(o.flip?-1:1),s);g.drawImage(k,-350-k.m,-1160-k.m);
  var ba=o.ba||0;if(o.pianta){g.save();g.translate(110+Math.cos(ba)*262,-700+Math.sin(ba)*262);g.rotate(o.pr||.25);pianta(o.pianta,0,70,o.ph||430);g.restore()}
  if(o.br!==false)braccio(110,-700,ba,210);g.restore()}
function ladroC(i){var c=mk(420,640),x=c.getContext('2d'),col=['#5a2f4f','#33465e','#5d4a26'][i],cap=['#231a33','#4a1f2a','#1f3330'][i];x.fillStyle='#b98a55';x.fillRect(198,520,22,120);
  var b=P('M70 560 C60 420 100 330 150 300 L270 300 C330 330 362 420 352 560 Z'),t=P('M130 150 C120 250 150 320 210 322 C270 320 300 250 290 150 Z'),h=i===0?P('M60 168 C120 120 300 120 362 168 C330 184 100 184 60 168 Z M130 150 C120 60 190 30 220 34 C280 40 300 100 292 150 Z'):i===1?P('M112 190 C90 80 170 26 214 26 C300 30 330 120 306 190 C250 150 170 150 112 190 Z'):P('M100 170 L330 150 C320 110 300 60 240 50 C170 40 110 90 100 170 Z');
  [b,t,h].forEach(function(p){x.lineJoin='round';x.strokeStyle='#fbf3e2';x.lineWidth=24;x.stroke(p)});x.fillStyle=col;x.fill(b);x.fillStyle='#e8b48c';x.fill(t);x.fillStyle=INK;x.beginPath();x.moveTo(122,186);x.lineTo(298,186);x.lineTo(296,244);x.quadraticCurveTo(210,262,126,244);x.fill();
  [170,250].forEach(function(X){x.fillStyle='#fff';x.beginPath();x.ellipse(X,214,22,17,0,0,TAU);x.fill();x.fillStyle=INK;x.beginPath();x.arc(X+7,214,9,0,TAU);x.fill()});x.fillStyle=cap;x.fill(h);x.strokeStyle='#7a3b2e';x.lineWidth=7;x.beginPath();if(i===1)x.arc(212,300,16,Math.PI,TAU);else{x.moveTo(186,290);x.quadraticCurveTo(212,280,240,292)}x.stroke();x.fillStyle=RO;x.beginPath();x.moveTo(126,316);x.quadraticCurveTo(210,350,296,316);x.lineTo(276,372);x.lineTo(212,410);x.lineTo(150,372);x.fill();return c}
function casaC(i){var c=mk(300,380),x=c.getContext('2d'),W=['#f3b73b','#e8745a','#f6d9a6','#7fb0a6','#e59a3a'][i],T=['#a83a2a','#6b2f4b','#c0492f','#8f3b2b','#4e3350'][i],hh=[250,210,270,220,240][i],y=376;
  var m=P('M40 '+y+' L40 '+(y-hh)+' L260 '+(y-hh)+' L260 '+y+' Z'),t=P('M18 '+(y-hh+8)+' L150 '+(y-hh-84)+' L282 '+(y-hh+8)+' Z');[m,t].forEach(function(p){x.lineJoin='round';x.strokeStyle='#fbf3e2';x.lineWidth=16;x.stroke(p)});x.fillStyle=W;x.fill(m);x.fillStyle=T;x.fill(t);x.fillStyle=INK;
  x.fillRect(78,y-hh+44,44,54);x.fillRect(178,y-hh+44,44,54);x.fillStyle=GI;x.fillRect(84,y-hh+50,32,42);x.fillRect(184,y-hh+50,32,42);
  if(i%2===0){x.fillStyle=INK;x.fillRect(70,y-100,160,100);for(var k=0;k<6;k++){x.fillStyle=k%2?CR:RO;x.beginPath();x.moveTo(56+k*31.4,y-130);x.lineTo(56+(k+1)*31.4,y-130);x.lineTo(56+(k+1)*31.4,y-92);x.arc(56+(k+.5)*31.4,y-92,15.7,0,Math.PI);x.fill()}x.fillStyle='#b98a55';x.fillRect(76,y-34,148,34);x.fillStyle=['#e4572e','#f3b73b','#7aa03d'][i%3];for(k=0;k<6;k++){x.beginPath();x.arc(92+k*23,y-40,12,0,TAU);x.fill()}}
  else{x.fillStyle=INK;x.beginPath();x.moveTo(118,y);x.lineTo(118,y-74);x.arc(150,y-74,32,Math.PI,TAU);x.lineTo(182,y);x.fill();x.strokeStyle='#fffaf0';x.lineWidth=3;x.beginPath();x.moveTo(40,y-130);x.quadraticCurveTo(150,y-104,260,y-130);x.stroke();['#e4572e','#fffaf0','#3f7fa6','#f3b73b'].forEach(function(q,k){x.fillStyle=q;x.fillRect(62+k*48,y-126+(k===1||k===2?8:2),32,36)})}
  return c}

/* ---------- cartellini di testo di carta strappata ---------- */
function strip(txt,x,y,sz,o){o=o||{};var a=o.a===undefined?1:o.a;if(a<=0)return;g.save();g.translate(x,y);g.rotate(o.r||0);var p=a<1?E.back(a):1;g.scale(p,p);g.font=(o.it?'italic ':'')+sz+'px '+(o.f||'Abr');g.textAlign='center';g.textBaseline='alphabetic';if(o.ls)g.letterSpacing=o.ls+'px';var w=g.measureText(txt).width+sz*.62,h=sz*1.16,R=L.rng(Math.round(txt.length*31+sz)),q=new Path2D(),n=14;
  for(var i=0;i<=n;i++)q.lineTo(-w/2+w*i/n,-h/2+(R()-.5)*sz*.09);for(i=1;i<4;i++)q.lineTo(w/2+(R()-.5)*sz*.12,-h/2+h*i/4);for(i=n;i>=0;i--)q.lineTo(-w/2+w*i/n,h/2+(R()-.5)*sz*.09);for(i=3;i>0;i--)q.lineTo(-w/2+(R()-.5)*sz*.12,-h/2+h*i/4);q.closePath();
  g.shadowColor='rgba(30,12,30,.45)';g.shadowBlur=18;g.shadowOffsetX=8;g.shadowOffsetY=13;g.fillStyle=o.bg||CR;g.fill(q);g.shadowColor='transparent';g.fillStyle=o.c||INK;g.fillText(txt,0,sz*(o.dy||.34));g.restore()}

/* ---------- titolo iniziale e finale ---------- */
function titolo(t,a){if(a<=0)return;g.save();g.translate(540,0);var f=function(i){return clamp(a*1.6-i*.22)};
  strip('Il Colosseo',-0,420,148,{a:f(0),r:-.035,bg:CR});strip('era una',150,566,96,{a:f(1),r:.03,f:'Fel',it:1,bg:GI});
  var s='GIUNGLA',X=-476;g.font='224px Abr';s.split('').forEach(function(c,i){var w=g.measureText(c).width*.9,p=f(2)*1;var b=Math.sin(TAU*(t*18/DUR+i/7))*7;g.save();g.translate(X+w/2+i*3,768+b);g.rotate((i%2?.055:-.05)+Math.sin(TAU*(t*9/DUR+i*.3))*.02);var k=p<1?E.back(p):1;if(p>0){g.scale(k,k);g.font='224px Abr';g.textAlign='center';g.lineJoin='round';g.shadowColor='rgba(20,8,24,.5)';g.shadowBlur=16;g.shadowOffsetX=8;g.shadowOffsetY=13;g.strokeStyle='#fbf3e2';g.lineWidth=34;g.strokeText(c,0,80);g.shadowColor='transparent';g.fillStyle=[VE,RO,'#a8357a',VE,'#d9661f','#2f3a5c',RO][i];g.fillText(c,0,80)}g.restore();X+=w});g.restore()}

/* ---------- sipario di piante ---------- */
var SIP=(function(){var R=L.rng(12),o=[];for(var r=0;r<5;r++)for(var i=0;i<6;i++){var x=(i+.5)*216-108+(R()-.5)*120+(r%2?90:0),y=520+r*390+(R()-.5)*90;o.push({n:PN[Math.floor(R()*12)],x:x,y:y,h:640+R()*330,r:(R()-.5)*.8,m:R()<.5,i:o.length,l:x<540?-1:1,q:.2+R()*.8})}o.sort(function(a,b){return a.q-b.q});return o})();
function sipario(t,ap){ // ap 0 chiuso, 1 aperto
  if(ap>=1)return;if(ap<=0){g.fillStyle='#183822';g.fillRect(0,0,1080,1920)}else{var w=lerp(1,0,E.io(clamp(ap*1.5)));if(w>0){g.fillStyle='#183822';g.fillRect(0,0,540*w,1920);g.fillRect(1080-540*w,0,540*w,1920)}}
  SIP.forEach(function(s){var p=E.i(clamp(ap*1.25-s.q*.25));pianta(s.n,s.x+s.l*p*1250,s.y+p*120,s.h*(1+p*.45),{r:s.r+s.l*p*.9+osc(t,s.i,9)*.035,m:s.m,k:osc(t,s.i+3,18)*.02})})}

/* ---------- 1. fuori ---------- */
var PF=(function(){var R=L.rng(31),o=[];
  [[860,-6],[1010,-20],[1180,-24],[1330,-26],[1470,30],[1600,48],[1700,30],[1850,-18],[2010,0],[2180,40],[2330,84],[2420,120],[700,60],[540,140],[400,260],[250,440],[140,660]].forEach(function(p,i){o.push([p[0],p[1]+26,330+R()*260,PN[i%12],(R()-.5)*.3])});
  [[1426,790],[1816,800],[1232,816],[1632,1216],[1046,1246],[1826,1226],[1966,818],[620,960],[2140,860],[2260,1260],[820,1230],[1426,1236],[2060,1240]].forEach(function(p,i){o.push([p[0],p[1],190+R()*130,PN[(i*5+2)%15],(R()-.5)*.7])});return o})();
function fuori(t,cx,cy,k){ // centro in pixel della facciata, k scala
  raggi(ROSA,'#f4b09d',540+(1640-cx)*k*.35,960+(700-cy)*k*.5,t*.02,18);
  g.fillStyle='#fbe3b4';g.beginPath();g.arc(540+(2500-cx)*k*.32,960+(150-cy)*k*.32,170+40*k,0,TAU);g.fill();
  // nuvole
  g.save();g.translate(540+(1500-cx)*k*.45,960+(0-cy)*k*.45);[[-520,-60,1],[430,-190,.8],[60,-330,.6]].forEach(function(n){g.save();g.translate(n[0]+osc(t,n[2],3)*18,n[1]);g.scale(n[2],n[2]);g.shadowColor='rgba(60,20,50,.28)';g.shadowBlur=16;g.shadowOffsetY=12;g.fillStyle='#fffaf0';g.beginPath();[[0,0,62],[70,-28,74],[146,0,58],[70,20,70]].forEach(function(q){g.moveTo(q[0]+q[2],q[1]);g.arc(q[0],q[1],q[2],0,TAU)});g.fill();g.restore()});g.restore();
  // colline di carta
  var gy=960+(1660-cy)*k*.8;g.save();g.shadowColor='rgba(60,20,50,.3)';g.shadowBlur=20;g.shadowOffsetY=-6;g.fillStyle='#8fa95a';g.beginPath();g.moveTo(0,1920);for(var x=0;x<=1080;x+=40)g.lineTo(x,gy-120+Math.sin((x+cx*k*.6)*.006)*46);g.lineTo(1080,1920);g.fill();g.restore();
  g.save();g.translate(540,960);g.scale(k,k);g.translate(-cx,-cy);var s=SP.facciata;g.drawImage(s,-s.m,-s.m);
  PF.forEach(function(p,i){pianta(p[3],p[0],p[1],p[2]*1.12,{r:p[4]*.7+osc(t,i,9)*.05+batt(t)*.02*(i%2?1:-1),m:i%2})});
  // case e botteghe nelle arcate
  var tc=A('case')-.15,tb=A('botteghe')-.12;[[1426,0,tc],[1826,1,tc+.17],[1046,3,tc+.3],[1632,2,tb],[1232,4,tb+.17],[2010,0,tb+.3]].forEach(function(q){var p=seg(t,q[2],q[2]+.34);if(p<=0)return;var c=SP.casa[q[1]],w=205/300;g.save();g.translate(q[0],1692);g.scale(w,w*E.back(p));g.drawImage(c,-150-c.m,-380-c.m);g.restore()});
  // terreno davanti
  g.fillStyle='#4f7a3c';g.beginPath();g.moveTo(-800,2900);for(x=-800;x<=4200;x+=90)g.lineTo(x,1716+Math.sin(x*.011)*20+Math.sin(x*.031)*8);g.lineTo(4200,2900);g.fill();
  for(var i=0;i<34;i++)pianta(PN[(i*7+1)%15],-200+i*108,1835+(i%3)*26,130+(i*53%60),{r:osc(t,i,9)*.06,m:i%2});
  g.fillStyle='#2f5a32';g.beginPath();g.moveTo(-800,2900);for(x=-800;x<=4200;x+=90)g.lineTo(x,1890+Math.sin(x*.009+2)*24);g.lineTo(4200,2900);g.fill();for(i=0;i<30;i++)pianta(PN[(i*4+3)%15],-150+i*128,2110+(i%3)*40,270+(i*53%90),{r:osc(t,i,9)*.06,m:i%2});for(i=0;i<16;i++)pianta(PN[(i*7+2)%15],-250+i*250,2560+(i%3)*60,560+(i*53%120),{r:osc(t,i,9)*.05,m:i%2});
  g.restore()}

/* ---------- 2. dentro ---------- */
var tEnt=6.5;
function occhi(t){g.fillStyle='#160c1a';g.fillRect(0,0,1080,1920);var t0=A('covo')-.55;[[300,700,1.2],[760,560,.9],[560,960,1.6],[210,1160,.8],[850,1120,1.15],[520,420,.7]].forEach(function(o,i){var p=seg(t,t0+i*.16,t0+i*.16+.14);if(p<=0)return;var bl=Math.abs(Math.sin(t*2.1+i*1.7))>.985?.1:1;g.save();g.translate(o[0]+osc(t,i,30)*5,o[1]);g.scale(o[2],o[2]);[-62,62].forEach(function(dx){g.shadowColor='rgba(243,183,59,.6)';g.shadowBlur=34;g.fillStyle='#ffeaa8';g.beginPath();g.ellipse(dx,0,46,Math.max(2,34*p*bl),0,0,TAU);g.fill();g.shadowColor='transparent';g.fillStyle='#160c1a';g.beginPath();g.arc(dx+Math.sin(t*3+i)*16,0,17*Math.min(1,p*bl),0,TAU);g.fill()});g.restore()})}
function dentro(t){var u=t-tEnt,tL=A('ladri',1),tC=A('cerca',1),tErb=A('erbacce');
  var cam=key([[tEnt,0],[tEnt+4.9,1,'sine']],t),k=1.24+cam*.1,im=IMG.interno,ox=lerp(760,900,cam);
  g.drawImage(im,540-ox*k,-190-cam*60,im.naturalWidth*k,im.naturalHeight*k);g.fillStyle='rgba(240,140,90,.20)';g.fillRect(0,0,1080,1920);
  // suolo
  g.fillStyle='#7b8f45';g.beginPath();g.moveTo(0,1920);for(var x=0;x<=1080;x+=40)g.lineTo(x,1420+Math.sin(x*.008+1)*30);g.lineTo(1080,1920);g.fill();
  // ladri che spuntano e restano a mani vuote
  var TL=[[150,1500,0,7.0],[930,1470,1,7.5],[620,1430,2,8.2]];TL.forEach(function(q,i){var p=E.back(seg(t,q[3],q[3]+.3)),giu=E.i(seg(t,tC-.1+i*.08,tC+.25+i*.08));if(p<=0)return;var s=SP.ladro[q[2]],K=[1,1.02,.74][i];g.save();g.translate(q[0]+(i===1?-20:20)*osc(t,i,30)*.2,q[1]+60+(1-p+giu)*620*K);g.rotate((i===1?-.1:.09)+(t>tL-.2?Math.sin(t*22)*.03:0));g.scale(K*(i===1?-1:1),K);g.drawImage(s,-210-s.m,-640-s.m);if(t>8.95&&!giu){g.fillStyle=RO;g.font='190px Abr';g.textAlign='center';g.scale(i===1?-1:1,1);g.strokeStyle='#fbf3e2';g.lineWidth=26;g.lineJoin='round';var b=E.back(seg(t,8.95+i*.1,9.2+i*.1));g.translate(0,-690);g.scale(b,b);g.strokeText('?',0,0);g.fillText('?',0,0)}g.restore()});
  g.fillStyle='#4f7a3c';g.beginPath();g.moveTo(0,1920);for(x=0;x<=1080;x+=40)g.lineTo(x,1500+Math.sin(x*.01+3)*26);g.lineTo(1080,1920);g.fill();
  // il medico passa a saltelli
  var mx=key([[tEnt+.1,-420],[tEnt+1.3,300,'o'],[tL-.5,300],[tC,400,'io'],[tC+1.9,380,'sine']],t),pas=t<tEnt+1.3||(t>tL-.5&&t<tC)?Math.abs(Math.sin(t*9)):0,gi=key([[tC-.05,0],[tC+.3,1,'io'],[tErb+.02,1],[tErb+.24,0,'back']],t);
  var su=t>tErb+.05;medico(mx,1800-pas*36+gi*150,1.0,(pas?Math.sin(t*9)*.05:0)+gi*.2,{ba:su?key([[tErb+.05,.5],[tErb+.3,-.62,'back']],t)+Math.sin(t*9)*.05:lerp(.25,.9,gi)+pas*.1,pianta:su?'papavero':null,pr:.12+Math.sin(t*9)*.07,ph:560});
  // piante davanti
  for(var i=0;i<9;i++){var X=-40+i*145;if(su&&i===6)continue;pianta(PN[(i*4+(i===6?0:3))%15],X,1960,330+(i*67%190),{r:osc(t,i,18)*.07,m:i%2})}
  if(su){g.save();g.globalAlpha=1-seg(t,tErb+.5,tErb+.9);g.translate(800,900);g.strokeStyle=GI;g.lineWidth=16;g.lineCap='round';for(i=0;i<14;i++){var a=i*TAU/14,r=300+seg(t,tErb+.1,tErb+.6)*170;g.beginPath();g.moveTo(Math.cos(a)*r,Math.sin(a)*r);g.lineTo(Math.cos(a)*(r+70),Math.sin(a)*(r+70));g.stroke()}g.restore()}
}

/* ---------- 3. l'elenco ---------- */
var FOG=(function(){var o=[],R=L.rng(77);for(var r=-12;r<=12;r++)for(var c=-9;c<=9;c++)o.push({c:c,r:r,d:Math.hypot(c*1.25,r)+R()*.7,rot:(R()-.5)*.11,n:0,m:R()<.5,tn:R()});o.sort(function(a,b){return a.d-b.d});o.forEach(function(q,i){q.i=i;q.n=i===0?'papavero':PN[(i*7)%15]});return o})();
function foglio(q,k,num,sp){g.save();g.rotate(q.rot);if(k>.42){g.shadowColor='rgba(30,12,30,.4)';g.shadowBlur=22*k;g.shadowOffsetX=10*k;g.shadowOffsetY=16*k}g.fillStyle=q.tn<.33?'#fbf1da':q.tn<.66?'#f6e6c4':'#fff8e8';g.fillRect(-225,-300,450,600);g.shadowColor='transparent';var im=k>.42?IMG[q.n]:MINI[q.n],w=im.naturalWidth||im.width,h=im.naturalHeight||im.height,s=Math.min(370/w,430/h);g.save();if(q.m)g.scale(-1,1);g.drawImage(im,-w*s/2,-30-h*s/2,w*s,h*s);g.restore();
  if(k>.1){g.fillStyle='rgba(243,183,59,.85)';g.save();g.translate(0,-292);g.rotate(-.05);g.fillRect(-60,-20,120,40);g.restore();g.fillStyle=RO;g.font='84px Abr';g.textAlign='center';g.fillText(num,0,276)}g.restore()}
var T1=[11.36,11.8,12.18,12.52,12.72,13.0];
function elenco(t){raggi('#1f4d47','#235851',540,900,t*.03,20);var z=key([[11.2,1.85],[11.8,1.72],[12.95,1.0,'io'],[14.75,.137,'io'],[15.4,.134]],t);
  var n;if(t<13.1){n=0;T1.forEach(function(q){if(t>=q)n++})}else n=Math.floor(lerp(6,FOG.length,Math.pow(seg(t,13.1,14.55),2.1)));
  g.save();g.translate(540,820);g.rotate(key([[11.2,-.04],[12.9,.03],[14.75,-.05]],t));g.scale(z,z);g.translate(key([[11.2,0],[11.7,0],[12.5,-90]],t)*(t<13?1:1-seg(t,13,14)),0);
  for(var i=n-1;i>=0;i--){var q=FOG[i],t0=i<6?T1[i]:13.1+Math.pow((i-6)/(FOG.length-6),1/2.1)*1.45,p=clamp((t-t0+.03)/.14),s=lerp(i<6?1.7:1.5,1,E.o(p));g.save();g.translate(q.c*500,q.r*650);g.globalAlpha=clamp(p*3);g.scale(s,s);foglio(q,z,i+1);g.restore()}
  g.restore();
  if(t>13.0){var v=t<14.55?n:300,a=seg(t,13.05,13.25),b=t>14.4?1+.14*Math.exp(-(t-14.4)*6):1;g.save();g.translate(540,820);g.scale(b*E.back(a),b*E.back(a));var pl=t>=14.15;sigillo(0,0,300);g.fillStyle=CR;g.textAlign='center';if(pl){g.font='italic 84px Fel';g.fillText('più di',0,-108);g.font='252px Abr';g.fillText('300',0,98);g.font='italic 84px Fel';g.fillText('piante',0,186)}else{g.font='270px Abr';g.fillText(Math.min(300,v),0,94)}g.restore()}}
function sigillo(x,y,r){g.save();g.translate(x,y);g.beginPath();for(var i=0;i<=64;i++){var a=i/64*TAU,q=r*(1+(i%2?.045:-.01));g.lineTo(Math.cos(a)*q,Math.sin(a)*q)}g.shadowColor='rgba(20,8,24,.55)';g.shadowBlur=30;g.shadowOffsetX=10;g.shadowOffsetY=20;g.fillStyle=RO;g.fill();g.shadowColor='transparent';g.strokeStyle='rgba(251,241,218,.75)';g.lineWidth=7;g.beginPath();g.arc(0,0,r*.88,0,TAU);g.stroke();g.restore()}
function libro(x,y,s,rot,chiuso){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);g.shadowColor='rgba(20,8,24,.55)';g.shadowBlur=34;g.shadowOffsetX=18;g.shadowOffsetY=28;g.fillStyle='#e9dcc0';g.fillRect(-340,-470,720,960);g.shadowColor='transparent';g.fillStyle='#cdbb95';for(var i=0;i<9;i++)g.fillRect(350,-466+i*2,26,948);g.strokeStyle='#b7a47c';g.lineWidth=2;for(i=0;i<5;i++){g.beginPath();g.moveTo(352+i*6,-466);g.lineTo(352+i*6,486);g.stroke()}g.fillStyle='#7a2230';g.fillRect(-360,-480,700,960);g.fillStyle='#631a27';g.fillRect(-360,-480,64,960);g.strokeStyle=GI;g.lineWidth=7;g.strokeRect(-270,-444,574,888);g.lineWidth=3;g.strokeRect(-252,-426,538,852);
  g.fillStyle=GI;g.textAlign='center';g.font='186px Abr';g.fillText('1643',17,-216);g.font='62px Fel';g.fillText('il primo inventario',17,-104);g.fillText('delle piante',17,-34);g.fillText('del Colosseo',17,36);var im=MINI.rosa;g.drawImage(IMG.cimbalaria,17-180,110,360,206);g.fillStyle=GI;g.fillRect(-120,352,274,5);g.restore()}

/* ---------- 4. il lavoretto, il papa ---------- */
var tPap=19.35,tInv=A('invece')-.25,tFine=A('erbacce',1);
function sala(t){var gelo=t>tInv&&t<tFine-1.6;raggi('#8f1f2b','#9d2934',540,980,(t<tInv?t:tInv)*.05,22);
  // tende
  g.fillStyle='#5e1220';[0,1].forEach(function(d){g.save();if(d){g.translate(1080,0);g.scale(-1,1)}g.shadowColor='rgba(20,4,16,.5)';g.shadowBlur=30;g.shadowOffsetX=12;for(var i=3;i>=0;i--){g.fillStyle=i%2?'#c2313a':'#a8242f';g.beginPath();g.moveTo(-10,-10);g.lineTo(60+i*52,-10);g.quadraticCurveTo(30+i*56+osc(t,i,9)*8,760,20+i*22,1500);g.lineTo(-10,1500);g.fill()}g.restore()});
  g.fillStyle='#f3b73b';for(var i=0;i<9;i++){g.beginPath();g.arc(60+i*120,0,92,0,Math.PI);g.fill()}g.fillStyle='#d8932a';g.fillRect(0,0,1080,26);
  // palco
  g.fillStyle='#6d4424';g.fillRect(0,1560,1080,360);g.fillStyle='#8a5a31';g.fillRect(0,1560,1080,34);g.strokeStyle='#573419';g.lineWidth=5;for(i=0;i<9;i++){g.beginPath();g.moveTo(540+(i-4)*130,1594);g.lineTo(540+(i-4)*210,1920);g.stroke()}}
function scenaPapa(t){sala(t);var tCat=A('cattedra'),tSap=A('sapienza'),cresc=seg(t,A('proprio')-.5,tFine+.35),via=E.i(seg(t,tFine-.25,tFine+.55));
  // il papa sale dal basso
  var pp=E.back(seg(t,tPap,tPap+.45)),py=lerp(3100,1640,pp)-via*2400+(t<tInv?-Math.abs(Math.sin((t-.02)*6.2))*16*(t>20.3?1:0):0),s=SP.papa,K=.80;if(pp>0){g.save();g.translate(720+via*160,py);g.rotate(-.02+via*.5+(t<tInv?osc(t,1,30)*.012:0)-seg(t,tInv+.2,tInv+.5)*.03);g.scale(K,K);g.fillStyle='#b98a55';g.fillRect(-30,-60,60,700);g.drawImage(s,-s.w0/2-s.m,-s.h0-s.m);g.restore()}
  // cattedra che cade dall'alto con il medico sopra
  var pc=E.i(seg(t,tCat-.05,tCat+.22)),cy=lerp(-1500,1770,pc)+via*0-via*2300,sq=t>tCat+.22?1-.1*Math.exp(-(t-tCat-.22)*9)*Math.cos((t-tCat-.22)*28):1;
  if(t<tCat+.22){var sal=seg(t,tCat+.02,tCat+.22);var a=t<18.95?0:0;medico(270,1790-Math.sin(sal*Math.PI)*120-sal*470,.74,0,{ba:key([[17.3,-.5],[18.35,-.55],[18.6,.5,'io'],[19.2,.2]],t)})}
  if(pc>0){g.save();g.translate(270-via*200,cy);g.rotate(-via*.4);g.scale(1/sq,sq);if(t>=tCat+.22)medico(0,-430,.7,osc(t<tInv?t:tInv,2,30)*.02,{ba:t<tInv?-.75+osc(t,1,30)*.2:-.1});cattedra();g.restore()}
  // etichette
  if(t<tInv+.35){var q=seg(t,A('botanica')-.1,A('botanica')+.15)*(1-seg(t,tInv+.1,tInv+.3));strip('cattedra di botanica',610,452,80,{a:q,r:-.02,f:'Fel',it:1,bg:CR});strip('e anatomia',700,548,80,{a:clamp(seg(t,A('anatomia')-.1,A('anatomia')+.15)*(1-seg(t,tInv+.1,tInv+.3))),r:.02,f:'Fel',it:1,bg:CR});strip('Sapienza',600,335,128,{a:clamp(seg(t,tSap-.1,tSap+.15)*(1-seg(t,tInv+.1,tInv+.3))),r:.015,bg:GI})}
  // anni che corrono
  if(t>tInv+.2){var pa=seg(t,tInv+.2,tInv+.4)*(1-via),an=Math.round(lerp(1643,2026,E.io(seg(t,A('quasi')-.1,A('dopo')+.1))));g.save();g.translate(540,390);g.rotate(-.02);g.scale(E.back(pa)*.84,E.back(pa)*.84);if(pa>0)odometro(an);g.restore()}
  // erbacce che crescono
  if(t>tInv){var N=30;for(var i=0;i<N;i++){var q0=(i*37%N)/N,row=i%3,p=clamp((cresc*1.7-q0*.7)),x=((i*197)%1240)-80,h=(620+(i*83%420))*(1+via*1.1);if(p>0)pianta(PN[(i*4+1)%15],x,1960+row*40-via*300,h*1.25,{g:E.back(clamp(p))*1,r:osc(t,i,30)*.05+(x-540)/2400,m:i%2})}
    var p1=E.back(seg(t,tInv+.12,tInv+.42));if(cresc<=0||p1<1.2)pianta('cimbalaria2',600,1680,170,{g:p1,r:osc(t,1,60)*.1})}
}
function cattedra(){g.save();g.shadowColor='rgba(20,4,16,.5)';g.shadowBlur=26;g.shadowOffsetX=14;g.shadowOffsetY=16;var p=P('M-210 -470 L210 -470 L180 -400 L160 -120 L210 0 L-210 0 L-160 -120 L-180 -400 Z');bordoCarta(g,p,'#7c4a22',22);g.shadowColor='transparent';g.fillStyle='#5e3516';g.fillRect(-140,-380,280,240);g.fillStyle='#93602f';g.fillRect(-118,-358,236,196);g.fillStyle=GI;g.font='150px Abr';g.textAlign='center';g.fillText('S',0,-210);g.fillStyle='#93602f';g.fillRect(-214,-478,428,34);g.restore()}
function odometro(an){var s=String(an);g.shadowColor='rgba(20,4,16,.5)';g.shadowBlur=24;g.shadowOffsetX=10;g.shadowOffsetY=16;g.fillStyle=INK;g.beginPath();g.roundRect(-380,-150,760,300,34);g.fill();g.shadowColor='transparent';for(var i=0;i<4;i++){g.fillStyle=CR;g.beginPath();g.roundRect(-350+i*178,-120,166,240,16);g.fill();g.fillStyle=RO;g.font='214px Abr';g.textAlign='center';g.fillText(s[i],-267+i*178,76);g.fillStyle='rgba(42,26,44,.22)';g.fillRect(-350+i*178,-3,166,6)}}

/* ---------- 5. il nome, la targa ---------- */
var tSi=28.75,tCen=A('centocelle')-.3,tTua=A('e',7);
(function(){for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0]==='E'&&PAROLE[i][1]>34)tTua=PAROLE[i][1]})();
function nome(t){raggi('#e9a23a','#f0ae49',540,900,t*.04,18);g.save();g.translate(540,850);var p=E.back(seg(t,tSi,tSi+.4));g.scale(p,p);sigilloFoglie(t);g.restore();
  medico(500,1690,1.08,osc(t,1,18)*.02,{ba:-.62+osc(t,2,30)*.12,pianta:'papavero',ph:520,pr:.1+osc(t,1,30)*.08});
  g.fillStyle='#4f7a3c';g.beginPath();g.moveTo(0,1920);for(var x=0;x<=1080;x+=40)g.lineTo(x,1500+Math.sin(x*.01+3)*26);g.lineTo(1080,1920);g.fill();for(var i=0;i<9;i++)pianta(PN[(i*4+2)%15],-20+i*140,1960,300+(i*67%170),{r:osc(t,i,18)*.07,m:i%2});
  strip('Domenico',500,1140,150,{a:seg(t,A('domenico')-.08,A('domenico')+.14),r:-.03});strip('Panaroli',590,1290,150,{a:seg(t,A('panaroli')-.08,A('panaroli')+.14),r:.02,bg:GI})}
function sigilloFoglie(t){for(var i=0;i<14;i++){var a=i/14*TAU+t*.05;g.save();g.rotate(a);pianta(PN[(i*4)%12],0,-250,390,{r:osc(t,i,18)*.05,m:i%2});g.restore()}g.fillStyle='#fbf1da';g.beginPath();g.arc(0,0,400,0,TAU);g.shadowColor='rgba(30,12,30,.45)';g.shadowBlur=30;g.shadowOffsetY=16;g.fill();g.shadowColor='transparent';g.strokeStyle=RO;g.lineWidth=8;g.beginPath();g.arc(0,0,372,0,TAU);g.stroke()}
var MURO=null;function muro(){if(MURO)return MURO;var c=mk(1300,2100),x=c.getContext('2d'),R=L.rng(8);x.fillStyle='#d8854a';x.fillRect(0,0,1300,2100);for(var i=0;i<900;i++){x.fillStyle='rgba('+(R()<.5?'120,50,30':'255,210,150')+','+R()*.10+')';x.beginPath();x.ellipse(R()*1300,R()*2100,10+R()*120,6+R()*50,R()*3,0,TAU);x.fill()}
  x.strokeStyle='rgba(90,34,24,.75)';x.lineWidth=5;x.beginPath();var X=800,Y=1010;x.moveTo(X,Y);for(i=0;i<14;i++){X+=(R()-.42)*70;Y+=38+R()*46;x.lineTo(X,Y)}x.stroke();x.lineWidth=3;x.beginPath();X=800;Y=1100;x.moveTo(X,Y);for(i=0;i<8;i++){X-=20+R()*40;Y+=24+R()*36;x.lineTo(X,Y)}x.stroke();
  // finestra con persiane
  [[120,-220],[860,-220]].forEach(function(q){x.fillStyle='#b8632f';x.fillRect(q[0]-22,q[1]-22,364,724);x.fillStyle='#2f6b3a';x.fillRect(q[0],q[1],156,680);x.fillRect(q[0]+164,q[1],156,680);x.fillStyle='#245330';for(var k=0;k<26;k++){x.fillRect(q[0]+16,q[1]+18+k*26,124,10);x.fillRect(q[0]+180,q[1]+18+k*26,124,10)}x.fillStyle='#e9d8b8';x.fillRect(q[0]-40,q[1]+694,400,36)});MURO=c;return c}
var LASTRA=null;function lastra(){if(LASTRA)return LASTRA;var c=mk(900,520),x=c.getContext('2d'),R=L.rng(3);x.fillStyle='#f3efe6';x.fillRect(0,0,900,520);for(var i=0;i<26;i++){x.strokeStyle='rgba(120,120,135,'+(.05+R()*.16)+')';x.lineWidth=2+R()*9;x.beginPath();var X=R()*900,Y=-20;x.moveTo(X,Y);for(var k=0;k<7;k++){X+=(R()-.35)*150;Y+=90;x.lineTo(X,Y)}x.stroke()}x.strokeStyle='#8d877c';x.lineWidth=4;x.strokeRect(26,26,848,468);[[48,48],[852,48],[48,472],[852,472]].forEach(function(p){x.fillStyle='#6b655c';x.beginPath();x.arc(p[0],p[1],10,0,TAU);x.fill()});LASTRA=c;return c}
function inciso(s,y,sz,f){g.font=sz+'px '+(f||'Abr');g.textAlign='center';g.fillStyle='#fff';g.fillText(s,3,y+4);g.fillStyle='#3a3230';g.fillText(s,0,y)}
function targa(t){var z=key([[tCen,.94],[A('via',0)-.1,1.0,'sine'],[A('via',0)+1,1.07,'sine'],[tTua,1.05],[37.6,1.1,'sine']],t);g.save();g.translate(540,850);g.scale(z,z);g.translate(-540,-850);g.drawImage(muro(),-110,-90);
  var gi=t<tTua-.1?0:E.io(seg(t,tTua-.1,tTua+.4)),dav=gi<.5,sx=Math.abs(Math.cos(gi*Math.PI)),cade=seg(t,tCen+.02,tCen+.3);
  // piante dalla crepa
  var pc=E.o(seg(t,A('strada')-.2,A('strada')+.7));
  if(pc>0)[[960,1040,430,'papavero',.62],[985,860,360,'cimbalaria2',1.25],[860,1085,330,'capelvenere',2.5],[180,640,300,'violacciocca',-.5],[640,1085,250,'cimbalaria',3.0]].forEach(function(q,i){pianta(q[3],q[0],q[1],q[2],{g:E.back(clamp(pc*1.5-i*.13)),r:q[4]+osc(t,i,18)*.06})});
  g.save();g.translate(540,850+lerp(-1300,0,E.i(cade)));var tr=t>tCen+.3?Math.exp(-(t-tCen-.3)*9)*Math.sin((t-tCen)*60)*7:0;g.translate(0,tr);g.scale(Math.max(.02,sx),1);g.shadowColor='rgba(40,10,20,.55)';g.shadowBlur=30;g.shadowOffsetX=14;g.shadowOffsetY=24;g.drawImage(lastra(),-450,-260);g.shadowColor='transparent';
  if(dav){inciso('VIA',-110,120);inciso('DOMENICO',24,142);inciso('PANAROLI',170,142)}
  else{inciso('VIA',-110,120);var c=Math.floor((t-tTua)*2.4)%2===0;g.fillStyle='#3a3230';g.fillRect(-330,58,560,8);g.fillStyle=RO;if(c)g.fillRect(-326,-52,12,100);var q=E.back(seg(t,A('chi')-.05,A('chi')+.2));if(q>0){g.save();g.translate(292,14);g.scale(q,q);g.rotate(.1);g.fillStyle=RO;g.font='300px Abr';g.fillText('?',0,80);g.restore()}inciso('chi era?',192,96,'Fel')}
  g.restore();
  g.restore();
  var tq=A('scrivila');if(t>tq){var a=seg(t,tq-.05,tq+.2)*(1-seg(t,38.35,38.55));if(a>0){g.save();g.translate(540,1262+Math.sin(t*9)*14);g.scale(E.back(a),E.back(a));g.shadowColor='rgba(30,12,30,.45)';g.shadowBlur=18;g.shadowOffsetY=12;var p=P('M-46 -84 L46 -84 L46 6 L104 6 L0 112 L-104 6 L-46 6 Z');bordoCarta(g,p,RO,22);g.restore()}}}

/* ---------- regia ---------- */
var cap=L.didascalie(document.getElementById('cap'),PAROLE,{max:17}),capEl=document.getElementById('cap');
function scossa(t,t0,a){return t<t0?0:Math.exp(-(t-t0)*8)*Math.sin((t-t0)*52)*a}
function paint(t){if(!pronto){if(!carica())return;prepara()}
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;var tBuio=A('dentro')+.02;g.save();var sh=scossa(t,11.36,16)+scossa(t,14.4,14)+scossa(t,15.35,18)+scossa(t,A('cattedra')+.17,22)+scossa(t,tCen+.3,16);g.translate(sh*.6,sh);
  if(t<tBuio+.36){var k=key([[0,.56],[1.9,.6,'sine'],[2.75,1.42,'io'],[tBuio-.12,1.56,'sine'],[tBuio+.36,15,'i']],t),cx=key([[0,1700],[1.9,1700],[2.75,1530,'io'],[tBuio-.12,1560],[tBuio+.3,1632]],t),cy=key([[0,820],[1.9,860],[2.75,1470,'io'],[tBuio-.12,1480],[tBuio+.3,1600]],t);fuori(t,cx,cy,k);if(t>tBuio){g.fillStyle='rgba(22,12,26,'+E.i(seg(t,tBuio,tBuio+.32))+')';g.fillRect(-60,-60,1200,2040)}}
  else if(t<tEnt)occhi(t);
  else if(t<11.25){dentro(t);var p=seg(t,tEnt,tEnt+.3);if(p<1){g.fillStyle='#fbe3b4';g.globalAlpha=1-p;g.fillRect(0,0,1080,1920);g.globalAlpha=1}}
  else if(t<17.55){elenco(t);
    if(t>15.0){var pl=E.i(seg(t,15.02,15.35));g.save();g.fillStyle='rgba(18,40,38,'+.55*pl+')';g.fillRect(-60,-60,1200,2040);libro(540,lerp(-900,850,pl)+scossa(t,15.35,10),1.02+seg(t,15.35,17.4)*.05,lerp(.5,-.05,pl));g.restore()}}
  else if(t<tSi){scenaPapa(t);
    // il lavoretto: librone che diventa piccolo in mano al medico, poi vola via
    if(t<19.4){var a=E.io(seg(t,17.55,18.05)),th=seg(t,18.72,19.35),mx=545,my=1130;libro(lerp(540,mx,a)+th*900,lerp(850,my,a)-Math.sin(th*Math.PI)*620+th*500,lerp(1.07,.2,a),-.05+th*9)}}
  else if(t<tCen)nome(t);
  else targa(t);
  // stacchi con le piante che passano
  passaggio(t,17.55,.3);passaggio(t,tCen,.28);
  if(t>tSi-.4&&t<tSi+.5)sipario(t,t<tSi?1-E.o(seg(t,tSi-.4,tSi)):seg(t,tSi,tSi+.5));
  g.restore();
  if(t<1.4)sipario(t,seg(t,.28,1.25));if(t>38.3)sipario(t,1-seg(t,38.3,39.35));
  grana(.75);
  titolo(t,t<3?1-E.i(seg(t,2.05,2.4)):t>38.9?seg(t,38.95,39.45)*1.25:0);
  if(t>2.2&&t<4.7){var a1=seg(t,2.75,2.95)*(1-seg(t,4.55,4.7));strip('Roma, 1643',540,400,140,{a:a1,r:-.03,bg:GI})}
  if(t>14.99&&t<15)0;
  capEl.style.top=(t<2.3?1290:t>tSi&&t<tCen?1440:1420)+'px';cap(t)}
function passaggio(t,t0,d){var u=(t-t0)/d;if(u<-1||u>1)return;for(var i=0;i<11;i++){var y=100+i*190,x=lerp(-900,1980,(u+1)/2)+((i*71)%5-2)*70;pianta(PN[(i*3)%12],x,y+260,760,{r:1.35+((i*13)%7-3)*.09,m:i%2})}g.save();g.fillStyle='#1f4a2b';g.globalCompositeOperation='destination-over';g.restore()}
window.PAINT=paint;
var s={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s.t)}});tl.to(s,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function via(){if(carica()){prepara();paint(s.t)}else setTimeout(via,30)}(document.fonts&&document.fonts.load?Promise.all(['40px Abr','40px Fel','italic 40px Fel'].map(function(f){return document.fonts.load(f,'Aè1?')})):Promise.resolve()).then(via);
})();
