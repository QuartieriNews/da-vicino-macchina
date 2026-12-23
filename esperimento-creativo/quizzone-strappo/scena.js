(function(){
var L=LAB,E=L.E,key=L.key,seg=L.seg,clamp=L.clamp,lerp=L.lerp,DUR=39,TAU=Math.PI*2,W=960,H=1130,PX=60,PY=290;
var cv=document.getElementById('c'),G=cv.getContext('2d');G.imageSmoothingQuality='high';
function mk(w,h){var c=document.createElement('canvas');c.width=Math.round(w);c.height=Math.round(h);return c}
var NE='#141014',GI='#ffd21f',RO='#e2332b',CR='#f7ecd2',BL='#1b2c56',CE='#79c3d6',AR='#f59a1d';
var T1=6.98,T2=9.32,T3=12.82,T4=17.17,T5=20.42,T6=23.86,T7=26.75,TN=36.72;
function testo(x,s,X,Y,sz,f,col,o){o=o||{};x.save();x.translate(X,Y);if(o.r)x.rotate(o.r);x.font=sz+'px '+f;x.textAlign=o.al||'center';x.textBaseline='alphabetic';if(o.ls)x.letterSpacing=o.ls+'px';if(o.w){var w=x.measureText(s).width;x.scale(o.w/w,o.sy||1)}x.fillStyle=col;x.fillText(s,0,0);x.restore()}
/* inchiostro consumato e pieghe */
function usura(x,w,h,seed,n,col){var R=L.rng(seed);for(var i=0;i<n;i++){x.fillStyle=col||'rgba(247,236,210,'+(R()*.5)+')';var r=R()*R()*3.4+.4;x.beginPath();x.arc(R()*w,R()*h,r,0,TAU);x.fill()}}
function pieghe(x,w,h,seed,k){var R=L.rng(seed);x.save();for(var i=0;i<70*k;i++){var X=R()*w,Y=R()*h,a=R()*TAU,l=60+R()*330;x.lineCap='round';[[ 'rgba(255,255,255,',.13,0],['rgba(20,10,30,',.13,5]].forEach(function(q){x.strokeStyle=q[0]+(q[1]*(.35+R()*.65))+')';x.lineWidth=2+R()*7;x.beginPath();x.moveTo(X+q[2],Y+q[2]);x.quadraticCurveTo(X+Math.cos(a+.3)*l*.5+q[2],Y+Math.sin(a+.3)*l*.5+q[2],X+Math.cos(a)*l+q[2],Y+Math.sin(a)*l+q[2]);x.stroke()})}
  [.5].forEach(function(p){var gr=x.createLinearGradient(w*p-14,0,w*p+14,0);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(.48,'rgba(0,0,0,.16)');gr.addColorStop(.52,'rgba(255,255,255,.22)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(w*p-14,0,28,h)});[.33,.66].forEach(function(p){var gr=x.createLinearGradient(0,h*p-14,0,h*p+14);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(.48,'rgba(0,0,0,.14)');gr.addColorStop(.52,'rgba(255,255,255,.2)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(0,h*p-14,w,28)});x.restore()}

/* ---------- foglio che copre ---------- */
function fCopre(){var c=mk(W,H),x=c.getContext('2d');x.fillStyle=GI;x.fillRect(0,0,W,H);x.fillStyle=NE;x.fillRect(0,0,W,196);testo(x,'QUARTIERE PRATI',W/2,150,150,'Pas',GI,{w:872});
  testo(x,'CHI C’È',W/2,452,240,'Bow',NE,{w:860});testo(x,'QUI SOTTO',W/2,672,190,'Bow',NE,{w:872});
  x.save();x.translate(W/2,856);x.rotate(-.03);x.fillStyle=RO;x.beginPath();x.arc(0,30,186,0,TAU);x.fill();testo(x,'?',0,150,360,'Bow',GI);x.restore();
  [[-1,150],[1,W-150]].forEach(function(d){x.fillStyle=NE;for(var i=0;i<3;i++){x.save();x.translate(d[1]+d[0]*(-i*74+30),900);x.beginPath();x.moveTo(d[0]*-34,-52);x.lineTo(d[0]*34,0);x.lineTo(d[0]*-34,52);x.closePath();x.scale(-1,1);x.fill();x.restore()}});
  x.fillStyle=NE;x.fillRect(0,H-66,W,66);usura(x,W,H,3,1500,null);pieghe(x,W,H,5,1);return c}
/* ---------- manifesto del 1965 ---------- */
var Y=[0,268,392,672,826,1000,H];
function fSessanta(img){var c=mk(W,H),x=c.getContext('2d');x.fillStyle=CR;x.fillRect(0,0,W,H);
  x.fillStyle=CE;x.fillRect(0,0,W,Y[1]+24);x.save();x.beginPath();x.rect(28,22,250,238);x.clip();x.fillStyle=CR;x.fillRect(28,22,250,238);x.drawImage(img,28,18,250,293);x.restore();
  testo(x,'TEATRO',306,104,104,'Alf',BL,{al:'left',w:360,sy:.95});testo(x,'ADRIANO',306,180,100,'Alf',BL,{al:'left',w:410,sy:.84});testo(x,'piazza Cavour',306,228,44,'Alf',RO,{al:'left',w:320});
  x.fillStyle=BL;x.fillRect(0,Y[1]+10,W,Y[2]-Y[1]);testo(x,'DA LIVERPOOL',W/2,Y[2]-30,92,'Alf',CR,{w:800,sy:.92});
  x.fillStyle=RO;x.fillRect(0,Y[2],W,Y[3]-Y[2]);
  x.fillStyle=CR;x.fillRect(0,Y[3],W,Y[4]-Y[3]);[0,1,2,3].forEach(function(i){mic(x,96+i*116,Y[3]+30,.62,i)});testo(x,'SONO IN',742,Y[3]+70,46,'Alf',BL,{w:330});testo(x,'QUATTRO',742,Y[3]+124,64,'Alf',RO,{w:330,sy:.92});
  x.fillStyle=AR;x.fillRect(0,Y[4],W,Y[5]-Y[4]);testo(x,'27·28',224,Y[4]+124,118,'Alf',NE,{w:360,sy:.98});testo(x,'GIUGNO',676,Y[4]+78,58,'Alf',NE,{w:440});testo(x,'1965',676,Y[4]+142,74,'Alf',CR,{w:440,sy:.95});
  x.fillStyle=BL;x.fillRect(0,Y[5],W,H-Y[5]);testo(x,'UNICA SERIE DI CONCERTI',W/2,Y[5]+68,54,'Alf',GI,{w:850});testo(x,'IN ITALIA',W/2,Y[5]+118,50,'Alf',CR,{w:380});
  usura(x,W,H,11,2600,null);return c}
function mic(x,X,Yy,s,i){x.save();x.translate(X,Yy);x.scale(s,s);x.rotate((i%2?.06:-.05));x.fillStyle=[RO,BL,AR,NE][i];x.beginPath();x.ellipse(0,36,34,40,0,0,TAU);x.fill();x.strokeStyle='rgba(247,236,210,.75)';x.lineWidth=3;for(var k=-2;k<=2;k++){x.beginPath();x.moveTo(-32,36+k*13);x.lineTo(32,36+k*13);x.stroke();x.beginPath();x.moveTo(k*12,-2);x.lineTo(k*12,74);x.stroke()}x.fillStyle=NE;x.fillRect(-36,68,72,12);x.beginPath();x.moveTo(-20,80);x.lineTo(20,80);x.lineTo(12,166);x.lineTo(-12,166);x.closePath();x.fill();x.restore()}
/* ---------- locandina del 1898 ---------- */
function fOtto(){var c=mk(W,H),x=c.getContext('2d'),R=L.rng(21),ik='#2b1a14';x.fillStyle='#e6cf9c';x.fillRect(0,0,W,H);for(var i=0;i<60;i++){x.fillStyle='rgba(130,80,30,'+R()*.09+')';x.beginPath();x.ellipse(R()*W,R()*H,40+R()*190,30+R()*130,R()*3,0,TAU);x.fill()}
  x.strokeStyle=ik;x.lineWidth=12;x.strokeRect(34,34,W-68,H-68);x.lineWidth=3;x.strokeRect(54,54,W-108,H-108);[[54,54,1,1],[W-54,54,-1,1],[54,H-54,1,-1],[W-54,H-54,-1,-1]].forEach(function(q){x.save();x.translate(q[0],q[1]);x.scale(q[2],q[3]);x.lineWidth=5;for(var k=0;k<3;k++){x.beginPath();x.arc(0,0,30+k*17,0,Math.PI/2);x.stroke()}x.restore()});
  testo(x,'TEATRO ADRIANO',W/2,210,110,'Ult',ik,{w:760});testo(x,'Roma, piazza Cavour',W/2,280,58,'italic Fel'.replace('italic ',''),ik);x.font='italic 58px Fel';
  x.fillStyle=ik;x.fillRect(150,312,260,5);x.fillRect(W-410,312,260,5);cetra(x,W/2,330,ik);
  testo(x,'1898',W/2,700,330,'Abr',RO,{w:760,sy:.92});x.save();x.font='italic 76px Fel';x.textAlign='center';x.fillStyle=ik;x.fillText('il teatro apre con l’opera',W/2,800);x.restore();
  x.fillStyle=ik;x.fillRect(110,836,W-220,176);usura(x,W,H,13,3600,'rgba(230,207,156,.55)');pieghe(x,W,H,9,1.2);return c}
function cetra(x,X,Yy,ik){x.save();x.translate(X,Yy);x.strokeStyle=ik;x.lineWidth=11;x.lineCap='round';x.beginPath();x.moveTo(-34,84);x.bezierCurveTo(-96,40,-48,6,-74,-34);x.moveTo(34,84);x.bezierCurveTo(96,40,48,6,74,-34);x.stroke();x.lineWidth=8;x.beginPath();x.moveTo(-64,-8);x.lineTo(64,-8);x.stroke();x.lineWidth=3;for(var i=-2;i<=2;i++){x.beginPath();x.moveTo(i*13,-6);x.lineTo(i*10,82);x.stroke()}x.fillStyle=ik;x.beginPath();x.ellipse(0,92,48,14,0,0,TAU);x.fill();x.restore()}

/* ---------- muro ---------- */
function fMuro(){var w=1500,h=2400,c=mk(w,h),x=c.getContext('2d'),R=L.rng(2),i;x.fillStyle='#1f5a63';x.fillRect(0,0,w,h);for(i=0;i<9;i++){var X=i*172-20;x.fillStyle=['#205c66','#1b525b','#256873','#1d5660'][i%4];x.fillRect(X,0,168,h);x.fillStyle='rgba(0,0,0,.45)';x.fillRect(X+166,0,7,h);x.fillStyle='rgba(255,255,255,.09)';x.fillRect(X,0,4,h);for(var k=0;k<34;k++){x.strokeStyle='rgba('+(R()<.5?'0,20,26':'150,210,215')+','+R()*.13+')';x.lineWidth=1+R()*3;var q=X+R()*164,y0=R()*h;x.beginPath();x.moveTo(q,y0);x.bezierCurveTo(q+6,y0+120,q-6,y0+260,q+3,y0+300+R()*300);x.stroke()}for(k=0;k<3;k++){x.fillStyle='rgba(0,0,0,.4)';x.beginPath();x.arc(X+84,R()*h,7,0,TAU);x.fill()}}
  // resti di vecchi manifesti
  var col=['#f7ecd2','#e2332b','#79c3d6','#f59a1d','#f7ecd2','#d65a8a','#1b2c56'];for(i=0;i<34;i++){var a=R(),X=a<.36?100+R()*210:a<.72?1190+R()*210:200+R()*1100,Yy=a<.72?R()*h:(R()<.5?120+R()*320:1620+R()*640),s=30+R()*110;x.save();x.translate(X,Yy);x.rotate((R()-.5)*.5);var p=grumo(R,s*1.5,s);x.fillStyle='#fffaf0';x.save();x.scale(1.09,1.12);x.fill(p);x.restore();x.fillStyle=col[i%7];x.fill(p);x.save();x.clip(p);x.fillStyle='rgba(20,16,20,.75)';if(i%3===1)for(k=0;k<6;k++)x.fillRect(-s*2,-s+k*s*.34,s*4,s*.09);x.restore();x.restore()}x.fillStyle='rgba(16,58,66,.52)';x.fillRect(0,0,w,h);
  x.strokeStyle='rgba(235,245,235,.10)';x.lineWidth=60;for(i=0;i<5;i++){x.beginPath();x.moveTo(170,350+i*330);x.quadraticCurveTo(750,300+i*330+R()*120,1330,380+i*330);x.stroke()}return c}
function grumo(R,a,b){var p=new Path2D(),n=64,s=R()*900;for(var i=0;i<n;i++){var t=i/n*TAU,c=Math.cos(t),q=Math.sin(t),m=Math.pow(Math.pow(Math.abs(c),5)+Math.pow(Math.abs(q),5),-.2)*(.86+fr2(i*9,s)*.34);p[i?'lineTo':'moveTo'](c*a*m,q*b*m)}p.closePath();return p}
function fr2(x,s){return (L.noise1(x/40,s)-.5)+(L.noise1(x/13,s+1)-.5)*.5}

/* ---------- strappi ---------- */
function fr(x,s){var v=0,a=1;for(var o=0;o<5;o++){v+=(L.noise1(x*Math.pow(2.1,o)/90,s+o)-.5)*a;a*=.56}return v}
function linea(y0,pend,s,amp){return function(X,off){return y0+pend*(X/W-.5)+fr(X,s)*amp+(off||0)}}
var B=[function(X,o){return -20+(o||0)},linea(270,16,1,30),linea(393,-14,2,28),linea(670,16,3,30),linea(824,-14,4,28),linea(1001,14,5,28),function(X,o){return H+20+(o||0)}];
function banda(i,j,o){var p=new Path2D(),x;for(x=-20;x<=W+20;x+=7)p.lineTo(x,B[i](x,-(o?o*(.35+L.noise1(x/34,i+20)*1.1+L.noise1(x/9,i+70)*.5):0)));for(x=W+20;x>=-20;x-=7)p.lineTo(x,B[j](x,(o?o*(.35+L.noise1(x/34,j+40)*1.1+L.noise1(x/9,j+90)*.5):0)));p.closePath();return p}
function macchia(cx,cy,a,b,s,o){var p=new Path2D(),n=90;for(var i=0;i<n;i++){var t=i/n*TAU,r=1+fr(i*22%1980,s)*.34+((i%7)-3)*.012;var A=a+(o||0)*(.4+L.noise1(i/3,s)*1.1),BB=b+(o||0)*(.4+L.noise1(i/3,s+3)*1.1);p.lineTo(cx+Math.cos(t)*A*r,cy+Math.sin(t)*BB*r)}p.closePath();return p}
// bande: 0 adriano(T2) 1 liverpool(T5) 2 nome(T6) 3 microfoni(T1) 4 data(T3) 5 unica(T4)
var REG=[{t:T2,a:0,b:1,d:[-.985,.17]},{t:T5,a:1,b:2,d:[.99,.13]},{t:T6,a:2,b:3,d:[-.99,-.12]},{t:T1,a:3,b:4,d:[.985,-.17]},{t:T3,a:4,b:5,d:[-.985,-.17]},{t:T4,a:5,b:6,d:[.985,-.17]}];
REG.forEach(function(r){r.p=banda(r.a,r.b);r.f=banda(r.a,r.b,15);r.bb=[-20,B[r.a](0)-60,W+20,B[r.b](0)+60];r.dur=.5});
var SPIA=macchia(566,540,118,86,8),SPIAf=macchia(566,540,118,86,8,-20),TS=2.12;
var BIG=(function(){var p=macchia(W/2,H/2,W*.585,H*.55,31);return p})(),BIGf=macchia(W/2,H/2,W*.585,H*.55,31,-26);
var SCR=(function(){var R=L.rng(44),o=[];REG.forEach(function(r,i){for(var k=0;k<4;k++){var X=R()*W,su=R()<.5,y=su?B[r.a](X)+6+R()*18:B[r.b](X)-6-R()*18;if(i===2)continue;if(i===0&&X<300&&!su)X+=400;o.push({i:i,x:X,y:y,p:grumo(R,14+R()*34,8+R()*13),r:(R()-.5)*.6})}});return o})();
var COP,SES,OTT,MUR,GR,pronto=false;
function via_(p,q){ // piega: p 0..1
}
function limiti(bb,d){var v=[[bb[0],bb[1]],[bb[2],bb[1]],[bb[0],bb[3]],[bb[2],bb[3]]].map(function(q){return q[0]*d[0]+q[1]*d[1]});return[Math.min.apply(0,v),Math.max.apply(0,v)]}
function semip(d,s,verso){var p=new Path2D(),n=[-d[1],d[0]],c=[d[0]*s,d[1]*s],K=3000;p.moveTo(c[0]+n[0]*K,c[1]+n[1]*K);p.lineTo(c[0]-n[0]*K,c[1]-n[1]*K);p.lineTo(c[0]-n[0]*K+d[0]*K*verso,c[1]-n[1]*K+d[1]*K*verso);p.lineTo(c[0]+n[0]*K+d[0]*K*verso,c[1]+n[1]*K+d[1]*K*verso);p.closePath();return p}
// disegna un pezzo di foglio (img) nella forma f, arricciato fino a s lungo d
function pezzo(img,forma,frangia,d,s,retro,buco){var g=G;
  g.save();g.clip(semip(d,s,1));if(buco){var q=new Path2D();q.rect(-200,-200,W+400,H+400);q.addPath(buco);g.clip(q,'evenodd')}if(frangia){g.fillStyle='#fffaf0';g.fill(frangia)}g.clip(forma);g.drawImage(img,0,0);g.restore();
}
function ricciolo(forma,d,s,retro,buco,smin){var g=G,a=1-2*d[0]*d[0],b=-2*d[0]*d[1],dd=1-2*d[1]*d[1];if(s<=smin)return;
  g.save();g.shadowColor='rgba(10,6,14,.6)';g.shadowBlur=46;g.shadowOffsetX=d[0]*18;g.shadowOffsetY=22;
  var r=new Path2D();r.addPath(forma,new DOMMatrix([a,b,b,dd,2*s*d[0],2*s*d[1]]));g.clip(semip(d,s-14,1));g.fillStyle=retro;g.fill(r);g.shadowColor='transparent';g.clip(r);
  var gr=g.createLinearGradient(d[0]*s,d[1]*s,d[0]*(s+430),d[1]*(s+430));gr.addColorStop(0,'rgba(40,24,40,.62)');gr.addColorStop(.09,'rgba(90,70,80,.25)');gr.addColorStop(.2,'rgba(255,255,255,.55)');gr.addColorStop(.42,'rgba(120,100,110,.16)');gr.addColorStop(1,'rgba(60,40,60,.30)');g.fillStyle=gr;g.fillRect(-3000,-3000,8000,8000);g.restore()}

function lettere(t){ // il nome, lettere di legno che ballano dopo la scoperta
  var g=G,s='BEATLES',w=[136,118,142,128,116,118,130],X=-0+30,tot=w.reduce(function(a,b){return a+b},0),k=(W-60)/tot,on=t>T6+.1,bt=on?Math.exp(-((t-1.14*0)%.488)*6):0;
  s.split('').forEach(function(c,i){var ww=w[i]*k,q=on?E.back(seg(t,T6+.12+i*.035,T6+.34+i*.035)):1,ro=(i%2?.03:-.03)*(on?1+bt*2.2:1);g.save();g.translate(X+ww/2,534+(on?-bt*16*(i%2?1:-.3):0));g.rotate(ro);var z=on?.6+.4*q:1;g.scale(z,z);g.fillStyle=[CR,GI,CR,CE,CR,GI,CR][i];g.font='230px Bow';g.textAlign='center';var m=g.measureText(c).width;g.scale((ww-10)/m,1.02);g.fillText(c,0,84);g.restore();X+=ww})}
function manifesto(t){var g=G;g.save();g.beginPath();g.rect(0,0,W,H);g.clip();
  if(t<T7+1.2){g.drawImage(SES,0,0);g.fillStyle=RO;g.fillRect(0,Y[2],W,Y[3]-Y[2]);if(t>T6){g.save();g.translate(W/2,532);g.fillStyle='#f04a35';for(var i=0;i<14;i++){var a=i*TAU/14+t*.35;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*700,Math.sin(a)*700);g.lineTo(Math.cos(a+.22)*700,Math.sin(a+.22)*700);g.fill()}g.restore();
      // ripulisci fuori banda
      g.drawImage(SES,0,0,W,Y[2],0,0,W,Y[2]);g.drawImage(SES,0,Y[3],W,H-Y[3],0,Y[3],W,H-Y[3])}
    lettere(t)}g.restore()}
var CIF={'millenovecentosessantacinque.':'1965.','Milleottocentonovantotto:':'1898:','ventisette':'27','ventotto':'28'},DID=PAROLE.map(function(w){return[CIF[w[0]]||w[0],w[1],w[2]]});
var cap=L.didascalie(document.getElementById('cap'),DID,{max:19}),CORI=(function(){var R=L.rng(6),o=[];for(var i=0;i<90;i++)o.push({a:-Math.PI/2+(R()-.5)*2.5,v:700+R()*1500,c:[GI,CR,CE,AR,RO,'#fff'][i%6],w:14+R()*26,h:8+R()*20,r:R()*9,rv:(R()-.5)*18,x:(R()-.5)*700});return o})();
var ORE=[[T1,80],[T2,60],[T3,40],[T4,20],[T5,0]];
function scossa(t,t0,a){return t<t0?0:Math.exp(-(t-t0)*9)*Math.sin((t-t0)*55)*a}
function bollino(X,Yy,r,num,sub,rot,k,c1,c2){var g=G;if(k<=0)return;g.save();g.translate(X,Yy);g.rotate(rot);g.scale(k,k);g.shadowColor='rgba(10,6,14,.55)';g.shadowBlur=24;g.shadowOffsetX=7;g.shadowOffsetY=13;g.fillStyle=c1||RO;g.beginPath();for(var i=0;i<=48;i++){var a=i/48*TAU,q=r*(i%2?1.05:.96);g.lineTo(Math.cos(a)*q,Math.sin(a)*q)}g.fill();g.shadowColor='transparent';g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=r*.035;g.beginPath();g.arc(0,0,r*.86,0,TAU);g.stroke();g.fillStyle=c2||'#fff';g.textAlign='center';g.font=(r*(String(num).length>2?.86:1.02))+'px Bow';g.fillText(num,0,r*(sub?.25:.36));if(sub){g.font=(r*(sub.length>6?.27:.34))+'px Pas';g.fillText(sub,0,r*.62)}g.restore()}
var bandaY=function(i){return PY+(B[REG[i].a](480)+B[REG[i].b](480))/2};
function paint(t){if(!pronto)return;var g=G;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  // camera
  var Z=[[0,1.0],[1.9,1.02,'sine'],[TS+.05,1.02],[TS+.38,1.42,'io'],[3.42,1.5,'sine'],[3.8,1.0,'io'],[T1-.1,1.02,'sine'],[T1+.45,1.2,'io'],[T2-.3,1.22,'sine'],[T2+.4,1.2,'io'],[T3-.35,1.23,'sine'],[T3+.4,1.16,'io'],[T4-.35,1.19,'sine'],[T4+.4,1.09,'io'],[T5-.3,1.11,'sine'],[T5+.4,1.2,'io'],[T6-1.2,1.23,'sine'],[T6-.06,1.42,'i'],[T6+.3,1.0,'o'],[T7-.1,1.03,'sine'],[T7+.6,1.0],[31.9,1.05,'sine'],[32.4,1.18,'io'],[34.7,1.22,'sine'],[35.1,1,'io'],[DUR,1]];
  var CY=[[0,960],[TS+.05,960],[TS+.38,PY+560,'io'],[3.42,PY+560],[3.8,960,'io'],[T1-.1,960],[T1+.45,890,'io'],[T2-.3,890],[T2+.4,810,'io'],[T3-.35,810],[T3+.4,900,'io'],[T4-.35,900],[T4+.4,958,'io'],[T5-.3,958],[T5+.4,820,'io'],[T6-1.2,820],[T6-.06,bandaY(2)+60,'i'],[T6+.3,960,'o'],[31.9,960],[32.4,PY+840,'io'],[34.7,PY+840],[35.1,960,'io'],[DUR,960]];
  var CX=[[0,540],[TS+.05,540],[TS+.38,610,'io'],[3.42,610],[3.8,540,'io'],[DUR,540]];
  var k=key(Z,t),cx=key(CX,t),cy=key(CY,t),sh=0;ORE.forEach(function(o){sh+=scossa(t,o[0]+.12,13)});sh+=scossa(t,T6+.1,30)+scossa(t,T7+.2,18)+scossa(t,TN+1.0,14)+scossa(t,TS,8);
  g.save();g.translate(540+sh*.7,960+sh);g.scale(k,k);g.rotate(Math.sin(TAU*t/DUR*3)*.004+scossa(t,T6+.1,.012));g.translate(-cx,-cy);
  g.drawImage(MUR,-210,-240);
  g.save();g.translate(PX,PY);g.shadowColor='rgba(6,14,18,.6)';g.shadowBlur=26;g.shadowOffsetX=6;g.shadowOffsetY=14;g.fillStyle='#e6cf9c';g.fillRect(0,0,W,H);g.shadowColor='transparent';
  // strato 1898
  if(t>T7-.05){g.drawImage(OTT,0,0);// parola nascosta
    var tq=32.4,sq=t>tq?Math.exp(-(t-tq)*2.2)*Math.sin((t-tq)*34)*10:0;g.save();g.translate(W/2+sq,924);g.fillStyle=GI;g.textAlign='center';g.font='136px Bow';var n=7;for(var i=0;i<n;i++){var y=Math.sin(t*7-i*.8)*7;g.fillText('?',(i-(n-1)/2)*98,48+y)}g.restore()}
  // strato 1965
  if(t<T7+1.3){var u=(t-T7)/.62;if(u<=0)manifesto(t);else{var d=[.8,.6],lm=limiti([-60,-60,W+60,H+60],d),s=lerp(lm[0],lm[1],E.io(clamp(u)));
      // resta il bordo
      g.save();var fuori=new Path2D();fuori.rect(0,0,W,H);fuori.addPath(BIGf);var tut=new Path2D();tut.rect(0,0,W,H);tut.addPath(BIG);g.save();g.beginPath();g.rect(0,0,W,H);g.clip();g.fillStyle='#fffaf0';g.fill(fuori,'evenodd');g.clip(tut,'evenodd');manifesto(T7);g.restore();
      if(u<1){g.save();g.clip(semip(d,s,1));g.clip(BIG);manifesto(T7);g.restore();}g.restore();if(u<1.0)ricciolo(BIG,d,s,'#e9dfd0',null,lm[0])}}
  else{g.save();g.beginPath();g.rect(0,0,W,H);g.clip();var f2=new Path2D();f2.rect(0,0,W,H);f2.addPath(BIGf);var t2=new Path2D();t2.rect(0,0,W,H);t2.addPath(BIG);g.fillStyle='#fffaf0';g.fill(f2,'evenodd');g.clip(t2,'evenodd');manifesto(T7);g.restore()}
  // strato giallo
  if(t<T6+.7){var spia=t>TS?E.back(seg(t,TS,TS+.16)):0;
    var viv=REG.filter(function(r){return t<r.t+r.dur});
    g.save();g.beginPath();g.rect(0,0,W,H);g.clip();
    SCR.forEach(function(s){var r=REG[s.i];if(t<r.t+.05)return;g.save();g.translate(s.x,s.y);g.rotate(s.r);g.save();g.scale(1.22,1.4);g.fillStyle='#fffaf0';g.fill(s.p);g.restore();g.fillStyle=GI;g.fill(s.p);g.restore()});
    viv.forEach(function(r){var lm=limiti(r.bb,r.d),p=clamp((t-r.t)/r.dur);r.s=p>0?lerp(lm[0],lm[1],E.io(p)):lm[0]-50;r.lm=lm;g.save();g.clip(semip(r.d,r.s,1));if(r.a===2&&spia>0){var q=new Path2D();q.rect(-200,-200,W+400,H+400);q.addPath(SPIAf);g.clip(q,'evenodd')}g.shadowColor='rgba(10,6,14,.5)';g.shadowBlur=14;g.shadowOffsetY=8;g.fillStyle='#fffaf0';g.fill(viv.length===6&&t<T1?r.p:r.f);g.restore()});
    viv.forEach(function(r){g.save();g.clip(semip(r.d,r.s,1));if(r.a===2&&spia>0){var q=new Path2D();q.rect(-200,-200,W+400,H+400);q.addPath(SPIA);g.clip(q,'evenodd')}g.clip(r.p);g.drawImage(COP,0,0);g.restore();if(r.p2!==1&&t<T1){g.save();if(r.a===2&&spia>0){var q=new Path2D();q.rect(-200,-200,W+400,H+400);q.addPath(SPIA);g.clip(q,'evenodd')}g.beginPath();var yy=B[r.b](480);g.restore()}});
    if(t<T1){g.save();if(spia>0){var q=new Path2D();q.rect(0,0,W,H);q.addPath(SPIA);g.clip(q,'evenodd')}g.drawImage(COP,0,0);g.restore()}
    g.restore();
    // pezzetto della spia che cade
    if(t>TS&&t<TS+.9){var uu=t-TS;g.save();g.translate(566+uu*240,548-uu*160+uu*uu*1500);g.rotate(uu*5);g.scale(.9,Math.cos(uu*9)*.8+.1);g.translate(-566,-548);g.fillStyle='#e9dfd0';g.shadowColor='rgba(10,6,14,.5)';g.shadowBlur=20;g.shadowOffsetY=14;g.fill(SPIA);g.restore()}
    viv.forEach(function(r){if(t>r.t)ricciolo(r.p,r.d,r.s,'#ece2d2',null,r.lm[0])})}
  // fogli dei punteggi
  if(t>34.9&&t<TN+1.1){[100,80,60,40,20,0].forEach(function(v,i){var p=E.back(seg(t,34.95+i*.085,35.15+i*.085));bollino(190+(i%3)*290,300+Math.floor(i/3)*318,146,v,'PUNTI',(i%2?.09:-.08)+Math.sin(t*3+i)*.02,p,[RO,BL,'#d6417e','#1f7a5a',AR,NE][i])});var p=E.back(seg(t,35.6,35.8));bollino(W/2,930,140,'×2','RADDOPPIO',-.06,p,GI,NE)}
  // si incolla il foglio nuovo
  if(t>TN){var d=[0,1],u=E.io(seg(t,TN,TN+1.0)),yb=u*(H+40);g.save();g.beginPath();g.rect(0,0,W,yb);g.clip();g.drawImage(COP,0,0);var gl=g.createLinearGradient(0,yb-260,0,yb);gl.addColorStop(0,'rgba(255,255,255,0)');gl.addColorStop(1,'rgba(255,255,255,'+(.5*(1-seg(t,TN+1,TN+1.5)))+')');g.fillStyle=gl;g.fillRect(0,0,W,yb);g.restore();
    if(u<1){// rotolo e spazzola
      g.save();g.shadowColor='rgba(6,10,14,.65)';g.shadowBlur=34;g.shadowOffsetY=26;var hh=96*(1-u)+26,gg=g.createLinearGradient(0,yb-14,0,yb-14+hh);gg.addColorStop(0,'#fffdf6');gg.addColorStop(.35,'#e9dfd0');gg.addColorStop(1,'#a89c8f');g.fillStyle=gg;g.fillRect(-8,yb-14,W+16,hh);g.restore()}
    }
  g.restore();
  // coriandoli
  if(t>T6+.08&&t<T6+2.6){var tt=t-T6-.08;CORI.forEach(function(c){var X=540+c.x*.4+Math.cos(c.a)*c.v*tt*Math.exp(-tt*.7),Yy=PY+530+Math.sin(c.a)*c.v*tt*Math.exp(-tt*.7)+900*tt*tt*.62;g.save();g.translate(X,Yy);g.rotate(c.r+c.rv*tt);g.scale(1,Math.cos(c.r*3+tt*11));g.fillStyle=c.c;g.fillRect(-c.w/2,-c.h/2,c.w,c.h);g.restore()})}
  g.restore();
  if(t>T6+.06&&t<T6+.3){g.fillStyle='rgba(255,250,235,'+(.75*(1-seg(t,T6+.06,T6+.3)))+')';g.fillRect(0,0,1080,1920)}
  // vignetta e grana
  var v=g.createRadialGradient(540,900,640,540,960,1240);v.addColorStop(0,'rgba(6,16,20,0)');v.addColorStop(1,'rgba(6,16,20,.55)');g.fillStyle=v;g.fillRect(0,0,1080,1920);g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.2;g.drawImage(GR,0,0,1080,1920);g.restore();
  // punteggio
  if(t>3.95&&t<34.85){var val=100,tc=-9;ORE.forEach(function(o){if(t>=o[0]+.16){val=o[1];tc=o[0]+.16}});if(t>33.9){val='×2';tc=33.9}
    var en=seg(t,3.98,4.2),mv=E.io(seg(t,6.0,6.5)),X=lerp(540,898,mv),Yy=lerp(850,372,mv),r=lerp(300,122,mv),out=1-seg(t,34.62,34.82),hit=tc>0?Math.exp(-(t-tc)*6):0;
    if(t>T6-.1&&t<33.9)out*=1-seg(t,T6-.05,T6+.1);if(t>=33.9)out=seg(t,33.86,34.0)*(1-seg(t,34.62,34.82));if(t>=33.9){X=540;Yy=560;r=230}
    bollino(X,Yy,r,val,t>=33.9?null:val===0?'PUNTI':'PUNTI',-.08+hit*.35*Math.sin((t-tc)*30),E.back(en)*(out>0?E.back(clamp(out)):0)*(1+hit*.35),val==='×2'?GI:val<=20?NE:RO,val==='×2'?NE:'#fff');
    if(tc>0&&t<tc+.95&&t<T6){var uu=t-tc;g.save();g.globalAlpha=1-seg(t,tc+.6,tc+.95);g.translate(X-190,Yy+20+uu*70);g.rotate(-.1);g.font='110px Bow';g.textAlign='center';g.lineJoin='round';g.lineWidth=22;g.strokeStyle=NE;g.strokeText('−20',0,0);g.fillStyle=GI;g.fillText('−20',0,0);g.restore()}}
  cap(t)}
window.PAINT=paint;
var s={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s.t)}});tl.to(s,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function avvia(){var im=document.querySelector('#imgs img');if(!im.complete||!im.naturalWidth)return setTimeout(avvia,30);COP=fCopre();SES=fSessanta(im);OTT=fOtto();MUR=fMuro();GR=new Image();GR.onload=function(){pronto=true;paint(s.t)};GR.src='assets/grana.png'}
Promise.all(['40px Alf','40px Ult','40px Pas','40px Bow','40px Abr','italic 40px Fel','800 40px Bri'].map(function(f){return document.fonts.load(f,'Aè1?')})).then(avvia,avvia);
})();
