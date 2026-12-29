/* Trieste-Salario, Perché…?: i cinque pini di corso Trieste con l'ancora. Sotto, un viaggio solo: i pini che galleggiano come navi, il mare che se ne va e scopre la strada, il liceo e il pino che cade, i tre tagliati, il pino vecchio e il comitato, giu' tra le radici con l'aria compressa, i tiranti, il vento, i cinque pini in fila, l'idea del 2021, la domanda. */
(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,V=S.V,TAU=Math.PI*2,PI=Math.PI,g,B={},TT=0;
var {tempo,CR,INK,GI,BO,RO,VE,BL,cerchio,rr,poli,forma,pieno,linea,scritta,con,et,coriandoli,pinoGrande,quercia,salice}=AT;
var DUR=67.8,AZ='#3a7ab0';
function X(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0].toLowerCase().replace(/[.,:;?!«»"]/g,'')===w&&n--===0)return PAROLE[i][1];throw new Error('parola '+w)}
var tPin=X('pini'),tAnc=X("l'ancora"),tCom=X('come'),tNav=X('navi'),tSon=X('sono'),tMez=X('mezzo'),tCor=X('corso'),tEla=X('e'),tSta=X('sta'),tSot=X('sottoterra'),tPer=X('perché'),t9=X('9'),t21=X('2021'),tUnP=X('pino'),tCad=X('cade'),tLic=X('liceo'),tPoc=X('poco'),tTag=X('tagliano'),tTre=X('tre'),tMa=X('ma'),t90=X('90'),tCmt=X('comitato'),tBat=X('batte'),tEal=X('allora'),tCo2=X('come',1),tFer=X('fermo'),tDas=X('sotto'),tMa2=X('ma',1),tPag=X('pagina'),tCon=X('con'),tAri=X("l'aria"),tGet=X('getto'),tTog=X('toglie'),tTer=X('terra'),tSen=X('senza'),tRad=X('radici'),tCos=X('così'),tSco=X('scoprono'),tImp=X('importanti'),tReg=X('reggono'),tAlb=X("l'albero"),tLi=X('lì'),tAtt=X('attaccano'),tTir=X('tiranti'),tFis=X('fissano'),tTrn=X('terreno'),tQua=X('quando'),tVen=X('vento'),tSfo=X('sforzo'),tDiv=X('divide'),tCmi=X('comincia'),t24=X('24'),tFeb=X('febbraio'),t26=X('2026'),tSui=X('sui'),tRom=X('roma'),tPri=X('prima',1),tIde=X("l'idea"),tCm2=X('comitato',1),tPro=X('proponeva'),tGia=X('già'),t2B=X('2021',1),tETu=X('tu'),tQal=X('quale'),tSal=X('salveresti');
var XH=6000,K=1.25;   /* il pino della storia */
function luce(x,y,r,c,a){a=clamp(a===undefined?1:a);if(a<=0)return;g.save();g.globalAlpha*=a;var q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.replace(/,[^,]*\)$/,',0)'));g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
/* ---- telecamera: [x,y,ingrandimento] ---- */
var CAM=[[0,[0,-300,.66]],[1.7,[0,-240,.60]],[tAnc+.10,[0,-190,.60]],[tCom+.1,[20,30,.64],'io'],[tNav+.45,[40,-60,.62],'io'],
 [tSon+1.2,[260,-520,.80]],[tEla-.1,[330,-510,.86],'sine'],[tSta+.35,[330,420,.80]],[tPer-.35,[330,470,.86],'sine'],
 [tPer+1.15,[2950,-540,.80]],[tUnP-.1,[3010,-520,.86],'sine'],[tLic,[3060,-520,.80]],[tPoc-.35,[3080,-510,.84],'sine'],[tTag-.05,[4420,-540,.80]],[tTre+.35,[4480,-530,.84],'sine'],
 [t90-.15,[XH,-520,.84]],[tCmt-.2,[XH+20,-490,.90],'sine'],[tBat+.3,[XH-20,-450,.96],'sine'],[tEal,[XH,-460,.86]],[tFer,[XH,-150,.84],'sine'],[tMa2+.2,[XH,120,.86]],[tPag+.6,[XH+10,170,.90],'sine'],[tCon-.12,[XH,230,.94],'sine'],
 [tGet,[XH-20,400,.90]],[tTer+.3,[XH-30,420,.97],'sine'],[tRad+.5,[XH,410,.90],'sine'],[tSco,[XH-150,360,1.10]],[tReg,[XH+170,360,1.10],'sine'],[tAlb+.35,[XH,230,.80],'io'],
 [tAtt+.2,[XH-180,480,1.0]],[tTir+.5,[XH+190,500,1.0],'sine'],[tFis+.5,[XH,520,.84]],[tQua-.15,[XH,470,.80],'sine'],[tVen+.45,[XH,-190,.60]],[tDiv+.5,[XH,-130,.64],'sine'],
 [t24,[XH+380,-90,.62]],[t26+.4,[XH+1300,-90,.64],'sine'],[tSui+.2,[XH+2300,-90,.62],'sine'],[tPri+.5,[XH+3020,-90,.66],'sine'],
 [tIde,[10300,-440,.96]],[tPro,[10320,-430,1.04],'sine'],[t2B+.4,[10300,-440,1.12],'sine'],[tQal,[12300,-500,.80]],[DUR-.3,[12340,-500,.84],'sine'],[DUR,[12340,-500,.90],'sine']];
/* ---- pezzi ---- */
function ancora(x,y,k,r){con(x,y,{k:k,r:r||0},function(){function d(w,c){g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(0,-150);g.lineTo(0,120);g.moveTo(-78,-104);g.lineTo(78,-104);g.moveTo(-138,34);g.quadraticCurveTo(-120,142,0,142);g.quadraticCurveTo(120,142,138,34);g.stroke();g.beginPath();g.arc(0,-184,32,0,TAU);g.stroke()}d(56,BO);[-1,1].forEach(function(q){forma(poli([q*138,-34,q*188,58,q*92,54]),'#4a5a6e',13,0)});d(32,'#4a5a6e');linea([-8,-140,-8,110],'rgba(255,255,255,.30)',7)})}
function catena(x0,y0,x1,y1,n){for(var i=0;i<n;i++){var u=(i+.5)/n,x=lerp(x0,x1,u),y=lerp(y0,y1,u),a=Math.atan2(y1-y0,x1-x0);con(x,y,{r:a},function(){g.strokeStyle=BO;g.lineWidth=17;g.stroke(cerchio(0,0,19,i%2?6:12));g.strokeStyle='#5a6a7e';g.lineWidth=9;g.stroke(cerchio(0,0,19,i%2?6:12))})}}
function pino(x,i,r,k,al){con(x,6,{r:r||0,a:al},function(){pinoGrande(0,0,k||K,i)})}
/* radici: [x1,y1,x2,y2,x3,y3,spessore] dal piede del pino; le prime quattro sono quelle che reggono */
var RD=[[-150,70,-330,120,-640,300,44],[-80,170,-180,300,-330,440,40],[90,180,190,300,350,430,40],[160,70,360,110,660,290,44],[-60,120,-420,60,-820,150,16],[70,120,430,60,830,140,16],[-20,200,-60,330,-90,480,18],[30,190,70,340,130,470,17],[-120,100,-300,240,-520,460,14],[130,110,320,230,560,450,14]];
function radici(o){o=o||{};g.lineCap='round';function giro(w,c,i){var q=RD[i];g.strokeStyle=typeof c==='function'?c(i):c;g.lineWidth=q[6]+w;g.beginPath();g.moveTo(q[0]*.16,-22);g.bezierCurveTo(q[0],q[1],q[2],q[3],q[4],q[5]);g.stroke();if(i<4){g.lineWidth=(q[6]+w)*.42;[[.62,1,-1],[.8,-1,1]].forEach(function(z){var x=lerp(q[2],q[4],z[0]),y=lerp(q[3],q[5],z[0]);g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+z[1]*50,y+50,x+(q[4]>0?1:-1)*90*z[0],y+110);g.stroke()})}}
 if(o.bordo!==0)for(var i=0;i<RD.length;i++)giro(15,BO,i);for(i=RD.length-1;i>=0;i--)giro(0,o.c||'#8a5a3a',i)}
function punto(j){return[[-470,212],[-250,372],[262,366],[486,204]][j]}
var ANC=[[-800,690],[-330,760],[340,760],[806,690]];
/* il palazzo del liceo, disegno generico con colonne */
function liceo(x){con(x,0,{},function(){forma(rr(-640,-760,1280,766,3),'#e6c79a',16);forma(rr(-680,-800,1360,60,4),'#fbf1da',13);for(var i=0;i<8;i++){var X=-560+i*160;if(i===3||i===4)continue;[-650,-420,-190].forEach(function(Y,j){forma(rr(X-46,Y,92,140,3),'#fbf1da',8,0);pieno(rr(X-36,Y+10,72,120),(i*3+j)%4===1?'#ffd98a':'#4a5a72');pieno(rr(X-3,Y+10,6,120),'#fbf1da')})}forma(rr(-190,-720,380,726,3),'#d9b07a',13);[-150,-50,50,150].forEach(function(q){forma(rr(q-17,-560,34,560,3),'#fbf1da',9)});forma(rr(-210,-600,420,52,3),'#fbf1da',10);forma(rr(-330,-720,660,96,6),BL,13);scritta('LICEO GIULIO CESARE',0,-654,'56px Abr',CR)})}
function auto(x,k,c,mir){con(x,-26+Math.sin(TT*14+x*.01)*2,{k:k,sx:mir?-1:1},function(){C.put(B[c],0,0,{})})}
function cartello(x,y,k,a,b,o){o=o||{};con(x,y,{k:k,r:o.r||0},function(){if(o.asta)linea([0,60,0,o.asta],BO,30),linea([0,60,0,o.asta],'#6a4a30',16);forma(rr(-250,-96,500,190,8),o.bg||'#fffdf6',14);scritta(a,0,b?-8:26,(o.z||78)+'px Abr',o.c||INK);if(b)scritta(b,0,66,(o.z2||70)+'px Abr',o.c2||RO)})}
function vento(t,x,y,n,al){for(var i=0;i<n;i++){var u=((t*.9+i*.173)%1),X0=x-1100+u*2200,Y=y+((i*137)%780);g.save();g.globalAlpha=al*Math.sin(u*PI);g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=11;g.lineCap='round';g.beginPath();g.moveTo(X0,Y);g.bezierCurveTo(X0+90,Y-26,X0+170,Y+24,X0+270,Y);if(i%3===0)g.bezierCurveTo(X0+330,Y-20,X0+320,Y-80,X0+270,Y-60);g.stroke();g.restore()}}
function gente(t,x,y,h,S_,o){o=o||{};C.attore(S_,x,y-Math.abs(Math.sin(t*(o.v||4)+x))*(o.s||8),h,{b1:o.b1===undefined?2.0+Math.sin(t*3+x)*.08:o.b1,b2:o.b2===undefined?1.1+Math.sin(t*3+x+1)*.08:o.b2,l:o.l||165,mir:o.mir,r:Math.sin(t*2.2+x)*.03,mano:o.mano})}
/* ---- il mondo sopra: cielo, case, strada ---- */
function cielo(){var q=g.createLinearGradient(0,-1500,0,60);q.addColorStop(0,'#6fbcd6');q.addColorStop(.62,'#bfe3df');q.addColorStop(1,'#ffeec2');g.fillStyle=q;g.fillRect(V.x0-30,V.y0-30,V.x1-V.x0+60,Math.max(0,60-V.y0+30));luce(V.c[0]+280,-1010,360,'rgba(255,246,206,.95)',.9);
 for(var i=0;i<4;i++){var W=(V.x1-V.x0)+900,x=(((i*620+TT*34-V.c[0]*.15)%W)+W)%W+V.x0-450;C.put(B.nuv,x,-1060+(i%2)*170,{k:.9})}}
function case_(){var d=V.c[0]*.30;for(var i=Math.floor((V.x0-d-300)/310);i*310+d<V.x1+300;i++){var j=((i%3)+3)%3;C.put(B.pal[j],i*310+d,-20,{k:1.05+(((i%2)+2)%2)*.1})}}
function strada(t){pieno(rr(V.x0-40,-78,V.x1-V.x0+80,90),'#8d8796');pieno(rr(V.x0-40,-84,V.x1-V.x0+80,10),'rgba(255,255,255,.55)');for(var i=0;i<4;i++){var W=(V.x1-V.x0)+900,s=i%2?-1:1,x=(((i*730+s*t*(150+i*22))%W)+W)%W;auto(V.x0-450+x-(s<0?0:0),1.0,['au1','au2','au3','au1'][i],s<0)}}
function aiuola(){C.striscia(V.x0-60,V.x1+60,-16,70,'#6f9a4a',C.ondina(120,5,1),{om:.12,bordo:7})}
/* ---- scena ---- */
function mondo(t){
 var mar=E.io(seg(t,tNav+.45,tSon+.95)),y0=lerp(-70,2100,mar);
 if(V.y0<60){cielo();if(t>tSon-.4)g.save();case_();if(t>tSon-.4)g.restore();strada(t);aiuola()}
 S.suolo(0,2600,[[0,'#a5683c'],[.16,'#8a5034'],[.4,'#5f3a34'],[1,'#33203a']],function(x){return Math.sin(x/190)*6},{st:380});
 for(var i=Math.floor((V.x0-200)/470);i*470<V.x1+200;i++){var a=Math.abs((i*7919)%97)/97;if(Math.abs(i*470-XH)<1000)continue;VIAGGIO.reperto(['osso','vaso','stivale','conchiglia','lisca','vaso'][((i%6)+6)%6],i*470+a*120,430+a*620,.9+a*.5,(a-.5)*1.4)}
 /* i pini della strada, uguali ai cinque dell'inizio */
 var ro=1-mar;
 if(mar<1){C.striscia(-2200,2200,y0-10,2700,'#2f86ae',C.festone(150,26,t*70),{om:.16});var sf=g.createLinearGradient(0,y0,0,y0+1500);sf.addColorStop(0,'rgba(120,210,230,.55)');sf.addColorStop(1,'rgba(10,40,90,.60)');g.fillStyle=sf;g.fillRect(-2200,y0+30,4400,2600);
  for(i=0;i<9;i++){var fx=(((i*517+t*(i%2?90:-110))%2600)+2600)%2600-1300,fy=y0+300+((i*211)%820);con(fx,fy+Math.sin(t*3+i)*14,{k:.9+(i%3)*.25,sx:i%2?1:-1},function(){forma(poli([-52,0,-96,-34,-96,34]),['#f3b73b','#e2503a','#fbf1da'][i%3],8,0);forma(cerchio(0,0,62,34),['#f3b73b','#e2503a','#fbf1da'][i%3],8,0);pieno(cerchio(34,-6,6),INK)})}
  for(i=0;i<14;i++){var bu=(t*.5+i/14)%1;g.save();g.globalAlpha=(1-bu)*.6;g.strokeStyle='#e6f6fa';g.lineWidth=6;g.stroke(cerchio(-900+((i*337)%1800)+Math.sin(t*3+i)*16,y0+1100-bu*1000,12+(i%3)*8));g.restore()}}
 for(i=-2;i<=2;i++){x=i*440;on=Math.sin(t*1.9+i*1.1);
  if(mar>0){g.save();g.globalAlpha=.30+.35*seg(t,tSta-.2,tSta+.4);con(x,0,{k:.72},function(){radici({bordo:0,c:'#4a2a1e'})});g.restore()}
  var ca=0;
  con(x,on*18*ro-22*ro,{r:on*.055*ro},function(){pinoGrande(0,8,K,i+3)})}
 if(mar<1){g.save();g.beginPath();g.rect(-2300,y0-120,4600,232);g.clip();C.striscia(-2200,2200,y0-14,400,'#55aecb',C.festone(150,26,-t*90),{om:.16});g.restore();for(i=-2;i<=2;i++){var x=i*440,on=Math.sin(t*1.9+i*1.1),ca=E.o(seg(t,tAnc-.15+Math.abs(i)*.06,tAnc+1.15+Math.abs(i)*.06)),ay=y0+70+lerp(-190,560+(i%2?-90:60),ca);con(x,0,{r:on*.055*ro},function(){catena(110,y0-170,140,ay-110,Math.max(2,Math.round((ay-y0+60)/34)));ancora(140,ay+30,.95,Math.sin(t*2.6+i)*(.14-.06*ca))})}}
 if(t>tSon-.4&&t<tPer+1.6){var sg=E.back(seg(t,tCor-.35,tCor+.02));if(sg>0)con(540,0,{sy:sg,k:.92},function(){linea([-150,0,-150,-640],BO,30);linea([150,0,150,-640],BO,30);linea([-150,0,-150,-640],'#5a6470',16);linea([150,0,150,-640],'#5a6470',16);forma(rr(-300,-760,600,186,6),'#f3efe6',15);g.strokeStyle='#4a4550';g.lineWidth=5;g.strokeRect(-282,-742,564,150);scritta('CORSO',0,-684,'48px Fel','#2a2430');scritta('TRIESTE',0,-612,'84px Abr','#2a2430')});
  /* l'ancora che non si vede, disegnata a tratti sottoterra */var gh=seg(t,tSta-.05,tSot);if(gh>0)con(330,560,{k:1.25*E.back(gh),r:Math.sin(t*2.2)*.07},function(){luce(0,0,420,'rgba(255,222,140,.75)',.85);ancora(0,0,1.25,0)})}
 /* 9 dicembre 2021 */
 if(V.x1>2000&&V.x0<5300){liceo(3000);[[2560,0],[2720,1],[3330,2]].forEach(function(q,i){});
  var f=E.i(seg(t,tCad-.18,tCad+.50)),bo=t>tCad+.5?Math.exp(-(t-tCad-.5)*6)*Math.sin((t-tCad-.5)*26)*.05:0;con(2560,4,{r:Math.sin(t*2.4)*.015*(1-f)+f*1.30-Math.abs(bo)},function(){pinoGrande(0,0,1.16,2)});
  if(f>=1){var u=seg(t,tCad+.5,tCad+1.7);for(i=0;i<16;i++){var an=-PI*(i+.5)/16;g.save();g.globalAlpha=(1-u)*.8;pieno(cerchio(3080+Math.cos(an)*(260+u*420),-60+Math.sin(an)*(60+u*220),46+u*60),['#e8d2a8','#d9b98a','#f3e2c0'][i%3]);g.restore()}}
  [[2330,3],[3640,1]].forEach(function(q,i){gente(t,q[0],14,430,t>tCad?B.am[q[1]][1]:B.am[q[1]][0],{b1:t>tCad?-2.2+Math.sin(t*9)*.15:undefined,b2:t>tCad?-.9+Math.sin(t*9+1)*.15:undefined,mir:i>0})});
  /* i tre tagliati */for(i=0;i<3;i++){var tk=tTag-.05+i*.34,h=E.i(seg(t,tk,tk+.42)),px=4060+i*400;con(px,8,{},function(){forma(P('M-46 6 L-38 -58 L38 -58 L46 6 Z'),'#7a4a34',12);forma(cerchio(0,-60,40,13),'#e8c08a',8,0);g.strokeStyle='#b8804a';g.lineWidth=4;g.stroke(cerchio(0,-60,22,7))});if(h<1)con(px+h*180,-50+h*40,{r:h*1.25,a:1-seg(h,.75,1)},function(){pinoGrande(0,40,1.12,i)})}}
 /* il pino vecchio */
 if(V.x1>XH-1500&&V.x0<XH+4200)storia(t);
 if(V.x1>9500&&V.x0<11200)idea(t);
 if(V.x1>11200)finale(t)}
/* ---- il pino vecchio, sopra e sotto ---- */
function storia(t){var fi=E.io(seg(t,tCmi-.25,tCmi+.35)),kr=lerp(1,.45,fi),sc=E.io(seg(t,tGet-.10,tSen+.25))*(1-fi),lu=[0,1,2,3].map(function(j){return seg(t,tSco-.05+j*.42,tSco+.25+j*.42)}),dopo=t>tTog;
 var tiri=[0,1,2,3].map(function(j){return E.io(seg(t,tAtt+.05+j*.36,tAtt+.55+j*.36))}),fis=[0,1,2,3].map(function(j){return E.back(seg(t,tFis-.05+j*.20,tFis+.22+j*.20))}),ve=E.sine(seg(t,tVen-.35,tVen+.25))*(1-seg(t,tCmi-.2,tCmi+.3)),r=ve*(.035+Math.sin(t*3.1)*.022)+(t<tAtt?Math.sin(t*1.7)*.016*seg(t,tCo2-.3,tFer):0);
 con(XH,0,{},function(){
  if(V.y1>60)con(0,0,{k:kr},function(){
   if(fi>.02){g.save();g.globalAlpha=fi;radici({c:'#c98a4a'});g.restore()}
   if(sc<1&&fi<.5){g.save();g.globalAlpha=.42;radici({bordo:0,c:'#4a2a1e'});g.restore()}
   if(sc>0){/* la buca aperta con l'aria */var w=lerp(60,1010,sc),h=lerp(20,600,sc),p=new Path2D();p.moveTo(-w,-4);p.bezierCurveTo(-w*.98,h*.55,-w*.88,h*.96,-w*.62,h);p.lineTo(w*.62,h);p.bezierCurveTo(w*.88,h*.96,w*.98,h*.55,w,-4);p.closePath();g.save();g.strokeStyle='rgba(20,6,10,.5)';g.lineWidth=44;g.lineJoin='round';g.stroke(p);g.strokeStyle='#d9a066';g.lineWidth=20;g.stroke(p);var q=g.createLinearGradient(0,0,0,600);q.addColorStop(0,'#fff0cc');q.addColorStop(1,'#e3b27a');g.fillStyle=q;g.fill(p);g.clip(p);for(var i=0;i<26;i++)pieno(cerchio(-900+((i*281)%1800),560+((i*53)%60),12+(i%4)*7,8+(i%3)*4),'rgba(140,80,46,.38)');radici({c:function(i){return i<4?(lu[i]>.5?'#e0913a':'#9a6440'):'#a87850'}});g.restore();
    for(i=0;i<4;i++)if(lu[i]>0&&lu[i]<=1&&t<tLi+.2){var z=punto(i);luce(z[0],z[1],190,'rgba(255,214,90,.9)',lu[i]*(.6+.3*Math.sin(t*6+i)))}}
   /* i tiranti */for(i=0;i<4;i++)if(tiri[i]>0){var a=punto(i),b=ANC[i],bx=lerp(a[0],b[0],tiri[i]),by=lerp(a[1],b[1],tiri[i]);linea([a[0],a[1],bx,by],BO,27);linea([a[0],a[1],bx,by],'#3f6f9a',15);linea([a[0],a[1],bx,by],'rgba(255,255,255,.55)',4);con(a[0],a[1],{r:Math.atan2(b[1]-a[1],b[0]-a[0])},function(){forma(rr(-20,-42,40,84,10),'#5a7a9a',10,0);[-24,24].forEach(function(q){pieno(cerchio(0,q,7),'#dfe9f2')})});if(fis[i]>0)con(b[0],b[1],{k:fis[i]},function(){con(0,0,{r:Math.atan2(b[1]-a[1],b[0]-a[0])},function(){forma(rr(-14,-60,28,120,8),GI,10,0);for(var j=0;j<4;j++)forma(P('M'+(14+j*30)+' -26 L'+(40+j*30)+' 0 L'+(14+j*30)+' 26 Z'),'#3f6f9a',7,0)})});
     if(ve>0){var u=(t*1.1+i*.2)%1;g.save();g.globalAlpha=ve*Math.sin(u*PI);con(lerp(a[0],b[0],u),lerp(a[1],b[1],u),{r:Math.atan2(b[1]-a[1],b[0]-a[0])},function(){forma(poli([-34,-34,42,0,-34,34]),GI,11,0)});g.restore()}}});
  /* il pino */con(0,0,{r:r},function(){pinoGrande(0,10,K,1)});
  if(sc>0&&t<tLi){/* i due tecnici con la lancia ad aria */var so=t>tCon+.4&&t<tSen+.6;[[-452,1,0],[452,-1,1]].forEach(function(z){var e=E.back(seg(t,tGet+.1+z[2]*.12,tGet+.6+z[2]*.12))*(1-E.i(seg(t,tSco+.2,tSco+.7)));if(e<=0)return;C.attore(so?B.te[z[2]][1]:B.te[z[2]][0],z[0],590+(1-e)*500,440,{mir:z[1]<0,b1:1.5,b2:.18+Math.sin(t*20)*.03,l:150,mano:function(gg,m1,m2){linea([m1[0]-20,m1[1]+30,m2[0]+190,m2[1]-60],BO,46);linea([m1[0]-20,m1[1]+30,m2[0]+190,m2[1]-60],'#d42a1e',28);linea([m2[0]+120,m2[1]-40,m2[0]+214,m2[1]-68],'#4a4550',34)}});
     if(so)for(var i=0;i<16;i++){var u=(t*2.1+i/16)%1,sx=z[0]+z[1]*(210+u*250),sy=292+Math.sin(i*2.4)*u*150-u*30;g.save();g.globalAlpha=(1-u);if(i%2){pieno(cerchio(sx,sy,14+u*34),'rgba(255,255,255,.75)')}else con(sx+z[1]*u*60,sy-u*230+u*u*200,{r:u*7+i},function(){forma(P('M-16 -8 L6 -16 L18 4 L-4 15 Z'),['#8a5034','#a5683c','#6f4430'][i%3],5,0)});g.restore()}})}
  });
 /* 90 anni e il comitato */
 if(t>tMa-.6&&t<tMa2+.6){var q9=E.back(seg(t,t90-.12,t90+.2))*(1-seg(t,tCmt-.4,tCmt-.15));if(q9>0)con(XH+300,-560,{k:q9*1.2,r:Math.sin(t*3)*.05},function(){for(var i=0;i<12;i++)con(0,0,{r:i*TAU/12+t*.2},function(){forma(cerchio(0,-128,30),i%2?GI:'#fff3c8',7,0)});forma(cerchio(0,0,128),RO,12);scritta('90',0,24,'150px Abr',CR);scritta('ANNI',0,78,'48px Abr',CR)});
  var mu=E.back(seg(t,tCmt-.30,tCmt+.10)),q=t>tEal-.2;[[-430,0,0],[-215,1,0],[215,2,1],[430,3,1]].forEach(function(z,i){var e=E.back(seg(t,tCmt-.34+i*.09,tCmt+.06+i*.09));if(e>0)gente(t,XH+z[0],16+(1-e)*620,520,B.am[z[1]][q?0:1+Math.floor((t*2+i*.4)%1*2)],{mir:z[2]===1,b1:q?undefined:-2.3+Math.sin(t*5+i)*.15,b2:q?undefined:-.8+Math.sin(t*5+i+1)*.15,v:5,s:10})});
  if(mu>0&&!q)con(XH,-325+(1-mu)*300,{k:mu,r:Math.sin(t*3)*.02},function(){cartello(0,-250,1.15,'SALVIAMO','I PINI!',{z:90,z2:92})});
  if(q)for(i=0;i<2;i++){var e=E.back(seg(t,tCo2-.1+i*.2,tCo2+.25+i*.2));if(e>0)con(XH+[-330,330][i],[-590,-560][i]+Math.sin(t*3+i)*16,{k:e*.95,r:Math.sin(t*2.4+i)*.14},function(){AT.domanda(1,0,0,0)})}}
 /* il vento */if(ve>0)vento(t,XH,-900,14,ve);
 /* i cinque in fila */
 if(t>tCmi-.6)for(var i=1;i<5;i++){con(XH+i*760,0,{},function(){if(V.y1>60){con(0,0,{k:.45},function(){radici({c:'#c98a4a'});for(var j=0;j<4;j++){var a=punto(j),b=ANC[j];linea([a[0],a[1],b[0],b[1]],BO,24);linea([a[0],a[1],b[0],b[1]],'#3f6f9a',15);forma(cerchio(b[0],b[1],34),GI,10,0)}})}pinoGrande(0,10,K,i+1)})}
 if(t>tCmi-.4)for(i=0;i<5;i++){var tk=[t24-.2,tFeb+.15,t26+.1,t26+.85,tSui+.35][i],e=E.back(seg(t,tk,tk+.3));if(e>0)con(XH+i*760,-270,{k:e*1.15,r:Math.sin(t*3+i)*.06},function(){forma(cerchio(0,0,92),GI,14);scritta(String(i+1),0,44,'128px Abr',INK)})}
 if(t>tPri-.5&&t<tIde+.6){var e=E.back(seg(t,tPri-.14,tPri+.2));if(e>0)con(XH+3330,-300,{k:e*1.15,r:-.05+Math.sin(t*3)*.03},function(){[[-1,RO],[1,'#8a1c2a']].forEach(function(q){forma(poli([q[0]*20,90,q[0]*104,80,q[0]*140,280,q[0]*86,240,q[0]*40,286]),q[1],10)});forma(cerchio(0,0,150),RO,16);forma(cerchio(0,0,116),CR,8,0);scritta('1ª',0,20,'140px Abr',RO);scritta('VOLTA',0,72,'46px Abr',INK)})}}
/* ---- l'idea del 2021 ---- */
function idea(t){var on=t>tIde+.05,an=E.back(seg(t,t2B-.14,t2B+.2));con(10300,0,{},function(){pino(-720,3,0,1.2);pino(760,4,0,1.2);
  gente(t,-330,20,620,B.am[2][t>tPro?2:0],{b2:t>tCm2-.2?-.5+Math.sin(t*4)*.1:undefined});gente(t,350,20,640,B.am[1][t>tPro?2:0],{mir:true,b2:t>tCm2-.2?-.5+Math.sin(t*4+1)*.1:undefined});
  /* il cartellone con il disegno */con(0,-430,{r:Math.sin(t*2)*.012},function(){linea([-150,190,-210,450],BO,30);linea([150,190,210,450],BO,30);linea([-150,190,-210,450],'#8a5a31',16);linea([150,190,210,450],'#8a5a31',16);forma(rr(-230,-270,460,480,8),'#fffdf6',16);var d=seg(t,tCm2-.3,tPro+.5);g.save();g.beginPath();g.rect(-220,-262,440,464*d);g.clip();con(0,20,{k:.30},function(){pinoGrande(0,0,1.0,2)});linea([-200,20,200,20],'#6f9a4a',9);[[-1],[1]].forEach(function(q){linea([0,20,q[0]*70,60,q[0]*130,90],'#8a5a3a',10);linea([q[0]*90,70,q[0]*150,160],AZ,8);pieno(cerchio(q[0]*150,162,12),GI)});g.restore()});
  if(an>0)con(130,-655,{k:an*.62,r:.08+Math.sin(t*3)*.02},function(){forma(rr(-190,-84,380,160,12),RO,15);scritta('2021',0,38,'134px Abr',CR)});
  /* la lampadina */var la=E.back(seg(t,tIde-.05,tIde+.3))*(1-seg(t,tCm2-.50,tCm2-.28));if(la>0)con(0,-440,{k:la*1.15,r:Math.sin(t*3)*.05},function(){luce(0,0,260,'rgba(255,236,140,.95)',.7+.3*Math.sin(t*8));forma(P('M-46 60 C-46 30 -86 6 -86 -40 C-86 -92 -46 -124 0 -124 C46 -124 86 -92 86 -40 C86 6 46 30 46 60 Z'),'#ffe27a',13);forma(rr(-40,62,80,46,8),'#8a94a4',9);for(var i=0;i<7;i++){var a=-PI+i*PI/6;linea([Math.cos(a)*120,-40+Math.sin(a)*120,Math.cos(a)*(154+8*Math.sin(t*9)),-40+Math.sin(a)*(154+8*Math.sin(t*9))],GI,12)}})})}
/* ---- la domanda ---- */
function finale(t){con(12300,0,{},function(){quercia(-520,10,1.15,1);PZ.cipresso(-150,10,1.35);salice(210,10,1.35,2);pinoGrande(620,10,1.2,3);
  [[-400,0,0],[-60,3,0],[330,2,1],[500,1,1]].forEach(function(z,i){gente(t,z[0],22,470,B.am[z[1]][(t*1.6+i*.3)%1<.5?1:2],{mir:z[2]===1,b1:-2.3+Math.sin(t*5+i)*.2,b2:-.8+Math.sin(t*5+i+1)*.2,v:4.5,s:14})});
  for(var i=0;i<7;i++){var u=((t-tETu)*.42+i/7)%1;if(t>tETu)con(-560+i*190+Math.sin(t*2+i)*30,-420-u*520,{k:.8+u*.5,a:1-u,r:Math.sin(t*2+i)*.2},function(){forma(P('M0 26 C-54 -16 -36 -54 0 -28 C36 -54 54 -16 0 26 Z'),i%2?RO:'#ff8aa8',8,0)})}})}
/* ---- scritte ---- */
function sopra(t){
 if(t<tCom-.05){C.lettere('5 PINI',540,520,220,[RO,GI,'#2f7a45'],{max:900,t:t,balla:1});C.strip("con l'ancora!",540,640,96,{r:-.014,bg:BL,c:CR,a:1})}
 et('come le navi?',tCom+.02,tSon-.05,{z:120,y:446,bg:GI});et('in mezzo alla strada',tMez-.10,tCor-.30,{z:96,y:446});et("dov'è l'ancora?",tEla-.05,tSta-.05,{z:112,y:446});et('tutta sottoterra!',tSta+.02,tPer-.30,{z:106,y:446,bg:RO,c:CR});
 et('perché?',tPer-.06,X('il')-.12,{z:190,y:462,bg:RO,c:CR});et('9 dicembre 2021',t9-.20,tUnP-.10,{z:112,y:446,bg:GI});et('un pino cade…',tUnP-.02,tLic-.20,{z:112,y:446});et('davanti al liceo',tLic-.12,tPoc-.15,{z:104,y:446});et('altri 3 tagliati',tTag-.12,tMa-.10,{z:116,y:446,bg:RO,c:CR});
 et('hanno più di 90 anni',X('hanno',1)-.06,tCmt-.50,{z:92,y:446});et('il comitato si batte',tCmt-.40,tEal-.35,{z:96,y:446,bg:GI});et('come si tiene fermo?',tCo2-.08,X('da')-.02,{z:92,y:446});et('da sotto?',X('da')+.06,tMa2-.08,{z:140,y:452,bg:BL,c:CR});
 et("con l'aria!",tAri-.20,tGet-.30,{z:118,y:474,bg:RO,c:CR});et('via la terra…',tGet+.35,tSen-.10,{z:116,y:446});et('ma non le radici',tSen-.02,tCos-.05,{z:108,y:446,bg:GI});et('le più importanti',tSco+.35,tReg-.15,{z:104,y:446});et("reggono tutto l'albero",tReg-.07,tLi-.05,{z:86,y:446,bg:GI});
 et('si attaccano i tiranti',tAtt-.06,tFis-.18,{z:92,y:446});et('fissati nel terreno',tFis-.10,tQua-.05,{z:98,y:446,bg:BL,c:CR});et('tira vento?',tQua+.02,tSfo-.35,{z:128,y:450});et('lo sforzo si divide!',tSfo-.27,tCmi-.05,{z:96,y:446,bg:GI});
 et('24 febbraio 2026',t24-.12,tSui-.12,{z:112,y:446,bg:RO,c:CR});et('prima volta a Roma',tSui-.02,X('e',4)-.05,{z:98,y:446,bg:GI});et("e l'idea?",tIde-.10,tCm2-.45,{z:150,y:454});et('del comitato!',tCm2-.35,tETu-.35,{z:120,y:448,bg:GI});
 if(t<DUR-.34&&t>tETu-.3){C.strip('E tu, quale albero',540,436,92,{a:seg(t,tETu-.12,tETu+.12),r:-.014});C.strip('del quartiere salveresti?',540,544,82,{a:seg(t,X('del',1)-.25,X('del',1)),r:.010,bg:GI});C.strip('Scrivilo nei commenti',540,648,72,{a:seg(t,tSal+.35,tSal+.6),bg:INK,c:CR,r:-.008})}}
/* ---- burattini ---- */
function prepara(){g=C.K.g;tempo(0);S.terra(5);var ps=C.persona;B.nuv=C.nuvola();B.au1=AT.auto('#e2503a');B.au2=AT.auto('#f3e2b8');B.au3=AT.auto('#3a8a9a');
 B.pal=[['#f0c890','#b8694a',4,5],['#e09a7a','#8a4a34',4,5],['#d8d0a8','#5a7a6a',4,5]].map(function(q,z){return C.palazzo({w:290,h:[620,560,660][z],c:q[0],tetto:q[1],n:q[2],piani:q[3],piatto:1})});
 var urlo=function(x){x.fillStyle='#5a1420';x.beginPath();x.ellipse(221,252,24,25,0,0,TAU);x.fill();x.fillStyle='#e0707a';x.beginPath();x.ellipse(221,266,14,8,0,0,TAU);x.fill()};
 function v(o,e,f){return ps(Object.assign({s:.66},o,e||{},f?{extra:f}:{}))}
 var A=[{tipo:'giacca',c1:'#3a7ab0',c2:'#4a3a34',c3:'#fdf6e6',crav:0,hair:'ricci',cap:'#2a1a12',pelle:1},{tipo:'giacca',c1:'#8a6a4a',c2:'#3a4a6a',c3:'#fdf6e6',crav:0,hat:'coppola',hair:'corti',cap:'#cfc8bc',pelle:0},{tipo:'gonna',c1:'#c2408a',c2:GI,hair:'frangia',cap:'#1c1218',pelle:2},{tipo:'gonna',c1:'#d9643a',c2:'#fffaf0',hair:'lunghi',cap:'#c98a3a',pelle:3}];B.am=A.map(function(o){return[v(o),v(o,{occhi:'gioia'},urlo),v(o,{occhi:'gioia',bocca:'ride'})]});
 var ca=function(x){x.fillStyle='#fdf6e6';x.beginPath();x.ellipse(222,104,112,74,0,PI,TAU);x.fill();x.fillStyle='#f3b73b';x.beginPath();x.ellipse(222,102,98,62,0,PI,TAU);x.fill();x.fillRect(112,98,220,16)};
 B.te=[{tipo:'giacca',c1:'#e8862a',c2:'#2a3a5a',c3:'#fdf6e6',crav:0,hair:'corti',cap:'#3a241c',pelle:1},{tipo:'giacca',c1:'#e8862a',c2:'#2a3a5a',c3:'#fdf6e6',crav:0,hair:'lunghi',cap:'#5a3420',pelle:0}].map(function(o){return[v(o,{},ca),v(o,{occhi:'gioia',bocca:'ride'},ca)]})}
function scena(t){TT=t;tempo(t);g=C.K.g;g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);S.vista(CAM,t,function(){mondo(t)});sopra(t);S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:tMa2,prima:1,parla:tPag+.48-tMa2,max:21});
})();
