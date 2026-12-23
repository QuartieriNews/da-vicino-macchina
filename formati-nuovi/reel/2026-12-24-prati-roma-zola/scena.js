(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,TAU=Math.PI*2,DUR=38.6,g,S={};
var tPie=A('pierre'),tFra=A('francese'),tSog=A('sogno'),tCit=A('città'),tAmi=A('amico'),tPorta=A('porta'),tCas=A('castello'),tUna=A('una',1),tPra=A('prati',2),tPio=A('pioppi'),tTev=A('tevere'),tOra=A('ora'),tPal=A('palazzi'),tUgu=A('uguali'),tMa=A('ma'),tFer=A('fermi'),tTet=A('tetto'),tFin=A('finite'),tVuo=A('vuote'),tFine=A('finestre'),tCie=A('cielo'),tLe=A('«le'),tPer=A('«per'),tQ=A('questa'),tRoma=A('roma',1),tZola=A('émile'),tTu=A('riesci'),tV=A('vuota');
var P2=11.1,P4=30.05,T5=34.0;
function corpo(c){return C.palazzo({w:360,h:640,c:c,n:4,piani:5,senza:1,buche:1,terra:1,s:1.15,fascia:'rgba(255,250,235,.55)'})}
function tetto(){return C.sprite(400,90,function(x){C.ritaglia(x,[[P('M10 84 L56 10 L344 10 L390 84 Z'),'#a83a2a'],[P('M90 20 L90 -10 L120 -10 L120 20 Z'),'#7a3b2e'],[P('M280 20 L280 -14 L308 -14 L308 20 Z'),'#7a3b2e']],14);x.strokeStyle='rgba(60,16,20,.35)';x.lineWidth=5;for(var i=0;i<8;i++){x.beginPath();x.moveTo(70+i*38,14);x.lineTo(40+i*46,82);x.stroke()}},{s:1.1,m:40})}
function castello(){return C.sprite(760,420,function(x){C.ritaglia(x,[[P('M20 416 L20 300 L740 300 L740 416 Z'),'#c98d5a'],[P('M90 310 L90 150 C90 110 670 110 670 150 L670 310 Z'),'#e0a66a'],[P('M250 130 L250 60 L510 60 L510 130 Z'),'#c98d5a'],[P('M340 66 L340 24 L420 24 L420 66 Z'),'#e0a66a'],[P('M372 26 L380 -14 L390 26 Z'),'#2a1a2c']],16);x.fillStyle='#5a2f4f';for(var i=0;i<14;i++)x.fillRect(110+i*40,140,22,22);for(i=0;i<8;i++)x.fillRect(150+i*62,214,16,36)},{s:1})}
function gru(){return C.sprite(900,980,function(x){C.ritaglia(x,[[P('M190 976 L214 120 L246 120 L270 976 Z'),'#7a5a3a'],[P('M40 150 L40 118 L880 96 L880 124 Z'),'#7a5a3a'],[P('M214 124 L230 20 L246 124 Z'),'#7a5a3a'],[P('M40 150 L40 230 L120 230 L120 146 Z'),'#5a4a4a']],14);x.strokeStyle=C.BO;x.lineWidth=6;for(var i=0;i<10;i++){x.beginPath();x.moveTo(206-i*1.4+6,200+i*78);x.lineTo(254+i*1.4,270+i*78);x.stroke()}x.strokeStyle='#5a4a4a';x.beginPath();x.moveTo(230,24);x.lineTo(860,100);x.moveTo(230,24);x.lineTo(60,122);x.stroke()},{s:1})}
function prepara(){g=C.K.g;
 S.pie=C.persona({tipo:'talare',c1:'#231a2c',c2:'#fffaf0',c3:'#4a3a5e',hat:'saturno',hair:'corti',cap:'#8a5a31',pelle:3});S.pieS=C.persona({tipo:'talare',c1:'#231a2c',c2:'#fffaf0',c3:'#4a3a5e',hat:'saturno',hair:'corti',cap:'#8a5a31',pelle:3,occhi:'gioia'});S.pieO=C.persona({tipo:'talare',c1:'#231a2c',c2:'#fffaf0',c3:'#4a3a5e',hat:'saturno',hair:'corti',cap:'#8a5a31',pelle:3,bocca:'o'});S.pieT=C.persona({tipo:'talare',c1:'#231a2c',c2:'#fffaf0',c3:'#4a3a5e',hat:'saturno',hair:'corti',cap:'#8a5a31',pelle:3,bocca:'giu',sop:-1});
 S.ami=C.persona({tipo:'giacca',c1:'#2f6b5a',c2:'#4a4048',c3:'#fffaf0',crav:'#d42a1e',hat:'feltro',hatc:'#3a3440',hair:'corti',cap:'#3a241c',pelle:1,extra:function(x){x.strokeStyle='#f3b73b';x.lineWidth=5;x.beginPath();x.arc(260,184,24,0,TAU);x.stroke();x.beginPath();x.moveTo(284,190);x.lineTo(296,300);x.stroke();x.fillStyle='#3a241c';x.beginPath();x.moveTo(186,232);x.quadraticCurveTo(204,218,221,228);x.quadraticCurveTo(240,218,256,232);x.quadraticCurveTo(238,240,221,235);x.quadraticCurveTo(204,240,186,232);x.fill()}});
 S.c=corpo('#e9b05a');S.t=tetto();S.cas=castello();S.gru=gru();S.pio=C.pioppo();S.nuv=C.nuvola();S.pin=C.pino();
 S.val=C.sprite(200,170,function(x){C.ritaglia(x,[[P('M10 160 L10 46 L190 46 L190 160 Z'),'#8a4a2a'],[P('M66 48 L66 14 L134 14 L134 48 L118 48 L118 30 L82 30 L82 48 Z'),'#5a2f1e']],12);x.fillStyle='#f3b73b';x.fillRect(38,46,16,114);x.fillRect(146,46,16,114)},{s:1});
 S.sogno=C.sprite(760,560,function(x){C.ritaglia(x,[[P('M80 430 C0 410 0 300 90 280 C40 170 170 90 250 140 C300 30 500 30 540 140 C640 90 750 190 690 290 C780 320 750 430 660 430 Z'),'#fffdf6'],[P('M250 480 m-34 0 a34 34 0 1 0 68 0 a34 34 0 1 0 -68 0 Z'),'#fffdf6'],[P('M196 536 m-19 0 a19 19 0 1 0 38 0 a19 19 0 1 0 -38 0 Z'),'#fffdf6']],12);[['#d42a1e',230],['#f3b73b',204],['#4f8a45',178],['#24618f',152]].forEach(function(q){x.strokeStyle=q[0];x.lineWidth=26;x.lineCap='butt';x.beginPath();x.arc(375,400,q[1],Math.PI,TAU);x.stroke()});[[230,'#e8745a',120],[330,'#f3b73b',170],[430,'#7fb0a6',140],[525,'#f0a190',110]].forEach(function(q){x.fillStyle=C.BO;x.fillRect(q[0]-46,400-q[2]-6,92,q[2]+6);x.fillStyle=q[1];x.fillRect(q[0]-40,400-q[2],80,q[2]);x.fillStyle='#a83a2a';x.beginPath();x.moveTo(q[0]-52,400-q[2]);x.lineTo(q[0],400-q[2]-46);x.lineTo(q[0]+52,400-q[2]);x.fill();x.fillStyle='#fffaf0';for(var j=0;j<2;j++)for(var i=0;i<2;i++)x.fillRect(q[0]-26+i*32,400-q[2]+18+j*44,20,26)});x.fillStyle='#7fa368';x.fillRect(130,398,500,24)},{s:1});
 S.oggi=[['#e8a05a','#a83a2a'],['#d9785a','#5a2f3b'],['#efc27a','#7a3b2e']].map(function(q,i){return C.palazzo({w:330,h:640+i*40,c:q[0],tetto:q[1],n:4,piani:6,piatto:1,luce:function(a,b){return (a*5+b*3+i)%4!==0}})});
 S.auto=['#d42a1e','#24618f'].map(function(c){return C.sprite(300,130,function(x){C.ritaglia(x,[[P('M14 104 C10 70 30 60 70 56 C96 20 120 14 160 14 C200 14 222 30 238 56 C278 60 292 74 286 104 Z'),c]],12);x.fillStyle='#bfe0e6';x.beginPath();x.moveTo(92,56);x.quadraticCurveTo(112,28,150,28);x.lineTo(150,56);x.fill();x.beginPath();x.moveTo(162,56);x.lineTo(162,28);x.quadraticCurveTo(196,28,216,56);x.fill();x.fillStyle='#2a1a2c';[80,222].forEach(function(X){x.beginPath();x.arc(X,104,24,0,TAU);x.fill()});x.fillStyle='#8a7f78';[80,222].forEach(function(X){x.beginPath();x.arc(X,104,9,0,TAU);x.fill()})},{s:1})})}
function fiori(y,seme,k,al){var R=L.rng(seme);for(var i=0;i<24;i++){var x=-20+i*50+R()*30,h=(60+R()*120)*k*al,c=['#d42a1e','#f3b73b','#fffdf6','#e8745a','#8f7fe0'][Math.floor(R()*5)],yy=y+R()*40;if(h<4)continue;g.strokeStyle='#4f7a3c';g.lineWidth=8*k;g.lineCap='round';g.beginPath();g.moveTo(x,yy);g.quadraticCurveTo(x+14,yy-h*.5,x+(R()-.5)*30,yy-h);g.stroke();g.fillStyle=C.BO;g.beginPath();g.arc(x,yy-h,23*k,0,TAU);g.fill();g.fillStyle=c;g.beginPath();g.arc(x,yy-h,17*k,0,TAU);g.fill()}}
/* 1 · Pierre e il sogno */
function s1(t){var k=C.apertura(t,-1,P2+.2),cx=key([[0,540],[tAmi+.2,540],[P2,1180,'io']],t),z=key([[0,1.02],[tSog-.2,1.0,'sine'],[tSog+.5,1.06,'io'],[tAmi,1.0,'io']],t);
 g.save();g.translate(540,1330);g.scale(z,z);g.translate(-540,-1330);C.fondale(k,'#f0b9a0','#f4c6b0',540,820,t*.03);
 C.inpiedi(k,1330,function(){g.fillStyle='#fff3da';g.beginPath();g.arc(220,560,120,0,TAU);g.fill();[[90,700,.7],[960,480,.8],[700,640,.5]].forEach(function(n,i){C.put(S.nuv,n[0]+Math.sin(t*.5+i)*26-(cx-540)*.2,n[1],{k:n[2]})})});
 g.save();g.translate(540-cx,0);
 // titolo d'apertura: la fila di palazzi vuoti
 var fv=1-E.i(seg(t,tPie-.55,tPie-.1));C.inpiedi(k*Math.max(fv,.001),1340,function(){[[-80,.86],[230,.86],[540,.86],[850,.86],[1160,.86]].forEach(function(q){C.put(S.c,q[0],1345,{k:q[1]});C.put(S.t,q[0],1345-640*q[1]+16,{k:q[1]})})});
 var fc=C.alza(t,tPie-.1,.5);C.inpiedi(k,1340,function(){C.put(S.cas,1420,1345,{k:1.0,sy:fc});for(var i=0;i<3;i++)C.put(S.pio,[40,1010,1880][i],1345,{k:.8,sy:fc})});
 C.striscia(-900,2600,1342,700,'#c98d6a',C.ondina(190,8,1));C.striscia(-900,2600,1590,700,'#a8705a',C.ondina(170,12,2));
 // Pierre
 var kp=C.alza(t,tPie-.35,.5),mu=t>tPorta-.35,px=t<tAmi?540:lerp(540,1260,E.io(seg(t,tPorta-.4,P2+.1)));var so=t>tSog-.15&&t<tAmi-.1;
 C.attore(so?S.pieS:S.pie,px,1620,740,{sy:1,b1:so?-2.3+Math.sin(t*4)*.06:1.85,b2:so?-.85-Math.sin(t*4)*.06:1.25,passo:mu?t*8:0});
 if(t>tPie-.1)C.put(S.val,px-210,1640,{k:.95*clamp(kp),r:mu?Math.sin(t*8)*.04:0});
 // l'amico
 var ka=C.apertura(t,tAmi-.3,P2+.15,.45,.2);C.attore(S.ami,px+lerp(330,290,seg(t,tPorta-.4,tPorta)),1640,760,{sy:ka,b1:mu?2.75:2.2,b2:mu?-.5+Math.sin(t*3)*.05:1.1,passo:mu?t*8+1.4:0});
 var ks=C.apertura(t,tSog-.05,tAmi-.05,.5,.25);if(ks>0){g.save();g.translate(600,930);g.scale(ks,ks);g.rotate(Math.sin(t*2)*.012);C.put(S.sogno,0,0,{k:1.12});g.restore()}
 g.restore();g.restore();
 var v=E.i(seg(t,tPie-.6,tPie-.2));if(v<1){g.save();g.translate(0,-v*900);C.strip('Un quartiere',400,430,118,{r:-.03});C.lettere('NUOVO',540,672,206,[C.RO,'#24365e','#2f6b3a'],{max:820,st:1.05,t:t,balla:1});C.strip('e vuoto',650,762,118,{r:.03,bg:C.GI});g.restore()}
 C.strip('1894',540,446,150,{a:seg(t,tPie-.05,tPie+.2)*(1-seg(t,tSog-.35,tSog-.15)),r:-.03,bg:C.RO,c:'#fff6dc'});
 C.strip('Prati di Castello',540,440,100,{a:seg(t,tCas-.35,tCas-.1)*(1-seg(t,P2-.1,P2+.1)),r:-.02})}
/* 2 · dai prati ai palazzi */
var PALI=(function(){var o=[];[[1120,.50,-60,186,7],[1230,.72,-20,268,5],[1392,1.04,-70,398,4]].forEach(function(r,j){for(var i=0;i<r[4];i++)o.push({x:r[2]+i*r[3]+(j===1?0:0),y:r[0],k:r[1],j:j})});var ord=[0,3,6,1,5,2,4,8,10,7,11,9,13,14,12,15];return o.map(function(q,i){q.n=ord.indexOf(i);return q})})();
var W0=PALI[13]; // il palazzo della finestra
function s2(t){if(t<P2)return;var k=C.apertura(t,P2+.22,P4+.25),gr=seg(t,tFer-.1,tFer+.8);
 var bw=W0?{x:W0.x-360*W0.k/2+10*W0.k+(340/4)*(1.5)*W0.k,y:W0.y-640*W0.k+(6+20+((634-109)/5)*(1+.45))*W0.k}:{x:540,y:900};
 var zf=key([[tFine-.15,0],[tCie+.05,1,'io'],[tCie+.45,1],[tCie+.95,0,'io']],t),z=lerp(1,8.5,zf*zf),fx=lerp(540,bw.x,Math.min(1,zf*1.6)),fy=lerp(960,bw.y,Math.min(1,zf*1.6));
 g.save();g.translate(540,960);g.scale(z,z);g.translate(-fx,-fy);
 C.fondale(k,'#8fcadb','#a0d5e3',540,820,t*.03);
 C.inpiedi(k,1330,function(){g.fillStyle='#fff3c8';g.beginPath();g.arc(830,540,120,0,TAU);g.fill();[[160,520,.8],[640,440,.6],[980,760,.7],[bw.x-10,bw.y+16,.13],[bw.x+16,bw.y-8,.09]].forEach(function(n,i){C.put(S.nuv,n[0]+(i<3?Math.sin(t*.5+i)*30:0),n[1],{k:n[2]})})});
 // prati, fiume, pioppi
 var giu=E.io(seg(t,tOra-.1,tPal+1.6));C.striscia(-300,1400,1010,500,'#9cbc78',C.ondina(170,30,.4));C.inpiedi(k,1080,function(){for(var i=0;i<9;i++){var q=C.alza(t,tPio-.5+i*.06,.45)*(1-E.i(seg(t,tOra-.1+i*.11,tOra+.2+i*.11)));C.put(S.pio,-20+i*140,1085,{k:.62+.08*(i%3),sy:q,sk:Math.sin(t*1.5+i)*.02})}});
 var fi=seg(t,tTev-.7,tTev+.2);C.striscia(-300,1400,1078,300,'#7fa368',C.ondina(150,10,1));if(fi>0){g.save();g.beginPath();g.rect(-300,900,1800*E.io(fi),400);g.clip();C.striscia(-300,1500,1124,300,'#4fa3b4',C.festone(110,12,t*30),{st:12});C.striscia(-300,1500,1176,300,'#7fa368',C.ondina(150,10,2));g.restore()}
 // gru
 var kg=C.alza(t,tOra-.1,.6)*k,ag=t<tMa?Math.sin(t*1.5)*.05:Math.sin(tMa*1.5)*.05;if(kg>0){C.put(S.gru,760,1240,{k:.86,sy:kg,r:ag*.4});var hx=1080+ag*300,hy=lerp(700,560,.5+.5*Math.sin(Math.min(t,tMa)*2.4));g.strokeStyle='#5a4a4a';g.lineWidth=6;g.beginPath();g.moveTo(hx,470);g.lineTo(hx+Math.sin(t*2)*8,hy);g.stroke()}
 // palazzi uguali
 [0,1,2].forEach(function(j){if(j)C.striscia(-300,1400,[0,1226,1388][j]-4,700,gr>.5?['','#a39a86','#8f8478'][j]:['','#8fae6c','#b99a72'][j],C.ondina(160,8,j));PALI.forEach(function(q){if(q.j!==j)return;var t0=tOra+.05+q.n*.215,p=C.alza(t,t0,.4)*k*(j<2?1-seg(zf,.03,.3):1);if(p<=0.01)return;C.put(S.c,q.x,q.y,{k:q.k,sy:p});
   // tetti che volano via
   var fl=t-(tTet-.12+q.n*.03),X=q.x,Y=q.y-640*q.k*p+14*q.k,r=0,a=1;if(fl>0&&(q.n%3!==1||fl<-1)){X+=((q.n%2)?1:-1)*fl*420;Y-=fl*900-fl*fl*760;r=fl*((q.n%2)?3:-3);a=1-seg(fl,.9,1.3)}if(a>0)C.put(S.t,X,Y,{k:q.k,sy:p,r:r,a:a})})});
 if(gr>0&&zf<.9){g.save();g.globalAlpha=.30*gr*(1-zf);g.globalCompositeOperation='multiply';g.fillStyle='#8f8aa8';g.fillRect(-700,-900,2500,3400);g.restore()}
 // terra davanti
 C.striscia(-300,1400,1398,900,gr>.5?'#a08a78':'#c9a97a',C.ondina(190,8,1));if(t<tOra+2.5)fiori(1560,4,1.15,C.alza(t,tPra-.4,.6)*(1-giu)*clamp(k));if(t<tOra+2.5)fiori(1760,7,1.45,C.alza(t,tPra-.3,.6)*(1-giu)*clamp(k));C.striscia(-300,1400,1690,900,gr>.5?'#8a7566':'#b08c62',C.ondina(170,12,2.5),{om:.12});
 // i due amici
 var kd=C.apertura(t,P2+.45,P4+.2,.5,.2);if(t>tTet&&t<tCie+.6)0;var dl=t>tLe-.1&&t<tPer-.8,dp=t>tPer-.15;C.attore(dp?S.pieT:dl?S.pieS:t>tPal?S.pieO:S.pie,175-E.o(clamp(zf*3))*700,1610,750,{sy:kd,b1:dl?-2.2+Math.sin(t*5)*.06:1.85,b2:dl?-.75:t>tUna&&t<tOra?-.4+Math.sin(t*2)*.1:1.25});C.attore(S.ami,905+E.o(clamp(zf*3))*700,1620,760,{sy:kd,b1:t>tUna&&t<tOra?2.7:1.9,b2:dp?.15:1.2,mir:false});
 // foglie e carte al vento
 if(t>tFer)for(var i=0;i<14;i++){var R=L.rng(i+11),u=((t*.35+R())%1.0),y=900+R()*760;g.save();g.translate(lerp(-120,1220,u),y+Math.sin(u*14+i)*40);g.rotate(u*12+i);g.scale(1,Math.cos(u*16+i)*.7+.3);g.fillStyle=C.BO;g.fillRect(-22,-28,44,56);g.fillStyle=['#efe2c4','#e3d3ae','#d9785a'][i%3];g.fillRect(-18,-24,36,48);g.restore()}
 g.restore();
 C.strip('tutti uguali',540,440,120,{a:seg(t,A('tutti')-.05,A('tutti')+.2)*(1-seg(t,tMa-.25,tMa)),r:-.02,bg:C.GI});
 C.strip('CANTIERI FERMI',540,440,112,{a:seg(t,tFer-.12,tFer+.12)*(1-seg(t,tTet-.4,tTet-.2)),r:-.03,bg:C.RO,c:'#fff6dc'});
 C.strip('«Le finiranno,',470,420,100,{a:seg(t,tLe-.05,tLe+.2)*(1-seg(t,tPer-.7,tPer-.5)),f:'Fel',it:1,r:-.025});C.strip('un giorno!»',600,530,100,{a:seg(t,A('giorno')-.1,A('giorno')+.15)*(1-seg(t,tPer-.7,tPer-.5)),f:'Fel',it:1,r:.02});
 C.strip('«Per chi?»',540,470,190,{a:seg(t,tPer-.05,tPer+.2)*(1-seg(t,P4-.1,P4+.15)),bg:C.INK,c:'#fff6dc',r:-.02})}
/* 4 · il libro e la domanda */
function s4(t){if(t<P4)return;C.raggi('#2f6b5a','#377a67',540,820,t*.05,20);var via=E.io(seg(t,T5-.1,T5+.45));
 if(t>T5-.2){var fz=E.i(seg(t,tV-.02,tV+.32)),b=1330;g.save();C.striscia(-200,1300,lerp(2000,1330,E.back(seg(t,T5,T5+.5))),900,'#6b6470',C.ondina(200,8,1));S.oggi.concat(S.oggi).forEach(function(s,i){C.put(s,-40+i*230,1340,{k:.86,sy:C.alza(t,T5+.05+i*.07,.4)*(1-E.i(seg(t,tV+i*.04,tV+.25+i*.04)))})});
  for(var i=0;i<14;i++)g.fillStyle='rgba(251,241,218,.6)',g.fillRect(-60+i*92,1560,54,14);[0,1].forEach(function(i){var x=i?lerp(1500,-900,seg(t,T5+.2,tV+.5)):lerp(-600,1700,seg(t,T5+.3,tV+.6));if(t<tV+.7)C.put(S.auto[i],x,i?1530:1670,{k:1.15,mir:!!i})});
  [[S.pieS,190],[S.ami,920]].forEach(function(q,i){C.attore(q[0],q[1],1800,620,{sy:C.alza(t,T5+.35+i*.1,.45),b1:i?2.6:1.9,b2:i?1.1:-.5+Math.sin(t*3)*.1})});g.restore()}
 if(via<1){g.save();g.translate(-via*1100,via*60);g.rotate(-via*.3);C.copertina(t,P4+.05,{c1:'#8fcadb',titolo:'Roma',ty:170,sz:190,autore:'Émile Zola',anno:'Charpentier, 1896',ta:tZola,disegno:function(g,W,H,t){g.fillStyle='#fff3c8';g.beginPath();g.arc(190,-120,70,0,TAU);g.fill();C.put(S.nuv,-150,-40,{k:.5});C.striscia(-W/2-20,W/2+20,210,600,'#9cbc78',C.ondina(120,8,1),{st:10,bordo:7});[-240,-80,80,240].forEach(function(x,i){C.put(S.c,x,240,{k:.42});if(i%2)C.put(S.t,x,240-640*.42+7,{k:.42})});C.striscia(-W/2-20,W/2+20,236,600,'#c9a97a',C.ondina(120,6,2),{st:10,bordo:7});C.attore(S.pie,0,330,210,{b1:1.9,b2:1.2})}});g.restore()}
 if(t>T5){C.strip('Prati,',360,440,120,{a:seg(t,A('prati,',1)-.1,A('prati,',1)+.15),r:-.03});C.strip('riesci a immaginarla',540,570,92,{a:seg(t,tTu-.05,tTu+.2),r:.015,bg:C.GI});C.strip('vuota?',620,742,180,{a:seg(t,tV-.05,tV+.2),r:-.02,bg:C.RO,c:'#fff6dc'});C.strip('Scrivilo nei commenti',540,904,70,{a:seg(t,tV+.8,tV+1.05),bg:C.INK,c:'#fff6dc',r:.01})}}
function scena(t){g.fillStyle='#4a2a3a';g.fillRect(0,0,1080,1920);if(t<P4+.1)C.pagine(1330,{tavolo:'#4a2a3a'});if(t<P2+.25)s1(t);if(t>=P2&&t<P4+.25)s2(t);C.volta(t,P2+.02);
 if(t>=P4-.24){var u=seg(t,P4-.24,P4+.24);if(t>=P4)s4(t);if(u<1){var x=lerp(-1500,1500,E.io(u));g.fillStyle='rgba(28,10,30,.35)';g.fillRect(x-160,0,1420,1920);g.fillStyle=C.BO;g.fillRect(x-140,0,1380,1920);g.fillStyle=C.GI;g.fillRect(x-122,0,1344,1920)}}}
C.avvia(DUR,prepara,scena,{segui:12.2,muti:function(w){return w[1]>=tRoma-.02}});
})();
