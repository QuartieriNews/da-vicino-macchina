(function(){
/* Un solo mondo in sezione: y=0 e' il prato, sotto c'e' la stazione (x -900..900, y 330..1010), la galleria corre da un lato all'altro. La telecamera segue il treno, sale per la scala, torna giu'. */
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,A=C.ancora,S=SOTTO,V=S.V,TAU=Math.PI*2,PI=Math.PI,g,B={},TT=0;
var {tempo,CR,INK,GI,BO,RO,VE,cerchio,rr,poli,forma,pieno,linea,scritta,con,et,titolo,coriandoli,pinoGrande,chiedi}=AT;var {lampione,uccelli,binario}=PZ;
var DUR=57.6,BLU='#2a5f9e',GR='#8e2433';
var tSal=A('saltato'),tPiu=A('più'),tSi=A('si'),tQ=A('quintiliani,'),tLin=A('linea'),tOtt=A('è',1),t90=A('1990,'),tTra=A('tratto'),tReb=A('rebibbia'),tLaf=A('la',1),tPro=A('pronta'),tSca=A('scale,'),tBan=A('banchine'),tBin=A('binari'),tMa=A('ma'),tArr=A('arriva,'),tPas=A('passa'),tNon=A('non'),tFe=A('ferma.'),tPe=A('perché'),tPe2=A('perché',1),tNie=A('niente'),tStr=A('strade'),tPar=A('parcheggi.'),tLi=A('lì'),tQua=A('quartiere'),tUff=A('uffici'),tMin=A('ministeri'),tFuo=A('fuori'),tQue=A('quel'),tMai=A('mai'),tE2=A('e',3),tSot=A('sotto'),tAsp=A('aspettare'),tAll=A('alla'),tCom=A('comune'),tSt2=A('strada'),tLam=A('lampioni'),tFa=A('fa'),tPk=A('parcheggio'),t80=A('80'),t23=A('23'),t03=A('2003'),tTr2=A('treno',1),tFin=A('finalmente'),tFe2=A('ferma.',1),tAde=A('adesso'),tPrv=A('previsto'),tSta=A('stadio'),tCh=A('chi',1),tNom=A('nome'),tDi=A('dino'),tPrs=A('presidente'),tScu=A('scudetto'),tTu=A('tu,'),tDi2=A('dino',1),tQ2=A('quintiliani?');
/* ancore: controllo dell'ordine in fondo (prepara) */
var CAM=[[0,[100,518,.56]],[tSi-.35,[70,512,.60],'sine'],[tQ-.05,[-330,600,1.08],'io'],[tOtt-.35,[-330,600,1.16],'sine'],[tOtt+.55,[-3000,600,.66],'io'],[tReb+.2,[-380,600,.68],'sine'],[tLaf+.5,[60,690,.80],'io'],[tMa-.2,[80,700,.85],'sine'],[tMa+.3,[0,640,.74],'io'],[tFe+.35,[20,640,.77],'sine'],[tPe2+.15,[790,-190,.92],'io'],[tLi-.25,[770,-190,.98],'sine'],[tLi+.6,[620,-222,.70],'io'],[tQue-.1,[660,-222,.74],'sine'],[tE2-.35,[680,-222,.77],'sine'],[tE2+.6,[-330,720,1.0],'io'],[tAll-.3,[-330,726,1.08],'sine'],[tAll+.65,[1480,-222,.74],'io'],[tFa-.35,[1400,-222,.79],'sine'],[tFa+.45,[400,-222,.75],'io'],[t23-.75,[400,-222,.79],'sine'],[t23+.05,[-30,640,.75],'io'],[tAde-.35,[-30,655,.82],'sine'],[tAde+.4,[290,-222,.72],'io'],[tCh-.45,[330,-222,.76],'sine'],[tCh+.25,[430,-205,.96],'io'],[tTu-.45,[440,-205,1.02],'sine'],[tTu+.45,[100,518,.56],'io'],[DUR,[95,516,.572],'sine']];
/* ---------- la metro ---------- */
function metro(x,y,k,o){o=o||{};con(x,y,{k:k},function(){var D=[-280,0,280],F=[[-395,78],[-140,128],[140,128],[395,78]],ap=o.ap||0,i;
 if(o.vel>0)for(i=0;i<9;i++){g.save();g.globalAlpha=.55*o.vel;pieno(rr(-1050-i*60-(TT*900+i*170)%260,-310+i*33,520+(i%3)*160,6),BO);g.restore()}
 forma(rr(-450,-330,900,296,[34,34,8,8]),'#f1ead8',15);pieno(rr(-450,-150,900,46),BLU);pieno(rr(-450,-100,900,10),GI);pieno(rr(-432,-320,864,16,8),'#fff');
 function dentro(X,w,y0,h,b,kk,ks){g.save();g.beginPath();g.roundRect(X-w/2,y0,w,h,10);g.clip();pieno(rr(X-w/2,y0,w,h),o.luce===0?'#6f93a0':'#ffe6a6');if(b)C.put(b,X+Math.sin(TT*5+X)*3,y0+h*kk+Math.abs(Math.sin(TT*9+X))*3,{k:ks,mir:X>0});g.restore()}
 F.forEach(function(q,j){pieno(rr(q[0]-q[1]/2-8,-292,q[1]+16,126,14),'#2a2632');dentro(q[0],q[1],-284,110,B.pas[j%B.pas.length],3.5,.45)});
 D.forEach(function(X,j){pieno(rr(X-58,-296,116,252,6),'#2a2632');if(ap>0){dentro(X,104,-290,244,j===1?null:B.pas[(j+1)%4],1.02,.29);if(j===1&&o.talpa){g.save();g.beginPath();g.rect(X-52,-290,104,246);g.clip();VIAGGIO.talpa(X-4,-92+Math.abs(Math.sin(TT*8))*-10,.56,TT);g.restore()}}
  [-1,1].forEach(function(s){var z=ap*46;g.save();g.beginPath();g.rect(X-52,-290,104,246);g.clip();pieno(rr(X+(s<0?-52-z:0+z),-290,52,246),'#d9d2c0');pieno(rr(X+(s<0?-44-z:8+z),-276,36,100,6),'#8fb6c4');g.restore()});linea([X,-288,X,-46],ap>.02?'rgba(0,0,0,0)':'#2a2632',4)});
 [-340,-230,230,340].forEach(function(X){pieno(cerchio(X,-22,30),'#2a2632');pieno(cerchio(X,-22,12),'#8a8492');var a=(o.f||0);linea([X-Math.cos(a)*24,-22-Math.sin(a)*24,X+Math.cos(a)*24,-22+Math.sin(a)*24],'#5a5464',5)});
 pieno(rr(-440,-52,880,18),'#3a3440');g.save();g.globalAlpha=.75;pieno(cerchio(446,-122,14),'#fff6c0');g.restore()})}
function convoglio(x,o){metro(x-1160,973,1.25,Object.assign({},o,{talpa:0}));metro(x,973,1.25,o)}
/* ---------- la stazione in sezione ---------- */
function cartello(x,y,k,s,o){o=o||{};con(x,y,{k:k,sy:o.sy},function(){forma(rr(-330,-78,660,156,8),o.bg||BLU,14);pieno(rr(-312,-60,624,120,4),'rgba(255,255,255,.10)');g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=5;g.stroke(rr(-312,-60,624,120,4));scritta(s,0,38,(o.z||112)+'px Abr',o.c||'#fffdf6')})}
function galleria(t){var x0=V.x0-40,x1=V.x1+40,i;pieno(rr(x0,500,x1-x0,552),'rgba(16,5,10,.75)');pieno(rr(x0,520,x1-x0,512),'#c08a56');pieno(rr(x0,532,x1-x0,488),'#3a2a3a');
 for(i=Math.floor(x0/240)*240;i<x1;i+=240){pieno(rr(i,532,16,488),'rgba(255,220,180,.09)');pieno(rr(i+120,532,120,488),'rgba(10,2,10,.10)')}linea([x0,640,x1,640],'#5a4656',9);linea([x0,664,x1,664],'#6a3a3a',6);
 for(i=Math.floor(x0/480)*480;i<x1;i+=480)if(Math.abs(i)>940){g.save();g.globalAlpha=.20;pieno(poli([i-16,572,i+16,572,i+190,1000,i-190,1000]),'#ffe6a0');g.restore();forma(rr(i-26,552,52,22,8),'#ffe9a0',6,0)}
 pieno(rr(x0,996,x1-x0,36),'#5a4a4a');binario(x0,x1,985)}
function scala(){var p=new Path2D(),x=250,y=800,i;p.moveTo(x,y);for(i=0;i<20;i++){y-=40;p.lineTo(x,y);x+=40;p.lineTo(x,y)}p.lineTo(1050,74);p.lineTo(326,800);p.closePath();return p}
var SC_;
function stazione(t,o){var i,j;
 /* il passaggio della scala fino al prato */
 var pas=poli([752,-4,1052,-4,716,336,424,336]);g.save();g.lineJoin='round';g.strokeStyle='rgba(16,5,10,.7)';g.lineWidth=46;g.stroke(pas);g.strokeStyle='#c08a56';g.lineWidth=20;g.stroke(pas);g.restore();pieno(pas,'#d9ccb2');pieno(poli([752,-4,800,-4,470,336,424,336]),'rgba(60,30,30,.18)');
 g.save();g.strokeStyle='rgba(16,5,10,.7)';g.lineWidth=46;g.stroke(rr(-900,330,1800,690,20));g.strokeStyle='#c08a56';g.lineWidth=22;g.stroke(rr(-900,330,1800,690,20));g.restore();
 var q=g.createLinearGradient(0,330,0,800);q.addColorStop(0,'#fbf3de');q.addColorStop(1,'#dccdb0');g.fillStyle=q;g.fill(rr(-900,330,1800,690,20));pieno(poli([752,-2,1050,-2,724,350,410,350]),'#e6d9be');
 /* piastrelle */g.save();g.globalAlpha=.5;for(i=0;i<8;i++)pieno(rr(-900,360+i*56,1800,3),'#c9b48e');for(j=0;j<30;j++)pieno(rr(-890+j*62,336,3,464),'rgba(201,180,142,.6)');g.restore();
 pieno(rr(-900,560,1800,34),BLU);pieno(rr(-900,600,1800,8),GI);
 /* colonne e luci */[-820,-60,860].forEach(function(X){pieno(rr(X-30,340,60,460),'#cbbb9b');pieno(rr(X-30,340,16,460),'rgba(255,255,255,.35)')});
 for(i=0;i<5;i++){var X=-700+i*300,fl=o.buio?(L.noise1(t*9,i)>.62?1:.25):1;if(X<420){g.save();g.globalAlpha=.24*fl;pieno(poli([X-80,362,X+80,362,X+210,800,X-210,800]),'#fff3b8');g.restore();forma(rr(X-84,344,168,20,8),fl>.5?'#fffbe0':'#b8ac90',6,0)}}
 /* orologio */con(150,452,{},function(){forma(cerchio(0,0,54),'#fffdf6',10);var a=o.ore;linea([0,0,Math.sin(a/12)*26,-Math.cos(a/12)*26],INK,8);linea([0,0,Math.sin(a)*38,-Math.cos(a)*38],RO,5)});
 /* binari, banchina, scala */pieno(rr(-900,800,1800,220),'#5a4a4e');forma(rr(-902,792,1804,46,3),'#cfc2aa',8);pieno(rr(-900,794,1800,10),GI);pieno(rr(-900,838,1800,60),'#8a7c74');
 SC_=SC_||scala();forma(SC_,'#b9a78a',9);linea([330,560,1010,-120+0],'rgba(0,0,0,0)',1);linea([300,640,960,-20],BO,16);linea([300,640,960,-20],'#3a6a8a',8);for(i=0;i<8;i++)linea([300+i*90,640-i*90,300+i*90,750-i*90],'#3a6a8a',6);
 binario(-900,900,985);
 /* panca */forma(rr(-590,724,300,22,6),'#a8683f',8);[-560,-330].forEach(function(X){pieno(rr(X,746,18,48),'#5a4a44')});
 var fli=o.gira||0;cartello(-330,452,1,fli%2<1?'Quintiliani':'Dino Viola?',{sy:Math.max(.03,Math.abs(Math.cos(fli*PI))),bg:fli%2<1?BLU:GR});
 if(o.buio){g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=3;[[-870,345,1],[395,345,-1]].forEach(function(c){for(var z=1;z<4;z++){g.beginPath();g.moveTo(c[0]+c[2]*z*34,c[1]);g.quadraticCurveTo(c[0]+c[2]*z*14,c[1]+z*14,c[0],c[1]+z*34);g.stroke()}linea([c[0],c[1],c[0]+c[2]*76,c[1]+76],'rgba(255,255,255,.55)',3)})}}
/* ---------- sopra ---------- */
function cielo(t){var c0=V.c[0];S.cielo(-1500,40,['#7fbfd2','#a9d6dc','#e6e6c0']);pieno(cerchio(c0*.92+330,-620,92),'#fff0b0');g.save();g.globalAlpha=.25;pieno(cerchio(c0*.92+330,-620,150+Math.sin(t*2)*8),'#fff0b0');g.restore();
 [[-1500,-640,1.1],[-420,-520,.9],[520,-700,1.2],[1500,-560,1]].forEach(function(q,i){con(c0*.8+q[0]*.7+t*9,q[1],{k:q[2]},function(){C.put(B.nuv,0,0,{k:.8,a:.95})})});
 /* citta' lontana */g.save();g.globalAlpha=.55;var o1=c0*.62;for(var i=Math.floor((V.x0-o1)/120)-1;i*120+o1<V.x1+120;i++){var h=70+Math.abs(Math.sin(i*2.7))*130;pieno(rr(i*120+o1,-150-h,96,h+160,2),i%2?'#9fbfc4':'#b2ccca');for(var z=0;z<3;z++)pieno(rr(i*120+o1+16+z*26,-130-h+20,12,18),'rgba(255,255,255,.4)')}g.restore();
 var x0=V.x0-60,x1=V.x1+60;C.striscia(x0,x1,-128,220,'#a9c47a',function(x){return Math.sin((x-c0*.42)/300)*34},{om:.08,st:60});C.striscia(x0,x1,-52,120,'#93b45e',function(x){return Math.sin((x-c0*.2)/210+1)*18},{om:.10,st:50})}
function erba(t){var x0=Math.floor(V.x0/30)*30;pieno(rr(V.x0-30,-6,V.x1-V.x0+60,34),'#7f9f4a');for(var x=x0;x<V.x1+30;x+=30){if(x>745&&x<1055)continue;var h=16+Math.abs(Math.sin(x*1.7))*26;linea([x,4,x+Math.sin(t*2+x*.02)*7+5,-h],x%60?'#6f9440':'#8fb050',6)}
 for(x=Math.floor(V.x0/210)*210;x<V.x1+30;x+=210)if(x<730||x>1080){linea([x+40,0,x+40+Math.sin(t*1.8+x)*5,-46],'#5a7f36',5);pieno(cerchio(x+40+Math.sin(t*1.8+x)*5,-50,11),[RO,GI,CR][Math.abs(x/210)%3|0])}}
function ingresso(){forma(rr(744,-92,316,96,4),'#d9cfba',11);pieno(rr(744,-92,316,14),'#f0e8d6');pieno(poli([770,4,1040,4,1040,-60,800,-60]),'#4a3a44');con(1112,4,{},function(){linea([0,0,0,-330],BO,26);linea([0,0,0,-330],'#4a5a6a',14);forma(rr(-92,-400,184,84,8),BLU,11);scritta('METRO',0,-338,'54px Abr','#fffdf6')})}
function terra(t){S.suolo(0,2700,[[0,'#a8744a'],[.2,'#85543a'],[.5,'#5a3a44'],[1,'#33203a']],function(){return 0},{st:430});B.rep.forEach(function(r){if(r[0]>V.x0-120&&r[0]<V.x1+120&&r[1]>V.y0-100&&r[1]<V.y1+100)VIAGGIO.reperto(r[2],r[0],r[1],r[3],r[4])});for(var i=Math.floor(V.x0/170);i*170<V.x1+100;i++){var x=i*170+40;if(x>640&&x<1130)continue;linea([x,16,x+14,90,x-16,170],'rgba(60,30,24,.55)',7);linea([x+14,90,x+50,140],'rgba(60,30,24,.45)',5)}}
/* i palazzi solo disegnati */
function torre(x,w,h,u,v,i,s){if(u<=0||v>=1)return;con(x,0,{sy:u*(1-E.i(v)),r:(i%2?1:-1)*v*.32,sx:1+v*.35,a:1.6-v*1.4},function(){forma(rr(-w/2,-h,w,h+4,2),'#4a7fc0',13);g.save();g.globalAlpha=.9;g.strokeStyle='#dcebfa';g.lineWidth=4;g.setLineDash([16,10]);g.stroke(rr(-w/2+12,-h+12,w-24,h-20,2));g.setLineDash([]);var n=Math.max(3,Math.round(w/52)),m=Math.round(h/74);for(var a=0;a<n;a++)for(var b=0;b<m-1;b++)g.strokeRect(-w/2+26+a*(w-52)/n+4,-h+40+b*(h-60)/m,(w-52)/n-8,(h-60)/m-20);g.restore();
 var ta=s?E.back(seg(TT,s[1]-.12,s[1]+.2)):0;if(ta>0)con(0,-h+118,{k:ta,r:(i%2?.03:-.03)},function(){g.font=s[2]+'px Abr';var W=g.measureText(s[0]).width+44;forma(rr(-W/2,-s[2]*.72,W,s[2]*1.32,5),s[3]||CR,9);scritta(s[0],0,s[2]*.32,s[2]+'px Abr',s[3]===RO?CR:INK)})})}
function auto(m,x,y,k,mir){C.put(B.auto[m],x,y,{k:k,mir:mir,r:Math.sin(TT*20+x)*.004})}
/* stadio inventato, solo previsto: tratteggio */
function stadio(x,k,u){if(u<=0)return;con(x,0,{k:k,sy:u},function(){var p=P('M-470 0 C-500 -130 -480 -240 -410 -290 C-200 -350 200 -350 410 -290 C480 -240 500 -130 470 0 Z');forma(p,'#efe4cc',13);g.save();g.clip(p);for(var i=0;i<11;i++){var X=-440+i*88;pieno(rr(X-26,-190,52,200,[26,26,0,0]),i%2?'#c9a27a':'#b88c66')}pieno(rr(-520,-232,1040,16),GI);pieno(rr(-520,-212,1040,12),GR);g.restore();forma(P('M-430 -286 C-260 -400 260 -400 430 -286 C260 -340 -260 -340 -430 -286 Z'),'#d9ccb2',11);g.save();g.strokeStyle='#5a4a54';g.lineWidth=6;g.setLineDash([20,14]);g.lineDashOffset=-TT*40;g.stroke(P('M-500 0 C-530 -140 -510 -256 -430 -312 C-210 -430 210 -430 430 -312 C510 -256 530 -140 500 0'));g.restore();
 [-330,-165,0,165,330].forEach(function(X,i){var y=-346-(1-Math.abs(X)/440)*28;linea([X,y,X,y-104],'#5a4a54',7);var w=Math.sin(TT*6+i)*9;pieno(P('M'+X+' '+(y-104)+' Q'+(X+40)+' '+(y-120+w)+' '+(X+84)+' '+(y-100-w)+' L'+(X+84)+' '+(y-72-w)+' Q'+(X+40)+' '+(y-92+w)+' '+X+' '+(y-76)+' Z'),GI);pieno(P('M'+X+' '+(y-76)+' Q'+(X+40)+' '+(y-92+w)+' '+(X+84)+' '+(y-72-w)+' L'+(X+84)+' '+(y-46-w)+' Q'+(X+40)+' '+(y-64+w)+' '+X+' '+(y-48)+' Z'),GR)})})}
/* ---------- quello che succede sopra ---------- */
function sopra(t){var i,u;
 if(V.y0<30){
 /* la citta' a sinistra finisce, poi solo prato */
 for(i=0;i<9;i++){var X=-3900+i*265;if(X>V.x0-200&&X<V.x1+200)C.put(B.pal[i%3],X,6,{k:1})}[[-1480,.52],[-1290,.42]].forEach(function(q,i){pinoGrande(q[0],6,q[1],i)});[[2350,.5],[2620,.6]].forEach(function(q,i){pinoGrande(q[0],6,q[1],i)});
 /* il quartiere di uffici mai nato */
 if(t>tLi-.2&&t<tMai+1.2)[[150,190,540,0,['uffici',tUff-.1,62]],[395,220,720,1,['ministero',tMin,50,RO]],[650,200,610,2,['uffici',tUff+.12,62]],[900,230,760,3,['ministero',tMin+.25,52,RO]],[1150,190,560,4,['uffici',tUff+.3,58]]].forEach(function(q,i){torre(q[0],q[1],q[2],E.back(seg(t,tLi+.35+i*.17,tLi+.85+i*.17)),seg(t,tMai-.12+i*.07,tMai+.42+i*.07),i,q[4])});
 /* lo stadio previsto */
 if(t>tAde-.3)stadio(150,1.02,E.back(seg(t,tPrv-.2,tPrv+.35))*(1-E.i(seg(t,tTu-.3,tTu+.15))));
 var o0=1-E.i(seg(t,tTu-.42,tTu-.1));if(t>tCh-.6&&o0>0)[60,440].forEach(function(X){linea([X,0,X,-560*o0],BO,28);linea([X,0,X,-560*o0],'#4a5a6a',15)});
 }
 /* la strada, i lampioni, il parcheggio (dal 2003 restano) */
 u=E.io(seg(t,tSt2-.35,tSt2+.4));if(u>0&&t<tTu){pieno(rr(lerp(2900,1090,u),-10,3000,40,4),BO);pieno(rr(lerp(2900,1096,u),-4,3000,34,3),'#4a4a58');for(i=0;i<20;i++){X=1140+i*110;if(X>lerp(2900,1090,u))pieno(rr(X,8,56,8),CR)}}
 if(t<tTu)[1240,1560,1880].forEach(function(X,i){var s=C.alza(t,tLam-.3+i*.17,.4);if(s>0)con(X,0,{sy:s},function(){lampione(0,0,.98,{luce:t>tLam+.2+i*.17})})});
 var pk=t>tFa-.3&&t<tAde+.2;if(pk){pieno(rr(-260,-10,980,40,4),BO);pieno(rr(-256,-4,972,34,3),'#4a4a58');for(i=0;i<5;i++)pieno(rr(-250+i*236,-4,8,34),CR);
  for(i=0;i<4;i++){var v=E.o(seg(t,tPk-.35+i*.14,tPk+.3+i*.14));if(v>0)auto(i%3,lerp(-900,-130+i*236,v),8,.78,0)}
  con(560,0,{sy:C.alza(t,tPk-.1,.4)},function(){linea([0,0,0,-420],BO,28);linea([0,0,0,-420],'#4a5a6a',15);forma(rr(-110,-640,220,230,10),BLU,14);scritta('P',0,-462,'190px Abr','#fffdf6')});
  var pp=E.back(seg(t,t80-.12,t80+.18));if(pp>0)con(560,-352,{k:pp,r:-.03},function(){forma(rr(-150,-46,300,92,5),GI,10);scritta('80 posti',0,24,'70px Abr',INK)})}
 ingresso();erba(t);if(u>0&&t<tTu)pieno(rr(Math.max(1096,lerp(2900,1096,u)),-4,3000,30,3),'#4a4a58'),[0,1,2,3,4,5,6,7,8,9,10,11,12].forEach(function(i){var X=1140+i*110;if(X>lerp(2900,1090,u))pieno(rr(X,8,56,8),CR)});
 if(pk){pieno(rr(-256,-4,972,30,3),'#4a4a58');for(i=0;i<5;i++)pieno(rr(-250+i*236,-4,8,30),CR);for(i=0;i<4;i++){v=E.o(seg(t,tPk-.35+i*.14,tPk+.3+i*.14));if(v>0)auto(i%3,lerp(-900,-130+i*236,v),10,.78,0)}}
 /* il passeggero che sbuca e non trova niente */
 if(t>tPe2-.5&&t<tLi+.45){var c=seg(t,tPe2-.45,tNie+.1),x=lerp(790,1262,E.sine(c)),y=x<1050?Math.max(0,1050-x):0;C.attore(B.uom,x,y+6,470,{passo:c<1?t*10:undefined,r:c<1?0:Math.sin(t*2.4)*.03,mir:Math.sin((t-tNie)*2.6)>0&&c>=1,b1:1.9,b2:c>=1?-.9+Math.sin(t*5)*.2:.5,l:165,mano:function(gg,m1){con(m1[0],m1[1]+30,{},function(){forma(rr(-54,-20,108,80,8),'#7a4a2a',8);pieno(rr(-18,-34,36,14),'#5a3420')})}});if(c>=1)con(1262,-540,{k:E.back(seg(t,tNie+.1,tNie+.4)),r:Math.sin(t*5)*.08},function(){AT.domanda(.62,0,0,0)});uccelli(3,300+(t-tPe2)*60,-560,t,INK)}
 /* gli impiegati con la borsa */
 if(t>tMin-.3&&t<tMai+.5)for(i=0;i<4;i++){var z=t-tMin;C.attore(B.imp[i%3],1420+i*150-z*230,8,330,{passo:t*9+i*1.4,mir:true,b1:1.9,b2:-.5+Math.sin(t*7+i)*.3,l:160,sy:1-E.i(seg(t,tMai-.1,tMai+.35)),mano:function(gg,m1){con(m1[0],m1[1]+26,{},function(){forma(rr(-60,-16,120,84,8),'#5a3a24',8)})}})}
 if(t>tMai-.15&&t<tMai+1.7){coriandoli(tMai-.05,650,-260,60,['#4a7fc0','#dcebfa',CR],{v:760,d:1.6,ap:4});for(i=0;i<7;i++){u=(t-tMai-.15)/.9;if(u>0&&u<1){g.save();g.globalAlpha=(1-u)*.8;pieno(cerchio(120+i*170,-30-u*70,40+u*70),'#f4ecd8');g.restore()}}}
 /* il Comune: operai */
 if(t>tAll-.2&&t<tFa+.6)[[1330,0,tAll+.15],[1700,1,tAll+.3]].forEach(function(q,i){C.attore(B.ope[q[1]],q[0],6,460,{sy:C.alza(t,q[2],.4),mir:i===1,b1:1.9,b2:-.7+Math.sin(t*10+i)*.45,l:170,mano:function(gg,m1,m2){con(m2[0]+4,m2[1]-4,{r:.4+Math.sin(t*10+i)*.3},function(){linea([0,60,0,-150],BO,24);linea([0,60,0,-150],'#8a5a31',13);forma(P('M-42 -150 L42 -150 L34 -236 Q0 -262 -34 -236 Z'),'#7a8494',9)})}})});
 /* il cartello che cambia nome */
 var ou=1-E.i(seg(t,tTu-.42,tTu-.1));if(t>tCh-.6&&ou>0){var f=E.io(seg(t,tDi-.45,tDi+.05)),gi=Math.abs(Math.cos(f*PI));con(250,-545+Math.sin(t*3)*4,{r:Math.sin(t*2.2)*.012,k:C.alza(t,tCh-.35,.35)*ou},function(){cartello(0,0,.98,f<.5?'Quintiliani':'Dino Viola?',{sy:Math.max(.03,gi),bg:f<.5?BLU:GR,z:f<.5?112:104})});if(t>tDi)coriandoli(tDi,250,-560,34,[GI,GR,CR],{v:520,d:1.5});
  [[40,0],[260,1]].forEach(function(q,i){C.attore(B.tif[i],q[0],8,372,{sy:C.alza(t,tNom-.45+i*.14,.4)*ou,mir:i===1,r:Math.sin(t*6+i*2)*.05,b1:-2.0+Math.sin(t*6+i)*.12,b2:-1.14-Math.sin(t*6+i)*.12,l:165,mano:function(gg,m1,m2){var mx=(m1[0]+m2[0])/2,dx=(m2[0]-m1[0])/2;con(mx,m1[1]-6,{r:Math.atan2(m2[1]-m1[1],m2[0]-m1[0])},function(){forma(rr(-dx-60,-24,dx*2+120,48,4),GI,9);pieno(rr(-dx-60,-24,dx*2+120,17),GR)})}})});
  C.attore(B.vio,640,8,580,{sy:C.alza(t,tDi-.1,.45)*ou,mir:true,b1:1.95,b2:t>tPrs-.1?.24+Math.sin(t*4)*.05:.6,l:180,mano:t>tPrs-.1?function(gg,m1,m2){var ks=E.back(seg(t,tPrs-.1,tPrs+.25));con(m2[0]+26,m2[1]-70,{k:ks*1.25,sx:-1},function(){var sc=P('M-72 -92 L72 -92 L72 10 C72 60 30 92 0 108 C-30 92 -72 60 -72 10 Z');forma(sc,'#fffdf6',13);g.save();g.clip(sc);pieno(rr(-80,-100,56,230),'#2f8a4a');pieno(rr(24,-100,56,230),RO);g.restore();scritta('1983',0,10,'58px Abr',INK)})}:null})}
}
/* ---------- quello che succede sotto ---------- */
function xTreno(t){ /* posizione del treno, NaN = nessuno */
 if(t<tSi+.2)return ((t*2300+2900)%5600)-2000;
 if(t<tOtt)return ((t-tSi)*2300)%5600-2600;
 if(t<tLaf+.9)return lerp(-3150,-560,E.sine(seg(t,tOtt+.3,tReb+.1)))+Math.max(0,t-tReb-.1)*2600;
 if(t>tMa-.2&&t<tPe+.6)return lerp(-2300,3700,Math.pow(seg(t,tArr-.55,tFe+.35),1.12));
 if(t>tE2-.3&&t<tAll+.4)return lerp(-2200,3600,seg(t,tSot-.1,tSot+1.15));
 if(t>t23-.6&&t<tAde+.6)return lerp(-2900,-30,E.o(seg(t,t03+.25,tFe2+.05)));
 if(t>=tTu-.3)return lerp(-2600,-30,E.o(seg(t,tTu+.1,tDi2+.7)));
 return NaN}
function sotto(t){var x=xTreno(t),x2=xTreno(t-.04),vel=clamp(Math.abs(x-x2)/.04/2000-.35),buio=t>tQue&&t<tAll+.6,i;
 galleria(t);if(V.x1>-1000)stazione(t,{buio:buio,ore:t<tE2-.4?t*.6:t<tAll?(t-tE2)*26:t*.6,gira:t>tTu?Math.floor((t-tTu)/1.15)+E.io(clamp(((t-tTu)%1.15)/.4))*1:0});
 if(V.x1>-1000){
 /* la talpa che aspetta con la valigia */
 var pd=t>t23-.5&&t>tFe2+.15&&t<tTu;if(!pd){var su=!isNaN(x)&&Math.abs(x+440)<900&&vel>.2;con(-250,794,{},function(){forma(rr(-52,-74,104,74,8),'#c2503a',9);pieno(rr(-20,-92,40,16),'#7a2a22');pieno(rr(-52,-44,104,10),'#7a2a22')});VIAGGIO.talpa(-440+(su?Math.sin(t*40)*4:0),724-58-Math.abs(Math.sin(t*(su?14:2)))*(su?16:5),.98,t,0)}
 /* gente in attesa nel 2003 */
 if(t>t23-.6&&t<tAde+.6){[[-120,0],[40,1],[190,2]].forEach(function(q,i){C.attore(B.att[q[1]],q[0],796,300,{passo:t*7+i,b1:-2.2+Math.sin(t*8+i)*.2,b2:-.9-Math.sin(t*8+i)*.2,l:160})});for(i=0;i<14;i++){var X=-880+i*130;linea([X,352,X+130,352],'rgba(90,60,40,.5)',4);pieno(poli([X+20,352,X+90,352,X+55,408+Math.sin(t*4+i)*6]),[RO,GI,BLU,VE][i%4])}}
 /* fogli che volano quando passa */
 if(vel>.15&&Math.abs(x)<2600)for(i=0;i<9;i++){var u=((t*1.9+i*.23)%1);con(-760+u*1700,700-Math.sin(u*PI)*190+(i%3)*34,{r:t*8+i,sx:Math.cos(t*13+i)},function(){forma(rr(-22,-28,44,56,2),i%2?CR:'#f0e0bc',5,0)})}
 }
 if(!isNaN(x)){var ap=(t>tFe2-.1&&t<tTu)?E.io(seg(t,tFe2+.1,tFe2+.5)):t>tDi2+.75?E.io(seg(t,tDi2+.8,tDi2+1.2)):0;convoglio(x,{vel:vel,f:x/38,ap:ap,talpa:1});if(vel>.3){g.save();g.globalAlpha=.10*vel;pieno(rr(V.x0,620,V.x1-V.x0,340),'#fff');g.restore()}}
 if(buio){g.save();g.globalAlpha=.36*E.sine(seg(t,tE2-.3,tE2+.5))*(1-seg(t,tAll,tAll+.4));pieno(rr(-920,320,1840,710),'#1a1030');g.restore()}
 if(t>tFe2-.1&&t<tAde+.5)coriandoli(tFe2-.05,-30,560,70,[RO,GI,CR,'#3a7ab0'],{v:900,d:1.7,ap:3});
 /* scale, banchine, binari: tutto pronto */
 [['scale',tSca,440,470],['banchine',tBan,-60,742],['binari',tBin,-60,930]].forEach(function(q,i){var k=E.back(seg(t,q[1]-.12,q[1]+.18))*(1-E.i(seg(t,tMa-.25,tMa+.02)));if(k>0)con(q[2],q[3],{k:k,r:i%2?.02:-.025},function(){g.font='92px Abr';var w=g.measureText(q[0]).width+190;forma(rr(-w/2,-62,w,124,6),CR,12);scritta(q[0],-46,31,'92px Abr',INK);forma(cerchio(w/2-66,0,40),'#2f8a4a',7,0);linea([w/2-86,2,w/2-70,20,w/2-46,-18],'#fff',11)})})}
/* carte in primo piano sullo schermo */
function carta(x,y,k,s,f,tx){if(k<=0)return;con(x,y,{k:k,r:Math.sin(TT*2+x)*.015-.015},function(){forma(rr(-172,-150,344,300,6),CR,14);f();scritta(s,0,128,'62px Abr',INK);var a=E.back(seg(TT,tx,tx+.22));if(a>0)con(0,-36,{k:a},function(){linea([-104,-84,104,84],BO,46);linea([104,-84,-104,84],BO,46);linea([-104,-84,104,84],RO,28);linea([104,-84,-104,84],RO,28)})})}
function mappa(t){var a=E.back(seg(t,t90+1.05,t90+1.4))*(1-E.i(seg(t,tLaf-.3,tLaf)));if(a<=0)return;con(540,478,{k:a,r:-.008},function(){forma(rr(-452,-104,904,212,8),CR,14);var u=E.sine(seg(t,tTra-.1,tReb+.45));linea([-370,14,370,14],'#c9bfa8',18);linea([-370,14,lerp(-370,370,u),14],BLU,18);for(var i=0;i<11;i++){var X=-370+i*74,on=u*10>=i-.05;if(i===5)continue;forma(cerchio(X,14,17),on?'#fffdf6':'#e6dcc4',0,0);g.strokeStyle=on?BLU:'#b8ac90';g.lineWidth=7;g.stroke(cerchio(X,14,17))}forma(cerchio(0,14,25+Math.sin(t*8)*3),RO,8,0);scritta('Termini',-372,-34,'50px Abr',INK,'left');scritta('Rebibbia',372,-34,'50px Abr',INK,'right');scritta('Quintiliani',0,84,'46px Abr',RO)})}
function sopra2(t){
 titolo(tSi-.35,function(){C.lettere('SALTATA!',540,478,150,[RO,GI],{max:900,st:.98,t:t,balla:1});var b2=seg(t,tPiu-.2,tPiu+.05);C.strip('una fermata della metro già finita',540,560,58,{r:-.01,bg:CR,a:1-b2});if(b2>0)C.strip('per più di 12 anni',540,562,84,{r:-.01,bg:GI,a:b2})});
 et('la fermata Quintiliani',tQ-.1,tLin-.3,{z:92,y:450});et('metro linea B',tLin-.2,tOtt-.25,{z:124,y:450,bg:BLU,c:CR});et('8 dicembre 1990',tOtt+.05,t90+1.0,{z:118,y:450,bg:RO,c:CR});mappa(t);
 et('il treno arriva…',tArr-.35,tPas-.15,{z:100,y:450});et('passa…',tPas-.1,tNon-.12,{z:136,y:450,bg:GI});et('e non si ferma!',tNon-.05,tPe-.12,{z:120,y:450,bg:RO,c:CR});et('perché?',tPe-.05,tPe2-.02,{z:170,y:470,bg:GI});
 et('sopra non c’è niente',tPe2+.05,tStr-.42,{z:98,y:450});if(t>tStr-.4&&t<tLi+.2){var fo=1-E.i(seg(t,tLi-.25,tLi+.1));carta(235,600,E.back(seg(t,tStr-.35,tStr-.05))*fo,'strade',function(){pieno(poli([-24,-124,24,-124,92,52,-92,52]),'#5a5a66');for(var i=0;i<4;i++)pieno(rr(-3-i*1.6,-112+i*42,6+i*3,22+i*4),CR)},tStr+.5);carta(615,600,E.back(seg(t,tPar-.4,tPar-.1))*fo,'parcheggi',function(){pieno(rr(-84,-128,168,180,12),BLU);scritta('P',0,22,'170px Abr','#fffdf6')},tPar+.3)}
 et('un quartiere di uffici',tQua-.15,tMin-.45,{z:92,y:440});et('i ministeri via dal centro',tMin-.3,tQue-.15,{z:80,y:440,bg:GI});et('mai nato!',tMai-.1,tE2+.1,{z:150,y:460,bg:RO,c:CR});
 S.anni(t,tE2+.45,tAsp+.35,tAll-.05,1990,2002,440,150);
 et('ci pensa il Comune',tCom-.5,tSt2-.45,{z:100,y:440,bg:GI});et('la strada',tSt2-.2,tLam-.3,{z:128,y:440});et('i lampioni',tLam-.15,tFa-.1,{z:128,y:440});et('un parcheggio',tPk-.15,t23-.3,{z:112,y:440});
 et('23 giugno 2003',t23-.1,tFin-.15,{z:122,y:450,bg:RO,c:CR});et('finalmente…',tFin-.05,tFe2-.2,{z:120,y:450});et('si ferma!',tFe2-.1,tAde+.02,{z:150,y:460,bg:GI});
 et('oggi, lì vicino…',tAde+.12,tSta-.25,{z:100,y:440});et('lo stadio in progetto',tSta-.15,tCh-.2,{z:92,y:440,bg:GI});et('e un nome nuovo?',tCh,tDi-.2,{z:104,y:425});et('per ora è una proposta',tDi+.1,tPrs-.12,{z:80,y:420});et('il presidente dello scudetto',tPrs,tTu-.35,{z:70,y:420,bg:GI});
 if(t>tTu)chiedi([['la chiameresti Dino Viola',tTu+.3,72,CR],['o la lasceresti Quintiliani?',tDi2+.5,72,GI]],420,tQ2+.25)}
function prepara(){g=C.K.g;tempo(0);S.terra(5);VIAGGIO.fai({DUR:1,tappe:[{T:0,f:function(){},su:1},{T:.9,f:function(){},su:1}]})(0);var ps=C.persona,i,R=L.rng(21);B.nuv=C.nuvola();B.auto=[AT.auto('#c2503a'),AT.auto('#3a7a9a'),AT.auto('#e0a53a')];
 B.pas=[ps({tipo:'giacca',c1:'#3a4a6a',c2:'#2a2a3a',c3:'#fdf6e6',hair:'corti',cap:'#3a241c',pelle:0,bocca:'o',s:.6}),ps({tipo:'gonna',c1:'#c2503a',c2:'#fdf6e6',hair:'lunghi',cap:'#5a3420',pelle:1,bocca:'o',s:.6}),ps({tipo:'canotta',c1:'#2f8a78',c2:'#24365e',hair:'ricci',cap:'#1c1218',pelle:2,s:.6}),ps({tipo:'giacca',c1:'#8a6a4a',c2:'#4a3a2a',c3:'#fdf6e6',crav:0,hat:'coppola',cap:'#cfc8bc',pelle:0,s:.6,extra:AT.baffi('#cfc8bc')})];
 B.uom=ps({tipo:'giacca',c1:'#c98a3a',c2:'#4a3a44',c3:'#fdf6e6',crav:BLU,hair:'corti',cap:'#3a241c',pelle:0,bocca:'o',s:.7});
 B.imp=[ps({tipo:'giacca',c1:'#4a4a5a',c2:'#3a3a48',c3:'#fdf6e6',crav:RO,hair:'tonsura',cap:'#8a8078',pelle:0,s:.6,extra:AT.occhiali()}),ps({tipo:'gonna',c1:'#5a7a8a',c2:'#fdf6e6',hair:'ricci',cap:'#5a2f1c',pelle:1,s:.6}),ps({tipo:'giacca',c1:'#6a5a44',c2:'#3a3430',c3:'#fdf6e6',crav:GI,hair:'corti',cap:'#2a1a16',pelle:2,s:.6})];
 var casco=function(x){x.fillStyle='#fdf6e6';x.beginPath();x.ellipse(222,104,112,74,0,PI,TAU);x.fill();x.fillStyle='#f3b73b';x.beginPath();x.ellipse(222,102,98,62,0,PI,TAU);x.fill();x.fillRect(112,98,220,16)};B.ope=[ps({tipo:'canotta',c1:'#e07a3a',c2:'#4a5a7a',hair:'corti',cap:'#3a241c',pelle:1,s:.7,extra:casco}),ps({tipo:'canotta',c1:'#e07a3a',c2:'#4a4a54',hair:'corti',cap:'#5a3420',pelle:0,s:.7,extra:casco})];
 B.att=[ps({tipo:'gonna',c1:'#8a5aa0',c2:'#fdf6e6',hair:'velo',cap:'#5a3420',pelle:0,occhi:'gioia',bocca:'ride',s:.6}),ps({tipo:'canotta',c1:'#f3b73b',c2:'#2f6b5a',hair:'frangia',cap:'#3a241c',pelle:1,occhi:'gioia',bocca:'ride',s:.6}),ps({tipo:'giacca',c1:'#3f6fa0',c2:'#3a3a48',c3:'#fdf6e6',crav:0,hair:'ricci',cap:'#1c1218',pelle:2,occhi:'gioia',bocca:'ride',s:.6})];
 B.tif=[ps({tipo:'canotta',c1:GR,c2:'#fdf6e6',hair:'corti',cap:'#3a241c',pelle:0,occhi:'gioia',bocca:'ride',s:.65}),ps({tipo:'gonna',c1:GI,c2:GR,hair:'lunghi',cap:'#5a3420',pelle:1,occhi:'gioia',bocca:'ride',s:.65})];
 B.vio=ps({tipo:'giacca',c1:'#2f3446',c2:'#262a38',c3:'#fdf6e6',crav:GR,hair:'corti',cap:'#c9c4ba',pelle:0,s:.8,extra:AT.occhiali('#3a2a2a')});
 B.pal=[['#e8c98a','#a8482f',230,360],['#d98a5a','#8a3a26',210,450],['#f0e0bc','#b8573a',240,310]].map(function(q){return C.palazzo({w:q[2],h:q[3],c:q[0],tetto:q[1],n:3,piani:4,piatto:1})});
 B.rep=[];var N=['moneta','anfora','osso','chiave','vaso','ammonite'];for(i=0;i<70;i++){var x=-3900+R()*6600,y=R()<.35?110+R()*150:1130+R()*1100;if(y<330&&x>330&&x<1150||y<330&&x>-960&&y>250)continue;B.rep.push([x,y,N[i%6],.8+R()*.5,(R()-.5)*1.5])}}
function scena(t){TT=t;tempo(t);g=C.K.g;g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);
 S.vista(CAM,t,function(){if(V.y0<60)cielo(t);terra(t);sotto(t);sopra(t)});g=C.K.g;sopra2(t);S.anello(t,DUR)}
C.avvia(DUR,function(){prepara();S.scatto(scena)},scena,{segui:tLaf-.05,max:21});
})();
