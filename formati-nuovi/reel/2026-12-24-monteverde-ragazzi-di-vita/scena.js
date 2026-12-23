(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,TAU=Math.PI*2,DUR=38.2,g,S={};
var tRic=A('riccetto'),tFur=A('furti'),tBag=A('bagni'),tEsp=A('espedienti'),tMa=A('ma'),tPon=A('ponte'),tTuf=A('tuffa'),tBar=A('barca'),tSal=A('salvare'),tRon=A('rondine'),tAnn=A('annegando'),tViv=A('vive'),tMad=A('madre'),tScu=A('scuola'),tFam=A('famiglie'),tCro=A('crolla'),tMuo=A('muore'),tMar=A('marcello'),tCre=A('cresce'),tQue=A('questa'),tRag=A('ragazzi',1),tPas=A('pier'),tTu=A('ragazzino,');
var P2=10.05,P3=16.75,P4=29.2,T5=33.55;
function ponte(){return C.sprite(1500,620,function(x){var p=P('M0 616 L0 210 C300 110 520 70 750 70 C980 70 1200 110 1500 210 L1500 616 L1380 616 C1380 470 1300 380 1190 380 C1080 380 1000 470 1000 616 L880 616 L880 600 L620 600 L620 616 L500 616 C500 470 420 380 310 380 C200 380 120 470 120 616 Z');var q=new Path2D();q.addPath(p);C.ritaglia(x,[[p,'#e2b36e']],18);x.save();x.clip(p);x.strokeStyle='rgba(120,60,30,.28)';x.lineWidth=5;for(var j=0;j<10;j++){x.beginPath();x.moveTo(0,250+j*46);x.lineTo(1500,250+j*46);x.stroke();for(var i=0;i<18;i++){x.beginPath();x.moveTo(i*88+(j%2?44:0),250+j*46);x.lineTo(i*88+(j%2?44:0),296+j*46);x.stroke()}}x.strokeStyle='#c98d4f';x.lineWidth=26;[310,1190].forEach(function(X){x.beginPath();x.moveTo(X-190,620);x.bezierCurveTo(X-190,450,X-110,372,X,372);x.bezierCurveTo(X+110,372,X+190,450,X+190,620);x.stroke()});x.restore();
  x.strokeStyle=C.BO;x.lineWidth=16;x.lineCap='round';x.beginPath();x.moveTo(0,186);x.bezierCurveTo(300,86,520,46,750,46);x.bezierCurveTo(980,46,1200,86,1500,186);x.stroke();x.strokeStyle='#c98d4f';x.lineWidth=8;x.stroke();
  x.fillStyle=C.BO;x.beginPath();x.arc(750,330,96,0,TAU);x.fill();x.save();x.globalCompositeOperation='destination-out';x.beginPath();x.arc(750,330,78,0,TAU);x.fill();x.restore()},{s:.9,b:14})}
function barca(){return C.sprite(560,150,function(x){C.ritaglia(x,[[P('M10 20 C120 44 440 44 550 14 C540 90 470 140 400 144 L150 144 C70 140 20 90 10 20 Z'),'#2f6b3a'],[P('M6 12 C120 40 440 40 554 6 L550 32 C440 62 120 62 12 38 Z'),'#fbf1da']],14);x.fillStyle='rgba(255,255,255,.2)';x.fillRect(60,86,430,9)},{s:1})}
function scuola(){var o={w:900,h:640,c:'#e6b25a',tetto:'#a83a2a',n:7,piani:4,piatto:1,luce:function(i,j){return (i*5+j*3)%4!==1},pers:'rgba(120,60,20,.25)'};return C.palazzo(o)}
var PEZZI=[P('M-40 -40 L360 -40 L300 180 L410 330 L-40 300 Z'),P('M360 -40 L960 -40 L960 210 L640 260 L410 330 L300 180 Z'),P('M-40 300 L410 330 L350 520 L430 700 L-40 700 Z'),P('M410 330 L640 260 L700 480 L620 700 L430 700 L350 520 Z'),P('M640 260 L960 210 L960 700 L620 700 L700 480 Z')],VOLI=[[-170,-.5],[120,.55],[-260,.35],[20,-.3],[250,-.45]];
function prepara(){g=C.K.g;
 S.ric=C.persona({tipo:'canotta',c1:'#fffaf0',c2:'#5b6b78',hair:'ricci',cap:'#2a1712',pelle:1,scalzo:1});S.ricO=C.persona({tipo:'canotta',c1:'#fffaf0',c2:'#5b6b78',hair:'ricci',cap:'#2a1712',pelle:1,scalzo:1,bocca:'o'});S.ricT=C.persona({tipo:'canotta',c1:'#fffaf0',c2:'#5b6b78',hair:'ricci',cap:'#2a1712',pelle:1,scalzo:1,occhi:'chiusi',bocca:'giu',sop:-1});
 S.uomo=C.persona({tipo:'giacca',c1:'#34323a',c2:'#4a4048',c3:'#fffaf0',crav:0,hair:'ricci',cap:'#2a1712',pelle:1,bocca:'giu',sop:-1});
 S.mamma=C.persona({tipo:'gonna',c1:'#7a2f5c',c2:'#f0a190',hair:'lunghi',cap:'#3a241c',pelle:1});S.mammaT=C.persona({tipo:'gonna',c1:'#7a2f5c',c2:'#f0a190',hair:'lunghi',cap:'#3a241c',pelle:1,occhi:'chiusi',bocca:'giu',sop:-1});S.marc=C.persona({tipo:'canotta',c1:'#e8745a',c2:'#3b4a5e',hair:'frangia',cap:'#5a3a20',pelle:0});
 S.am=[C.persona({tipo:'canotta',c1:'#f3b73b',c2:'#4a5a3a',hair:'corti',cap:'#3a241c',pelle:2,occhi:'gioia',bocca:'ride'}),S.marc,C.persona({tipo:'canotta',c1:'#7fb0a6',c2:'#7a3b2e',hair:'tonsura',cap:'#6b4a2f',pelle:0,hat:'coppola'})];
 S.fam=[['gonna','#2f6b3a','lunghi'],['giacca','#5b6b78','corti'],['gonna','#c2313a','velo'],['canotta','#fbf1da','frangia']].map(function(q,i){return C.persona({tipo:q[0],c1:q[1],c2:i%2?'#3b2b33':'#f3b73b',hair:q[2],cap:['#3a241c','#2a1712','#24365e','#7a3f1c'][i],pelle:i%3})});
 S.pal=[C.palazzo({w:330,h:760,c:'#e8a05a',tetto:'#7a3b2e',n:4,piani:8,piatto:1}),C.palazzo({w:300,h:640,c:'#d9785a',tetto:'#5a2f3b',n:4,piani:7,piatto:1}),C.palazzo({w:340,h:840,c:'#efc27a',tetto:'#7a3b2e',n:4,piani:9,piatto:1})];
 S.pon=ponte();S.bar=barca();S.scu=scuola();S.nuv=C.nuvola();S.pin=C.pino();
 S.spr=C.sprite(420,360,function(x){var F=[];[[-70,-1],[-38,-.55],[0,0],[38,.55],[70,1]].forEach(function(q,i){var h=[190,270,330,270,190][i];F.push([P('M'+(210+q[0]-26)+' 350 Q'+(210+q[0]*1.7)+' '+(350-h*.6)+' '+(210+q[0]*2.3)+' '+(350-h)+' Q'+(210+q[0]*1.9+34)+' '+(350-h*.5)+' '+(210+q[0]+26)+' 350 Z'),i%2?'#bfe0e6':'#8cc4cf'])});C.ritaglia(x,F,12)},{s:1})}
function panni(x0,x1,y,t){g.strokeStyle=C.BO;g.lineWidth=5;g.beginPath();g.moveTo(x0,y);g.quadraticCurveTo((x0+x1)/2,y+60,x1,y);g.stroke();var n=5;for(var i=0;i<n;i++){var u=(i+.6)/(n+.2),x=lerp(x0,x1,u),yy=y+60*4*u*(1-u)*.5;g.save();g.translate(x,yy);g.rotate(Math.sin(t*2+i)*.07);g.fillStyle=C.BO;g.fillRect(-32,-4,64,86);g.fillStyle=['#c2313a','#fffaf0','#3f7fa6','#f3b73b','#7fb0a6'][i%5];g.fillRect(-27,0,54,77);g.restore()}}
/* 1 · Donna Olimpia */
function s1(t){var k=C.apertura(t,-1,P2+.2),cx=key([[0,540],[3.3,560,'sine'],[4.2,540,'io'],[P2,540]],t),z=key([[0,1.03],[3.3,1.10,'sine'],[4.1,1.0,'io'],[P2,1.03,'sine']],t);
 g.save();g.translate(540,1330);g.scale(z,z);g.translate(-cx,-1330);C.fondale(k,'#f2a86a','#f5b47c',700,560,t*.03);
 C.inpiedi(k,1330,function(){g.fillStyle='#fbe3b4';g.beginPath();g.arc(820,520,130,0,TAU);g.fill();[[180,560,.8],[620,430,.6],[980,660,.7]].forEach(function(n,i){C.put(S.nuv,n[0]+Math.sin(t*.5+i)*26,n[1],{k:n[2]})})});
 C.inpiedi(k,1345,function(){C.put(S.pal[1],60,1330,{k:.92});C.put(S.pal[1],1010,1330,{k:.92,mir:1});C.put(S.pin,400,1335,{k:.5})});
 C.inpiedi(k*(t<.8?1:1),1370,function(){C.put(S.pal[0],-20,1375);C.put(S.pal[2],880,1375,{k:.86});panni(140,730,930,t)});
 C.striscia(-300,1400,1372,500,'#c9a56a',C.ondina(150,8,1));
 S.am.forEach(function(s,i){var q=C.apertura(t,.0+i*.0-1,P2+.1);C.attore(s,[120,960,840][i],1480+i*26,330,{sy:q,b1:2.5+Math.sin(t*4+i)*.2,b2:-.5+Math.sin(t*5+i)*.2,corta:1,passo:t*4+i})});
 var kr=t<tRic-.35?0:C.apertura(t,tRic-.35,P2+.15,.5);C.attore(S.ric,520,1610,680,{sy:kr,b1:t>tFur?lerp(1.9,2.5,seg(t,tFur,tFur+.2)):1.9,b2:t>tFur?-.6+Math.sin(t*3)*.1:1.1,corta:1});g.restore();
 // titolo
 var v=E.i(seg(t,tRic-.75,tRic-.35));if(v<1){g.save();g.translate(0,-v*900);C.strip('Si tuffò',360,430,132,{r:-.04});C.strip('per salvare',560,560,108,{r:.02,f:'Fel',it:1,bg:C.GI});C.lettere('UNA RONDINE',540,730,150,[C.RO,'#24365e'],{max:960,st:1.05,t:t,balla:1});g.restore();C.rondine(lerp(-160,1240,seg(t,.0,3.2))*1+0,860-Math.sin(t*1.7)*70,.62,-.12+Math.cos(t*1.7)*.12,.55+.45*Math.sin(t*16))}
 // i tre mestieri
 var h=1-E.i(seg(t,P2-.35,P2));[[210,760,tFur,'#7a2230',function(g,r){g.fillStyle='#8a5a31';g.beginPath();g.roundRect(-70,-42,140,92,16);g.fill();g.fillStyle='#b98a55';g.beginPath();g.roundRect(-70,-42,140,44,16);g.fill();g.fillStyle=C.GI;g.beginPath();g.arc(0,8,12,0,TAU);g.fill();g.fillStyle='#7aa845';g.fillRect(-46,-72,92,34);g.fillStyle='#fff';g.font='700 28px Osw';g.textAlign='center';g.fillText('100',0,-45)}],
  [840,620,tBag,'#3f7fa6',function(g,r){g.fillStyle='#e3a97c';g.beginPath();g.arc(20,-22,30,0,TAU);g.fill();g.fillStyle='#2a1712';g.beginPath();g.arc(20,-34,30,Math.PI,TAU);g.fill();g.strokeStyle='#e3a97c';g.lineWidth=20;g.lineCap='round';g.beginPath();g.moveTo(-6,6);g.quadraticCurveTo(-50,-60,-74,-8);g.stroke();g.fillStyle='#bfe0e6';g.beginPath();g.moveTo(-104,20);for(var i=0;i<=8;i++)g.lineTo(-104+i*26,14+(i%2?-12:6));g.lineTo(104,70);g.lineTo(-104,70);g.fill()}],
  [820,980,tEsp,'#2f6b3a',function(g,r){[[-34,8,-.3],[36,-10,.25]].forEach(function(q,k){g.save();g.translate(q[0],q[1]);g.rotate(q[2]);g.fillStyle='#fffaf0';g.beginPath();g.roundRect(-36,-36,72,72,12);g.fill();g.fillStyle=C.RO;(k?[[0,0]]:[[-16,-16],[16,16],[0,0]]).forEach(function(d){g.beginPath();g.arc(d[0],d[1],8,0,TAU);g.fill()});g.restore()})}]].forEach(function(q,i){var p=seg(t,q[2]-.08,q[2]+.26);if(p>0)C.gettone(q[0],q[1],128,E.back(p)*h,(i-1)*.08+Math.sin(t*2+i)*.04,q[3],q[4])})}
/* 2 · Ponte Sisto */
function onde(y,col,a,l,v,t){C.striscia(-300,1400,y,900,col,C.festone(l,a,t*v),{st:12,om:.22,bordo:8})}
function s2(t){if(t<P2)return;var k=C.apertura(t,P2+.22,P3+.2),u=t-tTuf,z=key([[P2,1],[tPon+.8,1.04,'sine'],[tTuf-.2,1.07,'sine'],[tTuf+.5,1.16,'io'],[tAnn-.3,1.2,'sine'],[tAnn+.5,1.0,'io'],[P3,1.02]],t),cx=key([[P2,540],[tTuf-.2,540],[tTuf+.5,600,'io'],[tAnn-.3,640,'sine'],[tAnn+.5,540,'io']],t);
 g.save();g.translate(540,1130);g.scale(z,z);g.translate(-cx,-1130);C.fondale(k,'#8fc6c9','#9fd0d2',540,640,t*.03);
 C.inpiedi(k,1200,function(){g.fillStyle='#fff3da';g.beginPath();g.arc(300,520,110,0,TAU);g.fill();[[760,470,.8],[190,650,.6],[930,620,.55]].forEach(function(n,i){C.put(S.nuv,n[0]+Math.sin(t*.5+i)*26,n[1],{k:n[2]})});[[90,.55],[230,.62],[900,.6],[1040,.52]].forEach(function(q,i){C.put(S.pal[i%3],q[0],1010,{k:q[1]*.62})});C.striscia(-300,1400,985,400,'#7fa368',C.ondina(150,16,1));C.put(S.pon,540,1190,{k:.92})});
 var kw=clamp(k);onde(lerp(1500,1175,kw),'#3f8f9c',20,150,40,t);
 // la barca e i ragazzi
 var bx=300+Math.sin(t*1.3)*10+(t>tTuf?seg(t,tTuf,tTuf+.4)*-26:0),by=1290+Math.sin(t*2.2)*8;if(k>0){g.save();g.translate(bx,by);g.rotate(Math.sin(t*2.2)*.03+(t>tTuf?-.08*Math.exp(-(t-tTuf)*3):0));g.scale(1,Math.max(.01,k));C.attore(S.am[0],-130,-20,330,{b1:2.4+Math.sin(t*6)*.2,b2:t>tTuf?-1.1:.8,corta:1});if(t<tTuf-.03)C.attore(S.ric,70,-20,400,{b1:t>tPon?-2.2:2,b2:t>tPon?-.9:1.1,corta:1,r:Math.sin(t*2)*.02+seg(t,tTuf-.35,tTuf-.03)*.16});C.put(S.bar,0,36,{k:.98});g.restore()}
 onde(lerp(1560,1300,kw),'#2f7f90',24,190,-56,t);
 // la rondine che annega
 var rx=900,ry=1300,sal=seg(t,tAnn-.05,tAnn+.55);if(k>.3&&sal<=0){g.save();g.beginPath();g.rect(0,0,1080,ry+18);g.clip();C.rondine(rx+Math.sin(t*7)*8,ry-10+Math.sin(t*5)*10,.62,-.35+Math.sin(t*9)*.14,.5+.5*Math.sin(t*26));g.restore()}
 // il tuffo
 if(u>-.03&&u<.72){var p=clamp((u+.03)/.72),X=lerp(bx+70,650,p),Y=lerp(by-40,1330,p)-Math.sin(p*Math.PI)*430;g.save();g.translate(X,Y-170);g.rotate(lerp(.1,2.65,E.sine(p)));C.attore(S.ricO,0,190,400,{b1:-1.75,b2:-1.4,corta:1,l:230});g.restore()}
 if(u>.66&&u<1.5){var q=(u-.66)/.84;C.put(S.spr,650,1370+q*q*260,{k:E.o(clamp(q*3))*1.15,sy:1-q*.4});for(var i=0;i<12;i++){var a=-Math.PI/2+(i-5.5)*.22,v=420+((i*97)%260);g.fillStyle=i%2?'#bfe0e6':'#fdf6e6';g.beginPath();g.arc(650+Math.cos(a)*v*q,1320+Math.sin(a)*v*q+700*q*q,12*(1-q)+4,0,TAU);g.fill()}}
 // riemerge con la rondine in mano
 if(u>1.15){var p2=E.back(seg(u,1.15,1.6)),nx=lerp(690,900,E.io(seg(u,1.2,1.9)));g.save();g.beginPath();g.rect(-400,0,2000,1345);g.clip();C.attore(sal>0?S.ric:S.ric,nx,lerp(1800,1650,p2),470,{b1:sal>0?-2.0:2.6+Math.sin(t*10)*.3,b2:sal>0?-1.15:-.5,corta:1});g.restore();}
 onde(lerp(1640,1400,kw),'#256f82',26,230,70,t);onde(lerp(1720,1540,kw),'#1c5c70',28,260,-60,t);onde(lerp(1800,1700,kw),'#164a5c',28,300,50,t);
 if(sal>0){var w=seg(t,tAnn,P3+.1);g.save();g.globalAlpha=(1-seg(t,tAnn+1.0,tAnn+1.5));g.translate(900,1010);for(i=0;i<12;i++){g.rotate(TAU/12);g.fillStyle=i%2?'#fff3da':C.GI;g.beginPath();g.moveTo(-16,-120);g.lineTo(0,-190-120*sal);g.lineTo(16,-120);g.fill()}g.restore();C.rondine(lerp(900,250,E.sine(w)),lerp(1010,470,E.o(w)),lerp(.62,1.25,E.o(clamp(w*1.6))),lerp(-.5,-.15,w),.4+.6*Math.sin(t*17),w>.0)}
 g.restore();
 C.strip('Ponte Sisto',540,430,100,{a:seg(t,tPon-.05,tPon+.2)*(1-seg(t,tTuf-.1,tTuf+.12)),r:-.02})}
/* 3 · la scuola */
function s3(t){if(t<P3)return;var k=C.apertura(t,P3+.22,P4+.1),cr=t-tCro-.12,scossa=cr>0?Math.exp(-cr*2.4)*Math.sin(cr*52)*16:0,gri=seg(t,tCro+.1,tCro+1.0),z=key([[P3,1],[tCro-.1,1.06,'sine'],[tCro+1.6,1.0,'io'],[tCre-.2,1.05,'sine'],[tCre+1.3,1.0]],t);
 g.save();g.translate(540+scossa*.6,1330+scossa);g.scale(z,z);g.translate(-540,-1330);
 C.fondale(k,'#33406e','#3b497c',540,700,t*.02);if(gri>0){g.save();g.globalAlpha=gri*.75;C.fondale(k,'#4a4452','#524b5a',540,700,t*.02);g.restore()}
 C.inpiedi(k,1330,function(){g.fillStyle=gri>.5?'#b7afb0':'#fbe3b4';g.beginPath();g.arc(840,500,92,0,TAU);g.fill();var R=L.rng(3);for(var i=0;i<26;i++){g.fillStyle='rgba(251,241,218,'+(.5+.5*Math.sin(t*2+i))*(1-gri)+')';g.beginPath();g.arc(R()*1080,330+R()*420,3+R()*3,0,TAU);g.fill()}});
 C.inpiedi(k,1390,function(){g.save();g.translate(90,750);if(cr<=0)C.put(S.scu,450,640);else PEZZI.forEach(function(p,i){var d=i*.05,u=Math.max(0,cr-d),y=Math.min(u*u*1500,[560,520,300,270,300][i]),q=clamp(u/.7),f=S.scu;g.save();g.translate(VOLI[i][0]*q,y);g.translate(450,330);g.rotate(VOLI[i][1]*q);g.translate(-450,-330);g.globalAlpha=1-seg(cr,1.2,1.9);g.clip(p);g.drawImage(f.c,-f.m,-f.m,f.w+2*f.m,f.h+2*f.m);if(cr>.05){g.fillStyle='rgba(40,34,50,'+.45*clamp(cr*2)+')';g.fillRect(-60,-60,1100,900)}g.restore()});g.restore();
  if(cr<0)C.strip('scuola',540,790,72,{f:'Fel',bg:'#fbf1da',a:seg(t,tScu-.1,tScu+.15)})});
 C.striscia(-300,1400,1392,700,gri>.5?'#6b6470':'#7d6a58',C.ondina(150,10,1));
 // macerie
 if(cr>.3){var m=E.back(seg(cr,.35,.8));for(var i=0;i<16;i++){var R2=L.rng(i+40);g.save();g.translate(90+i*60,1410+R2()*50);g.rotate(R2()*2);g.scale(m,m);g.fillStyle=C.BO;g.fillRect(-42,-28,84,56);g.fillStyle=['#a98a5c','#8a5048','#8b8492'][i%3];g.fillRect(-35,-21,70,42);g.restore()}}
 // polvere
 if(cr>0&&cr<2.6)for(i=0;i<22;i++){var R3=L.rng(i+80),px=R3()*1080,pr=(80+R3()*150)*E.o(clamp(cr*1.6));g.globalAlpha=.85*(1-seg(cr,.7+R3()*.5,2.5))*k;g.fillStyle=['#e6d6bd','#cdbda6','#f3e6cf'][i%3];g.beginPath();g.arc(px+(px-540)*cr*.25,1330-R3()*340*clamp(cr*2)-cr*30,pr,0,TAU);g.fill();g.globalAlpha=1}
 // famiglie
 S.fam.forEach(function(s,i){var q=C.apertura(t,tFam-.6+i*.08,tCro+.12,.4,.2);if(q>0)C.attore(s,[70,190,900,1010][i],1470+(i%2)*26,400,{sy:q,b1:1.9,b2:1.2,corta:i===3})});
 // la madre, l'amico, il Riccetto
 var qm=C.apertura(t,tMad-.4,tMuo+1.0,.45,.7),qa=C.apertura(t,tMuo+1.2,tMar+1.0,.45,.7);C.attore(t<tCro?S.mamma:S.mammaT,300,1575,860,{sy:qm,b1:1.9,b2:t<tCro?.4:1.1,a:1-.0});C.attore(S.marc,790,1580,720,{sy:qa,b1:2.6,b2:1.2,corta:1});
 if(t>tMuo+.9&&t<P4)fiore(290,1575,seg(t,tMuo+.8,tMuo+1.2)*k);if(t>tMar+.9&&t<P4)fiore(800,1580,seg(t,tMar+.8,tMar+1.2)*k);
 var gr=E.io(seg(t,tCre-.1,tCre+1.0)),kr=C.apertura(t,P3+.35,P4+.05);if(gr<.5)C.attore(t<tCro?S.ric:S.ricT,560,1585,lerp(690,760,gr),{sy:kr*(1-Math.abs(gr-.0)*.15),b1:t<tCro?2.6:1.72,b2:1.42,corta:1});else C.attore(S.uomo,560,1585,lerp(780,960,gr),{sy:kr,b1:1.72,b2:1.42});
 g.restore();
 C.strip('in fretta',540,440,120,{a:seg(t,A('fretta')-.1,A('fretta')+.15)*(1-seg(t,P4-.1,P4+.1)),f:'Fel',it:1,r:-.02})}
function fiore(x,y,p){if(p<=0)return;g.save();g.translate(x,y);g.scale(E.back(clamp(p)),E.back(clamp(p)));g.strokeStyle='#4f7a3c';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(10,-50,0,-96);g.stroke();for(var i=0;i<6;i++){g.save();g.translate(0,-100);g.rotate(i*TAU/6);g.fillStyle=C.BO;g.beginPath();g.ellipse(0,-24,15,24,0,0,TAU);g.fill();g.restore()}g.fillStyle=C.GI;g.beginPath();g.arc(0,-100,13,0,TAU);g.fill();g.restore()}
/* 4 · il libro */
function s4(t){if(t<P4)return;C.raggi('#c2413a','#cb4f45',540,820,t*.05,20);
 var via=E.io(seg(t,T5-.1,T5+.5));
 g.save();g.translate(0,-via*0);if(via<1){g.save();g.translate(-via*1100,via*60);g.rotate(-via*.3);C.copertina(t,P4+.05,{c1:'#24365e',titolo:'Ragazzi',titolo2:'di vita',ty:170,sz:128,autore:'Pier Paolo Pasolini',anno:'Garzanti, 1955',ta:tPas,disegno:function(g,W,H,t){g.fillStyle='#f3b73b';g.beginPath();g.arc(120,40,96,0,TAU);g.fill();[[150,'#3f8f9c'],[215,'#2f7f90'],[280,'#256f82']].forEach(function(q,i){C.striscia(-W/2-20,W/2+20,q[0],500,q[1],C.festone(110+i*14,16,t*30*(i%2?-1:1)),{st:10,bordo:7})});C.rondine(-20,70,.86,-.25,.5+.5*Math.sin(t*9))}});g.restore()}g.restore();
 // giochi di cortile
 if(t>T5){var a=seg(t,T5+.1,T5+.6);C.striscia(-200,1300,lerp(2000,1400,E.back(a)),900,'#c9a56a',C.ondina(150,10,1));[0,1,2].forEach(function(i){var q=C.alza(t,T5+.25+i*.1,.45);C.attore([S.am[0],S.ric,S.am[2]][i],[190,540,890][i],1650+(i===1?40:0),i===1?600:520,{sy:q,b1:2.6+Math.sin(t*7+i)*.3,b2:-.5+Math.sin(t*6+i)*.3,corta:1,passo:t*5+i*2})});
  var bx=540+Math.sin(t*2.1)*330,by=1180-Math.abs(Math.sin(t*4.2))*300;g.save();g.translate(bx,by);g.rotate(t*4);C.gettone(0,0,56,E.back(clamp(a*1.2)),0,'#c2313a',function(g,r){g.fillStyle='#fffaf0';for(var i=0;i<4;i++){g.beginPath();g.moveTo(0,0);g.arc(0,0,r*.9,i*TAU/4,i*TAU/4+TAU/8);g.fill()}});g.restore();
  C.strip('E tu, da ragazzino,',540,440,92,{a:seg(t,tTu-.4,tTu-.12),r:-.02});C.strip('dove giocavi?',540,556,112,{a:seg(t,A('giocavi')-.15,A('giocavi')+.12),r:.02,bg:C.GI});C.strip('Scrivilo nei commenti',540,690,70,{a:seg(t,A('monteverde',1)+.3,A('monteverde',1)+.55),bg:C.INK,c:'#fff6dc',r:-.01})}}
function scena(t){g.fillStyle='#5b2a2f';g.fillRect(0,0,1080,1920);if(t<P4+.1)C.pagine(1330,{tavolo:'#5b2a2f'});if(t<P2+.25)s1(t);if(t>=P2&&t<P3+.25)s2(t);C.volta(t,P2+.02);if(t>=P3&&t<P4+.12)s3(t);C.volta(t,P3+.02);if(t>=P4)s4(t)}
C.avvia(DUR,prepara,scena,{segui:18.2,muti:function(w){return w[1]>=tRag-.02}});
})();
