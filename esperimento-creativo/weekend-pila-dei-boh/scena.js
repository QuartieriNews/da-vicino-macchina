(function(){
var L=LAB,E=L.E,key=L.key,seg=L.seg,clamp=L.clamp,lerp=L.lerp,DUR=33.6,TAU=Math.PI*2,FPS=30;
var cv=document.getElementById('c'),g=cv.getContext('2d');g.imageSmoothingQuality='high';
function mk(w,h){var c=document.createElement('canvas');c.width=Math.round(w);c.height=Math.round(h);return c}
var IN='#1a1030',LI='#c9b6ff',TO='#ff5a3c',CR='#fff4dc',BU='#ffd54a',COL={marta:['#e8368f','#fff'],dario:['#3346e8','#fff'],ilaria:['#ffd54a','#1a1030'],pagina:['#ff5a3c','#fff']};
var T=function(v,w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][3]===v&&PAROLE[i][0].toLowerCase().indexOf(w)===0&&n--===0)return PAROLE[i][1];throw new Error('ancora '+v+' '+w)};
var tCiao=T('wk-pagina','ciao')-.05,tCi=T('wk-pagina','ci',1),tE1=T('wk-pagina','sabato')-.15,tGif=T('wk-pagina','giftl'),tOpi=T('wk-pagina',"all'opificio"),tReg=T('wk-pagina','regali'),tCosta=T('wk-dario','quanto')-.05,tLo=T('wk-pagina','lo'),tSera=T('wk-marta','e')-.05,tJ=T('wk-pagina','casa')-.12,tS2=T('wk-pagina','sabato',1),tD2=T('wk-pagina','domenica',1),tSto=T('wk-ilaria','jazz')-.05,tDec=T('wk-marta','abbiamo')-.05,tVen=T('wk-marta','in'),tBoh=31.0,tMan=T('wk-pagina','mandalo')-.1,tLoop=33.05;
(function(){PAROLE.forEach(function(w){if(w[3]==='wk-pagina'&&w[0]==='Ci')tCi=w[1]})})();

/* ---------- fumetto morbido ---------- */
function rr(c,x,y,w,h,r){c.beginPath();c.roundRect(x,y,w,h,r)}
function fumetto(s,chi,fs,nome,w,h){var m=40,c=mk(w+2*m,h+2*m+30),x=c.getContext('2d'),C=COL[chi],r=Math.min(w,h)*.42;x.translate(m,m);
  function forma(){x.beginPath();x.roundRect(0,0,w,h,r);var d=chi==='dario'?1:-1,bx=chi==='dario'?w-r*.9:r*.9;x.moveTo(bx-d*46,h-6);x.quadraticCurveTo(bx+d*6,h+8,bx+d*46,h+26);x.quadraticCurveTo(bx+d*34,h-10,bx+d*30,h-34);x.closePath()}
  x.save();x.shadowColor='rgba(26,16,48,.38)';x.shadowBlur=22;x.shadowOffsetY=12;x.fillStyle=C[0];forma();x.fill();x.restore();x.save();forma();x.clip();
  var gr=x.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(255,255,255,.42)');gr.addColorStop(.22,'rgba(255,255,255,.08)');gr.addColorStop(.62,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(26,10,60,.34)');x.fillStyle=gr;x.fillRect(-10,-10,w+60,h+60);x.fillStyle='rgba(255,255,255,.55)';x.beginPath();x.ellipse(r*.95,h*.13+6,r*.62,Math.max(5,h*.035),-.06,0,TAU);x.fill();x.restore();
  x.fillStyle=C[1];x.textAlign='center';var R=s.split('\n'),lh=fs*1.02,y0=h/2+(nome?fs*.2:0)-(R.length-1)*lh/2+fs*.33;x.font='800 '+fs+'px Bri';x.letterSpacing=(-fs*.03)+'px';R.forEach(function(q,i){x.fillText(q,w/2,y0+i*lh)});if(nome){x.letterSpacing='0px';x.font='600 '+Math.round(fs*.38)+'px Bri';x.globalAlpha=.85;x.fillText(nome,w/2,fs*.62)}c.m=m;c.w0=w;c.h0=h;return c}
function posa(c,x,y,a,sx,sy){g.save();g.translate(x,y);g.rotate(a||0);g.scale(sx===undefined?1:sx,sy===undefined?(sx===undefined?1:sx):sy);g.drawImage(c,-c.w0/2-c.m,-c.h0/2-c.m);g.restore()}
var SPR=[],CHAT={};
function misura(s,fs){g.font='800 '+fs+'px Bri';var w=0;s.split('\n').forEach(function(r){w=Math.max(w,g.measureText(r).width)});return w}
function prepara(){FISICA.pila.forEach(function(b,i){SPR[i]=fumetto(b.s,b.c,b.fs,b.n,b.w,b.h)});
  function ch(k,s,chi,fs,nome){var w=misura(s,fs)+fs*1.15,h=s.split('\n').length*fs*1.05+fs*1.0+(nome?fs*.42:0);CHAT[k]=fumetto(s,chi,fs,nome,w,h)}
  ch('costa','Quanto costa?','dario',86,'Dario');ch('sera','E la sera?','marta',98,'Marta');ch('sto','Jazz? Ci sto!','ilaria',98,'Ilaria');ch('dec','Abbiamo\ndeciso.','marta',150,'Marta');ch('ven','In venti secondi!','marta',84);ch('boh','Boh.','dario',150,'Dario');ch('mini1','Boh.','dario',74);ch('mini2','Mah.','ilaria',74);ch('mini3','Boh.','marta',74);ch('mini4','Idem.','ilaria',66)}
function pop(k,t,t0,t1,x,y,a,s){if(t<t0||t>t1+.25)return;s=s||1;var p=E.back(seg(t,t0,t0+.24)),q=1-E.i(seg(t,t1,t1+.22)),u=t-t0,w=Math.exp(-u*5)*Math.sin(u*26)*.07;posa(CHAT[k],x,y+(1-q)*200,a+Math.sin(t*3)*.012,s*p*q*(1+w),s*p*q*(1-w))}

/* ---------- fondo, contatore ---------- */
function sfondo(c1,c2){g.fillStyle=c1;g.fillRect(0,0,1080,1920);g.fillStyle=c2;for(var y=0;y<17;y++)for(var x=0;x<10;x++){g.beginPath();g.arc(x*120+(y%2)*60,y*120,9,0,TAU);g.fill()}}
function txt(s,x,y,sz,col,o){o=o||{};g.save();g.translate(x,y);if(o.r)g.rotate(o.r);if(o.k!==undefined)g.scale(o.k,o.k);g.font=(o.f||'800')+' '+sz+'px '+(o.ff||'Bri');g.letterSpacing=(o.ls===undefined?-sz*.03:o.ls)+'px';g.textAlign=o.al||'center';if(o.st){g.lineJoin='round';g.lineWidth=o.sw||20;g.strokeStyle=o.st;g.strokeText(s,0,0)}g.fillStyle=col;g.fillText(s,0,0);g.restore()}
function lavagna(t,num,label,msg,ore,al){g.save();g.globalAlpha=al===undefined?1:al;txt(ore,540,322,50,IN,{f:'600'});g.save();g.translate(540,1010);var k=num===1?1+.14*Math.exp(-(t-tVen)*4)*Math.cos((t-tVen)*18):1;g.scale(k,k);g.font='920px Bow';g.textAlign='center';g.fillStyle=num===1?BU:'#ab92f2';g.fillText(num,num===1?-10:0,190);g.restore();txt(label,540,1300,104,num===1?IN:'#8c70e0');if(msg)txt(msg,540,1376,54,'#8c70e0',{f:'600'});g.restore()}
var BIP=[];function nmsg(t){var n=0;FISICA.pila.forEach(function(b){if(b.t0!==undefined?t>=b.t0-.2:t>=b.t)n++});return n}

function pila(t){var i=Math.min(FISICA.pila[0].f.length-1,t*FPS),a=Math.floor(i),u=i-a;FISICA.pila.forEach(function(b,k){var p=b.f[a],q=b.f[Math.min(a+1,b.f.length-1)];if(!p){if(b.primo){var d=1+Math.exp(-t*5)*Math.sin(t*24)*.05*(t>0?1:0);var par=t>.1&&t<1.35?1+.018*Math.abs(Math.sin(t*17)):1;posa(SPR[k],b.x,b.y+Math.sin(t*2.6)*6,Math.sin(t*2)*.012,1.0*par*d)}return}if(!q)q=p;var x=lerp(p[0],q[0],u),y=lerp(p[1],q[1],u),r=lerp(p[2],q[2],u);if(y>2300||y<-500||x<-600||x>1700)return;var v=Math.hypot(q[0]-p[0],q[1]-p[1]),st=Math.min(.10,v/900);posa(SPR[k],x,y,r,1-st*.5,1+st*.4)})}

/* ---------- regali ---------- */
var GC=[['#ff5a3c','#ffd54a'],['#3346e8','#fff4dc'],['#1fa37a','#ffd54a'],['#e8368f','#fff4dc'],['#ffd54a','#e8368f'],['#8c5cf0','#fff4dc']];
function regalo(x,y,a,w,h,k){var c=GC[k%6];g.save();g.translate(x,y);g.rotate(a);g.fillStyle=c[0];rr(g,-w/2,-h/2,w,h,9);g.fill();g.save();g.clip();if(k%3===0){g.fillStyle='rgba(255,255,255,.28)';for(var i=0;i<5;i++)for(var j=0;j<5;j++){g.beginPath();g.arc(-w/2+12+i*w/4.2,-h/2+12+j*h/4.2,7,0,TAU);g.fill()}}else if(k%3===1){g.fillStyle='rgba(255,255,255,.22)';for(i=-4;i<8;i++){g.save();g.translate(-w/2+i*40,-h/2);g.rotate(.5);g.fillRect(0,-60,14,h*2+80);g.restore()}}var gr=g.createLinearGradient(-w/2,0,w/2,0);gr.addColorStop(0,'rgba(255,255,255,.22)');gr.addColorStop(.5,'rgba(255,255,255,0)');gr.addColorStop(1,'rgba(26,10,50,.32)');g.fillStyle=gr;g.fillRect(-w/2,-h/2,w,h);g.restore();
  g.fillStyle=c[1];g.fillRect(-13,-h/2,26,h);g.fillRect(-w/2,-h*.12-11,w,22);[-1,1].forEach(function(d){g.beginPath();g.moveTo(0,-h/2+2);g.bezierCurveTo(d*20,-h/2-52,d*74,-h/2-46,d*56,-h/2-12);g.bezierCurveTo(d*44,-h/2+6,d*16,-h/2+4,0,-h/2+2);g.fill()});g.fillStyle=IN;g.globalAlpha=.16;g.beginPath();g.arc(0,-h/2+1,10,0,TAU);g.fill();g.restore()}
function scheda(y,h,col){g.save();g.shadowColor='rgba(26,10,50,.42)';g.shadowBlur=50;g.shadowOffsetY=26;g.fillStyle=col;rr(g,-470,y,940,h,64);g.fill();g.restore()}
function pillola(s,x,y,sz,bg,col,k){if(k<=0)return;g.save();g.translate(x,y);g.scale(k,k);g.font='800 '+sz+'px Bri';g.letterSpacing=(-sz*.03)+'px';var w=g.measureText(s).width+sz*.95;g.fillStyle=bg;rr(g,-w/2,-sz*.76,w,sz*1.42,sz*.7);g.fill();g.fillStyle=col;g.textAlign='center';g.fillText(s,0,sz*.29);g.restore()}
var P=function(t,a,d){return E.back(seg(t,a,a+(d||.28)))};
function evento1(t){var en=P(t,tE1,.45),es=E.i(seg(t,tJ-.25,tJ+.05));g.save();g.translate(540-es*1300,(1-en)*1500);g.rotate((1-en)*.12-es*.14);scheda(330,1070,CR);
  // finestra dei regali
  g.save();rr(g,-430,470,860,540,40);g.fillStyle='#ffd9c4';g.fill();g.clip();g.fillStyle='rgba(255,90,60,.16)';for(var i=0;i<20;i++){g.save();g.translate(0,1010);g.rotate(-Math.PI+i*Math.PI/20+t*.03);if(i%2)g.beginPath(),g.moveTo(0,0),g.lineTo(1300,-100),g.lineTo(1300,100),g.fill();g.restore()}
  // lucine
  g.strokeStyle='#1a1030';g.lineWidth=5;g.beginPath();g.moveTo(-440,500);g.quadraticCurveTo(-215,590,0,500);g.quadraticCurveTo(215,590,440,500);g.stroke();for(i=0;i<16;i++){var u=(i%8+.5)/8,s0=i<8?-440:0,X=s0+u*440,Y=500+90*2*u*(1-u)*1.0+14,on=(i+Math.floor(t*4.1))%3!==0;g.save();if(on){g.shadowColor='#ffd54a';g.shadowBlur=26}g.fillStyle=on?['#ffd54a','#ff5a3c','#3346e8','#1fa37a'][i%4]:'#cdb5a5';g.beginPath();g.ellipse(X,Y,11,16,0,0,TAU);g.fill();g.restore()}
  var i0=clamp((t-FISICA.r0)*FPS,0,FISICA.reg[0].f.length-1.001),a=Math.floor(i0),v=i0-a;FISICA.reg.forEach(function(b){var p=b.f[a],q=b.f[a+1]||p;if(!p)return;regalo(lerp(p[0],q[0],v)-540,lerp(p[1],q[1],v),lerp(p[2],q[2],v),b.w,b.h,b.k)});g.restore();
  pillola('SAB 12 + DOM 13 DIC',-150,408,52,IN,'#fff',P(t,tE1+.25));pillola('10 – 20',300,408,56,TO,'#fff',P(t,T('wk-pagina','dalle')-.05));
  var k=P(t,tGif-.08,.3);if(k>0){g.save();g.translate(0,1130);g.scale(k,k);g.font='118px Bow';g.textAlign='center';var w=g.measureText('GIFTLANDino').width;g.scale(Math.min(1,850/w),1);g.fillStyle=TO;g.fillText('GIFTLANDino',0,16);g.restore()}
  if(t>tOpi-.1){g.globalAlpha=seg(t,tOpi-.1,tOpi+.1);txt('Opificio ItaliaCamp',0,1226,72,IN);txt('via Luigi Pierantoni 2',0,1290,50,'#6b5a86',{f:'600'});g.globalAlpha=1}
  if(t>tReg-.1){g.globalAlpha=seg(t,tReg-.1,tReg+.1);txt('regali originali e sostenibili',0,1358,48,TO,{f:'800'});g.globalAlpha=1}
  // bollo ingresso
  var b=P(t,tLo-.05,.26);if(b>0){g.save();g.translate(190,790);g.rotate(-.13+Math.exp(-(t-tLo)*5)*Math.sin((t-tLo)*24)*.2);g.scale(b*1.12,b*1.12);g.shadowColor='rgba(26,10,50,.45)';g.shadowBlur=26;g.shadowOffsetY=16;g.fillStyle=BU;g.beginPath();for(i=0;i<=40;i++){var an=i/40*TAU,q=230*(i%2?1.045:.965);g.lineTo(Math.cos(an)*q,Math.sin(an)*q)}g.fill();g.shadowColor='transparent';txt('INGRESSO:',0,-66,56,IN);txt('LO DECIDI',0,20,82,TO);txt('TU',0,124,118,TO);g.restore()}
  g.restore()}
function batt(t){var b=(t-20.49-.0)%.4878;if(b<0)b+=.4878;return Math.exp(-b*7)}function bn(t){return Math.floor((t-20.49)/.4878)}
function tasti(x,y,w,h,t){var n=14,k=w/n,b=bn(t);for(var i=0;i<n;i++){var giu=((i*5+b*3)%14<3)?batt(t):0;g.fillStyle=giu>.25?BU:'#fff';rr(g,x+i*k+2,y+giu*14,k-4,h,[0,0,12,12]);g.fill()}for(i=0;i<n-1;i++){if([2,6,9,13].indexOf(i)>=0)continue;var gg=((i*3+b*5)%11<2)?batt(t):0;g.fillStyle=gg>.25?TO:IN;rr(g,x+(i+1)*k-k*.29,y-4+gg*10,k*.58,h*.6,[0,0,8,8]);g.fill()}}
function nota(x,y,s,a,c,d){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.fillStyle=c;g.beginPath();g.ellipse(-16,34,17,12,-.4,0,TAU);g.fill();g.fillRect(-4,-34,7,68);if(d){g.beginPath();g.ellipse(38,26,17,12,-.4,0,TAU);g.fill();g.fillRect(50,-42,7,68);g.beginPath();g.moveTo(-4,-36);g.lineTo(57,-46);g.lineTo(57,-24);g.lineTo(-4,-14);g.fill()}else{g.beginPath();g.moveTo(3,-34);g.quadraticCurveTo(34,-18,24,14);g.quadraticCurveTo(22,-8,3,-10);g.fill()}g.restore()}
function occhiali(x,y,a,s){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.fillStyle='#120a22';[-46,46].forEach(function(d){rr(g,d-40,-22,80,46,[8,8,24,24]);g.fill();g.fillStyle='rgba(255,255,255,.5)';g.fillRect(d-26,-14,18,7);g.fillStyle='#120a22'});g.fillRect(-14,-20,28,10);g.restore()}
function evento2(t){var en=P(t,tJ,.42),es=E.i(seg(t,tSto+.55,tSto+.95)),im=document.querySelector('#imgs img'),bt=batt(t);
  // fumetti ballerini
  [['mini1',120,1360],['mini2',345,1392],['mini3',585,1372],['mini4',800,1392],['mini1',985,1352]].forEach(function(q,i){var e=P(t,tJ+.3+i*.08,.3)*(1-es);if(e<=0)return;var d=(bn(t)+i)%2?1:-1,x=q[1],y=q[2]-bt*34*(i%2?1:.5),a=d*.13*Math.sin(clamp(((t-20.49)%.4878)/.4878)*Math.PI);posa(CHAT[q[0]],x,y,a,e*1.12)});
  if(!es)for(var i=0;i<7;i++){var u=((t-tJ)*.42+i/7)%1;if(t<tJ+.4+i*.1)continue;nota(90+((i*337)%900),1500-u*1300,1.5,Math.sin(t*3+i)*.3,['#ffd54a','#fff','#ff5a3c'][i%3],i%2);}
  g.save();g.translate(540+es*1300,(1-en)*1500);g.rotate((en-1)*.12+es*.14);var bo=1+bt*.008;g.translate(0,800);g.scale(bo,bo);g.translate(0,-800);scheda(330,960,CR);
  g.save();rr(g,-430,470,860,360,40);g.clip();var z=1.02+seg(t,tJ,tSto+.6)*.10;g.drawImage(im,-430*z-20,650-239*z,860*z,860*z*833/1500);g.restore();g.fillStyle='rgba(26,16,48,.82)';rr(g,84,784,334,38,12);g.fill();txt('Foto: Lalupa, CC BY-SA 4.0',251,811,24,'#fff4dc',{f:'600',ls:0});
  pillola('SAB 12 + DOM 13 DIC',-150,408,52,IN,'#fff',P(t,tJ+.2));
  var k=P(t,tJ+.1,.3);g.save();g.translate(0,906);g.scale(k,k);g.font='104px Bow';g.textAlign='center';g.fillStyle='#e8368f';var w=g.measureText('CASA DEL JAZZ').width;g.scale(Math.min(1,850/w),1);g.fillText('CASA DEL JAZZ',0,18);g.restore();
  txt('viale di Porta Ardeatina 55',0,972,44,'#6b5a86',{f:'600'});
  [[tS2,'SAB','19:30','la voce di','Martha Deribe',1056],[tD2,'DOM','18:00','il trio di','Cesare Mangiocavallo',1166]].forEach(function(q){var p=E.o(seg(t,q[0]-.1,q[0]+.2));if(p<=0)return;g.save();g.translate((1-p)*-700,0);g.fillStyle=q[1]==='SAB'?'#3346e8':TO;rr(g,-430,q[5]-50,290,100,30);g.fill();txt(q[1]+' '+q[2],-285,q[5]+20,54,'#fff');txt(q[3],-116,q[5]-10,38,'#6b5a86',{al:'left',f:'600',ls:0});txt(q[4],-116,q[5]+38,q[4].length>16?50:56,IN,{al:'left'});g.restore()});
  g.save();rr(g,-470,330,940,960,64);g.clip();tasti(-470,1232,940,66,t);g.restore();
  g.restore();
}
function coriandoli(t,t0){var u=t-t0;if(u<0||u>2.4)return;var R=L.rng(8);for(var i=0;i<100;i++){var a=-Math.PI/2+(R()-.5)*2.6,v=900+R()*1500,k=u*Math.exp(-u*.6),x=540+Math.cos(a)*v*k,y=900+Math.sin(a)*v*k+760*u*u,w=14+R()*22,r=R()*9+u*(R()-.5)*20,c=['#ff5a3c','#ffd54a','#3346e8','#fff','#e8368f','#1fa37a'][i%6];g.save();g.translate(x,y);g.rotate(r);g.scale(1,Math.cos(r*2+u*9));g.fillStyle=c;g.fillRect(-w/2,-6,w,13);g.restore()}}
function aereo(x,y,a,s){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.shadowColor='rgba(26,10,50,.4)';g.shadowBlur=20;g.shadowOffsetY=16;g.fillStyle='#fff';g.beginPath();g.moveTo(130,0);g.lineTo(-110,-86);g.lineTo(-58,0);g.lineTo(-110,86);g.closePath();g.fill();g.shadowColor='transparent';g.fillStyle='#d9ccff';g.beginPath();g.moveTo(130,0);g.lineTo(-58,0);g.lineTo(-110,86);g.closePath();g.fill();g.fillStyle='#a88df0';g.beginPath();g.moveTo(130,0);g.lineTo(-58,0);g.lineTo(-76,48);g.closePath();g.fill();g.restore()}
function scossa(t,t0,a){return t<t0?0:Math.exp(-(t-t0)*8)*Math.sin((t-t0)*52)*a}

var GR,pronto=false,CIF={'dieci':'10','venti:':'20:','GiftLandìno,':'GIFTLANDino,','Derìbe.':'Deribe.','sei,':'18,'},DID=[];
PAROLE.forEach(function(w,i){if(w[3]!=='wk-pagina')return;if(w[0]==='sette'){DID.push(['19:30,',w[1],PAROLE[i+2][2]]);return}if(i>0&&PAROLE[i-1][0]==='sette'||i>1&&PAROLE[i-2][0]==='sette')return;DID.push([CIF[w[0]]||w[0],w[1],w[2]])});
var cap=L.didascalie(document.getElementById('cap'),DID,{max:18});
function paint(t){if(!pronto)return;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;var boom=tCi,sh=scossa(t,boom+.02,34)+scossa(t,tVen-.0,14)+scossa(t,tLo,12)+scossa(t,tBoh+.05,10);g.save();g.translate(sh*.7,sh);
  // fondi con cambio a cerchio
  sfondo(LI,'rgba(140,112,224,.30)');
  if(t<boom+.4){var n=nmsg(t),min=Math.round(lerp(14,178,Math.pow(clamp(t/6.95),1.7))),h=20+Math.floor((min+60)/60),m=(min+60)%60;lavagna(t,0,'DECISIONI',n+(n===1?' messaggio':' messaggi'),'giovedì, ore '+h+':'+(m<10?'0':'')+m)}
  function cerchio(t0,col,punti,cx,cy){if(t<t0)return;var r=E.o(seg(t,t0,t0+.42))*1500;g.save();g.beginPath();g.arc(cx,cy,r,0,TAU);g.clip();sfondo(col,punti);g.restore()}
  if(t>=boom&&t<tDec+.5)cerchio(boom+.02,TO,'rgba(255,255,255,.16)',540,900);
  if(t>=tJ-.1&&t<tDec+.5)cerchio(tJ-.1,'#2b1465','rgba(255,213,74,.20)',540,1250);
  if(t>=tDec-.05){cerchio(tDec-.05,LI,'rgba(140,112,224,.30)',540,900)}
  // pila
  if(t<boom+1.35){var fr=t>6.95&&t<boom?1:0;pila(t);if(t>6.9&&t<boom){g.fillStyle='rgba(26,16,48,'+.42*seg(t,6.9,7.1)+')';g.fillRect(-60,-60,1200,2040)}}
  // la pagina arriva
  if(t>6.85&&t<tCiao+.02){var p=P(t,6.88,.2);g.save();g.translate(540,820);g.scale(p,p);g.shadowColor='rgba(26,10,50,.5)';g.shadowBlur=40;g.shadowOffsetY=20;g.fillStyle='#fff';rr(g,-170,-84,340,168,84);g.fill();g.shadowColor='transparent';for(var i=0;i<3;i++){g.fillStyle=TO;g.beginPath();g.arc((i-1)*84,-Math.max(0,Math.sin(t*16-i*1.1))*30+8,25,0,TAU);g.fill()}g.restore()}
  if(t>=tCiao&&t<boom+1.02){var q=P(t,tCiao,.26),ex=E.i(seg(t,boom+.72,boom+1.0)),sl=t>=boom;g.save();g.translate(540,820-ex*1500);var im2=sl?1+.22*Math.exp(-(t-boom)*7)*Math.cos((t-boom)*22):1,tk=t<boom?1+.015*Math.abs(Math.sin(t*15)):1;g.scale(q*im2*tk,q*im2*tk);g.rotate(sl?-.05:-.02);g.shadowColor='rgba(26,10,50,.5)';g.shadowBlur=60;g.shadowOffsetY=30;g.fillStyle='#fff';rr(g,-450,-270,900,540,150);g.fill();g.shadowColor='transparent';g.beginPath();g.fillStyle='#fff';g.moveTo(-300,240);g.quadraticCurveTo(-340,330,-420,360);g.quadraticCurveTo(-260,350,-180,250);g.fill();
    if(!sl){txt('Garbatella',0,-138,64,TO);txt(t<T('wk-pagina','sono')-.05?'Ciao.':'Sono Garbatella',0,t<T('wk-pagina','sono')-.05?90:20,t<T('wk-pagina','sono')-.05?190:112,IN);if(t>=T('wk-pagina','sono')-.05)txt('da vicino.',0,140,132,IN)}
    else{txt('CI PENSO',0,-26,158,TO,{ff:'Bow',f:'400',ls:-6});g.save();txt('IO.',0,196,250,IN,{ff:'Bow',f:'400',ls:-6});g.restore()}g.restore()}
  if(t>tE1-.05&&t<tJ+.1)evento1(t);
  pop('costa',t,tCosta,tLo+.5,335,640,-.06);pop('sera',t,tSera,tJ+.1,540,1225,-.03,1.2);
  if(t>tJ-.02&&t<tSto+1.0)evento2(t);
  pop('sto',t,tSto,tDec-.05,560,860,-.05,1.25);
  if(t>=tDec&&t<tLoop+.1){var o=1-seg(t,tMan-.05,tMan+.15);if(o>0)lavagna(t,t<tVen?0:1,t<tVen?'DECISIONI':'DECISIONE',null,'',o);pop('dec',t,tDec,tBoh-.12,540,520,-.04,.82);pop('ven',t,tVen,tBoh-.12,560,1440,.02,1.15);coriandoli(t,tVen);pop('boh',t,tBoh,tMan+.02,540,760,.06,1.35)}
  // mandalo
  if(t>tMan-.05&&t<tLoop+.25){var es=E.i(seg(t,tLoop-.02,tLoop+.22));g.save();g.translate(0,-es*1700);var R=[['MANDALO',620,190,TO,'mandalo'],['al gruppo',790,150,IN,'al'],['che non decide',950,136,IN,'che'],['MAI.',1180,250,TO,'mai.']];R.forEach(function(q,i){var t0=i===0?tMan:T('wk-pagina',q[4],i===1?1:0);if(i===1)PAROLE.forEach(function(w){if(w[3]==='wk-pagina'&&w[0]==='al')t0=w[1]});if(i===2)PAROLE.forEach(function(w){if(w[3]==='wk-pagina'&&w[0]==='che')t0=w[1]});var p=P(t,t0-.05,.2);if(p<=0)return;txt(q[0],540,q[1],q[2],q[3],{k:p,ff:i%3===0?'Bow':'Bri',f:i%3===0?'400':'800',st:'#fff',sw:26,r:i%2?.012:-.015})});g.restore();
    var u=E.io(seg(t,tMan+.1,tLoop+.2));aereo(lerp(-200,1300,u),1360-Math.sin(u*Math.PI)*260-u*200,-.35+u*.3,1.25)}
  // di nuovo il primo messaggio: il giro ricomincia
  if(t>tLoop-.02){var al=seg(t,tLoop,tLoop+.2);lavagna(t,0,'DECISIONI','1 messaggio','giovedì, ore 21:14',al);var b0=FISICA.pila.filter(function(b){return b.primo})[0],k0=FISICA.pila.indexOf(b0),pz=P(t,tLoop+.1,.34);if(pz>0)posa(SPR[k0],b0.x,b0.y+(1-pz)*-900,0,1)}
  g.restore();
  var v=g.createRadialGradient(540,940,700,540,960,1280);v.addColorStop(0,'rgba(26,10,60,0)');v.addColorStop(1,'rgba(26,10,60,.34)');g.fillStyle=v;g.fillRect(0,0,1080,1920);g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.10;g.drawImage(GR,0,0,1080,1920);g.restore();cap(t)}
window.PAINT=paint;
var s={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s.t)}});tl.to(s,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function avvia(){var im=document.querySelector('#imgs img');if(!im.complete||!im.naturalWidth)return setTimeout(avvia,30);prepara();GR=new Image();GR.onload=function(){pronto=true;paint(s.t)};GR.src='assets/grana.png'}
Promise.all(['40px Bow','800 40px Bri','600 40px Bri'].map(function(f){return document.fonts.load(f,'Aè1?')})).then(avvia,avvia);
})();
