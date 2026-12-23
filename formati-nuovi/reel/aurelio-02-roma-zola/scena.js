(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,S=SOTTO,TAU=Math.PI*2,PI=Math.PI,g,B={};
var {tempo,CR,INK,GI,BO,RO,VE,BL,ROSSI,cerchio,rr,poli,forma,pieno,linea,scritta,pop,via,con,et,lett,titolo,coriandoli,pinoGrande,cupola,casetta,ciminiera,fornace,cava,piccone,domanda,mondo,chiedi,schermo}=AT;
var DUR=38.7,t94=A('1894'),tPie=A('pierre'),tPre=A('prete'),tImm=A('immagina'),tPap=A('papa'),tLeo=A('leone'),tPas=A('passeggia'),tGia=A('giardini'),tVat=A('vaticano'),tDa=A('da'),tVed=A('vede'),tVal=A('valle,'),tPiedi=A('piedi'),tMon=A('monte'),tSve=A('sventrata'),tMat=A('mattoni'),tCol=A('colline'),tTri=A('trincee'),tLeF=A('le',1),tFor=A('fornaci'),tChi=A('chiuse'),tCim=A('ciminiere'),tNon=A('non'),tFum=A('fumano'),tQuei=A('quei'),tMa2=A('mattoni',1),tCas=A('case'),tVuo=A('vuote'),tChe=A('che',1),tPen=A('pensa'),tQst=A('questa'),tRom=A('roma'),tZol=A('zola'),tTu=A('tu,'),tVal2=A('valle',2),tCon=A('conosci'),tSto=A('storia',1),tDel=A('delle');
var P2=tDa-.32,P3=tLeF-.32,P4=tQst-.34,T5=tTu-.3;
function papa(x,y,h,o){o=o||{};C.attore(o.su?B.paS:o.giu?B.paG:B.pa,x,y,h,Object.assign({b1:1.95,b2:1.2,l:170},o))}
function siepe(x,y,w,h,c){forma(rr(x-w/2,y-h,w,h+10,[h*.3,h*.3,4,4]),c||'#2f7045',11);for(var i=0;i<w/46;i++)pieno(cerchio(x-w/2+26+i*46,y-h+18+(i%2)*16,13,9),'rgba(200,235,140,.22)')}
function cono(x,y,k){con(x,y,{k:k},function(){forma(rr(-14,-60,28,64,3),'#6b3f2a',9);forma(P('M0 -330 C40 -230 86 -120 92 -56 L-92 -56 C-86 -120 -40 -230 0 -330 Z'),'#3a7d4a',12);pieno(P('M0 -330 C-30 -230 -70 -130 -76 -70 L-34 -70 C-34 -150 -14 -250 0 -330 Z'),'rgba(255,255,255,.14)')})}
function fontana(x,y,k,t){con(x,y,{k:k},function(){forma(P('M-150 -70 L150 -70 L120 0 L-120 0 Z'),'#e6d8c0',12);forma(rr(-24,-190,48,124,4),'#efe3cc',11);forma(P('M-90 -196 L90 -196 L60 -158 L-60 -158 Z'),'#e6d8c0',11);pieno(cerchio(0,-72,140,16),'#6fb4cc');for(var i=0;i<14;i++){var u=(t*.8+i/14)%1,s=i%2?1:-1;pieno(cerchio(s*u*(60+i*5),-215-Math.sin(u*PI)*90+u*140,8-u*3),'#d8f2f6')}})}
/* il giardino immaginato: papa Leone che passeggia */
function giardino(t,x,passo,o){o=o||{};C.raggi('#8fcadb','#a0d5e3',540,820,t*.03,18);pieno(cerchio(880,470,92),'#fff3c4');[[170,640,.8],[690,560,.6]].forEach(function(n,i){C.put(B.nuv,n[0]+Math.sin(t*.5+i)*24,n[1],{k:n[2]})});
 C.striscia(-300,1400,1120,900,'#a9c77a',C.ondina(260,40,1),{om:.1});cupola(250,1190,.62);C.striscia(-300,1400,1180,900,'#8fb562',C.ondina(220,20,2),{om:.1});
 [[610,.62,0],[850,.74,1],[1060,.66,2],[-10,.70,3]].forEach(function(q){pinoGrande(q[0],1250,q[1],q[2])});
 for(var i=0;i<5;i++)siepe(40+i*250,1330,220,86+(i%2)*14,i%2?'#3a7d4a':'#2f7045');C.striscia(-300,1400,1330,900,'#e6cfa0',C.ondina(190,6,1));fontana(820,1420,1.05,t);cono(110,1420,.9);cono(500,1400,.72);
 papa(x,1610,o.h||640,{passo:passo,b1:1.95,b2:o.vede?-1.6:.55,l:o.vede?162:170,mir:o.mir,mano:o.vede?null:function(g,m1,m2){g.save();g.translate(m2[0],m2[1]);g.lineCap='round';g.strokeStyle=BO;g.lineWidth=30;g.beginPath();g.moveTo(0,-30);g.lineTo(16,330);g.stroke();g.strokeStyle='#8a5a31';g.lineWidth=17;g.stroke();g.restore()}});
 for(i=0;i<6;i++)siepe(-20+i*220,1890,210,130+(i%2)*20,i%2?'#2f7045':'#276339')}
/* 1: Pierre immagina */
function s1(t){var ti=tPie-.42;
 if(t<ti+.3)giardino(t,lerp(560,520,seg(t,0,ti)),undefined,{vede:1});
 if(t>=ti){var a=C.alza(t,ti,.5);if(a<1&&a>=0){}
  g.save();g.beginPath();g.rect(0,1920-1920*clamp(seg(t,ti,ti+.22)),1080,1920);g.clip();
  C.raggi('#f0b86a','#f4c47c',540,900,t*.03,18);C.striscia(-300,1400,1120,900,'#d9955a',C.ondina(230,50,1),{om:.1});cupola(800,1270,.52*Math.max(.01,C.alza(t,ti+.1,.5)));for(var i=0;i<8;i++)C.inpiedi(Math.max(.01,C.alza(t,ti+.05+i*.03,.4)),1345,function(){casetta(20+i*150,1345,1.15+.15*(i%2),['#e8b06a','#d98a5a','#f0c98a','#e0a06a'][i%4],i)});
  C.striscia(-300,1400,1345,900,'#d9b98a',C.ondina(190,6,1));C.striscia(-300,1400,1640,600,'#c9a474',C.ondina(170,10,2));
  C.attore(t>tImm-.1?B.piS:B.pi,360,1800,900,{sy:Math.max(.01,C.alza(t,ti+.12,.5)),b1:1.9,b2:t>tImm-.25?-1.15+Math.sin(t*5)*.05:1.24,l:185});
  // bolle del pensiero e nuvola che si apre sul giardino
  if(t>tImm-.12){[[500,1010,22,0],[560,930,34,.1],[640,840,50,.2]].forEach(function(q){var k=C.alza(t,tImm-.12+q[3],.3);con(q[0],q[1],{k:k},function(){forma(cerchio(0,0,q[2]),'#fffaf0',12)})});
   var u=E.io(seg(t,tImm+.12,tPap+.32)),R=lerp(0,1500,u*u*.72+u*.28);if(u>0){var p=new Path2D(),n=22,cx=lerp(700,540,u),cy=lerp(700,900,u);for(i=0;i<n;i++){var a1=i/n*TAU+t*.1;p.moveTo(cx+Math.cos(a1)*R*.8+R*.3,cy+Math.sin(a1)*R*.8);p.arc(cx+Math.cos(a1)*R*.8,cy+Math.sin(a1)*R*.8,R*.3,0,TAU)}p.moveTo(cx+R*.85,cy);p.arc(cx,cy,R*.85,0,TAU);if(u<1){g.strokeStyle='rgba(28,10,30,.3)';g.lineWidth=60;g.stroke(p);g.strokeStyle='#fffaf0';g.lineWidth=42;g.stroke(p);g.clip(p)}
     var go=t>tPas-.2;giardino(t,go?lerp(820,360,seg(t,tPas-.2,P2+.3)):820,go?t*7:undefined,{mir:true,h:700})}}
  g.restore()}
 titolo(tPie-.55,function(){C.strip('Quartiere Aurelio, 1894',540,420,84,{r:-.02,bg:GI});C.lettere('IL PAPA GUARDA',540,570,140,[RO,'#24365e','#2f6b3a'],{max:920,t:t,balla:1});C.lettere('LE FORNACI?',540,726,170,['#24365e',RO],{max:900,t:t,balla:1})});
 et('Pierre, prete francese',tPie,tImm-.1,{z:82,y:500});et('immagina…',tImm-.02,tPap+.1,{z:104,y:474,f:'Fel',it:1});et('Leone XIII',tLeo,tPas-.12,{z:150,y:474,bg:RO,c:CR});et('nei giardini del Vaticano',tPas+.15,P2+.1,{z:80,y:440,bg:GI})}
/* 2: la valle sventrata */
function operaio(i,x,y,h,mir,t,sy){var a=Math.sin(t*6.2+i*1.9),su=a>0?a:a*.5;C.attore(B.op[i%3],x,y,h,{sy:sy,mir:mir,b1:2.05,b2:-.15-su*.8,l:180,corta:i!==1,r:su*-.06,mano:function(g,m1,m2){piccone(g,m2,-.55-su*.9)}});if(su<-.3&&sy>.9)for(var j=0;j<4;j++){var f=(t*2.3+j*.25)%1;pieno(cerchio(x+(mir?-1:1)*(200+j*22),y-40-Math.sin(f*PI)*90,7+j*2),ROSSI[j])}}
function s2(t){if(t<P2)return;var k=C.apertura(t,P2+.2,P3+.2),cx=key([[P2,540],[tVed-.15,540],[tVal+.35,1800,'io'],[P3+.3,1830,'sine']],t),z=key([[P2,1],[tSve-.2,1.03,'sine'],[tCol-.1,1.06,'sine'],[tTri+.1,1.13,'io'],[P3,1.16,'sine']],t),ap=E.io(seg(t,tSve-.12,tSve+.55));
 schermo(z,540,1330,function(){C.fondale(k,'#f0c27a','#f4cd8c',540,820,t*.03);
 C.inpiedi(k,1330,function(){pieno(cerchio(820,560,100),'#fff3da');[[200,560,.7],[620,480,.55]].forEach(function(n,i){C.put(B.nuv,n[0]+Math.sin(t*.5+i)*24,n[1],{k:n[2]})})});
 mondo(cx,function(){
  // Monte Mario dietro
  C.inpiedi(k,1345,function(){g.save();g.translate(1980,0);var pm=pop(tVal-.2,.6);g.translate(0,1345);g.scale(1,Math.max(.01,pm));g.translate(0,-1345);forma(P('M-900 1345 C-700 1060 -420 760 -60 720 C300 690 620 900 860 1345 Z'),'#6f9a5a',15);[[-420,890,.42,0],[-260,800,.5,1],[-60,745,.55,2],[160,760,.5,3],[360,850,.44,4]].forEach(function(q){pinoGrande(q[0],q[1]+20,q[2],q[3])});g.restore()});
  // la valle: prima verde, poi aperta
  C.inpiedi(k,1400,function(){if(ap>0){g.save();g.translate(1810,1420);C.put(B.cava,0,0,{k:1.1,sy:Math.max(.01,E.back(clamp(ap)))});g.restore()}
   if(ap<1){[[-1],[1]].forEach(function(s){g.save();g.translate(1800+s[0]*ap*760,1420+ap*200);g.rotate(s[0]*ap*.5);forma(s[0]<0?P('M-700 0 C-600 -260 -360 -420 0 -440 L-26 -330 L22 -220 L-20 -110 L14 0 Z'):P('M0 -440 C360 -430 600 -260 700 0 L14 0 L-20 -110 L22 -220 L-26 -330 Z'),s[0]<0?'#8fb562':'#86ab5a',14);for(var i=0;i<5;i++)pieno(cerchio(s[0]*(90+i*115),-90-((i*83)%190),30,12),'rgba(230,245,160,.35)');g.restore()})}});
  C.striscia(-900,3300,1400,700,ap>.5?'#d79a55':'#a9c77a',C.ondina(190,8,1));C.striscia(-900,3300,1640,700,ap>.5?'#c4814a':'#8fb562',C.ondina(170,12,2));
  // trincee gialle
  if(t>tTri-.3)for(var i=0;i<4;i++){var kt=E.back(seg(t,tTri-.2+i*.1,tTri+.25+i*.1));if(kt>0)con(1800,1470+i*98,{sx:kt},function(){forma(P('M-560 0 C-300 -26 260 22 560 -6 L548 40 C260 66 -300 22 -548 46 Z'),'#7a3f22',12);pieno(P('M-552 -2 C-300 -28 260 20 552 -8 L548 12 C260 40 -300 -6 -548 20 Z'),'#ffcf4a')})}
  // il terrazzo con il papa
  C.inpiedi(k,1345,function(){forma(P('M-300 1920 L-300 1400 L860 1400 C900 1500 850 1640 900 1920 Z'),'#c9a474',15);for(i=0;i<11;i++){forma(P('M'+(-250+i*100)+' 1400 C'+(-270+i*100)+' 1350 '+(-250+i*100)+' 1330 '+(-240+i*100)+' 1300 L'+(-206+i*100)+' 1300 C'+(-196+i*100)+' 1330 '+(-176+i*100)+' 1350 '+(-196+i*100)+' 1400 Z'),'#efe3cc',9)}});
  C.inpiedi(k,1345,function(){forma(rr(-320,1282,1190,26,4),'#fbefd6',10)});papa(480,1580,900,{sy:k,b2:t>tVed-.3?-1.6:1.2,l:162});C.inpiedi(k,1345,function(){forma(rr(-320,1540,1200,54,5),'#fbefd6',12);for(i=0;i<11;i++)forma(P('M'+(-252+i*106)+' 1760 C'+(-290+i*106)+' 1690 '+(-240+i*106)+' 1650 '+(-240+i*106)+' 1594 L'+(-194+i*106)+' 1594 C'+(-194+i*106)+' 1650 '+(-144+i*106)+' 1690 '+(-182+i*106)+' 1760 Z'),'#efe3cc',10);forma(rr(-320,1756,1200,200,5),'#e3d2b2',12)});
  // operai e mattoni
  if(t>tSve+.1){operaio(0,1480,1560,520,false,t,pop(tSve+.15,.4));operaio(1,2130,1590,540,true,t,pop(tSve+.3,.4));if(t>tMat-.2)operaio(2,1720,1790,600,false,t,pop(tMat-.1,.4))}
  if(t>tMat-.35)for(i=0;i<15;i++){var f=seg(t,tMat-.35+i*.07,tMat+.05+i*.07);if(f>0){var r=i<5?0:i<9?1:i<12?2:i<14?3:4,o=[0,5,9,12,14][r],X=2010+(i-o)*62+r*31-60,Y=1800-r*36;con(lerp(1800,X,f),lerp(1300,Y,f)-Math.sin(f*PI)*240,{r:(1-f)*7},function(){forma(rr(-29,-17,58,34,3),ROSSI[i%5],7);pieno(rr(-22,-10,44,6,3),'rgba(255,255,255,.22)')})}}
 })});
 et('da lassù vede una valle',tDa,tPiedi-.15,{z:80,y:430});et('Monte Mario',tMon-.1,tSve-.18,{z:130,y:440,bg:VE,c:CR});lett('SVENTRATA',tSve-.05,tMat-.1,506,165,[RO,'#7a3f22','#c4532f'],{max:920});et('per fare mattoni',tMat-.05,tCol-.1,{z:104,y:440,bg:GI});et('la chiamavano',tCol+.2,P3+.05,{z:66,y:392,f:'Fel',it:1});et("Valle dell'Inferno",tCol+.45,P3+.05,{z:100,y:506,bg:RO,c:CR,r:.014})}
/* 3: fornaci spente, case vuote, il papa pensa */
function fumo(x,y,t,a,k,n){for(var i=0;i<(n||6);i++){var f=(t*.40+i/(n||6))%1;g.save();g.globalAlpha=(1-f)*.92*a;C.put(B.fum,x+f*150+Math.sin(f*7+i)*22,y-f*320,{k:(k||1)*(.22+f*.5)});g.restore()}}
function mattoncino(x,y,r,c){con(x,y,{r:r},function(){forma(rr(-29,-16,58,32,3),c,7)})}
function s3(t){if(t<P3)return;var k=C.apertura(t,P3+.2,P4+.24),acc=1-seg(t,tChi-.1,tChi+.35),fu=1-seg(t,tNon-.1,tFum+.5),cx=key([[P3,540],[tQuei-.15,560,'sine'],[tMa2+.75,1800,'io'],[P4,1800]],t),z=key([[P3,1],[tQuei-.1,1.05,'sine'],[tMa2+.7,1,'io'],[tChe-.1,1.03,'sine'],[tPen,1.08,'io'],[P4,1.14,'sine']],t),sera=seg(t,tChi-.1,tFum+.3);
 schermo(z,540,1330,function(){C.fondale(k,'#f0a95a','#f5b76c',540,820,t*.03);if(sera>0){g.save();g.globalAlpha=sera;C.fondale(k,'#8f86a8','#9b92b2',540,820,t*.03);g.restore()}
 mondo(cx,function(){C.inpiedi(k,1345,function(){C.striscia(-900,3300,1080,600,'#c98a4a',C.ondina(200,46,1.1),{om:.1});C.striscia(-900,3300,1180,600,'#b9733f',C.ondina(150,26,2.1),{om:.1});
   [[170,.86],[900,.96],[560,.72]].forEach(function(q,i){C.put(B.cim,q[0],1350,{k:q[1],sy:C.alza(t,P3+.25+i*.08,.5)});if(fu>0)fumo(q[0],1350-q[1]*880,t+i*.37,fu,q[1])});
   C.put(B.for_,540,1352,{k:1.1,sy:C.alza(t,P3+.3,.5)});if(acc>0)[-229,0,229].forEach(function(X,i){g.save();g.globalAlpha=acc;C.put(B.fia,540+X,1350,{k:.6,sy:(.9+.18*Math.sin(t*11+i))*acc});g.restore()});
   // assi inchiodate: chiuso
   [-229,0,229].forEach(function(X,i){var q=E.back(seg(t,tChi-.12+i*.1,tChi+.14+i*.1));if(q>0)con(540+X,1270,{k:q},function(){[-.5,.5].forEach(function(r){con(0,0,{r:r},function(){forma(rr(-95,-15,190,30,3),'#a8784a',9);pieno(cerchio(-76,0,5),INK);pieno(cerchio(76,0,5),INK)})})})})});
  // l'ultimo sbuffo scende come una foglia
  if(t>tFum+.1&&t<tQuei+1){var u=seg(t,tFum+.1,tQuei+.8);C.put(B.fum,900+Math.sin(u*9)*90,lerp(470,1500,u),{k:.34,r:Math.sin(u*9)*.4,a:1-seg(u,.85,1)})}
  // le case
  C.inpiedi(k,1345,function(){B.vuo.forEach(function(p,i){var h=C.alza(t,tMa2+.25+i*.17,.55);if(h>0)C.put(p,1420+i*255,1352,{k:1,sy:h})})});
  C.striscia(-900,3300,1345,700,'#a8653a',C.ondina(190,8,1));C.striscia(1250,3300,1346,700,'#d9b98a',C.ondina(190,8,1));C.striscia(-900,3300,1640,700,'#8a5030',C.ondina(170,12,2));C.striscia(1200,3300,1642,700,'#c9a474',C.ondina(170,10,2));
  // mattoni in volo dalla fornace alle case
  if(t>tQuei-.3&&t<tCas+.8)for(var i=0;i<34;i++){var t0=tQuei-.25+i*.052,f=seg(t,t0,t0+.8);if(f>0&&f<1)mattoncino(lerp(620+(i%5)*40,1420+(i%4)*255,E.sine(f)),lerp(1300,1300-((i*97)%420),f)-Math.sin(f*PI)*(260+(i%5)*50),f*(i%2?7:-7),ROSSI[i%5])}
  if(t<tQuei+.6){C.attore(B.opG[0],250,1700,660,{sy:C.alza(t,P3+.35,.45),b1:1.95,b2:t>tChi?1.15:-1.0+Math.sin(t*7)*.3,l:180,corta:1});C.attore(B.opG[1],850,1740,680,{sy:C.alza(t,P3+.45,.45),mir:true,b1:t>tNon-.2?-2.4:2.0,b2:1.2,l:170})}
  // vento nelle stanze vuote: un foglio di giornale
  if(t>tCas)for(i=0;i<5;i++){u=(t*.34+i*.2)%1;con(1200+u*1250,1560-Math.abs(Math.sin(u*11+i))*170-i*24,{r:u*12+i},function(){forma(rr(-34,-24,68,48,3),'#fffaf0',7);[-10,2,14].forEach(function(Y){pieno(rr(-24,Y,48,5),'rgba(28,10,30,.4)')})})}
  // il papa pensa
  if(t>tChe-.3){papa(1800,1840,1000,{sy:C.alza(t,tChe-.28,.5),b1:1.95,b2:-.98+Math.sin(t*3)*.03,l:135,r:Math.sin(t*1.6)*.015,giu:1});[[-300,930,-.16],[310,900,.14],[-60,740,.02]].forEach(function(q,i){domanda(E.back(seg(t,tPen-.15+i*.14,tPen+.15+i*.14))*(i===2?0:1),1800+q[0],q[1]+Math.sin(t*3+i)*14,q[2])})}
 })});
 et('le fornaci',tFor-.1,tChi-.12,{z:118,y:440,bg:GI});et('CHIUSE',tChi-.02,tCim-.14,{z:170,y:450,bg:RO,c:CR,ls:6});et('ciminiere senza fumo',tCim-.05,tQuei-.12,{z:82,y:440});et('quei mattoni…',tQuei,tCas-.15,{z:100,y:440,f:'Fel',it:1});et('case rimaste',tCas-.02,tChe-.12,{z:80,y:404});lett('VUOTE',tVuo-.05,tChe-.05,606,180,['#24365e',RO],{max:760});et('che cosa pensa, il papa?',tChe,P4+.05,{z:82,y:430,f:'Fel',it:1})}
/* 4: il libro e la domanda */
function s4(t){if(t<P4)return;C.raggi('#7a4a5a','#855464',540,820,t*.05,20);var v=E.io(seg(t,T5-.1,T5+.5));if(v<1){g.save();g.translate(-v*1200,v*60);g.rotate(-v*.3);C.copertina(t,P4+.05,{c1:'#e8a552',titolo:'Roma',ty:150,sz:190,autore:'Émile Zola',anno:'Charpentier, 1896',ta:tZol-.15,disegno:function(g_,W,H,t){pieno(cerchio(0,20,230),'#f8d08a');cupola(-150,190,.34);C.put(B.cim,170,330,{k:.52});con(0,0,{},function(){pieno(P('M-330 400 L-330 190 C-160 120 40 210 330 150 L330 420 L-330 420 Z'),'#b9623a');pieno(P('M-330 420 L-330 270 C-100 220 120 300 330 240 L330 420 Z'),'#d9864a')});papa(-60,400,260,{})}});g.restore()}
 if(t>T5){var a=seg(t,T5+.05,T5+.55),q=C.alza(t,T5+.2,.5);if(q>0){pieno(cerchio(540,980,330*Math.min(1,q)),'#f3c36a');[[150,1],[930,3]].forEach(function(p,i){C.put(B.pal[i],p[0],1400,{k:1,sy:q})});C.put(B.cim,540,1400,{k:.74,sy:q})}C.striscia(-200,1300,lerp(2000,1380,E.back(a)),900,'#d9864a',C.ondina(200,10,1));C.striscia(-200,1300,lerp(2100,1580,E.back(a)),900,'#c46a3a',C.ondina(170,10,2));
  [[B.o1,200,640],[B.o2,880,660],[B.o3,560,480]].forEach(function(p,i){var h=C.alza(t,T5+.3+i*.1,.45);if(h>0)C.attore(p[0],p[1],1800+(i===2?40:0),p[2],{sy:h,mir:p[1]>640,b1:1.9,b2:-.75+Math.sin(t*3+i)*.1,l:170})});
  chiedi([['E tu, a Valle Aurelia,',tTu,80],['conosci la storia',tCon,90],['delle fornaci?',tDel,112,GI]],404,tDel+.95)}}
function prepara(){g=C.K.g;tempo(0);var ps=C.persona;B.nuv=C.nuvola();B.fum=C.nuvola({c:'#8f8291'});
 var p={tipo:'talare',c1:'#2a2433',c2:'#8a2f3a',c3:'#1c1826',hat:'saturno',hair:'corti',cap:'#4a3024',pelle:0,s:.9};B.pi=ps(p);B.piS=ps(Object.assign({occhi:'gioia',bocca:'ride'},p));
 var zuc=function(x){x.fillStyle='#fffaf0';x.strokeStyle='#d8c9a4';x.lineWidth=5;x.beginPath();x.moveTo(150,96);x.quadraticCurveTo(222,8,294,96);x.quadraticCurveTo(222,70,150,96);x.fill();x.stroke();x.strokeStyle='#d9a520';x.lineWidth=7;x.beginPath();x.moveTo(190,326);x.quadraticCurveTo(222,440,254,326);x.stroke();x.lineWidth=13;x.beginPath();x.moveTo(222,388);x.lineTo(222,452);x.moveTo(200,408);x.lineTo(244,408);x.stroke();x.strokeStyle='rgba(120,80,60,.5)';x.lineWidth=4;[[160,206,176,226],[284,206,268,226],[196,120,248,120]].forEach(function(l){x.beginPath();x.moveTo(l[0],l[1]);x.lineTo(l[2],l[3]);x.stroke()})};
 var q={tipo:'talare',c1:'#fff6e2',c2:'#d9b24a',c3:'#f0dfb4',scarpe:'#a8281e',hair:'corti',cap:'#e4dfd4',pelle:0,s:1,extra:zuc,manica:'#f6e9cc'};B.pa=ps(q);B.paS=ps(Object.assign({},q,{bocca:'ride'}));B.paG=ps(Object.assign({},q,{bocca:'giu',sop:-1}));
 var o0={tipo:'giacca',c1:'#f1e3bf',c2:'#4f6070',c3:'#d9785a',crav:0,hair:'corti',cap:'#2a1712',barba:'#2a1712',pelle:2},o1={tipo:'giacca',c1:'#b9824a',c2:'#5a4a3a',c3:'#fff6dc',crav:0,hat:'coppola',hatc:'#7a6a52',hatc2:'#5a4c3a',pelle:1},o2={tipo:'giacca',c1:'#d9684a',c2:'#4a3a34',c3:'#fff6dc',crav:0,hair:'corti',cap:'#8a5a3a',barba:'#8a5a3a',hat:'feltro',hatc:'#e8c46a',pelle:1};
 B.op=[o0,o1,o2].map(function(o){return ps(o)});B.opG=[o0,o1].map(function(o){return ps(Object.assign({bocca:'giu',sop:-1},o))});
 B.cim=ciminiera();B.for_=fornace();B.cava=cava();B.fia=AT.fiamma();
 B.vuo=[['#e8b06a','#a83a2a',250,640],['#efd09a','#7a3b2e',240,760],['#d98a5a','#5a2f3b',250,600],['#f0c27a','#a83a2a',245,700]].map(function(q,i){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:3,piani:6,piatto:i%2,buche:1,porta:'#4a2418'})});
 B.pal=[['#e8a05a','#a83a2a',330,560],['#efd09a','#5a2f3b',330,640]].map(function(q,i){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:4,piani:5,piatto:i%2})});
 B.o1=ps({tipo:'gonna',c1:'#c2313a',c2:'#f3b73b',hair:'lunghi',cap:'#3a241c',s:.7,occhi:'gioia'});B.o2=ps({tipo:'giacca',c1:'#2f7a5a',c2:'#3a4a6a',c3:'#fffaf0',crav:0,hair:'tonsura',cap:'#dcd8d0',s:.7,extra:AT.occhiali()});B.o3=ps({tipo:'canotta',c1:'#f3b73b',c2:'#4a5468',hair:'frangia',cap:'#8a5a34',occhi:'gioia',s:.6})}
function scena(t){tempo(t);g.fillStyle='#4a2a3a';g.fillRect(0,0,1080,1920);if(t>P2-.4&&t<P4+.1)C.pagine(1330,{tavolo:'#4a2a3a'});if(t<P2+.25)s1(t);if(t>=P2&&t<P3+.25)s2(t);C.volta(t,P2);if(t>=P3&&t<P4+.25)s3(t);C.volta(t,P3);if(t>=P4)s4(t);C.volta(t,P4);S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:tPie-.05,max:21,scrivi:{'Tredicesimo,':'XIII,'},muti:function(w){return w[1]>=tRom-.02}});
})();
