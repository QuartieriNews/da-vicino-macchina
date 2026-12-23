(function(){
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,I=INK,F=FIG,N=L.noise1,TAU=Math.PI*2,PI=Math.PI,g,B={},DUR=42.7,CA=I.CA,IN=I.IN,GR=I.GR,RS=I.RS;
function W(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0]===w&&n--===0)return PAROLE[i][1];throw new Error('W '+w)}
var tVi=W('Via'),tVc=W('vicino'),tAd=W('Adriano'),tCm=W('cammina'),tCo=W('come'),tMt=W('matto.'),tMa=W('Ma'),tNo=W('non'),tEs=W('esiste:'),tMP=W('Mattia'),tPc=W('Pascal,'),tTu=W('tutti'),tMo=W('morto,'),tRo=W('Roma'),tNm=W('nome'),tFa=W('falso.'),tCs=W('Così,'),tGu=W('guarda'),tOm=W('ombra.'),tPa=W('pare'),tMr=W('morto.'),tPs=W('Passa'),tCa=W('carro,'),tLa=W('lascia'),tSo=W('sopra'),tPi=W('Poi'),tCg=W('cagnolino.'),tIn=W('incita:'),tAl=W('alza'),tZa=W('zampa!'),tMc=W('Ma',1),tSc=W('scappa.'),tCh=W('Chi'),tLu=W('lui',1),tLe=W('lei?'),tQ=W('Questa'),tLb=W('libro:'),tLg=W('Luigi'),tE=W('E',1),tA2=W('a',2);
var P2=7.62,P2b=11.42,P2c=13.12,P3=15.62,P3b=22.80,P4=24.62,P4b=27.08,P4c=28.18,P5=29.36,P6=32.10,P7=37.08;
function inv(f){var a=I.c,b=I.carta;I.c=CA;I.carta='#211e2c';f();I.c=a;I.carta=b}
function col(c,f){var a=I.c;I.c=c;f();I.c=a}
function a_(x,y,f,r,z){g.save();g.translate(x,y);if(r)g.rotate(r);if(z)g.scale(z,z);f();g.restore()}
/* titolo da tipografia: battuto a piombo, con filetto disegnato sotto */
function tit(t,x,a,b,o){o=o||{};var u=seg(t,a-.04,a+.10),v=1-seg(t,b-.10,b);if(u<=0||v<=0)return;var y=o.y||458,z=o.z||104,c=o.c||I.c;g.save();g.globalAlpha=v;g.translate(540,y);var q=lerp(1.28,1,E.o(u));g.scale(q,q);g.globalAlpha*=u;g.font='900 '+(o.it?'italic ':'')+z+'px Bod';g.textAlign='center';g.fillStyle=c;var m=g.measureText(x).width;if(m>980)g.scale(980/m,1);g.fillText(x,0,0);g.restore();if(o.fil!==0){var k=E.o(seg(t,a+.05,a+.4)),yy=y+38;g.save();g.globalAlpha=v;[[-1],[1]].forEach(function(s){I.linea([[540+s[0]*22,yy],[540+s[0]*100,yy+1],[540+s[0]*200,yy]],{w:6,c:c,k:k,s:4+s[0],ta:.3})});if(k>0){g.fillStyle=o.ro||RS;g.beginPath();g.moveTo(540,yy-11*k);g.lineTo(540+11*k,yy);g.lineTo(540,yy+11*k);g.lineTo(540-11*k,yy);g.fill()}g.restore()}}
/* lenti chiare: gli occhi dell'ombra */
function lente(x,y,r,sx,sy,bl){g.save();g.translate(x,y);g.scale(1,bl||1);g.fillStyle=CA;g.fill(I.path(I.mac(0,0,r,3,0,{am:.12,n:40})));g.fillStyle=IN;g.beginPath();g.arc((sx||0)*r*.42,(sy||0)*r*.42,r*.42,0,TAU);g.fill();g.restore()}
/* ombra a terra della figura o: M=[sx,sy,skew]; occhi */
function terra(x,y,o,M,c){g.save();g.translate(x,y);g.transform(M[0],0,M[2]||0,-M[1],0,0);F.ombra(o,c);g.restore()}
function occhiO(sx,sy,r,bl,P){P=P||F.oc;var a=P[0],b=P[1],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,k=r*1.12,dx=b[0]-a[0]<0?-1:1;[-1,1].forEach(function(m){lente(mx+m*k*dx,my,r,sx,sy,bl)})}
/* ---------- fondali incisi ---------- */
function nubi(x,y){var a=Math.sin(x/170+y/90)+Math.sin(x/97-y/61+2)+1.3*Math.sin(x/320+1.2);return a>1.1?0:a>.7?(1.1-a):.4}
function cielo(y0,y1,o){o=o||{};return I.sprite(1080,1200,function(){I.incisione(null,[0,y0,1080,y1-y0],{a:.012,d:15,w:o.w||8,s:o.s||3,c:o.c||'#8f8794',am:2.2,gap:.12,t:o.t||function(x,y){return nubi(x,y)*clamp((y-y0)/220)*1.25}})})}
function palazzo(x,b,w,h,s,o){o=o||{};var R=L.rng(s*13),t=b-h,n=o.n||Math.round(w/100),pi=o.p||Math.round(h/150),i,j,d=11;I.forma('M'+x+' '+b+' L'+x+' '+t+' L'+(x+w)+' '+t+' L'+(x+w)+' '+b+' Z',{l:4,s:s,d:d,w:6,a:1.5,t:function(X,Y){return .18+.5*clamp((X-x-w*.72)/(w*.28))+.14*(s%3)},gap:.22});
 I.forma('M'+(x-14)+' '+t+' L'+(x-20)+' '+(t-24)+' L'+(x+w+20)+' '+(t-24)+' L'+(x+w+14)+' '+t+' Z',{l:4,s:s+1,t:.5,d:9,w:5,a:.02});if(o.tetto!==0)I.forma('M'+(x-16)+' '+(t-24)+' L'+(x+30)+' '+(t-78)+' L'+(x+w-30)+' '+(t-78)+' L'+(x+w+16)+' '+(t-24)+' Z',{l:4,s:s+2,t:.7,d:12,w:7,a:1.45});
 for(j=0;j<pi;j++)for(i=0;i<n;i++){var X=x+w*(i+.5)/n,Y=t+44+j*(h-60)/pi,hw=20,hh=(h-60)/pi*.56;if(j===pi-1){I.forma('M'+(X-26)+' '+b+' L'+(X-26)+' '+(Y+10)+' Q'+X+' '+(Y-22)+' '+(X+26)+' '+(Y+10)+' L'+(X+26)+' '+b+' Z',{l:3.4,s:s+i+j*7,t:.95,d:8,w:6.6,a:.1})}else{I.forma('M'+(X-hw)+' '+Y+' L'+(X+hw)+' '+Y+' L'+(X+hw)+' '+(Y+hh)+' L'+(X-hw)+' '+(Y+hh)+' Z',{l:3.4,s:s+i+j*7,t:R()<.2?.1:.95,d:8,w:6.6,a:-.8});[-1,1].forEach(function(m){I.forma('M'+(X+m*hw)+' '+Y+' L'+(X+m*(hw+17))+' '+(Y+2)+' L'+(X+m*(hw+17))+' '+(Y+hh+2)+' L'+(X+m*hw)+' '+(Y+hh)+' Z',{l:3,s:s+i+j*5,t:.6,d:9,w:4,a:.05,gap:0})});I.seg(X-hw-20,Y+hh+9,X+hw+20,Y+hh+9,{w:6,s:i})}}}
function albero(x,b,h,s,o){o=o||{};I.tubo([[x,b],[x+4,b-h*.3],[x-2,b-h*.5]],[h*.06,h*.045,h*.03],{t:.8,d:9,l:4,s:s});var P=o.pioppo?[[0,-1],[.10,-.84],[.13,-.6],[.12,-.36],[.03,-.2],[-.08,-.24],[-.14,-.46],[-.12,-.74]]:[[0,-1],[.2,-.95],[.34,-.78],[.4,-.58],[.27,-.42],[.1,-.36],[-.1,-.34],[-.28,-.42],[-.4,-.6],[-.33,-.82],[-.16,-.96]];var A=I.cu(P.map(function(q){return[x+q[0]*h,b+q[1]*h]}),true,14),o2=[];A.forEach(function(p,i){var z=Math.abs(Math.sin(i*1.05))*h*.035;var dx=p[0]-x,dy=p[1]-(b-h*.65),D=Math.hypot(dx,dy)||1;o2.push([p[0]+dx/D*z,p[1]+dy/D*z])});o2[o2.length-1]=o2[0].slice();o2.ch=true;I.forma(o2,{l:4,s:s,d:10,w:7.4,a:.9,t:function(X,Y){return .30+.62*(X-x)/(h*(o.pioppo?.14:.4))+.35*Math.sin(X/21+Y/17)},t2:function(X,Y){return .75*(X-x)/(h*(o.pioppo?.14:.4))-.1},cu:.1})}
/* Ponte Milvio con la torretta */
function ponte(x,b,k,o){o=o||{};g.save();g.translate(x,b);g.scale(k,k);var y=-300;
 I.forma('M-40 20 L-40 -300 C340 -346 860 -346 1240 -300 L1240 20 L1160 20 L1160 -80 A100 100 0 0 0 960 -80 L960 20 L880 20 L880 -96 A112 112 0 0 0 656 -96 L656 20 L544 20 L544 -96 A112 112 0 0 0 320 -96 L320 20 L240 20 L240 -80 A100 100 0 0 0 40 -80 L40 20 Z',{l:5,s:5,d:13,w:8,a:.03,t:function(X,Y){return .22+.34*((Y+300)/300)+.2*Math.sin(X/40)*Math.sin(Y/19)},gap:.26,t2:function(X,Y){return .9*(Y+150)/200},a2:1.3});
 [[140,-80,100],[432,-96,112],[768,-96,112],[1060,-80,100]].forEach(function(q,i){for(var j=0;j<11;j++){var a=PI+j*PI/10;I.seg(q[0]+Math.cos(a)*q[2],q[1]+Math.sin(a)*q[2],q[0]+Math.cos(a)*(q[2]+26),q[1]+Math.sin(a)*(q[2]+26),{w:4,s:j+i})}I.L('M'+(q[0]-q[2]-26)+' '+q[1]+' A'+(q[2]+26)+' '+(q[2]+26)+' 0 0 1 '+(q[0]+q[2]+26)+' '+q[1],{w:4.4,s:i+8})});
 [[286,-190],[600,-206],[914,-190]].forEach(function(q,i){I.forma('M'+(q[0]-20)+' '+(q[1]+64)+' L'+(q[0]-20)+' '+(q[1]-14)+' A20 20 0 0 1 '+(q[0]+20)+' '+(q[1]-14)+' L'+(q[0]+20)+' '+(q[1]+64)+' Z',{l:4,t:.95,d:8,w:6.5,s:i})});
 I.linea(I.cu([[-60,-316],[300,-358],[600,-366],[900,-358],[1260,-316]],false),{w:9,s:3,ta:.02});
 if(o.torre!==0){I.forma('M-150 20 L-150 -560 L70 -560 L70 20 Z',{l:5.5,s:9,d:13,w:8,a:.03,t:function(X,Y){return .2+.75*clamp((X+10)/90)+.12*Math.sin(Y/13)},gap:.24,t2:function(X){return .8*clamp((X+10)/90)},a2:1.4});I.forma('M-168 -556 L-168 -602 L88 -602 L88 -556 Z',{l:5,t:.4,d:9,w:5,s:10,a:.02});for(var i=0;i<6;i++)I.forma('M'+(-166+i*45)+' -602 L'+(-166+i*45)+' -632 L'+(-140+i*45)+' -632 L'+(-140+i*45)+' -602 Z',{l:4,t:.5,d:8,s:i});I.forma('M-86 20 L-86 -240 A46 46 0 0 1 6 -240 L6 20 Z',{l:5,t:1,d:8,w:7.6,s:11,a:.3});[[-110,-430],[-40,-430],[30,-430]].forEach(function(q){I.forma('M'+(q[0]-13)+' '+(q[1]+44)+' L'+(q[0]-13)+' '+q[1]+' A13 13 0 0 1 '+(q[0]+13)+' '+q[1]+' L'+(q[0]+13)+' '+(q[1]+44)+' Z',{l:3.6,t:1,d:7,w:6.4})});I.seg(-156,-330,76,-330,{w:6,s:4})}g.restore()}
function fiume(x0,x1,y0,y1,s){var R=L.rng(s);for(var y=y0;y<y1;y+=15+(y-y0)*.03)for(var x=x0+R()*90;x<x1;x+=90+R()*190){var l=40+R()*130;I.linea([[x,y],[x+l*.3,y-4],[x+l*.6,y+4],[x+l,y]],{w:3+R()*3.4,s:x,ta:.35})}}
/* selciato: file di sampietrini; si ripete ogni 1440 px */
function selciato(h,s,o){o=o||{};return I.sprite(1440,h,function(){var R=L.rng(s),y=4,j=0,z=o.z||26;I.c=o.c||'#7a7284';while(y<h){var n=Math.round(1440/(z*2.1)),w=1440/n;for(var i=0;i<n;i++){var x=(i+(j%2)*.5)*w;if(R()<.80){var q=[[x+3,y+z*.42],[x+w*.2,y+2],[x+w*.8,y+R()*3],[x+w-4,y+z*.46]];[0,-1440].forEach(function(k){if(k===0||x+w>1440)I.linea(I.cu(q.map(function(p){return[p[0]+k,p[1]]}),false,6),{w:3+z*.05,s:i+j*31,ta:.25})})}if(R()<.16)I.incisione(null,[x+6,y+4,w-12,z*.5],{a:.5,d:7,w:4,t:.6,s:i+j,am:.6})}y+=z*.62;z*=o.cre||1.075;j++}I.c=IN})}
function terreno(sp,cx,y){var x=-(((cx%1440)+1440)%1440);g.drawImage(sp,x,y);g.drawImage(sp,x+1440,y)}
/* ---------- 1 · via Flaminia ---------- */
var HM={capelli:'lunghi',cappello:'feltro',occhiali:1};
function meis(o){o.testa=Object.assign({},HM,o.testa);return o}
var X1=[[0,200],[1.35,420,'sine'],[tVc-.15,1180,'io'],[3.1,1960,'io'],[tAd,2350,'sine'],[tCm-.02,2620,'sine'],[5.75,3180,'io'],[6.35,2380,'io'],[6.95,3120,'io'],[P2+.4,2500,'io']];
function s1(t){var cx=key(X1,t),v=(key(X1,t+.04)-key(X1,t-.04))/.08,q=E.io(seg(t,tVi-.38,tVi+.12)),suolo=lerp(1665,1085,q),Z=lerp(1.12,1,q),pp=t>tAd-.10&&t<tCm-.06,mir=v<-120&&t>tCm;
 if(pp)return s1b(t);
 var ro=t>tCo?Math.sin(t*9)*.022:0;g.save();g.translate(540,960);g.rotate(ro);g.scale(1+Math.abs(ro)*2,1+Math.abs(ro)*2);g.translate(-540,-960);
 g.drawImage(B.cielo,0,suolo-1085);g.save();g.translate(540,suolo);g.scale(Z,Z);g.drawImage(B.via,-540-cx*.8,-1000);g.restore();
 g.fillStyle=CA;g.fillRect(-40,suolo,1160,1000);terreno(B.sel,cx,suolo+8);I.seg(-40,suolo+2,1120,suolo+1,{w:8,s:3,ta:0});
 // l'uomo e la sua ombra che lo insegue
 if(q>.01){g.globalAlpha=q;velo();g.globalAlpha=1}var f=.9+t*(t>tCm?17:12),h=lerp(372,488,q),x=lerp(700,540,q),y=lerp(1665,1086,q),mo=meis({h:h,f:f,t:t,fl:t>tCm?1:.75,lean:t>tCm?.24:.16,mir:mir,b1:[Math.sin(f+PI)*.9+.25,-1.0],b2:[Math.sin(f)*.9+.2,-1.0],testa:{vento:t>tCm?1:.75,bocca:t>tCo?'o':undefined}});
 var su=lerp(2.30,-.95,E.io(seg(t,tVi-.38,tVi+.1))),om=Object.assign({},mo,{fl:.5,lean:.30,b1:[1.95+Math.sin(t*6)*.12,.1],b2:[2.3+Math.sin(t*6+1)*.12,.2],m1:'aperta',m2:'aperta'});
 if(su>0){g.save();g.translate(x-10,y);g.transform(2.0,0,.50,su,0,0);F.ombra(om);g.restore();if(su>.5){var OC=F.oc;g.save();g.setTransform(1,0,0,1,0,0);occhiO(.8,.7,23,((t+.4)%1.9)>1.8?.1:1,OC);g.restore()}}
 else{var M=[1,-su,(mir?-1:1)*.55];terra(x,y+4,mo,M);if(su<-.6){g.save();g.setTransform(1,0,0,1,0,0);occhiO(mir?-.7:.7,-.6,19,((t+.4)%2.1)>2?.1:1);g.restore()}}
 // scia di gambe quando corre come un matto
 if(t>tCm)[.10,.055].forEach(function(z,i){col(i?'#8a8293':'#b5adb4',function(){g.save();g.translate(x-(mir?-1:1)*(i?26:54),y);F.uomo(Object.assign({},mo,{f:f-z*17*1.6,s:60+i,testa:HM}));g.restore()})});
 a_(x,y,function(){F.uomo(mo)});
 if(t>tCo-.05){var k=seg(t,tCo-.05,tMt+.1),P=[];for(var i=0;i<90;i++){var a=i*.30+t*7,r=10+i*.9;P.push([x+(mir?-10:10)+Math.cos(a)*r*1.35,y-h-52+Math.sin(a)*r*.34])}I.linea(P,{w:7,k:k,s:5,c:RS})}
 for(i=0;i<5;i++){var z=((t*3.1+i*.37)%1);if(t>tCm)I.linea([[x-(mir?-1:1)*(80+z*150),y-14-i*9],[x-(mir?-1:1)*(150+z*230),y-20-i*20]],{w:6*(1-z)+1.5,s:i})}
 g.restore();
 // titolo
 var q2=E.i(seg(t,tVi-.38,tVi-.04));if(q2<1){g.save();g.translate(0,-760*q2);g.textAlign='center';g.fillStyle=RS;g.font='italic 900 74px Bod';g.fillText('Quartiere Cassia',540,428);g.fillStyle=IN;g.font='900 88px Bod';g.fillText('Scappare dalla propria',540,532,980);g.font='900 190px Bod';g.fillText('OMBRA?',540,706,900);cola(t);g.restore()}
 tit(t,'via Flaminia',tVi,tVc-.1,{z:122});tit(t,'a due passi da Ponte Milvio',tVc,tAd-.12,{z:78,it:1});tit(t,'come un matto!',tCo,P2+.05,{z:118,c:RS,ro:IN})}
function cola(t){[[262,0,60],[410,.7,96],[560,.3,44],[668,.5,120],[770,.2,70]].forEach(function(q,i){var l=q[2]*(.55+.45*Math.sin(t*1.4+q[1]*6)*.3+.3*seg(t,0,1.5)),x=q[0],y=694;g.fillStyle=IN;g.beginPath();g.moveTo(x-9,y-14);g.bezierCurveTo(x-5,y+l*.4,x-5,y+l*.7,x-9,y+l);g.arc(x,y+l,9.5,PI,0,true);g.bezierCurveTo(x+5,y+l*.7,x+5,y+l*.4,x+9,y-14);g.fill()})}
// primo piano di Adriano Meis che cammina
function s1b(t){var b=Math.abs(Math.sin(t*9))*16,k=E.o(seg(t,tAd-.1,tAd+.1));g.drawImage(B.cielo,0,0);g.save();g.globalAlpha=.9;g.translate(-1500-(t-tAd)*260,-700);g.scale(1.5,1.5);g.drawImage(B.via,0,0);g.restore();for(var i=0;i<9;i++){var y=640+i*118,z=(t*2.6+i*.31)%1;I.linea([[1100-z*1500,y],[1380-z*1500,y+4]],{w:7,s:i,ta:.4})}
 velo();a_(lerp(300,500,k),3130+b,function(){F.uomo(meis({h:2480,px:8.5,dd:17,f:t*12,t:t,fl:.8,lean:.10,b1:[Math.sin(t*12)*.6,-.7],b2:[-Math.sin(t*12)*.6,-.6],testa:{vento:.9}}))});
 tit(t,'Adriano Meis',tAd,tCm-.08,{z:122})}
/* ---------- 2 · non esiste ---------- */
function s2(t){var via=seg(t,tNo-.05,tEs+.28),kv=1-via,mp=t>tMP-.12,R=L.rng(2),i;
 // aureola di righe incise dietro al ritratto
 g.drawImage(B.raggi,0,0);
 velo();var u=E.back(seg(t,tMP-.12,tMP+.22)),sh=mp?0:Math.sin(t*3)*4,te;
 if(!mp)te={capelli:'lunghi',cappello:'feltro',occhiali:1,kv:kv,capTieni:0,vento:.05,xc:sh*via,yc:-26*via+Math.sin(t*4)*6*via,rc:-.07+via*.10*Math.sin(t*2.4),yo:Math.sin(t*4+1)*7*via};
 else{var h=seg(t,tMP-.12,tMP+.5),kk=E.o(seg(t,tMP-.08,tPc+.05));te={capelli:'arruffati',barba:1,kb:clamp(kk*1.4-.3),kv:Math.max(.05,kk),occhio:'sbarrato',sx:Math.sin(t*2.2)*.8,bocca:'ride',sotto:1,cappello:h<1?'feltro':0,xc:h*210,yc:-h*380+h*h*120,rc:h*2.6}}
 a_(440,3160,function(){F.uomo({h:2500,px:9,dd:18,t:t,testa:te,capo:mp?-.04+Math.sin(t*5)*.02:0,crav:undefined})});
 if(mp&&t<tMP+.6){var o=seg(t,tMP-.12,tMP+.5);a_(640+o*80,900+o*o*900,function(){I.linea(I.mac(-50,0,48,2,0,{am:.06}),{w:9});I.linea(I.mac(60,0,48,2,0,{am:.06}),{w:9});I.seg(-6,-6,16,-6,{w:8})},o*2)}
 if(via>.6&&!mp)[[640,870],[610,1000]].forEach(function(q,i){var z=Math.sin(t*6+i*2);I.linea(I.cu([[q[0]+80,q[1]-30],[q[0]+130+z*8,q[1]-60],[q[0]+170,q[1]-30],[q[0]+214+z*8,q[1]-62]],false),{w:6,s:i,k:seg(t,tEs+.1,tEs+.3)})});
 tit(t,'ma non esiste…',tMa,tMP-.16,{z:112});tit(t,'è Mattia Pascal!',tMP-.08,P2b,{z:112,c:RS,ro:IN})}
/* la tomba, a rovescio: segno chiaro su nero */
function s2b(t){g.drawImage(B.notte,0,0);inv(function(){var k=E.o(seg(t,P2b+.05,P2b+.5));
  var pk=E.back(seg(t,tMo-.25,tMo+.05));if(pk>0)a_(1130-pk*230,1520,function(){F.uomo({h:850,px:6,dd:12,t:t,mir:1,tipo:'giacca',tono:.35,lean:.10,capo:.12+Math.sin(t*5)*.03,testa:{capelli:'arruffati',barba:1,occhio:'sbarrato',sx:.8,bocca:'o'},b1:[1.35,-.5],m1:'indica',b2:[.1,-.3]})});
  I.forma('M250 1500 L250 850 C250 580 750 580 750 850 L750 1500 Z',{l:10,s:3,k:1,d:16,w:9,a:1.45,t:function(x,y){return .10+.75*clamp((x-600)/150)+.3*clamp((y-1200)/300)}});I.L('M292 1500 L292 860 C292 632 708 632 708 860 L708 1500',{w:5,s:5});
  I.L('M500 668 L500 780 M462 704 L538 704',{w:11,s:6});g.fillStyle=CA;g.textAlign='center';g.font='900 104px Bod';g.fillText('MATTIA',500,900,390);g.fillText('PASCAL',500,1010,390);
  I.L('M230 1500 L770 1500 L800 1560 L200 1560 Z',{w:8,s:8});for(var i=0;i<26;i++){var x=40+i*42,y=1560+Math.sin(i*3)*20;I.linea([[x,y],[x+10*Math.sin(t*3+i),y-40-(i%3)*14]],{w:6,s:i,ta:.5})}});
 tit(t,'per tutti è morto',tTu-.02,P2c+.05,{z:108,c:CA})}
/* la firma falsa: scrive un nome, l'ombra ne dice un altro */
function s2c(t){g.drawImage(B.roma,0,1240);var k=seg(t,tRo-.25,tNm+.05),w=860,x0=110,y=850,xx=x0+w*k;g.font='224px Pin';g.textAlign='left';g.fillStyle=IN;
 var o=E.o(seg(t,tFa-.28,tFa+.18));if(o>0){g.save();g.translate(540,y+10);g.transform(1,0,-.42*o,.78*o,0,0);g.fillStyle=IN;g.font='900 150px Bod';g.textAlign='center';g.globalAlpha=.94;g.fillText('Mattia Pascal',30,150,900);g.restore()}
 g.save();g.beginPath();g.rect(0,500,xx+14,470);g.clip();g.font='224px Pin';g.textAlign='center';g.fillStyle=IN;g.fillText('Adriano Meis',540,y,w);g.restore();
 I.L('M130 884 C400 874 700 890 950 880',{w:5,s:4,c:'#8f8794'});
 if(k<1||t<tFa){var yy=y-50+Math.sin(t*31)*46*(k<1?1:0)-(k<1?0:50*seg(t,tNm+.05,tNm+.3));a_(xx+6+(k<1?0:60*seg(t,tNm+.05,tNm+.3)),yy,function(){g.scale(.66,.66);penna(0,0,.98)})}
 tit(t,'e vive con un nome falso',P2c+.12,P3+.02,{z:80})}
function penna(x,y,r){g.save();g.translate(x,y);g.rotate(r);I.forma('M0 0 L-15 -46 L-13 -96 L13 -96 L15 -46 Z',{l:5,t:.35,d:8,a:1.4});I.L('M0 -4 L0 -56',{w:4});I.forma('M-15 -94 L-21 -340 C-20 -470 -10 -540 0 -600 C10 -540 20 -470 21 -340 L15 -94 Z',{f:RS,l:6,s:3});I.L('M8 -120 L10 -430',{w:5,c:CA});g.restore()}
/* ---------- 3 · guarda la sua ombra ---------- */
function s3(t){if(t>=P3b)return s3b(t);var an=E.o(seg(t,tPa-.1,tPa+.35)),x=540,y=1062,h=440,gu=seg(t,tGu-.2,tGu+.1),lu=E.o(seg(t,tCs+.05,tGu+.25)),M=[2.0,.30+1.14*lu,Math.sin(t*1.7)*.05],car=key([[tPs-.55,-420],[tCa,420,'sine'],[P3b+.1,1150,'sine']],t),pa=meis({h:h,t:t,f:t<tGu-.15?t*10:undefined,am:.6,capo:.42*gu,b1:t<tGu-.15?[Math.sin(t*10)*.5,-.3]:[.18,-.3],testa:{bocca:an>0?'o':undefined}});
 g.drawImage(B.prosp,0,0);velo(t>tPa-.2?40:0);g.save();g.beginPath();g.rect(0,y-10,1080,900);g.clip();terra(x,y,pa,M);g.restore();var OC=F.oc;
 if(an>0){I.incisione(null,[0,1062,1080,858],{a:.9,d:17,w:9,k:an,t:function(X,Y){return .55*clamp(Math.abs(X-540)/420)},s:7,c:'#4a4458'});g.save();g.translate(x,y);g.transform(M[0],0,M[2],-M[1],0,0);F.scheletro(h*.90,CA,an);g.restore()}
 if(an<.4)occhiO(Math.sin(t*2)*.3,-.75,26,Math.max(.03,(lu<.8?.02:1)*(((t+.2)%2.3)>2.2?.1:1)*(1-an*2.4)),OC);
 a_(x,y+2,function(){F.uomo(pa)});
 if(car>-400)carro(car,1650,t,395);
 tit(t,'guarda la sua ombra',tGu-.12,tPa-.7,{z:100});tit(t,'l’ombra di un morto?',tPa+.05,tPs-.12,{z:98,y:524,c:RS,ro:IN});tit(t,'passa un carro…',tPs,P3b-.02,{z:112,y:524})}
function carro(x,y,t,h){var U=h/520,sp=x/150;a_(x,y,function(){g.scale(U,U);
  I.tubo([[-250,-250],[-420,-214],[-560,-206]],[16,18,18],{t:.6,d:9,l:5});F.cavallo({h:520,f:t*11});
  I.tubo([[180,-290],[-120,-250],[-560,-214]],[16,18,18],{t:.6,d:9,l:5,s:4});
  [[-930,-300],[-800,-300],[-670,-300],[-866,-404],[-736,-404]].forEach(function(q,i){I.forma('M'+(q[0]-58)+' '+q[1]+' C'+(q[0]-84)+' '+(q[1]-90)+' '+(q[0]-30)+' '+(q[1]-118)+' '+q[0]+' '+(q[1]-112)+' C'+(q[0]+40)+' '+(q[1]-122)+' '+(q[0]+84)+' '+(q[1]-80)+' '+(q[0]+58)+' '+q[1]+' Z',{l:6,t:function(X,Y){return .15+.7*(X-q[0]+20)/90},d:12,a:.9+i*.3,s:20+i})});
  I.forma('M-1020 -300 L-560 -300 L-560 -206 L-1010 -206 Z',{l:7,t:.6,d:12,a:.03,s:30});I.seg(-1020,-254,-560,-254,{w:6,s:2});
  F.ruota(-800,-128,128,sp)})}
/* da vicino: la ruota sull'ombra */
function s3b(t){var x=key([[P3b,-420],[tSo-.15,250,'sine'],[tSo+.3,640,'sine'],[P4+.2,1700,'sine']],t),r=430,y=1560,pre=clamp(1-Math.abs(x-640)/360),i;g.drawImage(B.sterrato,0,0);
 // l'ombra distesa sul selciato, con cappello e profilo
 g.save();g.translate(720+30*pre,1590);g.scale(1+.10*pre,.66-.20*pre);g.rotate(PI/2+.05);g.translate(-20,1010*2.05);F.ombra(meis({h:1060*2.05,px:20,t:t,testa:{vento:.4}}));g.restore();var OC=F.oc;g.fillStyle=IN;g.fill(I.path(I.mac(300,1600,150,6,t*2,{sx:2.6,sy:.62-.15*pre})));
 var bl=pre>.55?.14:1,ex=clamp((x-640)/500,-1,1),pm=[(OC[0][0]+OC[1][0])/2-40,(OC[0][1]+OC[1][1])/2];[-1,1].forEach(function(m){lente(pm[0]+m*66,pm[1],58+(t<tSo?6:0),ex,-.6,bl)});
 // la striscia d'inchiostro lasciata dalla ruota
 if(x>640){g.save();g.beginPath();g.rect(640,1500,x-640,260);g.clip();for(i=0;i<16;i++){var X=700+i*96;g.fillStyle=IN;g.beginPath();g.ellipse(X,1668,40-i*1.4,13,-.12,0,TAU);g.fill();g.beginPath();g.ellipse(X+46,1690,26-i,9,.1,0,TAU);g.fill()}g.restore()}
 F.ruota(x,y+100-r,r,x/r,{});I.tubo([[x-900,y-330],[x-300,y-332],[x+60,y-330]],[60,60,50],{t:.7,d:14,l:8,s:4});
 // gambe del cavallo davanti e fondo del carro sopra
 I.forma('M'+(x-1300)+' '+(y-690)+' L'+(x+330)+' '+(y-690)+' L'+(x+330)+' '+(y-560)+' L'+(x-1300)+' '+(y-560)+' Z',{l:9,t:.6,d:15,w:10,a:.03,s:33});I.seg(x-1300,y-625,x+330,y-625,{w:7,s:3,ta:0});
 if(pre>.2)I.schizzi(640+(x-640)*.4,1640,190+pre*180,Math.floor(t*12),26,{c:IN,z:24,a0:-PI,da:PI,lung:1.2});
 var ah=E.back(seg(t,tSo+.02,tSo+.2))*(1-seg(t,P4-.2,P4-.06));if(ah>0)a_(850,760,function(){g.font='italic 900 190px Bod';g.textAlign='center';g.lineJoin='round';g.strokeStyle=CA;g.lineWidth=34;g.strokeText('ahi!',0,0);g.fillStyle=RS;g.fillText('ahi!',0,0)},-.10,ah);
 tit(t,'…sopra l’ombra!',tLa-.02,P4+.02,{z:112})}
/* ---------- 4 · il cagnolino ---------- */
function sfV(cx){g.drawImage(B.cielo,0,0);g.drawImage(B.via,-cx,85);g.fillStyle=CA;g.fillRect(0,1085,1080,900);terreno(B.sel,cx,1093);I.seg(-20,1087,1100,1086,{w:8,s:3,ta:0})}
function s4(t){if(t>=P4b&&t<P4c)return s4b(t);var fu=t>=P4c-.01,cx=2060,x=350,h=478,M=[1.45,1.08,-.20],i;sfV(cx);velo();
 var gi=t>tIn-.45&&!fu,pa=meis({h:h,t:t,b1:fu?[2.5+Math.sin(t*16)*.1,.2]:gi?[1.02+Math.sin(t*15)*.10,-.15]:[.12,-.25],b2:fu?[2.2-Math.sin(t*16)*.1,.2]:[-.06,-.18],m1:fu?'aperta':gi?'indica':undefined,m2:fu?'aperta':undefined,lean:gi?.10:fu?-.06:0,capo:gi?.24:0,testa:{bocca:gi?'ride':fu?'o':undefined}});terra(x,1088,pa,M);var dx=key([[P4,1300],[tCg+.05,800,'sine'],[P4c,800],[tSc+.45,1560,'i']],t),co=fu||t<tCg;
 occhiO(fu?.8:.75,fu?-.3:-.6,24,fu?.45:1);a_(x,1088,function(){F.uomo(pa)});
 if(fu)for(i=0;i<9;i++){var X=760+i*46;if(dx>X+20){g.fillStyle=IN;var Y=1118+(i%2)*22;[[0,0,9,7],[-9,-11,4,4],[0,-14,4,4],[9,-11,4,4]].forEach(function(q){g.beginPath();g.ellipse(X+q[0],Y+q[1]*.7,q[2],q[3]*.8,0,0,TAU);g.fill()})}}
 a_(dx,1090,function(){F.cane({h:215,t:t,mir:!fu,corsa:co,scod:1,capo:t>tIn-.3&&!fu?-.22:0,lingua:!co})});
 if(fu)for(i=0;i<5;i++){var z=(t*4+i*.21)%1;I.linea([[dx-190-z*160,960+i*26],[dx-280-z*220,964+i*26]],{w:6,s:i,ta:.4})}
 tit(t,'un cagnolino!',tPi+.1,tIn-.35,{z:116});tit(t,'lui lo incita:',tIn-.30,P4b-.02,{z:112,it:1});tit(t,'ma il cane scappa',tMc,P5+.1,{z:102,c:RS,ro:IN})}
function s4b(t){g.drawImage(B.cielo,0,0);g.save();g.translate(-2300,-840);g.scale(1.85,1.85);g.globalAlpha=.55;g.drawImage(B.via,0,0);g.restore();velo();g.fillStyle=CA;g.fillRect(0,1290,1080,700);terreno(B.sel,500,1300);I.seg(-20,1290,1100,1288,{w:9,s:3,ta:0});
 g.fillStyle=IN;g.fill(I.path(I.mac(230,1560,250,6,t*2,{sx:1.5,sy:.62})));lente(250,1540,46,.8,-.8,1);lente(372,1540,46,.8,-.8,1);
 var k=E.back(seg(t,tAl-.06,tAl+.2));a_(735,1296,function(){F.cane({h:455,t:t,mir:true,capo:-.26+Math.sin(t*4)*.03,scod:.4,s:71})});
 var br=Math.sin(t*15)*10,bx=-200+k*120;I.tubo([[bx-160,600+br],[bx+40,640+br*.6],[bx+230,700+br]],[150,136,112],{t:.86,d:15,w:11,l:8,s:9,om:1,ri:[-.55,-.15,.3]});g.save();g.translate(bx+226,700+br);g.scale(2.15,2.15);F.mano([0,0],.30,'indica',3.6,7);g.restore();
 var q=E.back(seg(t,tZa,tZa+.2));if(q>0)a_(925,800,function(){g.font='900 200px Bod';g.textAlign='center';g.lineJoin='round';g.strokeStyle=CA;g.lineWidth=30;g.strokeText('?',0,0);g.fillStyle=IN;g.fillText('?',0,0)},.12,q);
 tit(t,'alza la zampa!',tAl-.05,P4c-.02,{z:116,c:RS,ro:IN})}
/* ---------- 5 · chi e' piu' ombra? ---------- */
function s5(t){var sc=E.io(seg(t,tLe-.10,tLe+.22)),mv=seg(t,P5,P6),i;
 function meta(){var dx=30*E.o(mv);
  g.drawImage(B.pag,0,0);g.drawImage(B.raggi,0,120);a_(250+dx,2480,function(){F.uomo(meis({h:1780,px:8,dd:16,t:t,testa:{occhiali:1}}))});
  g.save();g.beginPath();g.rect(540,0,540,1920);g.clip();g.drawImage(B.nero,0,0);inv(function(){a_(830-dx,2480,function(){F.uomo(meis({h:1780,px:8,dd:16,t:t,mir:1,tono:.5,crav:CA,testa:{lente:CA,nastro:CA}}))});var oc=F.oc[2];g.save();g.setTransform(1,0,0,1,0,0);lente(oc[0],oc[1],40,sc>.5?.5:-.5,Math.sin(t*3)*.2,((t*1.1)%2.1)>2?.1:1);g.restore()});g.restore();I.seg(540,560,540,1920,{w:12,s:4,ta:0})}
 meta();if(sc>0){g.save();g.beginPath();g.rect(0,0,1080*sc,1920);g.clip();g.translate(1080,0);g.scale(-1,1);meta();g.restore();if(sc<1)I.seg(1080*sc,0,1080*sc,1920,{w:22,s:3,ta:0})}
 g.save();var L_=t<tLe;g.fillStyle=sc<.5?CA:IN;g.fillStyle=CA;g.restore();
 var a=seg(t,tCh-.04,tCh+.1),v=1-seg(t,P6-.02,P6+.1);if(a>0){g.save();g.font='900 104px Bod';g.textAlign='center';[[0,540*1,sc<.5],[540,1080,sc>=.5]].forEach(function(q){g.save();g.beginPath();g.rect(q[0],340,540,170);g.clip();g.fillStyle=q[2]?IN:CA;g.fillText('chi è più ombra?',540,458,980);g.restore()});g.restore()}
 var p=E.back(seg(t,tLu-.08,tLu+.14)),z=E.back(seg(t,tLe-.10,tLe+.12));function et(x,s,k,b){if(k<=0)return;a_(x,606,function(){g.font='italic 900 120px Bod';g.textAlign='center';g.fillStyle=b;g.fillText(s,0,0)},0,k)}et(255,'lui',p,sc>=.5?CA:RS);et(812,'o lei?',z,sc>=.5?RS:CA)}
/* ---------- 6 · la copertina ---------- */
function s6(t){g.drawImage(B.tavolo,0,0);var k=E.back(seg(t,P6+.15,P6+.6)),ap=Math.sin(t*1.1)*.008;a_(540,900,function(){g.scale(lerp(.8,1,k),lerp(.8,1,k));
  I.incisione(I.path(I.pt('M-300 -400 L420 -380 L430 530 L-290 540 Z')),[-300,-400,740,950],{a:-.8,d:15,w:13,t:.95,s:12,gap:.02});g.save();g.translate(22,26);I.forma('M-330 -440 L340 -440 L340 450 L-330 450 Z',{l:6,t:.4,d:9,w:5,a:.02,s:2});g.restore();
  I.forma('M-350 -460 L330 -460 L330 440 L-350 440 Z',{f:RS,l:9,s:3});I.forma('M-350 -460 L-292 -460 L-292 440 L-350 440 Z',{f:'#a82716',l:6,s:4});I.incisione(I.path(I.pt('M-350 -460 L330 -460 L330 440 L-350 440 Z')),[-350,-460,680,900],{a:-.8,d:17,w:7,c:'rgba(28,25,38,.55)',t:function(x,y){return clamp((x+y-240)/500)*.9},s:9});
  I.L('M-262 -430 L300 -430 L300 410 L-262 410 Z',{w:6,c:CA,s:6});I.L('M-248 -416 L286 -416 L286 396 L-248 396 Z',{w:3,c:CA,s:7});
  g.fillStyle=CA;g.textAlign='center';g.font='900 100px Bod';g.fillText('Il fu Mattia',19,-300,500);g.fillText('Pascal',19,-196,500);var q=seg(t,tLg-.08,tLg+.14);
  g.save();g.beginPath();g.rect(-246,-160,530,430);g.clip();g.fillStyle=CA;g.fillRect(-206,-150,450,370);var c0=I.c;g.beginPath();g.rect(-206,-150,450,370);g.clip();I.incisione(null,[-206,-150,450,230],{a:.01,d:13,w:6,t:function(x,y){return nubi(x*1.4,y)*.9},c:'#8f8794',s:5});var pa=meis({h:250,f:t*9,t:t,fl:.9,lean:.16,b1:[.8,-.8],b2:[-.7,-.8],testa:{vento:.9}});g.save();g.translate(60,186);g.transform(1.5,0,.42,1.32,0,0);F.ombra(Object.assign({},pa,{lean:.3,b1:[1.9,.1],b2:[2.3,.2],m1:'aperta',m2:'aperta'}));g.restore();a_(90,188,function(){F.uomo(pa)});I.seg(-206,190,244,190,{w:6,ta:0});g.restore();
  if(q>0){g.save();g.globalAlpha=q;g.fillStyle=CA;g.font='italic 900 62px Bod';g.fillText('Luigi Pirandello',19,300,500);g.font='900 44px Bod';g.fillText('1904',19,364);g.restore()}},-.025+ap);
 // la penna ha appena finito
 g.fillStyle=IN;g.fill(I.path(I.mac(700,1640,62,7,t,{sx:1.3,sy:.8})));I.schizzi(700,1640,84,4,12,{c:IN,z:12});penna(720,1630,.86)}
/* ---------- 7 · la tua passeggiata ---------- */
function s7(t){g.drawImage(B.fiume,0,0);velo(70);g.fillStyle=CA;g.fillRect(0,1290,1080,700);terreno(B.sel,(t-P7)*60,1300);I.seg(-20,1290,1100,1288,{w:9,s:3,ta:0});
 var V=[{x:150,h:400,o:{tipo:'gonna',tono:.3,testa:{capelli:'chignon',cappello:'paglia'},b1:[.7,-.5]}},{x:395,h:260,o:{tipo:'bimba',tono:.9,testa:{capelli:'corti',bocca:'ride'},b1:[2.7,.1],inmano:{f:function(g,w,d,b){I.linea([[0,0],[10,-160],[-10,-330]],{w:w*.8});I.forma(I.mac(-12,-440,118,3,0,{am:.12,sy:1.12}),{f:RS,l:w});I.L('M-60 -480 C-54 -510 -34 -524 -14 -526',{w:w*1.3,c:CA})}}}},{x:640,h:420,o:{tipo:'giacca',tono:.75,testa:{capelli:'bianchi',baffi:'bianchi',cappello:'coppola'},b1:[.5,-.3],inmano:{f:function(g,w,d,b){I.tubo([[0,0],[18,150],[22,318]],[16,14,12],{t:.8,d:d,l:w})}}}}];
 V.forEach(function(v,i){var a=E.o(seg(t,P7+.08+i*.12,P7+.5+i*.12)),x=v.x-(1-a)*700+Math.sin(t*1.1+i)*14,f=t*8+i*1.7,o=Object.assign({h:v.h,f:f,am:.62,t:t,fl:.25,s:3+i*9},v.o);if(!o.b1||i===0)o.b1=[Math.sin(f+PI)*.5+.1,-.35];o.b2=[Math.sin(f)*.5,-.3];
  var M=[1.12,1.0,-.18+Math.sin(t*2.6+i*2)*.10],om=Object.assign({},o,{inmano:0,b1:[2.4+Math.sin(t*8+i)*.35,.2],b2:[2.2-Math.sin(t*8+i)*.35,.2],m1:'aperta',m2:'aperta'});terra(x,1292+i%2*20,om,M);occhiO(Math.sin(t*2+i)*.6,-.5,i===1?15:19,((t+i*.7)%2.4)>2.3?.1:1);a_(x,1292+i%2*20,function(){F.uomo(o)})});
 var dx=905-(1-E.o(seg(t,P7+.5,P7+.95)))*-420;a_(dx,1304,function(){F.cane({h:170,t:t,corsa:1,lingua:1})});
 var k=seg(t,tA2-.06,tA2+.08);if(k>0){g.save();g.globalAlpha=k;g.textAlign='center';g.fillStyle=IN;g.font='900 84px Bod';g.fillText('A Ponte Milvio, qual è',540,456,980);g.fillStyle=RS;g.font='italic 900 98px Bod';g.fillText('la tua passeggiata?',540,558,980);g.restore()}
 var q=E.back(seg(t,W('passeggiata?')+.15,W('passeggiata?')+.4));if(q>0)a_(540,642,function(){I.forma('M-300 -46 L300 -46 L300 40 L-300 40 Z',{f:IN,l:5,s:5});g.fillStyle=CA;g.font='italic 900 56px Bod';g.textAlign='center';g.fillText('Scrivilo nei commenti',0,18,560)},0,q)}
/* ---------- montaggio ---------- */
function velo(d){g.drawImage(B.velo,0,d||0)}
function pag(f){return function(){g.drawImage(B.pag,0,0);f()}}
function nero(f){return function(){g.drawImage(B.nero,0,0);f()}}
function scena(t){I.bo=Math.floor(t*7.5)%3;I.c=IN;I.carta=CA;I.sil=0;
 var A1=pag(function(){s1(t)}),A2=pag(function(){s2(t)}),A2b=nero(function(){s2b(t)}),A2c=pag(function(){s2c(t)}),A3=pag(function(){s3(t)}),A4=pag(function(){s4(t)}),A5=pag(function(){s5(t)}),A6=pag(function(){s6(t)}),A7=pag(function(){s7(t)});
 if(t<P2+.45)I.allaga(t,P2-.12,.52,540,1090,A1,A2,3);else if(t<P2b+.4)I.allaga(t,P2b-.14,.46,560,860,A2,A2b,5);else if(t<P2c+.45)I.allaga(t,P2c-.16,.5,300,800,A2b,A2c,6);else if(t<P3+.45)I.allaga(t,P3-.14,.5,560,960,A2c,A3,7);else if(t<P4+.45)I.allaga(t,P4-.12,.5,640,1600,A3,A4,8);else if(t<P5+.45)I.allaga(t,P5-.12,.5,900,1000,A4,A5,9);else if(t<P6+.45)I.allaga(t,P6-.12,.5,540,900,A5,A6,10);else if(t<P7+.45)I.allaga(t,P7-.14,.52,860,1590,A6,A7,11);else I.allaga(t,DUR-.52,.50,540,1500,A7,pag(function(){s1(0)}),12)}
function prepara(){I.su(document.getElementById('c').getContext('2d'));g=I.g;var g0=g;function sp(w,h,f){return I.sprite(w,h,function(){g=I.g;f();g=g0})}
 B.pag=I.pagina(CA);B.nero=I.pagina('#211e2c',1);B.velo=sp(1080,700,function(){g.drawImage(B.pag,0,0);var q=g.createLinearGradient(0,490,0,640);q.addColorStop(0,'rgba(0,0,0,1)');q.addColorStop(1,'rgba(0,0,0,0)');g.globalCompositeOperation='destination-in';g.fillStyle=q;g.fillRect(0,0,1080,700)});
 function ci(y0,y1,o){var c=cielo(y0,y1,o);return c}B.cielo=ci(600,1080);
 B.sel=selciato(840,5,{z:26});
 // via Flaminia vista di fianco, fino al ponte (terra a y=1000)
 B.via=sp(3900,1010,function(){col(GR,function(){var x=-40;[[330,560,1],[270,430,2],[360,620,3],[300,480,4],[250,390,5]].forEach(function(q,i){palazzo(x,1000,q[0],q[1],q[2]+i*4);x+=q[0]+(i===1?150:36)});albero(620,1000,330,3);albero(1680,1000,420,4);albero(1790,1000,540,6,{pioppo:1});I.linea(I.cu([[1560,900],[1900,800],[2300,850],[2800,790],[3400,840],[3900,800]],false),{w:5,s:3});fiume(1960,3900,925,1002,5);ponte(2110,960,.92);albero(3400,1000,480,8,{pioppo:1});albero(3520,1000,560,9,{pioppo:1});albero(3700,1000,430,10)})});
 // raggi incisi dietro ai ritratti
 B.raggi=sp(1080,1920,function(){I.incisione(null,[0,560,1080,1360],{a:0,d:17,w:9,s:6,am:2,c:'#8f8794',gap:.08,t:function(x,y){var d=Math.hypot(x-540,(y-950)*.92);return clamp((d-300)/420)*.85*clamp((y-570)/140)}})});
 // notte nera con luna e cipressi
 B.notte=sp(1080,1920,function(){inv(function(){I.incisione(null,[0,590,1080,1000],{a:.012,d:17,w:7,s:4,am:2.4,c:'#8d879c',gap:.14,t:function(x,y){var d=Math.hypot(x-140,y-700);return d<88?0:clamp(1-(d-88)/330)*.9+.10*clamp((y-600)/200)}});var m=I.mac(140,700,74,2,0,{am:.05});g.fillStyle=CA;g.fill(I.path(m));[[86,1540,640],[196,1530,480],[1046,1540,430]].forEach(function(q,i){albero(q[0],q[1],q[2],i+3,{pioppo:1})});I.incisione(null,[0,1540,1080,380],{a:.03,d:21,w:8,s:9,c:'#8d879c',gap:.4,t:function(x,y){return .7-(y-1540)/420}})})});
 // Roma da lontano: cupola e tetti
 B.roma=sp(1080,680,function(){col(GR,function(){I.forma('M330 420 L330 300 L350 296 C352 170 430 96 520 84 C610 96 688 170 690 296 L710 300 L710 420 Z',{l:6,d:13,w:8.5,a:1.45,s:3,t:function(x,y){return .16+.8*clamp((x-540)/150)},t2:function(x){return clamp((x-610)/90)*.8}});for(var i=0;i<7;i++)I.linea(I.cu([[520,88],[520+(i-3)*34,150],[520+(i-3)*54,292]],false),{w:5,s:i});I.forma('M492 88 L492 34 L548 34 L548 88 Z',{l:5,t:.6,d:9,a:1.4});I.L('M520 34 L520 -10 M504 8 L536 8',{w:7});I.forma('M318 296 L722 296 L722 326 L318 326 Z',{l:5,t:.4,d:9});for(i=0;i<9;i++)I.forma('M'+(344+i*42)+' 420 L'+(344+i*42)+' 330 L'+(364+i*42)+' 330 L'+(364+i*42)+' 420 Z',{l:4,t:.7,d:8,a:1.4,s:i});[[-30,230,190],[190,170,150],[660,160,140],[800,210,200],[985,140,150]].forEach(function(q,i){palazzo(q[0],500,q[1],q[2],60+i,{p:2})});I.incisione(null,[0,500,1080,180],{a:.02,d:16,w:8,s:4,gap:.3,t:function(x,y){return .8-(y-500)/170}})})});
 // la strada in prospettiva col sole basso in fondo, e Ponte Milvio al termine
 B.prosp=sp(1080,1920,function(){col(GR,function(){var VX=540,VY=880;I.incisione(null,[0,580,1080,480],{a:.012,d:15,w:8,s:8,am:2,c:'#8f8794',gap:.12,t:function(x,y){var d=Math.hypot(x-VX,(y-800)*1.1);return d<150?0:clamp((d-150)/360)*.75*clamp((y-585)/150)}});I.linea(I.mac(540,800,118,2,0,{am:.03}),{w:6,s:3});for(var i=0;i<20;i++){var a=PI+i*PI/19;I.seg(540+Math.cos(a)*140,800+Math.sin(a)*140,540+Math.cos(a)*(182+(i%2)*34),800+Math.sin(a)*(182+(i%2)*34),{w:5,s:i,ta:.4})}
   g.save();g.translate(446,980);ponte(0,0,.16,{torre:0});g.restore();g.save();g.translate(556,982);g.scale(.34,.34);I.forma('M-110 20 L-110 -520 L110 -520 L110 20 Z',{l:12,t:.4,d:26,w:16,a:.03});I.forma('M-50 20 L-50 -230 A50 50 0 0 1 50 -230 L50 20 Z',{l:12,t:1,d:20,w:19});I.forma('M-130 -520 L-130 -566 L130 -566 L130 -520 Z',{l:12,t:.5,d:20});g.restore();
   function lato(m){var Q=[[1.0,1.5,560],[1.5,2.2,480],[2.2,3.2,600],[3.2,4.8,500]];for(var j=Q.length-1;j>=0;j--){var q=Q[j],p=function(z,u){return[VX+m*620/z,VY+(180-u*1.05)/z]},A=p(q[0],0),D=p(q[1],0),Bb=p(q[0],q[2]),Cc=p(q[1],q[2]);I.forma('M'+A+' L'+Bb+' L'+Cc+' L'+D+' Z',{l:5,s:j+3,d:12,w:8,a:m>0?1.5:1.2,t:m>0?.72:.24,t2:m>0?.45:0,gap:.16});I.forma('M'+Bb+' L'+Cc+' L'+[Cc[0]-m*14/q[1],Cc[1]-22/q[1]]+' L'+[Bb[0]-m*20,Bb[1]-28/q[0]]+' Z',{l:4,t:.6,d:8});for(var r=0;r<4;r++)for(var c=0;c<2;c++){var z0=lerp(q[0],q[1],.18+c*.42),z1=lerp(q[0],q[1],.38+c*.42),u0=r?70+r*q[2]*.21:0,u1=u0+(r?74:110),a0=p(z0,u0),a1=p(z0,u1),a2=p(z1,u1),a3=p(z1,u0);I.forma('M'+a0+' L'+a1+' L'+a2+' L'+a3+' Z',{l:3.6,t:1,d:8,w:7,s:r*3+c+j,a:.4})}}}lato(-1);lato(1);
   g.fillStyle=CA;g.beginPath();g.moveTo(0,1064);g.lineTo(1080,1064);g.lineTo(1080,1920);g.lineTo(0,1920);g.fill();I.seg(-10,1062,1090,1062,{w:7,s:2,ta:0})});g.drawImage(B.sel,-120,1068);for(i=0;i<7;i++){var X=[-900,-420,-60,1140,1500,1980][i];if(X!==undefined)I.linea([[540+(X-540)*.35,1066],[540+(X-540)*.7,1400],[X,1920]],{w:6,s:i,c:'#8f8794',ta:0})}});
 var i;B.sterrato=sp(1080,1920,function(){I.incisione(null,[0,590,1080,820],{a:.012,d:17,w:8,s:12,am:2.4,c:'#8f8794',gap:.2,t:function(x,y){return nubi(x,y)*clamp((y-600)/200)}});I.c=IN;var s=selciato(620,9,{z:58,cre:1.10,c:'#6b6477'});g=I.g;g.drawImage(s,-100,1380)});
 B.tavolo=sp(1080,1920,function(){for(var i=0;i<9;i++)I.linea([[-20,470+i*180],[360,474+i*180+Math.sin(i)*14],[760,466+i*180],[1100,472+i*180]],{w:6,s:i+2,c:'#8f8794',ta:0});I.incisione(null,[0,420,1080,1500],{a:.02,d:19,w:8,s:5,c:'#a39a9f',gap:.34,am:5,t:function(x,y){return .25+.6*clamp((Math.hypot(x-540,y-900)-420)/500)}})});
 B.fiume=sp(1080,1920,function(){g.drawImage(B.cielo,0,30);col(GR,function(){I.linea(I.cu([[-10,900],[200,840],[480,880],[800,830],[1090,880]],false),{w:5,s:3});albero(60,1010,330,3,{pioppo:1});albero(1010,1010,380,5,{pioppo:1});albero(930,1010,300,6,{pioppo:1});fiume(-60,1100,1010,1290,7);ponte(150,1060,.70)})})}
/* avvio */
var cv=document.getElementById('c'),G=cv.getContext('2d'),ok=false,st={t:0},cap=L.didascalie(document.getElementById('cap'),PAROLE.filter(function(w){return !(w[1]>=W('Il')-.02&&w[1]<W('E',1)-.1)}).map(function(w){return[w[0],w[1],w[2]]}),{max:21}),br=document.getElementById('brand'),se=document.getElementById('segui');
function paint(t){if(!ok)return;t=clamp(t,0,DUR-.0001);g=G;I.su(G);G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;scena(t);cap(t);var SG=19.4,a=seg(t,SG,SG+.35)*(1-seg(t,SG+3,SG+3.3));se.style.opacity=a>0?1:0;se.style.transform='translateX(-50%) scale('+(a<=0?.01:a<1?E.back(a):1)+')';br.style.opacity=a>0?0:1}
window.PAINT=paint;var tl=gsap.timeline({paused:true,onUpdate:function(){paint(st.t)}});tl.to(st,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
function vai(){prepara();ok=true;paint(st.t)}Promise.all(['900 40px Bod','italic 900 40px Bod','40px Pin','40px Fel','700 40px Osw','italic 40px Ser'].map(function(f){return document.fonts.load(f,'Aè1?')})).then(vai,vai);
})();
