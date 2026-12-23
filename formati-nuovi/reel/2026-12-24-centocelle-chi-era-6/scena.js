(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,TAU=Math.PI*2,DUR=43.4,g;
var S={},tP=A('pescava'),tVia=A('via'),tSan=A('santuario'),tFor=A('fortuna'),tFed=A('fedeli'),tDea=A('dea'),tInc=A('incise'),tSor=A('sorti'),tNon=A('non'),tEst=A('estrarle'),tBam=A('bambino',1),tGio=A('giove'),tMad=A('madri'),tIni=A("all'inizio"),tGab=A('gabii'),tPoi=A('poi'),tPra=A('praeneste',2),tPal=A('palestrina'),tNome=A('nome'),tTu=A('e',A.length?0:0),tFine=35.6;
var SORTI=['Sì, ma prima\nun caffè','Chiedi\na tua madre','Riprova\ndomenica','È più vicino\ndi quanto pensi','Sì.\nE offri tu','Dipende\nda te','Meglio\nil panettone','Scrivile','Aspetta\nla Befana','Lascia\nperdere','Sì, sì\ne ancora sì','Chiama\nquell’amico','Torna a casa\npresto','Meglio\nil pandoro','Non oggi.\nDomani sì','Hai già\nla risposta'];
function tavola(txt,seme){return C.sprite(640,400,function(x){var R=L.rng(seme+3),p=P('M22 40 C160 22 480 28 612 34 C634 90 626 300 618 366 C460 384 170 378 26 370 C8 300 10 110 22 40 Z');C.ritaglia(x,[[p,'#c98d4f']],18);x.save();x.clip(p);for(var i=0;i<26;i++){x.strokeStyle='rgba('+(R()<.5?'110,60,24':'240,190,120')+','+(.12+R()*.22)+')';x.lineWidth=2+R()*6;var y=30+R()*350;x.beginPath();x.moveTo(0,y);x.bezierCurveTo(200,y+R()*26-13,420,y+R()*26-13,640,y+R()*14-7);x.stroke()}x.restore();x.fillStyle='#2a1a2c';x.beginPath();x.arc(320,58,15,0,TAU);x.fill();x.strokeStyle='#e9d6a8';x.lineWidth=9;x.beginPath();x.moveTo(320,54);x.quadraticCurveTo(300,10,322,-30);x.stroke();
  if(txt){var r=txt.split('\n');x.textAlign='center';r.forEach(function(q,i){var z=r.length>1?92:112;x.font=z+'px Abr';var w=x.measureText(q).width;x.save();x.translate(320,(r.length>1?198:256)+i*100);x.scale(Math.min(1,560/w),1);x.fillStyle='rgba(255,225,170,.55)';x.fillText(q,3,4);x.fillStyle='#3a1a12';x.fillText(q,0,0);x.restore()})}else{x.strokeStyle='#4a2414';x.lineWidth=11;x.lineCap='round';[[120,150,120,250],[120,150,180,200],[180,200,120,250],[250,150,250,250],[250,200,300,200],[300,150,300,250],[370,150,430,150],[400,150,400,250],[490,150,470,250],[490,150,530,250],[180,310,460,310]].forEach(function(l){x.beginPath();x.moveTo(l[0],l[1]);x.lineTo(l[2],l[3]);x.stroke()})}},{s:.9,m:40})}
function pozzo(){return C.sprite(520,300,function(x){C.ritaglia(x,[[P('M30 70 L52 292 L468 292 L490 70 Z'),'#8d7fa6'],[P('M10 60 C10 10 510 10 510 60 C510 112 10 112 10 60 Z'),'#b9acd0']],18);x.fillStyle='#160c22';x.beginPath();x.ellipse(260,60,206,28,0,0,TAU);x.fill();x.strokeStyle='rgba(40,20,60,.4)';x.lineWidth=7;for(var j=0;j<3;j++){x.beginPath();x.moveTo(36+j*7,140+j*52);x.quadraticCurveTo(260,176+j*52,484-j*7,140+j*52);x.stroke();for(var i=0;i<4;i++){x.beginPath();var X=110+i*92+(j%2?40:0);x.moveTo(X,116+j*52);x.lineTo(X+2,162+j*52);x.stroke()}}},{s:1})}
function piano(w,h,col,arc,tipo){return C.sprite(w,h,function(x){C.ritaglia(x,[[P('M14 '+h+' L30 10 L'+(w-30)+' 10 L'+(w-14)+' '+h+' Z'),col],[P('M18 24 L18 2 L'+(w-18)+' 2 L'+(w-18)+' 24 Z'),'#fff1cf']],14);x.fillStyle='#5a2f4f';if(tipo==='rampa'){x.fillStyle='rgba(90,47,79,.35)';x.beginPath();x.moveTo(40,h);x.lineTo(w/2-40,40);x.lineTo(w/2-40,h);x.fill();x.beginPath();x.moveTo(w-40,h);x.lineTo(w/2+40,40);x.lineTo(w/2+40,h);x.fill();x.fillStyle='#5a2f4f'}var gw=(w-90)/arc;for(var i=0;i<arc;i++){var X=45+gw*(i+.5);if(tipo==='rampa'&&Math.abs(i-(arc-1)/2)>.6)continue;x.beginPath();x.moveTo(X-gw*.3,h);x.lineTo(X-gw*.3,h*.52);x.arc(X,h*.52,gw*.3,Math.PI,TAU);x.lineTo(X+gw*.3,h);x.fill()}},{s:1,b:12})}
function tempietto(){return C.sprite(340,250,function(x){var F=[[P('M20 248 L20 220 L320 220 L320 248 Z'),'#fff1cf']];for(var i=0;i<5;i++)F.push([P('M'+(44+i*56)+' 222 L'+(44+i*56)+' 108 L'+(72+i*56)+' 108 L'+(72+i*56)+' 222 Z'),'#fbe3b4']);F.push([P('M14 112 L170 14 L326 112 Z'),'#d42a1e']);C.ritaglia(x,F,14);x.fillStyle='#f3b73b';x.beginPath();x.arc(170,76,18,0,TAU);x.fill()},{s:1})}
function tram(){return C.sprite(520,230,function(x){C.ritaglia(x,[[P('M16 200 C10 120 14 60 36 44 L484 44 C506 60 510 120 504 200 Z'),'#2f6b3a'],[P('M180 44 L200 14 L320 14 L340 44 Z'),'#24365e']],14);x.fillStyle='#fbf1da';x.fillRect(16,130,488,16);x.fillStyle='#bfe0e6';[44,130,216,302,388].forEach(function(X){x.beginPath();x.roundRect(X,62,70,58,8);x.fill()});x.fillStyle='#2a1a2c';[90,150,370,430].forEach(function(X){x.beginPath();x.arc(X,204,20,0,TAU);x.fill()});x.fillStyle='#f3b73b';x.beginPath();x.arc(490,168,11,0,TAU);x.fill()},{s:1})}
function targa(a,b){return C.sprite(760,330,function(x){C.ritaglia(x,[[P('M14 14 L746 14 L746 316 L14 316 Z'),'#f4f1ea']],18);x.strokeStyle='#2a1a2c';x.lineWidth=8;x.strokeRect(40,40,680,250);x.fillStyle='#2a1a2c';x.textAlign='center';x.font='700 40px Osw';x.letterSpacing='14px';x.fillText('S·P·Q·R',387,100);x.letterSpacing='0px';x.font='76px Abr';x.fillText(a,380,182);var w;x.font='108px Abr';w=x.measureText(b).width;x.save();x.translate(380,272);x.scale(Math.min(1,630/w),1);x.fillText(b,0,0);x.restore();x.fillStyle='#8a7f78';[[58,58],[702,58],[58,272],[702,272]].forEach(function(q){x.beginPath();x.arc(q[0],q[1],8,0,TAU);x.fill()})},{s:1})}
function prepara(){g=C.K.g;
 S.bimbo=C.persona({tipo:'tunica',c1:'#fff3da',c2:'#d42a1e',c3:'#f3b73b',hair:'ricci',cap:'#7a3f1c',occhi:'aperti'});S.bimboG=C.persona({tipo:'tunica',c1:'#fff3da',c2:'#d42a1e',c3:'#f3b73b',hair:'ricci',cap:'#7a3f1c',occhi:'gioia',bocca:'ride'});
 S.dea=C.persona({tipo:'veste',c1:'#f3b73b',c2:'#fff3da',c3:'#d42a1e',hair:'lunghi',cap:'#5a2413',hat:'alloro',pelle:3});
 var ab=[['veste','#e8745a','#fff3da','velo','#7a2f5c'],['tunica','#7fb0a6','#24365e','corti','#3a241c'],['veste','#fffaf0','#24365e','corti','#8a7f78'],['tunica','#e59a3a','#7a2230','ricci','#2a1712'],['veste','#6a4c8c','#f3b73b','velo','#24365e'],['tunica','#c2313a','#fff3da','frangia','#4a2c1f'],['veste','#3f7fa6','#fbf1da','lunghi','#2a1712'],['tunica','#8fa95a','#4a2c1f','tonsura','#c9bba8']];
 S.gente=ab.map(function(q,i){return C.persona({tipo:q[0],c1:q[1],c2:q[2],hair:q[3],cap:q[4],pelle:i%4,occhi:i%3===1?'gioia':'aperti',barba:i===2?'#c9bba8':i===5?'#4a2c1f':null})});
 S.madri=[0,1,2,3,4].map(function(i){return C.persona({tipo:'veste',c1:['#e8745a','#7fb0a6','#f0a190','#8fa95a','#6a4c8c'][i],c2:['#fff3da','#f3b73b','#7a2230','#fff3da','#f0a190'][i],hair:i%2?'velo':'lunghi',cap:['#7a2f5c','#24365e','#3a241c','#a83a2a','#2a1712'][i],pelle:i%4,occhi:'gioia',bocca:'ride'})});
 S.vuota=tavola('',1);S.sorti=SORTI.map(tavola);S.pozzo=pozzo();
 S.t=[piano(1000,170,'#e8a05a',9),piano(870,150,'#f0b56a',3,'rampa'),piano(740,150,'#e8a05a',9),piano(590,130,'#f0b56a',7),piano(450,120,'#e8a05a',5)];S.tem=tempietto();
 S.case_=[C.palazzo({w:300,h:560,c:'#f3b73b',n:4,piani:6}),C.palazzo({w:260,h:470,c:'#e8745a',tetto:'#6b2f4b',n:3,piani:5,piatto:1}),C.palazzo({w:320,h:640,c:'#7fb0a6',tetto:'#4e3350',n:4,piani:7,piatto:1}),C.palazzo({w:280,h:500,c:'#f6d9a6',tetto:'#a83a2a',n:3,piani:5})];
 S.pino=C.pino();S.piop=C.pioppo();S.tram=tram();S.t1=targa('VIA','PRENESTINA');S.t0=targa('VIA','GABINA');S.nuv=C.nuvola();
 S.mano=C.sprite(520,150,function(x){C.ritaglia(x,[[P('M0 30 L330 40 L330 118 L0 134 Z'),'#e8745a'],[P('M326 44 C380 34 430 30 500 44 C516 50 512 66 496 66 L446 66 C510 66 516 86 498 90 L446 88 C500 90 502 112 484 112 L440 106 C420 124 370 120 326 114 Z'),'#efc39b']],14)},{s:1});
 S.porta=C.sprite(300,260,function(x){C.ritaglia(x,[[P('M10 256 L10 40 L290 40 L290 256 Z'),'#d9b98a'],[P('M2 44 L2 6 L298 6 L298 44 Z'),'#c49a62']],14);x.fillStyle='#5a2f4f';[90,210].forEach(function(X){x.beginPath();x.moveTo(X-38,256);x.lineTo(X-38,140);x.arc(X,140,38,Math.PI,TAU);x.lineTo(X+38,256);x.fill()})},{s:1});
 S.cuore=C.sprite(120,110,function(x){C.ritaglia(x,[[P('M60 104 C10 66 0 40 10 22 C24 0 52 6 60 30 C68 6 96 0 110 22 C120 40 110 66 60 104 Z'),'#d42a1e']],12)},{s:1,m:24})}
/* ---- grotta ad archi di carta ---- */
function grotta(t,k){C.raggi('#4a3a86','#5646a0',540,820,t*.05,18);[['#3b2d6e',470,150],['#2d2158',410,60],['#1f1642',345,-40]].slice(0,3).reverse().forEach(function(q,i){});
 [[ '#6a56b4',520,330],['#4d3c8c',455,250],['#33265f',395,170]].forEach(function(){});
 [['#3d2f74',330,470],['#2c2158',400,380],['#1d1540',474,280]].forEach(function(q,i){var p=new Path2D(),R=L.rng(i+5);p.rect(-400,-400,1880,2800);var n=40;for(var j=0;j<=n;j++){var a=Math.PI+Math.PI*j/n,r=1+(R()-.5)*.05;p[j?'lineTo':'moveTo'](540+Math.cos(a)*q[1]*r*(1+i*.10),q[2]+560+Math.sin(a)*(560+i*40)*r)}p.lineTo(540+q[1]*(1.1+i*.1),2400);p.lineTo(540-q[1]*(1.1+i*.1),2400);p.closePath();g.save();g.translate(0,14);g.fillStyle='rgba(10,4,24,.35)';g.fill(p,'evenodd');g.restore();g.lineWidth=8;g.strokeStyle='rgba(253,246,230,.55)';g.stroke(p);g.fillStyle=q[0];g.fill(p,'evenodd')})}
function sassi(y,cols){for(var i=0;i<3;i++)C.striscia(-200,1280,y+i*150,1200,cols[i],C.ondina(110-i*12,22,i*2.1+.6),{om:.3});}
function cristalli(t){var R=L.rng(9);for(var i=0;i<16;i++){var x=-20+i*74,y=1700+R()*190,h=90+R()*190,w=34+R()*30,a=(R()-.5)*.5,c=['#8f7fe0','#6a56b4','#b9acf0','#f3b73b'][i%4];g.save();g.translate(x,y);g.rotate(a);g.fillStyle='rgba(10,4,24,.35)';g.beginPath();g.moveTo(-w/2+8,14);g.lineTo(-w/2+8,-h*.7+14);g.lineTo(8,-h+14);g.lineTo(w/2+8,-h*.7+14);g.lineTo(w/2+8,14);g.fill();g.beginPath();g.moveTo(-w/2,0);g.lineTo(-w/2,-h*.7);g.lineTo(0,-h);g.lineTo(w/2,-h*.7);g.lineTo(w/2,0);g.closePath();g.lineWidth=9;g.strokeStyle=C.BO;g.stroke();g.fillStyle=c;g.fill();g.fillStyle='rgba(255,255,255,.28)';g.beginPath();g.moveTo(-w/2,0);g.lineTo(-w/2,-h*.7);g.lineTo(0,-h);g.lineTo(-4,0);g.fill();g.restore()}}
function fiori(x0,x1,y,seme,k){var R=L.rng(seme);for(var i=0;x0+i*46<x1;i++){var x=x0+i*46+R()*30,h=(70+R()*120)*k,c=['#d42a1e','#f3b73b','#fff3da','#e8745a'][Math.floor(R()*4)],yy=y+R()*40;g.strokeStyle='#4f7a3c';g.lineWidth=8*k;g.lineCap='round';g.beginPath();g.moveTo(x,yy);g.quadraticCurveTo(x+14,yy-h*.5,x+(R()-.5)*30,yy-h);g.stroke();if(i%2){g.fillStyle=C.BO;g.beginPath();g.arc(x,yy-h,24*k,0,TAU);g.fill();g.fillStyle=c;g.beginPath();g.arc(x,yy-h,18*k,0,TAU);g.fill()}else{g.fillStyle='#5f9147';g.beginPath();g.ellipse(x,yy-h,12*k,34*k,.3,0,TAU);g.fill()}}}
function terra(y,c){C.striscia(-200,1280,y,1200,c||'#2c2158',C.ondina(90,14,1),{om:.3})}
function canna(x,y,a,l,lx,ly,t){g.save();g.lineCap='round';g.strokeStyle='#fdf6e6';g.lineWidth=20;g.beginPath();var ex=x+Math.cos(a)*l,ey=y+Math.sin(a)*l;g.moveTo(x,y);g.quadraticCurveTo((x+ex)/2-30,(y+ey)/2-40,ex,ey);g.stroke();g.strokeStyle='#8a5a31';g.lineWidth=11;g.stroke();g.strokeStyle='#fff3da';g.lineWidth=4;g.beginPath();g.moveTo(ex,ey);g.quadraticCurveTo((ex+lx)/2+12*Math.sin(t*3),(ey+ly)/2,lx,ly);g.stroke();g.restore()}
function scenaA(t){grotta(t);terra(1090,'#3d2f74');sassi(1480,['#352a68','#2a2058','#1f1746']);var tira=E.back(seg(t,tP-.05,tP+.4));
 // il bambino pesca nel pozzo
 var px=600,py=1420,y=lerp(1230,760,tira),ex=0;
 g.save();if(t>tP-.1)C.raggi('rgba(243,183,59,0)','rgba(243,183,59,'+.28*seg(t,tP,tP+.4)+')',600,y,t*.4,14);g.restore();
 if(t<tP-.05)C.put(S.vuota,600+Math.sin(t*2)*16,1290+Math.sin(t*3)*12,{k:.32,r:.12*Math.sin(t*2)});
 canna(300,1010,-.62+Math.sin(t*2.4)*.03-tira*.16,400,600+(t<tP?Math.sin(t*2)*10:0),t<tP?1190:y-150,t);
 C.put(S.pozzo,px,py,{k:1.05});
 if(tira>0){C.put(S.vuota,600,y+170*lerp(.5,1.05,tira),{k:lerp(.34,1.05,tira),r:-.06+Math.sin(t*4)*.03});g.save();g.translate(600,y+30);g.scale(tira,tira);g.fillStyle=C.RO;g.font='300px Abr';g.textAlign='center';g.lineJoin='round';g.lineWidth=34;g.strokeStyle=C.BO;g.strokeText('?',0,80);g.fillText('?',0,80);g.restore()}
 C.attore(t<tP?S.bimbo:S.bimboG,215,1500,640,{b1:-.2+tira*-.1,b2:-.55-tira*.25+Math.sin(t*2.4)*.04,l:190,corta:1,r:-.03+tira*-.05});
 cristalli(t);
 // titolo
 var via=E.i(seg(t,tP-.75,tP-.3));if(via<1){g.save();g.translate(0,-via*900);C.strip('Il futuro',330,452,124,{r:-.04});C.lettere('LO PESCAVA',540,672,176,[C.RO,'#24365e','#2f6b3a'],{max:960,st:1.05,t:t,balla:1});C.strip('un bambino',652,800,124,{r:.03,bg:C.RO,c:'#fff6dc'});g.restore()}}
/* ---- la strada ---- */
function scenaB(t){var cx=key([[5.3,540],[6.62,600,'sine'],[7.95,4340,'io'],[15.7,4340]],t),z=key([[5.3,1.04],[6.6,1],[7.95,.96],[tFor,.97],[15.0,1.04,'sine'],[15.85,3.4,'i']],t),cy=key([[5.3,960],[6.62,960],[7.95,776,'io'],[15.0,770],[15.85,1010,'i']],t);
 C.raggi('#f3a35a','#f6b26c',540+(4340-cx)*.05,900,t*.03,18);
 g.save();g.translate(540,960);g.scale(z,z);g.translate(0,-cy);
 g.fillStyle='#fbe3b4';g.beginPath();g.arc(230-(cx-540)*.05,560,150,0,TAU);g.fill();
 [[300,520,.9,.10],[900,430,.7,.08],[1500,560,1,.12]].forEach(function(n){C.put(S.nuv,((n[0]-cx*n[3]+t*8+1600)%2000)-460,n[1],{k:n[2]})});
 g.save();g.translate(-cx*.35+200,0);C.striscia(-900,2900,1010,900,'#e8865a',C.ondina(170,70,.6));g.restore();
 g.save();g.translate(-cx*.6+300,0);C.striscia(-900,3600,1120,900,'#c96a4e',C.ondina(130,46,2.2));for(var i=0;i<9;i++)C.put(i%3?S.piop:S.pino,980+i*190,1140,{k:.5+.1*(i%3)});g.restore();
 g.translate(-cx,0);
 S.case_.forEach(function(c,i){C.put(c,-60+i*300+(i>1?380:0),1250,{k:1})});C.put(S.case_[1],-330,1250);C.put(S.case_[0],1500,1250);
 // monte e santuario
 C.striscia(3500,5200,1220,900,'#a34f4a',function(x){return -560*Math.exp(-Math.pow((x-4340)/420,2))},{st:20});
 var y=1235;S.t.forEach(function(s,i){var p=C.alza(t,(i===0?tSan-.42:tSan-.42+i*.17),.42);if(p>0)C.put(s,4340,y-i*[0,150,136,140,133][i]*1-(i>1?6*i:0),{sy:p,k:1})});
 var pt=C.alza(t,tSan+.5,.4);if(pt>0)C.put(S.tem,4340,674,{sy:pt,k:.92});
 // la dea
 var pd=C.alza(t,tFor-.1,.5);if(pd>0){g.save();g.globalAlpha=.8*clamp(pd);g.translate(4340,400);for(i=0;i<16;i++){g.rotate(TAU/16);g.fillStyle=i%2?'#fff3da':C.GI;g.beginPath();g.moveTo(-20,-150);g.lineTo(0,-300-18*Math.sin(t*4+i));g.lineTo(20,-150);g.fill()}g.restore();C.attore(S.dea,4340,560+0*pd,340,{sy:pd,b1:2.6+Math.sin(t*2)*.1,b2:-.5+Math.sin(t*2)*.1})}
 // strada di basoli
 C.striscia(-500,5400,1236,700,'#8d7fa6',C.ondina(240,8,0));g.fillStyle='rgba(50,30,70,.30)';for(i=0;i<130;i++){var X=-460+i*46;[0,1,2].forEach(function(r){g.beginPath();g.roundRect(X+(r%2?22:0),1262+r*44,38,34,9);g.fill()})}
 C.put(S.tram,lerp(-260,1300,seg(t,5.3,8.2)),1262,{k:1.05});
 // fedeli
 S.gente.concat(S.gente).forEach(function(s,i){var d=i%2?1:-1,t0=tFed-.55+Math.floor(i/2)*.16,p=seg(t,t0,t0+2.6),fx=4340+d*(90+Math.floor(i/2)*62),x=fx+d*760*(1-E.o(p));if(p<=0)return;C.attore(s,x,1330+(i%3)*34,300,{passo:p<1?t*9+i:0,b1:p<1?1.9:2.4+Math.sin(t*5+i)*.2,b2:t>tDea-.9?-1.1+Math.sin(t*6+i)*.12:1.1,mir:d>0})});
 C.striscia(-500,5400,1500,700,'#8fa95a',C.ondina(200,16,1));fiori(-400,1700,1590,3,1);fiori(3500,5200,1600,4,1);C.striscia(-500,5400,1690,700,'#6f9459',C.ondina(160,18,2.4));fiori(-400,1700,1800,5,1.3);fiori(3500,5200,1800,6,1.3);g.restore();
 if(t<7.7){var a=C.alza(t,tVia-.12,.35),su=E.i(seg(t,6.95,7.5));if(a>0){g.save();g.translate(540,0);g.rotate(Math.sin((t-tVia)*7)*.05*Math.exp(-(t-tVia)*1.8));g.strokeStyle='#fdf6e6';g.lineWidth=7;g.beginPath();g.moveTo(-250,-20);g.lineTo(-250,460-su*900);g.moveTo(250,-20);g.lineTo(250,460-su*900);g.stroke();C.put(S.t1,0,lerp(-60,780,clamp(a))-su*1000,{k:1.12});g.restore()}}
 if(t>15.55){g.fillStyle='rgba(29,21,64,'+seg(t,15.55,15.85)+')';g.fillRect(0,0,1080,1920)}}
/* ---- le sorti ---- */
function scenaC(t){grotta(t);terra(1130,'#3d2f74');sassi(1480,['#352a68','#2a2058','#1f1746']);if(t<tMad)cristalli(t);
 var via=seg(t,tEst-.15,tEst+.25);
 // tavolette in cerchio
 var n=9;for(var i=0;i<n;i++){var p=seg(t,tInc-.6+i*.07,tInc-.2+i*.07);if(p<=0)continue;var pr=t>tNon-.2?1-E.io(seg(t,tNon-.3+i*.03,tNon+.15+i*.03)):1,a=i*TAU/n+t*.55,R1=330*E.o(p)*pr;if(pr<=0.01)continue;C.put(S.vuota,540+Math.cos(a)*R1*1.02,lerp(1230,760+Math.sin(a)*R1*.62,E.o(p)*pr)+60,{k:.36*E.back(p)*(.6+.4*pr),r:Math.sin(t*2+i)*.16})}
 var ps=seg(t,tSor-.12,tSor+.14)*(1-seg(t,tNon-.35,tNon-.1));if(ps>0){C.strip('le sorti',540,770,190,{a:ps,r:-.035,bg:C.GI})}
 // il bambino scende dal filo
 if(t>tEst-.2){var d=E.back(seg(t,tEst-.15,tEst+.5)),pr=seg(t,tBam+.1,tBam+.5),by=lerp(300,1230,d)-E.io(pr)*150,al=seg(t,tGio-.3,tGio+.1);
   if(al>0){g.save();g.globalAlpha=al;g.beginPath();g.arc(540,by-330,430+Math.sin(t*4)*10,0,TAU);g.fillStyle='rgba(243,183,59,.9)';g.fill();g.translate(540,by-330);g.rotate(t*.25);for(i=0;i<18;i++){g.rotate(TAU/18);g.fillStyle=i%2?'#fff3da':'#f7cd6a';g.beginPath();g.moveTo(-46,-300);g.lineTo(0,-430-(i%2)*30);g.lineTo(46,-300);g.fill()}g.restore()}
   g.strokeStyle='#fdf6e6';g.lineWidth=5;g.beginPath();g.moveTo(440,-20);g.lineTo(480,by-420);g.moveTo(640,-20);g.lineTo(600,by-420);g.stroke();
   C.attore(t>tBam+.2?S.bimboG:S.bimbo,540,by,620,{b1:t>tBam?lerp(1.6,-2.2,E.io(pr)):1.75,b2:t>tBam?lerp(1.5,-.94,E.io(pr)):1.4,l:200,corta:1,r:Math.sin(t*2.6)*.03,mano:function(){}});
   if(t>tBam)C.put(S.vuota,540+Math.sin(t*3)*6,lerp(1190,by-330-250,E.io(pr))+60,{k:lerp(.3,.62,pr),r:Math.sin(t*3)*.05});
   C.strip('Giove bambino',540,430,104,{a:seg(t,tGio-.1,tGio+.15)*(1-seg(t,tMad-.6,tMad-.4)),r:-.02,bg:C.RO,c:'#fff6dc'})}
 C.put(S.pozzo,540,1440,{k:1.15});
 // mani che non possono toccare
 if(t>tNon-.75&&t<tEst+.4){var v=E.o(seg(t,tNon-.75,tNon-.05))*(1-E.i(seg(t,tEst-.35,tEst+.1)))*(1-.14*Math.max(0,Math.sin((t-tNon)*18))*(t>tNon?1:0));[[840,0],[1000,.06],[1150,-.05]].forEach(function(q,i){C.put(S.mano,-300+v*[470,520,430][i],q[0]+80,{r:q[1],k:.95});C.put(S.mano,1380-v*[470,430,520][i],q[0]+120,{r:-q[1],k:.95,mir:1})});
   C.strip('NON TOCCARE',540,600,136,{a:seg(t,tNon-.05,tNon+.18)*(1-seg(t,tEst-.3,tEst-.1)),r:-.05,bg:C.RO,c:'#fff6dc'})}
 // le madri
 S.madri.forEach(function(s,i){var p=C.alza(t,tMad-.5+i*.07,.4);if(p>0)C.attore(s,120+i*210,1640+(i%2)*40,560,{sy:p,b1:3.75+Math.sin(t*7+i)*.16,b2:-.6+Math.sin(t*7+i+1)*.16,passo:0})});
 for(i=0;i<10;i++){var u=seg(t,tMad-.1+i*.12,tMad+1.6+i*.12);if(u>0&&u<1)C.put(S.cuore,80+(i*293)%940,1200-u*720,{k:.5+.4*((i*7)%5)/5,r:Math.sin(u*9+i)*.3,a:1-seg(u,.75,1)})}}
/* ---- da Gabii a Praeneste ---- */
var VIA=(function(){var p=[],n=160;for(var i=0;i<=n;i++){var u=i/n;p.push([540+Math.sin(u*Math.PI*2.4+.4)*(290-110*u),1640-u*840])}return p})();
function scenaD(t){C.raggi('#8fb27a','#9abd84',540,1000,t*.03,18);
 C.striscia(-100,1180,640,1400,'#7fa368',C.ondina(150,36,1));C.striscia(-100,1180,980,1200,'#6f9459',C.ondina(130,34,3));C.striscia(-100,1180,1330,1200,'#5f864b',C.ondina(140,30,.4));
 [[130,880,.42],[960,960,.46],[960,1200,.42],[90,1330,.5],[110,1620,.55],[1000,1640,.6]].forEach(function(q,i){C.put(i%2?S.pino:S.piop,q[0],q[1],{k:q[2]})});
 var f=key([[tIni-.1,0],[tIni+.7,.22,'o'],[tGab-.5,.42,'sine'],[tGab+.1,.675,'io'],[tPoi,.675],[tPra+.15,1,'io']],t),n=Math.floor(f*160);
 function traccia(c,w,dy){g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.beginPath();for(var i=0;i<=n;i++)g[i?'lineTo':'moveTo'](VIA[i][0],VIA[i][1]+(dy||0));g.stroke()}
 traccia('rgba(28,10,30,.25)',112,12);traccia('#fdf6e6',112);traccia('#8d7fa6',92);g.fillStyle='rgba(50,30,70,.32)';for(var i=0;i<=n;i+=4){var q=VIA[i],b=VIA[Math.min(160,i+1)],a=Math.atan2(b[1]-q[1],b[0]-q[0]);g.save();g.translate(q[0],q[1]);g.rotate(a);[-28,0,28].forEach(function(d,k){g.beginPath();g.roundRect(-9+(k%2?10:0),d-11,20,22,6);g.fill()});g.restore()}
 C.put(S.porta,VIA[0][0]-150,1650,{k:.8,sy:C.alza(t,tIni-.1,.4)});C.strip('Roma',VIA[0][0]-150,1700,1,{a:0});
 var pg=VIA[108],pp=VIA[160];
 C.put(S.tem,pg[0]-170,pg[1]+34,{k:.62,sy:C.alza(t,tGab-.15,.4)});C.strip('Gabii',pg[0]-170,pg[1]+70,74,{a:seg(t,tGab-.1,tGab+.15),bg:C.GI,r:-.03});
 S.t.forEach(function(s,k){C.put(s,pp[0]+0,pp[1]+20-[0,150,286,420,532][k]*.34,{k:.34,sy:C.alza(t,tPra-.15+k*.05,.35)})});
 C.strip('Praeneste',pp[0],pp[1]+92,88,{a:seg(t,tPra-.05,tPra+.2),r:.02});C.strip('oggi Palestrina',pp[0]+60,pp[1]+176,62,{a:seg(t,tPal-.1,tPal+.15),f:'Fel',it:1,bg:C.GI,r:-.02});
 if(t<tPoi+.1){var st=seg(t,A('solo')-.05,A('solo')+.2);if(st>0){g.save();g.translate(pg[0]+20,pg[1]-90);g.scale(E.back(st),1);[0,1,2,3,4,5].forEach(function(k){g.fillStyle=k%2?C.BO:C.RO;g.fillRect(-120+k*40,-20,40,40)});g.restore()}}
 var u=seg(t,tNome+.1,35.4);if(u>0){var qq=VIA[Math.floor(lerp(4,128,u))],q2=VIA[Math.floor(lerp(4,128,u))+2];C.put(S.tram,qq[0],qq[1]+16,{k:.46,r:0,mir:q2[0]<qq[0]})}
 // targa che si gira
 var fl=seg(t,tNome-.25,tNome+.25),sx=Math.cos(fl*Math.PI),pe=C.alza(t,tIni+.05,.45);g.save();g.translate(540,462);g.scale(Math.max(.02,Math.abs(sx))*.7*clamp(pe)*(1+.06*Math.exp(-Math.max(0,t-tNome-.2)*5)),.7*pe);C.put(fl<.5?S.t0:S.t1,0,0,{ay:.5});g.restore()}
/* ---- pesca la tua ---- */
var tQ=A('qualcosa')-.3,tCh=A('chiederesti')+.55;
function scenaE(t){C.raggi('#4a3a86','#5646a0',540,800,t*.12,18);var i=Math.floor((t-35.6)/.1),k=((i*7)%16+16)%16,go=E.back(seg(t,35.6,36.0));
 C.attore(S.bimboG,540,1985,840,{b1:-1.92+Math.sin(t*5)*.03,b2:-1.22-Math.sin(t*5)*.03,l:300,corta:1});
 g.save();g.translate(540,846);g.rotate((i%2?.018:-.018));g.scale(go*1.3,go*1.3);C.put(S.sorti[k],0,0,{ay:.5});g.restore();
 C.strip('Metti in pausa:',540,416,100,{a:seg(t,tQ,tQ+.25),r:-.025});C.strip('è la tua sorte',540,528,100,{a:seg(t,tQ+.3,tQ+.55),r:.02,bg:C.GI});
 C.strip('Scrivila nei commenti',540,1160,74,{a:seg(t,tCh,tCh+.25),r:-.015,bg:C.RO,c:'#fff6dc'})}
function scena(t,G){if(t<5.3)scenaA(t);else if(t<15.85)scenaB(t);else if(t<26.75)scenaC(t);else if(t<35.6)scenaD(t);else scenaE(t);
 // sipario di carta tra una scena e l'altra
 [[5.3,'#d42a1e'],[26.75,'#f3b73b'],[35.6,'#d42a1e']].forEach(function(q){var u=(t-q[0]+.24)/.48;if(u>0&&u<1){var x=lerp(-1500,1500,E.io(u));g.save();g.translate(x,0);g.fillStyle='rgba(28,10,30,.35)';g.fillRect(-160,0,1420,1920);g.fillStyle=C.BO;g.fillRect(-140,0,1380,1920);g.fillStyle=q[1];g.fillRect(-122,0,1344,1920);g.restore()}})}
C.avvia(DUR,prepara,scena,{segui:10.6,scrivi:{}});
})();
