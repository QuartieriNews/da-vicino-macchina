(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,TAU=Math.PI*2,PI=Math.PI,g,B={};
var CR='#fbf1da',INK='#1c1016',GI='#f3b73b',RO='#c9302a',BO='#fdf6e6',BL='#24365e',VE='#2f6b3a',OR='#e59a22',per=C.persona;
function W(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0]===w&&n--===0)return PAROLE[i][1];throw new Error('W '+w)}
function box(x,y,w,h,c,b,r){b=b===undefined?8:b;if(b){g.fillStyle=BO;g.beginPath();g.roundRect(x-b,y-b,w+2*b,h+2*b,(r||0)+b*.6);g.fill()}g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r||0);g.fill()}
function sag(p,c,w){if(typeof p==='string')p=P(p);g.lineJoin='round';g.lineCap='round';g.strokeStyle=BO;g.lineWidth=w||16;g.stroke(p);g.fillStyle=c;g.fill(p)}
function fil(p,c){g.fillStyle=c;g.fill(P(p))}
function lin(p,c,w){g.lineCap='round';g.lineJoin='round';g.strokeStyle=c;g.lineWidth=w;g.stroke(P(p))}
function cer(x,y,r,c,w){var p=new Path2D();p.arc(x,y,r,0,TAU);sag(p,c,w)}
function tondo(x,y,r,c){g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
function a(x,y,s,f,r,sy){g.save();g.translate(x,y);if(r)g.rotate(r);g.scale(s,s*(sy===undefined?1:sy));f();g.restore()}
function cielo(c1,c2){var gr=g.createLinearGradient(0,0,0,1150);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(-1600,-900,8200,4200)}
function onde(x0,x1,y,t,n,o){o=o||{};var K=['#5fa8a4','#4a9298','#3a7d8a','#2f6a7b','#26586b'];for(var i=0;i<(n||5);i++)C.striscia(x0,x1,y+i*(o.p||105),1200,(o.c||K)[i%5],C.festone(150-i*6,20+i*3,(i%2?-1:1)*t*(34+i*9)+i*60),{st:14,om:.16})}
function albero(c,l){return C.sprite(340,460,function(x){C.ritaglia(x,[[P('M150 456 C160 360 156 300 146 220 L196 220 C186 300 184 360 194 456 Z'),'#6b4630'],[P('M40 236 C-10 200 6 128 60 118 C56 50 130 20 172 48 C222 10 300 50 288 116 C342 134 346 210 296 236 C270 284 70 284 40 236 Z'),c]],15);x.fillStyle=l||'rgba(255,255,220,.16)';[[110,120,44],[210,100,38],[250,186,34],[90,196,30]].forEach(function(q){x.beginPath();x.ellipse(q[0],q[1],q[2],q[2]*.45,-.4,0,TAU);x.fill()})},{s:1})}
function targa(u,b){return C.sprite(760,330,function(x){C.ritaglia(x,[[P('M14 14 L746 14 L746 316 L14 316 Z'),'#f4f1ea']],18);x.strokeStyle='#2a1a2c';x.lineWidth=8;x.strokeRect(40,40,680,250);x.fillStyle='#2a1a2c';x.textAlign='center';x.font='700 38px Osw';x.letterSpacing='14px';x.fillText('S·P·Q·R',387,98);x.letterSpacing='0px';x.font='72px Abr';x.fillText(u,380,176);x.font='100px Abr';var w=x.measureText(b).width;x.save();x.translate(380,268);x.scale(Math.min(1,630/w),1);x.fillText(b,0,0);x.restore();x.fillStyle='#8a7f78';[[58,58],[702,58],[58,272],[702,272]].forEach(function(q){x.beginPath();x.arc(q[0],q[1],8,0,TAU);x.fill()})},{s:1})}
function iride(cx,cy,r,f){if(r>=1450){f();return}if(r<=0)return;g.save();g.fillStyle=BO;g.beginPath();g.arc(cx,cy,r+16,0,TAU);g.fill();g.beginPath();g.arc(cx,cy,r,0,TAU);g.clip();f();g.restore()}
function zo(cx,cy,z,f){g.save();g.translate(540,860);g.scale(z,z);g.translate(-cx,-cy);f();g.restore()}
function foglio(p,d,f){if(p>=1){f();return}if(p<=0)return;var x=(1-p)*1240*d;g.save();g.fillStyle='rgba(28,10,30,.35)';g.fillRect(x-(d>0?46:-1080),0,46,1920);g.fillStyle=BO;g.fillRect(x-(d>0?18:0),0,1098,1920);g.beginPath();g.rect(x,0,1080,1920);g.clip();g.translate(x,0);f();g.restore()}
function st(tx,b,c,x,y,z,o){var t=B.t;C.strip(tx,x,y,z,Object.assign({a:seg(t,b-.06,b+.16)*(1-seg(t,c-.16,c-.02))},o||{}))}
function occhi(d,y,r,sx,sy,t,k){var bl=((t+(k||0)*.77)%3)>2.86?.1:1;[-d,d].forEach(function(z){g.save();g.translate(z,y);g.scale(1,bl);g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=r*.2;g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.stroke();g.fillStyle=INK;g.beginPath();g.arc((sx||0)*r*.38,(sy||0)*r*.38,r*.45,0,TAU);g.fill();g.restore()})}
var RI={b1:PI*.62,b2:PI*.38,l:170};
var DUR=39.4,tEd=W('edificio'),tSc=W('scala'),tIn=W('interno'),t12=W('12.'),tUn=W('Un'),tNor=W('normale,'),tImp=W('impossibile.'),tDr=W('drago.'),t74=W('74'),tQua=W('quadri,'),tTro=W('troppo'),tLa=W('La'),tEsc=W('esce'),tBag=W('bagno.'),tE=W('E'),tRug=W('ruggisce,'),tViC=W('vicini'),tPau=W('paura.'),tCo=W('Come'),tMan=W('manda'),tQs=W('Questa'),tSt=W('Storie'),tAnt=W('Antonio'),tE2=W('E',1),tChe=W('che'),tGua=W('guardando');
var P2=t74-.75,P3=tE-.62,P4=tQs-.45,T5=tE2-.5;
/* ---- il drago ---- */
var DV='#5fae62',DS='#3f8a4c',DP='#f3e3a2';
function creste(L_,s){L_.forEach(function(q){a(q[0],q[1],s*(q[3]||1),function(){sag('M-20 6 L0 -40 L20 6 Z',RO,8)},q[2])})}
// testa di profilo, guarda a destra; bo = bocca aperta 0..1
function testa(x,y,s,o){o=o||{};var t=B.t,b=o.bo||0;g.save();g.translate(x,y);g.scale(s*(o.mir?-1:1),s);g.rotate((o.r||0)-b*.10);
 [[-70,-124,-.35],[2,-142,-.05]].forEach(function(q){a(q[0],q[1],1,function(){sag('M-20 8 C-24 -40 -6 -78 -26 -110 C22 -96 34 -40 20 8 Z',DP,10)},q[2])});
 a(66,24,1,function(){sag('M-8 -6 L134 -2 C140 34 84 62 -4 54 Z',DS,12);if(b>0){g.fillStyle='#fff';[30,62,94].forEach(function(z){fil('M'+(z-9)+' 0 L'+z+' -22 L'+(z+9)+' 0 Z','#fff')})}},b*.62);
 if(b>0)fil('M56 20 L190 14 L'+(170-b*30)+' '+(34+b*70)+' L60 '+(40+b*20)+' Z','#7a2230');
 sag('M-124 44 C-156 -40 -112 -134 -20 -142 C42 -148 74 -112 88 -78 C134 -84 196 -70 206 -22 C212 16 190 26 150 26 L62 34 C30 104 -86 112 -124 44 Z',DV,16);
 fil('M-118 40 C-60 84 20 74 62 34 L150 26 C190 26 206 10 206 -10 C150 14 60 0 -10 30 C-60 50 -100 48 -118 40 Z','rgba(255,250,190,.35)');
 creste([[-112,-74,-.9,.9],[-132,-10,-1.3,.9]],1);[[168,-46],[188,-40]].forEach(function(q){g.fillStyle='#2f5a38';g.beginPath();g.ellipse(q[0],q[1],7,10,.3,0,TAU);g.fill()});
 if(b<=0){lin('M196 6 C150 26 100 18 66 34','#2f5a38',7);fil('M150 16 L160 38 L170 12 Z','#fff')}
 var bl=(t%3.1)>2.95?.1:1;g.save();g.translate(24,-84);g.scale(1,bl);g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=6;g.beginPath();g.arc(0,0,33,0,TAU);g.fill();g.stroke();tondo((o.sx||0)*12+4,(o.sy||0)*12,16,INK);tondo((o.sx||0)*12+9,(o.sy||0)*12-6,5,'#fff');g.restore();if(b>.2||o.tri)lin(o.tri?'M-10 -124 L52 -136':'M-14 -134 L56 -112',INK,9);
 tondo(-28,-20,20,'rgba(230,110,80,.45)');if(o.fumo)for(var i=0;i<4;i++){var u=(t*.8+i/4)%1;tondo(206+u*70,-54-u*120,12+u*26,'rgba(255,250,240,'+(.75*(1-u))+')')}g.restore()}
function fuoco(x,y,s,k,t,mir){if(k<=0)return;g.save();g.translate(x,y);g.scale((mir?-1:1)*s*k,s*lerp(.6,1,k));g.rotate(.06);[['#e8542a',1],['#f3942b',.76],['#ffd84a',.5]].forEach(function(q,i){g.save();g.scale(q[1],q[1]);var w=Math.sin(t*26+i)*16;sag('M0 0 C60 -70 130 -60 190 -110 C190 -70 240 -80 '+(330+w)+' -128 C290 -70 330 -40 '+(410+w)+' -30 C330 0 340 30 '+(380+w)+' 66 C290 50 250 90 210 118 C200 70 90 70 0 0 Z',q[0],i?6:16);g.restore()});g.restore()}
function coda(d,w,sp){lin(d,BO,w+28);lin(d,DV,w);lin(d,'rgba(255,250,190,.25)',w*.35)}
/* ---- la facciata di Corviale ---- */
function facciata(x0,y0,nc,nr,cw,ch,f,nt){var W_=nc*cw,H=nr*ch;box(x0,y0,W_,H,nt?'#5a5674':'#cbbfb0',12);for(var j=0;j<nr;j++){g.fillStyle=nt?'#48445f':'#b5a898';g.fillRect(x0,y0+j*ch+ch-22,W_,22);g.fillStyle=nt?'#6b6786':'#ddd3c5';g.fillRect(x0,y0+j*ch,W_,9);for(var i=0;i<nc;i++){var X=x0+i*cw+cw*.15,Y=y0+j*ch+ch*.18,w=cw*.7,h=ch*.60;g.fillStyle=nt?'#2a2740':'#3a4560';g.fillRect(X,Y,w,h);g.save();g.beginPath();g.rect(X,Y,w,h);g.clip();g.translate(X,Y);var don=f&&f(i,j,w,h);g.restore();if(!don){g.strokeStyle=nt?'#6b6786':'#efe6d8';g.lineWidth=5;g.strokeRect(X,Y,w,h);g.beginPath();g.moveTo(X+w/2,Y);g.lineTo(X+w/2,Y+h);g.stroke();var q=(i*7+j*5)%6;if(q===0&&!nt){for(var z=0;z<4;z++){g.fillStyle=['#d9705a','#f3b73b','#7fb0d6','#fffaf0'][(z+i)%4];g.fillRect(X+6+z*w/4.2,Y+h-4,w/5.4,ch*.17)}}else if(q===3&&!nt){[0,1,2].forEach(function(v){tondo(X+w*.2+v*w*.3,Y+h-6,ch*.10,'#5f9147')})}}else{g.strokeStyle=nt?'#8a86a8':'#efe6d8';g.lineWidth=6;g.strokeRect(X,Y,w,h)}}}for(i=0;i<=nc;i+=3){g.fillStyle=nt?'#48445f':'#b5a898';g.fillRect(x0+i*cw-8,y0,16,H)}}
function gente(i,j,w,h,Sx,o){C.attore(Sx,w/2,h*2.35,h*2.3,Object.assign({b1:PI*.62,b2:PI*.38,l:120},o||{}))}
/* 1 */
function s1(t){var k=C.apertura(t,-1,P2+.2),su=E.i(seg(t,tEd-.45,tEd-.08)),po=E.back(seg(t,tUn-.2,tUn+.3)),ap=E.o(seg(t,tDr-.55,tDr-.1)),d=E.back(seg(t,tDr-.25,tDr+.3));
 C.fondale(k,'#9ad0e0','#aadae8',540,800,t*.02);C.inpiedi(k,1330,function(){C.put(B.nuv,180+Math.sin(t*.4)*24,560,{k:.8});C.put(B.nuv,900+Math.sin(t*.5)*24,470,{k:.6});C.put(B.pino,-10,960,{k:.8});C.put(B.pino,1090,980,{k:.9})});
 C.inpiedi(k,1345,function(){facciata(-60,704,8,5,150,108,function(i,j,w,h){if(i===1&&j===2){gente(i,j,w,h,B.v[0][0]);return 1}if(i===5&&j===1){gente(i,j,w,h,B.v[1][0]);return 1}if(i===6&&j===3){gente(i,j,w,h,B.v[2][0]);return 1}
   if(i===3&&j===2){tondo(w/2,h/2,40,'#f7e27a');g.fillStyle='#2a1a2c';g.beginPath();g.ellipse(w/2+Math.sin(t*1.3)*12,h/2,8,34,0,0,TAU);g.fill();if((t%2.6)>2.45){g.fillStyle=DV;g.fillRect(0,0,w,h)}return 1}})});
 C.striscia(-300,1400,1240,112,'#8cb35e',C.ondina(210,8,1),{om:.16});
 // il portone dell'interno 12
 if(po>0){g.save();g.globalAlpha=Math.min(1,po)*.35;g.fillStyle='#1c1016';g.fillRect(-10,-10,1100,1340);g.restore();a(540,1300,1,function(){box(-250,-640,500,640,'#e9dcc4',14,10);box(-206,-596,412,596,'#2a1a2c',8);if(d>0){g.save();g.beginPath();g.rect(-206,-596,412,596);g.clip();coda('M-150 120 C-60 -60 -160 -200 -60 -300',150);g.restore()}
   g.save();g.translate(-206,0);g.transform(1-ap*.86,-ap*.10,0,1,0,0);g.fillStyle='#8a4a2c';g.fillRect(0,-596,412,596);[[40,-556,332,220],[40,-300,332,250]].forEach(function(q){g.fillStyle='#a35f3a';g.beginPath();g.roundRect(q[0],q[1],q[2],q[3],12);g.fill()});tondo(368,-310,16,GI);box(136,-500,140,112,GI,7,10);g.fillStyle=INK;g.textAlign='center';g.font='92px Abr';g.fillText('12',206,-412);g.restore()},0,po);if(d>0)testa(lerp(470,520,d),900,1.12*Math.min(1.08,d),{fumo:1,sx:-.4,sy:.3})}
 if(su<1){g.save();g.translate(0,-820*su);C.strip('Corviale, vicino al quartiere Marconi',540,402,52,{r:-.012,bg:GI});C.lettere('UN DRAGO',540,560,150,['#2f8a4a',RO,BL],{max:880,t:t,balla:1});C.lettere('IN CONDOMINIO?',540,690,112,[BL,RO,'#8b1f4a','#a85a18'],{max:920,t:t,balla:1});g.restore()}
 st('edificio 2',tEd-.02,tUn-.1,540,420,96,{r:-.02});st('scala A',tSc-.02,tUn-.1,540,530,96,{r:.015,bg:GI});st('interno 12',tIn-.02,tUn-.1,540,640,96,{r:-.012,bg:RO,c:CR});
 st('un indirizzo normale…',tNor-.4,W('per')-.1,540,476,84,{r:-.012});st('un inquilino impossibile',W('inquilino')-.1,tDr-.5,540,476,76,{r:.012,bg:GI});st('un drago!',tDr-.05,P2+.05,540,440,140,{r:-.03,bg:RO,c:CR})}
/* 2: l'appartamento aperto come una casa di bambole */
function s2(t){if(t<P2)return;var k=C.apertura(t,P2+.2,P3+.2),cx=key([[P2,540],[tLa-.2,540],[tEsc+.3,690,'io'],[P3,700]],t),z=key([[P2,1],[tLa-.2,1.0],[tEsc+.3,1.10,'io']],t),re=Math.sin(t*2.2)*8,co=E.back(seg(t,tEsc-.1,tBag));
 C.fondale(k,'#f0b98a','#f5c69c',540,760,t*.02);g.save();g.translate(540,960);g.scale(z,z);g.translate(-cx,-960);
 C.inpiedi(k,1345,function(){box(40,560,900,560,'#d9c9b0',16);box(60,580,420,520,'#f0d9a8',0);box(490,580,250,520,'#c9dcc8',0);box(750,580,172,520,'#a8d0dc',0);
  for(var i=0;i<9;i++){g.fillStyle='rgba(180,120,60,.16)';g.fillRect(60+i*48,580,22,520)}for(i=0;i<9;i++)for(var j=0;j<4;j++){g.fillStyle='rgba(255,255,255,.35)';g.fillRect(754+j*43,860+i*27,38,22)}
  // mobili schiacciati
  a(110,1100,1,function(){box(0,-120,54,120,'#a8402e',8,8)});a(150,690,1,function(){box(-54,-46,108,80,'#8a5a34',7);g.fillStyle='#9ad0e0';g.fillRect(-44,-36,88,60);fil('M-44 24 L-10 -10 L14 10 L30 -6 L44 24 Z','#5f9147')},.22+Math.sin(t*2.2)*.03);lin('M280 580 L'+(292+Math.sin(t*3)*8)+' 640','#5a3a34',6);a(292+Math.sin(t*3)*8,650,1,function(){sag('M-40 22 L-22 -14 L22 -14 L40 22 Z',GI,7)},.2);
  a(830,1096,1,function(){box(-60,-86,120,50,'#fffaf0',7,20);box(-14,-40,28,40,'#fffaf0',6)});a(790,690,1,function(){box(-28,-40,60,76,'#dff0f4',7,8)});
  // il corpo del drago riempie le stanze
  coda('M620 1010 C760 1050 800 960 '+lerp(820,850,co)+' '+lerp(1000,800,co)+(co>.05?' C'+lerp(860,900,co)+' '+lerp(960,690,co)+' '+lerp(870,1000,co)+' 700 '+lerp(850,1070,co)+' '+lerp(900,790,co):''),76);if(co>.6)a(1086,812+Math.sin(t*5)*14,co,function(){sag('M-60 0 C-20 -50 30 -56 70 0 C30 56 -20 50 -60 0 Z',RO,12)},.9+Math.sin(t*5)*.2);
  a(470,1086,1,function(){sag('M-330 0 C-350 -220 -240 -390 -60 -396 C120 -400 240 -260 246 -90 C248 -40 240 0 230 0 Z',DV,18);fil('M-280 0 C-290 -150 -200 -280 -70 -290 C60 -296 150 -190 156 -60 L150 0 Z',DP);g.strokeStyle='rgba(170,130,50,.5)';g.lineWidth=7;[-60,-120,-180,-236].forEach(function(q){g.beginPath();g.moveTo(-250+(-q)*.25,q);g.quadraticCurveTo(-60,q+30,130+q*.25,q);g.stroke()})},0,1+re*.002);
  creste([[210,770,-.8],[300,706,-.4],[400,686,0],[500,700,.35],[590,752,.7]],1.2);[[250,1060],[560,1070]].forEach(function(q){a(q[0],q[1],1,function(){sag('M-60 28 C-64 -30 -30 -50 10 -46 C56 -40 70 0 66 28 Z',DS,12);[-40,-6,28].forEach(function(z){fil('M'+(z-9)+' 28 L'+z+' 48 L'+(z+9)+' 28 Z',DP)})})});
  testa(214,792+re*.6,.84,{r:.10,sx:.3,sy:.2,tri:1,mir:0});
  // muri e finestra del bagno, davanti
  g.fillStyle='#d9c9b0';g.fillRect(480,580,12,170);g.fillRect(740,580,12,240);box(924,660,30,210,co>.05?'#a8d0dc':'#d9c9b0',0);box(20,546,940,26,'#a8402e',9)});
 var mt=seg(t,t74-.1,tQua+.2)*(1-seg(t,tLa-.3,tLa-.1));if(mt>0){var X1=lerp(60,922,E.io(mt));g.fillStyle=BO;g.fillRect(52,1126,X1-44,46);g.fillStyle=GI;g.fillRect(60,1132,X1-60,34);g.fillStyle=INK;for(i=0;60+i*30<X1;i++)g.fillRect(60+i*30,1132,4,i%5?12:22)}
 g.restore();C.striscia(-300,1400,1240,112,'#8cb35e',C.ondina(210,8,1),{om:.16});
 st('74 metri quadri',t74-.05,tLa-.15,540,440,108,{r:-.015,bg:RO,c:CR});st('troppo pochi!',tTro-.05,tLa-.15,560,555,84,{r:.02,bg:GI});st('la coda? fuori dal bagno',tEsc-.3,P3-.02,540,440,74,{r:-.012,bg:GI})}
/* 3: il ruggito */
function s3(t){if(t<P3)return;var k=C.apertura(t,P3+.2,P4+.2),R=seg(t,tRug-.12,tRug+.1)*(1-seg(t,tCo-.75,tCo-.45)),sh=R*Math.sin(t*70)*7,pa=t>tRug-.05,do_=t>tCo-.35;C.fondale(k,'#f3a08a','#f8b09a',540,800,t*.03);
 g.save();g.translate(sh,R*Math.cos(t*61)*5);C.inpiedi(k,1345,function(){facciata(-90,560,7,5,180,140,function(i,j,w,h){var v={'0,1':0,'0,3':1,'5,0':2,'5,3':0,'1,4':2,'6,2':1,'4,4':1}[i+','+j];if(v!==undefined){var L_=B.v[v];gente(i,j,w,h+(pa&&!do_?10:0),L_[pa?1:0],{b1:pa?-PI*.70:PI*.62,b2:pa?-PI*.30:PI*.38,r:pa&&!do_?Math.sin(t*40+i)*.03:0});return 1}if(i===2&&j===2){g.fillStyle='#2a1a2c';g.fillRect(0,0,w,h);return 1}})});
 // il drago si affaccia
 var u=C.apertura(t,P3+.4,P4+.1,.5,.25);if(u>0){g.save();g.beginPath();g.moveTo(-90,-100);g.lineTo(1300,-100);g.lineTo(1300,1400);g.lineTo(-90,1400);g.closePath();g.clip();g.save();g.beginPath();g.rect(297,500,900,700);g.clip();coda('M250 912 C330 914 '+(340+60*u)+' 912 '+(330+110*u)+' '+(900-34*u),78);g.restore();box(289,860,14,94,'#efe6d8',0);testa(330+130*u,842-R*24,1.02*Math.min(1.05,u),{bo:R,r:-R*.12,fumo:!R,sx:.4,sy:do_?.5:0,tri:do_});fuoco(676+R*10,846,.86,R,t);g.restore()}
 g.restore();C.striscia(-300,1400,1240,112,'#8cb35e',C.ondina(210,8,1),{om:.16});
 if(R>0){g.save();g.translate(540+sh*2,452);g.scale(.8+R*.25,.8+R*.25);C.lettere('ROAAAR!',0,40,170,[RO,'#e8742a'],{max:980,t:t,balla:1});g.restore()}
 // l'assemblea: quattro vicini perplessi
 [0,1,2,0].forEach(function(v,i){var q=C.apertura(t,tCo-.45+i*.07,P4+.15,.4,.2);if(q>0)C.attore(B.v[v][0],[110,250,850,990][i],1500+(i%2)*24,540,{sy:q,b1:PI*.62,b2:i%2?-PI*.34+Math.sin(t*5+i)*.08:PI*.38,l:150,r:Math.sin(t*2+i)*.03})});
 st('Come si manda via',tCo-.02,P4-.02,540,440,96,{r:-.015});st('un vicino così?',tMan+.1,P4-.02,540,552,96,{r:.015,bg:RO,c:CR})}
/* 4: il libro, poi le finestre di notte */
function strano(i,j,w,h,t){var q=(i*5+j*3)%8;g.fillStyle=['#f7cf6a','#f3a86a','#9ad0c8','#f7cf6a','#c9a8e0','#f7dd8a','#8fc4e8','#f3b08a'][q];g.fillRect(0,0,w,h);var b=Math.sin(t*3+i*2+j)*5;
 if(q===0){[-1,0,1].forEach(function(z){lin('M'+(w/2+z*30)+' '+(h+10)+' C'+(w/2+z*30-20+b)+' '+h*.7+' '+(w/2+z*30+24+b)+' '+h*.5+' '+(w/2+z*26+b*2)+' '+h*.2,'#8a3a7a',17)})}
 else if(q===1){tondo(w/2,h*.72+b,34,'#4a3a40');fil('M'+(w/2-32)+' '+(h*.6+b)+' L'+(w/2-26)+' '+(h*.25+b)+' L'+(w/2-6)+' '+(h*.42+b)+' Z','#4a3a40');fil('M'+(w/2+32)+' '+(h*.6+b)+' L'+(w/2+26)+' '+(h*.25+b)+' L'+(w/2+6)+' '+(h*.42+b)+' Z','#4a3a40');tondo(w/2-13,h*.66+b,7,GI);tondo(w/2+13,h*.66+b,7,GI)}
 else if(q===2){fil('M'+(w/2-34)+' '+(h+4)+' L'+(w/2-34)+' '+(h*.55+b)+' C'+(w/2-34)+' '+(h*.05+b)+' '+(w/2+34)+' '+(h*.05+b)+' '+(w/2+34)+' '+(h*.55+b)+' L'+(w/2+34)+' '+(h+4)+' Z','#fffaf0');tondo(w/2-12,h*.5+b,6,INK);tondo(w/2+12,h*.5+b,6,INK)}
 else if(q===3){testa(w*.36,h*.74+b,.32,{sx:Math.sin(t+i)})}
 else if(q===4){tondo(w/2,h*.62+b,36,'#fffaf0');tondo(w/2,h*.62+b,26,'#33425f');lin('M'+(w/2-14)+' '+(h*.52+b)+' L'+(w/2-4)+' '+(h*.46+b),'#fff',5)}
 else if(q===5){C.attore(B.v[j%3][0],w/2,h*2.35,h*2.3,{})}
 else if(q===6){lin('M'+(w*.2)+' '+(h*.5+b)+' L'+w*.8+' '+(h*.5+b),'#e8742a',30);fil('M'+w*.78+' '+(h*.5+b)+' L'+w*.98+' '+(h*.25+b)+' L'+w*.98+' '+(h*.75+b)+' Z','#e8742a');tondo(w*.26,h*.45+b,5,'#fff')}
 else{for(var z=0;z<3;z++)tondo(w*.3+z*w*.2,h*(.35+.2*((z+i)%2))+b,11,['#c9302a','#3f6fb0','#2f8a4a'][z])}return 1}
function s4(t){if(t<P4)return;C.raggi('#2f6a4a','#38785a',540,820,t*.05,20);var via=E.io(seg(t,T5-.1,T5+.45));
 if(t>T5-.15){var q=E.back(seg(t,T5,T5+.6));g.save();g.globalAlpha=clamp(q);cielo('#1d2148','#5a4a8c');for(var i=0;i<30;i++)S.stella(g,(i*379)%1080,(i*211)%720,6+(i%3)*4,'rgba(255,240,200,'+(.5+.4*Math.sin(t*2+i))+')',i);tondo(880,560,70,'#fbe9b4');g.restore();g.save();g.translate(0,lerp(1300,0,q));facciata(-60,690,8,5,150,112,function(i,j,w,h){var on=seg(t,T5+.3+((i*3+j*5)%11)*.09,T5+.4+((i*3+j*5)%11)*.09);if(on>0&&((i+j*2)%3!==1))return strano(i,j,w,h,t);return 0},1);C.striscia(-300,1400,1246,900,'#3f5a4a',C.ondina(210,8,1),{om:.2});C.striscia(-300,1400,1420,900,'#33493f',C.ondina(190,10,3),{om:.2});g.restore();
  [[0,200,470],[1,870,470]].forEach(function(w,j){C.attore(B.b[j],w[1],1600,w[2],{sy:C.alza(t,T5+.4+j*.12,.4),b1:j?PI*.62:-PI*.74,b2:j?-PI*.26+Math.sin(t*5)*.08:PI*.38,l:150})})}
 if(via<1){g.save();g.translate(-via*1100,via*60);g.rotate(-via*.3);C.copertina(t,P4+.05,{c1:'#f0a25a',titolo:'Storie dalla',titolo2:'città eterna',ty:146,sz:92,autore:'Antonio Manzini e altri',anno:'Sellerio, 2015',ta:tAnt,disegno:function(g,WW,H){facciata(-WW/2-20,40,7,3,100,84,null);C.striscia(-WW/2-20,WW/2+20,286,600,'#8cb35e',C.ondina(120,8,1),{st:10,bordo:7});coda('M-60 300 C-80 200 -20 140 10 60',90);testa(20,20+Math.sin(t*2)*5,.86,{fumo:1})}});g.restore()}
 S.chiusura(t,tChe-.1,DUR,'Che storia inventeresti','guardando quelle finestre?',{s1:78,s2:68})}
function scena(t){B.t=t;g.fillStyle='#3a4a5a';g.fillRect(0,0,1080,1920);if(t<P4+.1)C.pagine(1330,{tavolo:'#3a4a5a'});if(t<P2+.25)s1(t);if(t>=P2&&t<P3+.25)s2(t);C.volta(t,P2);if(t>=P3&&t<P4+.22)s3(t);C.volta(t,P3);
 if(t>=P4-.24){var u=seg(t,P4-.24,P4+.24);if(t>=P4)s4(t);if(u<1){var x=lerp(-1500,1500,E.io(u));g.fillStyle='rgba(28,10,30,.35)';g.fillRect(x-160,0,1420,1920);g.fillStyle=BO;g.fillRect(x-140,0,1380,1920);g.fillStyle='#2f8a4a';g.fillRect(x-122,0,1344,1920)}}S.anello(t,DUR)}
function prepara(){g=C.K.g;S.terra(5);B.t=0;B.nuv=C.nuvola();B.pino=C.pino();
 B.v=[{tipo:'gonna',c1:'#7a4a8a',c2:'#f0c878',hair:'ricci',cap:'#8a8a92',pelle:0},{tipo:'canotta',c1:'#fff3d6',c2:'#4a5a7a',hair:'corti',cap:'#2a1712',barba:'#3a241c',pelle:1},{tipo:'gonna',c1:'#2f8a7a',c2:'#f3b73b',hair:'lunghi',cap:'#7a3f1c',pelle:3}].map(function(q){return[per(q),per(Object.assign({},q,{bocca:'o',sop:-1}))]});
 B.b=[per({tipo:'canotta',c1:'#e8745a',c2:'#3f6a8a',hair:'frangia',cap:'#3a1c12',occhi:'gioia',bocca:'ride'}),per({tipo:'gonna',c1:'#f3b73b',c2:'#c9302a',hair:'lunghi',cap:'#6b3a1c',occhi:'gioia',bocca:'ride',pelle:2})]}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:5.35,max:21,muti:function(w){return w[1]>=tSt-.02&&w[1]<tE2-.02}});
})();
