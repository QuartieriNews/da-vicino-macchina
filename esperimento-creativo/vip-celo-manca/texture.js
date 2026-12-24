(function(){
var L=LAB,E=L.E,seg=L.seg,clamp=L.clamp,lerp=L.lerp,key=L.key,T=TT,DU=TT.du,PA=TT.pa,DUR=TT.dur,TAU=Math.PI*2;
var cv=document.getElementById('c'),G0=cv.getContext('2d'),g=G0;G0.imageSmoothingQuality='high';
var IN='#171d4e',AR='#ef5a29',SE='#ffb92e',CR='#fff3dc',TE='#0f7c7b',PE='#1f3fb0',RS='#ff8fa8';
var IM={};document.querySelectorAll('#imgs img').forEach(function(i){IM[i.dataset.n]=i});
function mk(w,h){var c=document.createElement('canvas');c.width=w;c.height=h;return c}
function su(c,f){var o=g;g=c.getContext('2d');g.imageSmoothingQuality='high';g.save();f();g.restore();g=o;return c}
function poly(p){g.beginPath();p.forEach(function(q,i){i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])});g.closePath()}
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function ell(x,y,a,b,r){g.beginPath();g.ellipse(x,y,a,b===undefined?a:b,r||0,0,TAU)}
function pieno(c){g.fillStyle=c;g.fill()}
function riga(c,w){g.strokeStyle=c||IN;g.lineWidth=w||5;g.lineJoin=g.lineCap='round';g.stroke()}
function W(n,i){return T[n]+PA[n][i][1]}function WE(n,i){return T[n]+PA[n][i][2]}
function testo(s,x,y,f,c,al,ls){g.font=f;g.fillStyle=c;g.textAlign=al||'left';g.letterSpacing=(ls||0)+'px';g.fillText(s,x,y);g.letterSpacing='0px'}
function misura(s,f,ls){g.font=f;g.letterSpacing=(ls||0)+'px';var m=g.measureText(s).width;g.letterSpacing='0px';return m}
function stretto(s,x,y,w,px,fam,c,al){var m=misura(s,px+'px '+fam);var k=Math.min(1,w/m);testo(s,x,y,(px*k)+'px '+fam,c,al)}
function raggi(x,y,n,r,a,c){g.fillStyle=c;for(var i=0;i<n;i++){g.beginPath();g.moveTo(x,y);var b=a+i/n*TAU,d=TAU/n/2;g.lineTo(x+Math.cos(b)*r,y+Math.sin(b)*r);g.lineTo(x+Math.cos(b+d)*r,y+Math.sin(b+d)*r);g.closePath();g.fill()}}
function granaSu(w,h,a){g.save();g.globalAlpha=a;g.globalCompositeOperation='multiply';g.drawImage(IM.grana,0,0,w,h);g.restore()}
function punti(x,y,w,h,p,f,c){g.fillStyle=c;for(var j=0;j*p<h;j++)for(var i=0;i*p<w;i++){var X=x+i*p+(j%2?p/2:0),Y=y+j*p,r=f((X-x)/w,(Y-y)/h)*p*.62;if(r>.3){g.beginPath();g.arc(X,Y,r,0,TAU);g.fill()}}}

/* ---------- banco di scuola: formica verde, graffi, scritte a penna ---------- */
function banco(){return su(mk(2000,3000),function(){var q=g.createLinearGradient(0,0,2000,3000);q.addColorStop(0,'#a9d2bd');q.addColorStop(.5,'#8fc3ac');q.addColorStop(1,'#77ad99');g.fillStyle=q;g.fillRect(0,0,2000,3000);var R=L.rng(5),i;
  for(i=0;i<5200;i++){g.fillStyle=R()<.5?'rgba(255,255,255,.11)':'rgba(20,70,70,.09)';var s=1+R()*4;g.fillRect(R()*2000,R()*3000,s,s*(.6+R()))}
  g.lineCap='round';for(i=0;i<130;i++){var x=R()*2000,y=R()*3000,a=R()*TAU,l=30+R()*190;g.strokeStyle='rgba(255,255,255,'+(.08+R()*.16)+')';g.lineWidth=.8+R()*1.6;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*l*.5+R()*20,y+Math.sin(a)*l*.5,x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke()}
  function sc(s,x,y,r,px,c){g.save();g.translate(x,y);g.rotate(r);testo(s,0,0,px+'px Goc',c||'rgba(28,48,120,.5)');g.restore()}
  sc('W MONTESACRO',330,420,-.13,86);sc('Marco + Giulia',1190,300,.10,74,'rgba(150,30,60,.45)');sc('3ª B',1500,1500,-.2,120);sc('celo',250,1840,.16,96);sc('manca!',1420,2280,-.12,104,'rgba(150,30,60,.42)');sc('ti amo',240,2560,-.1,80);sc('IV F regna',1200,2700,.07,84);
  g.strokeStyle='rgba(28,48,120,.42)';g.lineWidth=6;g.beginPath();g.moveTo(1620,820);g.bezierCurveTo(1540,720,1430,820,1620,960);g.bezierCurveTo(1810,820,1700,720,1620,820);g.stroke();g.beginPath();g.moveTo(1480,930);g.lineTo(1760,770);g.stroke();
  g.lineWidth=5;for(i=0;i<4;i++){g.beginPath();if(i<2){g.moveTo(180,1180+i*80);g.lineTo(420,1186+i*80)}else{g.moveTo(260+(i-2)*80,1100);g.lineTo(256+(i-2)*80,1340)}g.stroke()}sc('x',200,1170,0,80);sc('o',285,1250,0,80);sc('x',360,1330,0,80);sc('o',200,1330,0,80)})}

/* ---------- bustina ---------- */
var PW=800,PH=1090,TY=150;
function zig(k){var R=L.rng(31),p=[];for(var i=0;i<=26;i++)p.push([i/26*PW,TY+(i%2?13:-13)+(R()-.5)*22+(k||0)]);return p}
function bustinaIntera(){return su(mk(PW,PH),function(){rr(0,0,PW,PH,10);g.clip();g.fillStyle=AR;g.fillRect(0,0,PW,PH);raggi(PW/2,640,18,1100,.1,'#f4702f');
  g.fillStyle=TE;g.fillRect(0,812,PW,PH);g.fillStyle=SE;g.fillRect(0,790,PW,26);g.fillStyle=CR;g.fillRect(0,824,PW,10);
  g.fillStyle=IN;g.fillRect(0,0,PW,250);g.fillStyle=SE;g.fillRect(0,250,PW,16);
  testo('I VIP DEL QUARTIERE',PW/2,222,'700 58px Bar',CR,'center',7);
  g.save();g.translate(PW/2,520);g.rotate(-.07);g.lineJoin='round';['Celo, celo,','manca!'].forEach(function(s,i){var px=i?204:138,y=i?160:-62;g.font=px+'px Shr';g.textAlign='center';g.strokeStyle=IN;g.lineWidth=i?44:34;g.strokeText(s,10,y+12);g.strokeText(s,0,y);g.fillStyle=i?SE:CR;g.fillText(s,0,y)});g.restore();
  stretto('MONTESACRO',PW/2,938,700,124,'Bow',CR,'center');testo("Nell'album, chi manca?",PW/2,1010,'700 50px Bar',SE,'center',2);
  // saldature a zigrino e luce della plastica
  [[0,46],[PH-46,46]].forEach(function(b){g.fillStyle='rgba(255,255,255,.18)';g.fillRect(0,b[0],PW,b[1]);g.strokeStyle='rgba(0,0,20,.22)';g.lineWidth=3;for(var i=0;i<PW;i+=11){g.beginPath();g.moveTo(i,b[0]);g.lineTo(i,b[0]+b[1]);g.stroke()}});
  var R=L.rng(8);for(var i=0;i<15;i++){var x=R()*PW,w=8+R()*46;var q=g.createLinearGradient(x,0,x+w,0);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(.5,'rgba(255,255,255,'+(.05+R()*.17)+')');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;poly([[x,60],[x+w,60],[x+w+(R()-.5)*160,PH-50],[x+(R()-.5)*160,PH-50]]);g.fill()}
  q=g.createLinearGradient(0,0,PW,0);q.addColorStop(0,'rgba(0,0,30,.34)');q.addColorStop(.08,'rgba(0,0,30,0)');q.addColorStop(.92,'rgba(0,0,30,0)');q.addColorStop(1,'rgba(0,0,30,.34)');g.fillStyle=q;g.fillRect(0,0,PW,PH)})}
function pezzo(tex,su_){return su(mk(PW,PH+30),function(){var z=zig(0),z2=zig(su_?9:-9);function p(q){return su_?[[0,0],[PW,0]].concat(q.slice().reverse()):[[0,PH],[PW,PH]].concat(q.slice().reverse())}poly(p(z2));pieno('#fff');poly(p(z));g.clip();g.drawImage(tex,0,0)})}

/* ---------- figurine: davanti ---------- */
var FW=800,FH=1060;
function davanti(o){return su(mk(FW,FH),function(){rr(0,0,FW,FH,30);pieno('#fffaf0');rr(34,34,FW-68,FH-68,14);g.save();g.clip();g.fillStyle=o.c1;g.fillRect(0,0,FW,FH);raggi(FW/2,o.ry||560,20,1200,o.ra||.08,o.c2);punti(34,34,FW-68,420,17,function(u,v){return clamp((1-v)*.62-.05)},'rgba(23,29,78,.20)');
  var im=o.im,w=o.w,h=w*im.naturalHeight/im.naturalWidth;var s=su(mk(FW,FH),function(){g.drawImage(im,o.x,o.y,w,h);g.globalCompositeOperation='source-in';g.fillStyle='#fffaf0';g.fillRect(0,0,FW,FH)});for(var i=0;i<20;i++){var a=i/20*TAU;g.drawImage(s,Math.cos(a)*11,Math.sin(a)*11)}
  g.save();g.globalAlpha=.30;g.drawImage(su(mk(FW,FH),function(){g.drawImage(im,o.x,o.y,w,h);g.globalCompositeOperation='source-in';g.fillStyle=IN;g.fillRect(0,0,FW,FH)}),26,16);g.restore();for(i=0;i<12;i++){a=i/12*TAU;g.drawImage(s,Math.cos(a)*9,Math.sin(a)*9)}g.drawImage(im,o.x,o.y,w,h);
  g.restore();rr(34,34,FW-68,FH-68,14);riga(IN,7);
  g.save();g.translate(FW/2,892);g.rotate(-.035);poly([[-372,-74],[372,-74],[344,0],[372,74],[-372,74],[-344,0]]);g.save();g.translate(8,12);g.fillStyle='rgba(23,29,78,.35)';g.fill();g.restore();pieno(o.n1);riga(IN,7);stretto(o.nome,0,38,620,104,'Bow',o.n2,'center');g.restore();
  testo(o.sotto,FW/2,1003,'700 40px Bar',IN,'center',4);g.fillStyle='#fffaf0';
  ell(118,118,62);pieno(IN);ell(118,118,52);riga(CR,4);testo(o.num,118,143,'70px Bow',SE,'center')})}
/* ---------- figurine: retro ---------- */
var RY=[196,334,472,610,748,886],RL=['RUOLO','ESORDIO','TROFEI','SQUADRA','IN CASA','CHI È?'];
function retro(){return su(mk(FW,FH),function(){rr(0,0,FW,FH,30);pieno('#faefd3');granaSu(FW,FH,.20);rr(26,26,FW-52,FH-52,16);riga(TE,6);g.save();rr(26,26,FW-52,128,[16,16,0,0]);g.clip();g.fillStyle=TE;g.fillRect(0,0,FW,160);raggi(FW/2,160,30,700,0,'rgba(255,255,255,.08)');g.restore();
  testo('MONTESACRO',58,104,'74px Bow',CR);testo('da vicino',62,140,'italic 34px Ser','#ffd98a');ell(712,90,50);pieno(SE);riga(IN,5);testo('3',712,114,'66px Bow',IN,'center');
  RL.forEach(function(s,i){var y=RY[i];if(i%2){g.fillStyle='rgba(15,124,123,.09)';g.fillRect(29,y-34,FW-58,138)}testo(s,58,y+66,'700 46px Bar',i==5?AR:TE,'left',2);g.setLineDash([3,13]);g.beginPath();g.moveTo(250,y+76);g.lineTo(742,y+76);riga('rgba(23,29,78,.45)',5);g.setLineDash([])});
  testo('FIGURINA N. 3 · I VIP DEL QUARTIERE',FW/2,1010,'700 25px Bar','rgba(23,29,78,.6)','center',4)})}
var SC=[['scrittore','ruolo',1,82],['Roma, 1922','esordio',2,70],['Premio Strega','trofei',2,63],['con Fellini','squadra',3,82],['via Montecristo 6','casa',3,68],['? ? ?','chi',0,84]];
function scritte(t,x0,y0){SC.forEach(function(s,i){var a=W(s[1],s[2])-.02,p=seg(t,a,a+.62);if(p<=0)return;g.save();g.translate(x0+262,y0+RY[i]+62);g.rotate(-.02);var px=s[3],m=misura(s[0],px+'px Goc');g.beginPath();g.rect(-10,-90,(m+20)*E.sine(p),140);g.clip();testo(s[0],0,0,px+'px Goc',PE);testo(s[0],1.4,.6,px+'px Goc','rgba(31,63,176,.55)');g.restore();
  if(i==1){var b=W('esordio',4),q=seg(t,b,b+.4);if(q>0){g.save();g.translate(x0+622,y0+RY[i]+56);g.rotate(-.10);g.beginPath();g.rect(-10,-60,170*q,90);g.clip();testo('12 anni!',0,0,'38px Goc',AR);g.restore()}}
  if(i==2){b=W('trofei',6);q=E.back(seg(t,b,b+.22));if(q>0){g.save();g.translate(x0+694,y0+RY[i]+56);g.rotate(-.10);g.scale(q,q);testo('il 1°!',0,0,'50px Goc',AR,'center');g.restore()}}})}
/* ---------- targa come figurina doppia ---------- */
var TW=960,TH=790;
function targa(){return su(mk(TW,TH),function(){rr(0,0,TW,TH,30);pieno('#fffaf0');g.save();rr(30,30,TW-60,TH-60,12);g.clip();g.drawImage(IM.targa,100,42,1078,877,24,24,912,742);g.restore();rr(30,30,TW-60,TH-60,12);riga(IN,6)})}
