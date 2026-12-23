(function(){
/* attrezzi comuni dei reel di Pietralata (in testa a ogni scena.js) */
var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,TAU=Math.PI*2,PI=Math.PI,g,B={};
var CR='#fbf1da',INK='#2a1a2c',GI='#f3b73b',RO='#d42a1e',BO='#fdf6e6',BL='#24365e',VE='#2f6b3a',PT='#a1462f';
function W(w,n){n=n||0;for(var i=0;i<PAROLE.length;i++)if(PAROLE[i][0]===w&&n--===0)return PAROLE[i][1];throw new Error('W '+w)}
function T(f){g.save();f();g.restore()}
function box(x,y,w,h,c,b,r){b=b===undefined?8:b;if(b){g.fillStyle=BO;g.beginPath();g.roundRect(x-b,y-b,w+2*b,h+2*b,(r||0)+b*.6);g.fill()}g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r||0);g.fill()}
function sag(p,c,w){g.lineJoin='round';g.strokeStyle=BO;g.lineWidth=w===undefined?16:w;if(w!==0)g.stroke(p);g.fillStyle=c;g.fill(p)}
function circ(x,y,r,c,b){if(b!==0){g.fillStyle=BO;g.beginPath();g.arc(x,y,r+(b===undefined?8:b),0,TAU);g.fill()}g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
function lin(pts,c,w,cap){g.strokeStyle=c;g.lineWidth=w;g.lineCap=cap||'round';g.lineJoin='round';g.beginPath();pts.forEach(function(q,i){g[i?'lineTo':'moveTo'](q[0],q[1])});g.stroke()}
function vgr(y0,y1,cols){var q=g.createLinearGradient(0,y0,0,y1);cols.forEach(function(c,i){q.addColorStop(i/(cols.length-1),c)});return q}
function sfondo(cols,y0,y1){g.fillStyle=vgr(y0||0,y1||1150,cols);g.fillRect(-2400,-1600,7600,5600)}
function txt(s,x,y,z,c,o){o=o||{};g.font=(o.it?'italic ':'')+(o.f==='Osw'?'700 ':'')+z+'px '+(o.f||'Abr');g.textAlign=o.al||'center';g.textBaseline='alphabetic';g.fillStyle=c;if(o.ls)g.letterSpacing=o.ls+'px';if(o.max){var w=g.measureText(s).width;if(w>o.max){g.save();g.translate(x,y);g.scale(o.max/w,1);g.fillText(s,0,0);g.restore();g.letterSpacing='0px';return}}g.fillText(s,x,y);g.letterSpacing='0px'}
// sprite disegnato con gli stessi attrezzi
function spr(w,h,f,o){return C.sprite(w,h,function(x){var G=g,K=C.K.g;g=x;C.K.g=x;f(x);g=G;C.K.g=K},o)}
function iride(cx,cy,r,f){if(r>=1450){f();return}if(r<=0)return;g.save();g.fillStyle=BO;g.beginPath();g.arc(cx,cy,r+16,0,TAU);g.fill();g.beginPath();g.arc(cx,cy,r,0,TAU);g.clip();f();g.restore()}
function zo(cx,cy,z,f,r){g.save();g.translate(540,860);g.scale(z,z);if(r)g.rotate(r);g.translate(-cx,-cy);f();g.restore()}
// scritta su carta strappata, visibile da a a b
function scr(t,s,a,b,x,y,z,o){C.strip(s,x,y,z,Object.assign({a:seg(t,a-.08,a+.14)*(1-seg(t,b-.16,b-.02))},o||{}))}
function trema(t,t0,d,k){var p=seg(t,t0,t0+d);if(p<=0||p>=1)return[0,0];return[Math.sin(t*97)*k*(1-p),Math.cos(t*83)*k*(1-p)]}
// cancellatura a zig-zag: punti, avanzamento 0..1 -> parte percorsa; ultimo punto = dove sta la gomma
function zig(x0,y0,x1,y1,n){var p=[];for(var i=0;i<=n;i++)p.push([i%2?x1:x0,lerp(y0,y1,i/n)]);return p}
function parte(pts,p){var n=pts.length-1,m=clamp(p)*n,o=[pts[0]];for(var i=1;i<=n;i++){var z=clamp(m-(i-1));if(z<=0)break;o.push([lerp(pts[i-1][0],pts[i][0],z),lerp(pts[i-1][1],pts[i][1],z)])}return o}
var TMP={};function strato(k,w,h){var c=TMP[k]||(TMP[k]=C.mk(w,h)),x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.clearRect(0,0,w,h);return c}
function gratta(c,pts,lw,al){var x=c.getContext('2d');x.save();x.globalCompositeOperation='destination-out';x.globalAlpha=al===undefined?1:al;x.lineWidth=lw;x.lineCap='round';x.lineJoin='round';x.beginPath();pts.forEach(function(q,i){x[i?'lineTo':'moveTo'](q[0],q[1])});x.stroke();x.restore()}
function occhi(x,y,d,r,o){o=o||{};var bl=o.chiusi?.08:((o.t||0)+(o.f||0))%3.1>2.96?.1:1;[-1,1].forEach(function(z){g.save();g.translate(x+z*d,y);g.scale(1,bl);g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=r*.2;g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.stroke();g.fillStyle=INK;g.beginPath();g.arc((o.sx||0)*r*.42,(o.sy||0)*r*.42,r*.46,0,TAU);g.fill();g.fillStyle='#fff';g.beginPath();g.arc((o.sx||0)*r*.42+r*.15,(o.sy||0)*r*.42-r*.16,r*.14,0,TAU);g.fill();g.restore();if(o.sop){g.strokeStyle=INK;g.lineWidth=r*.30;g.lineCap='round';g.beginPath();g.moveTo(x+z*(d+r*.95),y-r*(o.sop<0?1.75:1.35));g.lineTo(x+z*(d-r*.75),y-r*(o.sop<0?1.05:1.75));g.stroke()}})}
function targa(a,b,o){o=o||{};return spr(760,330,function(x){C.ritaglia(x,[[P('M14 14 L746 14 L746 316 L14 316 Z'),'#f4f1ea']],18);x.strokeStyle=INK;x.lineWidth=8;x.strokeRect(40,40,680,250);txt('S·P·Q·R',387,100,40,INK,{f:'Osw',ls:14});if(!o.vuota){txt(a,380,182,76,INK,{max:620});txt(b,380,272,100,INK,{max:620})}x.fillStyle='#8a7f78';[[58,58],[702,58],[58,272],[702,272]].forEach(function(q){x.beginPath();x.arc(q[0],q[1],8,0,TAU);x.fill()})},{s:1})}
function moneta(x,y,r,o){o=o||{};T(function(){g.translate(x,y);g.scale(o.gira===undefined?1:Math.max(.05,Math.abs(o.gira)),1);circ(0,0,r,'#e0a02c',r*.05+4);g.fillStyle='#f6cb58';g.beginPath();g.arc(0,0,r*.86,0,TAU);g.fill();g.strokeStyle='#c98a1e';g.lineWidth=r*.05;g.beginPath();g.arc(0,0,r*.74,0,TAU);g.stroke();if(o.dentro)o.dentro(r);else{g.fillStyle='#b87a18';g.beginPath();g.ellipse(0,-r*.12,r*.13,r*.42,0,0,TAU);g.fill();[-1,1].forEach(function(z){g.beginPath();g.ellipse(z*r*.27,-r*.02,r*.10,r*.30,z*.7,0,TAU);g.fill()});g.fillRect(-r*.34,r*.14,r*.68,r*.09);g.beginPath();g.ellipse(0,r*.36,r*.07,r*.18,0,0,TAU);g.fill()}g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.ellipse(-r*.38,-r*.5,r*.24,r*.08,-.7,0,TAU);g.fill()})}
function vetroRiflesso(){}
function baracca(x,y,s,i){T(function(){g.translate(x,y);g.scale(s,s);box(-74,-110,148,112,['#9a6a48','#7f8a94','#a8583a','#8a7a5a','#6b7a8a'][i%5],8);for(var k=0;k<6;k++){g.fillStyle='rgba(20,8,20,.16)';g.fillRect(-72+k*25,-108,5,108)}sag(P('M-92 -106 L-60 -146 L96 -130 L88 -98 Z'),['#6b7a8a','#a84a34','#5a6b74','#8a4a3a','#7a8a94'][i%5],9);box(-20,-70,40,72,'#2a1a22',5);if(i%2)box(36,-76,28,28,GI,5);else box(-62,-76,28,28,'#2a1a22',5);circ(-58,-142,9,'#4a4a54',4);box(56,-168,14,40,'#4a4a54',5)})}
function baffi(c){return function(x){x.fillStyle=c;x.beginPath();x.moveTo(221,226);x.bezierCurveTo(200,214,176,226,172,240);x.bezierCurveTo(190,246,210,244,221,236);x.bezierCurveTo(232,244,252,246,270,240);x.bezierCurveTo(266,226,242,214,221,226);x.fill()}}
function goccia(x,y,r,c,a){T(function(){g.translate(x,y);g.rotate(a||0);sag(P('M0 '+(-r*1.7)+' C'+r*.9+' '+(-r*.5)+' '+r+' '+r*.3+' 0 '+r+' C'+(-r)+' '+r*.3+' '+(-r*.9)+' '+(-r*.5)+' 0 '+(-r*1.7)+' Z'),c||'#5fb0d6',5)})}
function secchio(x,y,s,r,pieno){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.strokeStyle=INK;g.lineWidth=7;g.beginPath();g.arc(0,-60,52,PI*1.05,PI*1.95);g.stroke();sag(P('M-56 -62 L56 -62 L42 50 L-42 50 Z'),'#8f9bab',12);g.fillStyle=pieno?'#5fb0d6':'#4a5262';g.beginPath();g.ellipse(0,-62,54,13,0,0,TAU);g.fill();g.fillStyle='rgba(255,255,255,.3)';g.fillRect(-36,-40,12,78)})}
function pioggia(t,n,a,x0,x1,y0,y1,c){g.strokeStyle=c||'rgba(200,225,245,.55)';g.lineWidth=5;g.lineCap='round';var R=L.rng(8);g.globalAlpha*=a;for(var i=0;i<n;i++){var x=lerp(x0,x1,R()),v=((t*(1.5+R()*.7)+R())%1),y=lerp(y0,y1,v);g.beginPath();g.moveTo(x-v*50,y);g.lineTo(x-v*50-9,y+44);g.stroke()}g.globalAlpha=1}
/* libro pop-up: fondo a pagina aperta con il testo che si vede sotto la scena */
function libroBase(tav){C.pagine(1330,{tavolo:tav||'#5b2a2f'})}
function terreno(k,x0,x1,y,h,col,f,o){C.inpiedi(Math.min(k,1),1330,function(){C.striscia(x0,x1,y,h,col,f,o)})}
function sole(x,y,r,c){g.fillStyle=c||'#fff3c8';g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
/* attrezzi dei libri pop-up di Pietralata: camera, pagine che si voltano, copertina e domanda finale */
function K1(a,t){return typeof a==='number'?a:key(a,t)}
function cam(t,o,f){var z=K1(o.z||1,t),x=K1(o.x||540,t),y=K1(o.y||960,t);g.save();g.translate(540,960);g.scale(z,z);if(o.r)g.rotate(K1(o.r,t));g.translate(-x,-y);f(x,y,z);g.restore()}
// k con ritardo: elemento che si alza a t0 e scende a t1
function su(t,t0,t1,d,e){return C.apertura(t,t0,t1===undefined?999:t1,d||.5,e||.24)}
// PG=[[inizio, scena(t,k,a,b)],...]; T4 = copertina
function libro(t,PG,T4,fine,tav){tav=tav||'#5b2a2f';g.fillStyle=tav;g.fillRect(0,0,1080,1920);if(t<T4+.1)C.pagine(1330,{tavolo:tav});
 PG.forEach(function(p,i){var a=p[0],b=PG[i+1]?PG[i+1][0]:T4;if(t>=a&&t<b+.25){g.save();p[1](t,C.apertura(t,i?a+.22:-1,b+.2),a,b);g.restore()}if(PG[i+1])C.volta(t,b+.02)});
 if(t>=T4-.24){var u=seg(t,T4-.24,T4+.24);if(t>=T4)fine(t);if(u<1){var x=lerp(-1500,1500,E.io(u));g.fillStyle='rgba(28,10,30,.35)';g.fillRect(x-160,0,1420,1920);g.fillStyle=C.BO;g.fillRect(x-140,0,1380,1920);g.fillStyle=C.GI;g.fillRect(x-122,0,1344,1920)}}}
// copertina che poi vola via a T5
function cop(t,T4,T5,o){var via=E.io(seg(t,T5-.1,T5+.5));if(via<1)T(function(){g.translate(-via*1200,via*60);g.rotate(-via*.3);C.copertina(t,T4+.05,o)})}
// domanda finale: righe [testo, istante, sfondo, colore]
function domanda(t,R,tS,y,z){z=z||104;y=y||440;R.forEach(function(r,i){C.strip(r[0],540,y+i*z*1.13,r[3]||z,{a:seg(t,r[1]-.1,r[1]+.15),r:[-.02,.02,-.015,.012][i%4],bg:r[2]||[CR,GI,RO,CR][i%4],c:(r[2]||[CR,GI,RO,CR][i%4])===RO?'#fff6dc':INK})});C.strip('Scrivilo nei commenti',540,y+R.length*z*1.13+8,70,{a:seg(t,tS,tS+.25),bg:INK,c:'#fff6dc',r:.01})}
function cielo(k,c1,c2,cx,cy,t,n){C.fondale(k,c1,c2,cx||540,cy||760,(t||0)*.03,n)}
function fiocchi(t,n,y0,y1,f,s){var R=L.rng(s||5);for(var i=0;i<n;i++){var x=R()*1500-200,v=(t*(.25+R()*.3)+R())%1;T(function(){g.translate(x+Math.sin(t*2+i)*30,lerp(y0,y1,v));g.rotate(t*2+i);f(i)})}}
function coriandoli(t,t0,x,y,n,o){o=o||{};var u=t-t0;if(u<0||u>(o.d||1.8))return;var R=L.rng(o.s||9);for(var i=0;i<n;i++){var a=-PI*(.08+.84*R()),v=700+R()*900,px=x+Math.cos(a)*v*u*(1-u*.22),py=y+Math.sin(a)*v*u+980*u*u;T(function(){g.globalAlpha*=1-seg(u,(o.d||1.8)-.4,o.d||1.8);g.translate(px,py);g.rotate(u*8+i);g.fillStyle=[RO,GI,'#24618f','#2f8a5a','#fff6dc'][i%5];g.fillRect(-11,-7*Math.abs(Math.cos(u*9+i))-2,22,14*Math.abs(Math.cos(u*9+i))+4)})}}
function schizzi(t,t0,x,y,n,o){o=o||{};var u=t-t0;if(u<0||u>.9)return;var R=L.rng(o.s||4);for(var i=0;i<n;i++){var a=-PI*(.02+.96*R()),v=280+R()*620,px=x+Math.cos(a)*v*u,py=y+Math.sin(a)*v*u+1300*u*u;goccia(px,py,(8+R()*16)*(1-u*.7),i%3?'#5fb0d6':'#a9dcee',Math.atan2(Math.sin(a)*v+2600*u,Math.cos(a)*v)-PI/2+PI)}}
function foglio(x,y,w,h,r,righe,o){o=o||{};T(function(){g.translate(x,y);g.rotate(r||0);if(o.k)g.scale(o.k,o.k);g.fillStyle='rgba(28,10,30,.28)';g.fillRect(-w/2+7,-h/2+11,w,h);box(-w/2,-h/2,w,h,o.c||'#fffaf0',6);if(righe)righe(w,h)})}
function acqua(x0,x1,y,h,t,o){o=o||{};[['#4fa3b8',0,120,26],['#3b8ca6',46,150,-34],['#2d7690',100,180,42]].forEach(function(q,i){C.striscia(x0,x1,y+q[1]*(o.k||1),h,(o.c||[])[i]||q[0],C.festone(q[2],13+i*3,t*q[3]),{st:14,om:.18,bordo:8})})}
function chiave(x,y,s,r){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.lineJoin='round';var p=P('M-8 0 L8 0 L8 150 L44 150 L44 176 L8 176 L8 190 L52 190 L52 216 L-8 216 Z');g.strokeStyle=BO;g.lineWidth=18;g.stroke(p);g.beginPath();g.arc(0,-44,48,0,TAU);g.stroke();g.lineWidth=40;g.stroke();g.fillStyle='#f0b32e';g.fill(p);g.strokeStyle='#f0b32e';g.lineWidth=22;g.stroke();g.strokeStyle='rgba(120,70,10,.35)';g.lineWidth=5;g.beginPath();g.arc(0,-44,36,0,TAU);g.stroke()})}
function valigia(x,y,s,r,c){T(function(){g.translate(x,y);g.rotate(r||0);g.scale(s,s);g.strokeStyle=INK;g.lineWidth=10;g.beginPath();g.arc(0,-92,22,PI,0);g.stroke();box(-72,-92,144,92,c||'#8a4a2f',8,10);g.fillStyle='rgba(255,240,200,.55)';g.fillRect(-46,-92,12,92);g.fillRect(34,-92,12,92)})}
function targh(t,s,x,y,z,t0,t1,o){C.strip(s,x,y,z,Object.assign({a:seg(t,t0-.08,t0+.16)*(1-seg(t,t1-.2,t1))},o||{}))}
// ondata: l'acqua passa da destra a sinistra e copre tutto a T
function ondata(t,T,d,cc){d=d||.42;var u=(t-T)/d;if(u<=-1||u>=1)return;cc=cc||['#a9dcee','#4fa3b8','#3b8ca6','#2d7690'];var X=lerp(1700,-1980,(u+1)/2),i,y;cc.forEach(function(c,k){var p=new Path2D(),a=X+k*74,b=X+1900-k*60;p.moveTo(a,-140);for(y=-140;y<=2080;y+=40)p.lineTo(a+Math.abs(Math.sin((y+k*70+t*300)/110))*-62+Math.sin(y/420+k)*70,y);for(y=2080;y>=-140;y-=40)p.lineTo(b+Math.abs(Math.sin((y+k*50-t*300)/120))*58+Math.sin(y/380+k)*60,y);p.closePath();g.fillStyle='rgba(20,30,60,.22)';T_off(p);g.strokeStyle=BO;g.lineWidth=k?9:14;g.stroke(p);g.fillStyle=c;g.fill(p)});var R=L.rng(3);for(i=0;i<40;i++)circ(X-70+R()*150,R()*1920,6+R()*18,i%2?'#fff':'#d8f0f6',0)}
function T_off(p){g.save();g.translate(-14,10);g.fill(p);g.restore()}
// le aggiunte dei burattini (cappelli, elmi) si disegnano con gli stessi attrezzi, sul foglio del burattino
(function(){var q=C.persona;C.persona=function(o){if(o&&o.extra){var e=o.extra;o=Object.assign({},o,{extra:function(x){var G=g,K_=C.K.g;g=x;C.K.g=x;x.save();e(x);x.restore();g=G;C.K.g=K_}})}return q(o)}})();
var DUR=50.7;
/* Chi era? · via Feronia: il condominio degli dei, un piano per ogni pezzo di storia */
var tPie=W('Pietralata'),tDea=W('dea'),tPro=W('proteggeva'),tSch=W('schiavi'),tLi=W('liberati.'),tVia=W('È'),tMa=W('Ma'),tEra=W('era?'),tFe=W('Feronia',0),tIt=W('italici,'),tPrt=W('protettrice'),tBos=W('boschi'),tRac=W('raccolti.'),tPre=W('pregavano'),tMal=W('malati,'),tSc2=W('schiavi',1),tLib=W('liberarsi.'),tSan=W('santuario'),tBo2=W('bosco'),tCap=W('Capena,'),tLuc=W('Lucus'),tCul=W('culto'),tArr=W('arriva'),tRom=W('Roma'),tTer=W('terzo'),tMit=W('mito'),tMad=W('madre'),tEri=W('Erilo,'),tCor=W('corpi'),tT1=W('tre'),tT2=W('tre',1),tAni=W('anime.'),tCosi=W('Così,'),tEva=W('Evandro'),tUcc=W('ucciderlo'),tT3=W('tre',2),tVol=W('volte.'),tA2=W('A',1),tMol=W('molte'),tDiv=W('divinità'),tGre=W('greche.'),tE=W('E',0),tQua=W('quale'),tVor=W('vorresti'),tVic=W('vicino',1),tCas=W('casa?');
tE=PAROLE.filter(function(w){return w[0]==='E'&&w[1]>43})[0][1];
var DA=tEra+.80,F1=tPre-.55,F2=tSan-.72,F3=tCul-.75,F4=tMit-.55,DB=tA2-.42,FH=1700;
function prepara(){g=C.K.g;function p(o){return C.persona(o)}
 function spighe(x){for(var i=0;i<9;i++)T(function(){var a=lerp(-1.25,1.25,i/8);g.translate(221+Math.sin(a)*92,126-Math.cos(a)*66);g.rotate(a);sag(P('M-11 0 C-20 -26 -10 -56 0 -66 C10 -56 20 -26 11 0 Z'),i%2?GI:'#6b9a42',7)});circ(221,64,13,RO,5);circ(186,78,10,'#f0a5b8',5);circ(256,78,10,'#f0a5b8',5)}
 var fe={tipo:'veste',c1:'#2f7a4a',c2:'#e9c65e',c3:'#c2503a',hair:'lunghi',cap:'#8a3a1c',pelle:3,extra:spighe};B.fe=p(Object.assign({occhi:'aperti'},fe));B.feG=p(Object.assign({occhi:'gioia'},fe));
 B.sc=[p({tipo:'tunica',c1:'#a8906c',c2:'#7a6448',c3:'#5a4632',hair:'ricci',cap:'#2a1712',pelle:2,occhi:'gioia',bocca:'ride'}),p({tipo:'tunica',c1:'#c29a6a',c2:'#8a6a44',c3:'#5a4632',hair:'corti',cap:'#5a3a20',barba:'#5a3a20',pelle:1,occhi:'gioia',bocca:'ride'})];
 B.scT=[p({tipo:'tunica',c1:'#a8906c',c2:'#7a6448',c3:'#5a4632',hair:'ricci',cap:'#2a1712',pelle:2,bocca:'giu',sop:1}),p({tipo:'tunica',c1:'#c29a6a',c2:'#8a6a44',c3:'#5a4632',hair:'corti',cap:'#5a3a20',barba:'#5a3a20',pelle:1})];
 B.ma=[p({tipo:'tunica',c1:'#8fb7c2',c2:'#5b8594',c3:'#3a5a68',hair:'corti',cap:'#8b8078',pelle:0,bocca:'giu',extra:function(x){sag(P('M124 130 C126 60 318 60 318 130 L316 150 C270 124 172 124 126 150 Z'),'#fffaf0',8);[0,1,2].forEach(function(i){lin([[140+i*56,122-i*4],[176+i*56,92]],'#d8cdb8',5)});T(function(){g.translate(262,232);g.rotate(-.5);box(0,-7,74,14,'#fff',5,7);circ(74,0,9,RO,4)})}}),p({tipo:'veste',c1:'#c9a0b4',c2:'#94687e',c3:'#6b4a5a',hair:'velo',cap:'#6b4a5a',pelle:3,bocca:'giu',extra:function(x){[[176,214],[262,220],[200,246],[246,252]].forEach(function(q){circ(q[0],q[1],7,'#e2675a',0)})}})];
 function cor(c){return function(x){sag(P('M142 118 L134 62 L170 88 L221 42 L272 88 L308 62 L300 118 C262 98 180 98 142 118 Z'),c,11)}}
 function elmo(c,c2){return function(x){sag(P('M126 128 C124 34 318 34 316 128 C276 104 166 104 126 128 Z'),c,12);sag(P('M146 62 C160 -14 282 -14 296 62 C262 32 180 32 146 62 Z'),c2,9)}}
 var er={tipo:'tunica',c1:'#c2503a',c2:'#7a2f2a',c3:GI,hair:'ricci',cap:'#2a1712',barba:'#2a1712',pelle:1};B.er=p(Object.assign({occhi:'aperti',extra:cor('#c98a3a')},er));B.erG=p(Object.assign({occhi:'gioia',bocca:'ride',extra:cor('#c98a3a')},er));
 B.ev=p({tipo:'tunica',c1:'#fffaf0',c2:'#24618f',c3:GI,hair:'corti',cap:'#8b8078',barba:'#8b8078',pelle:0,occhi:'aperti',extra:elmo('#d9a53a','#24618f')});
 B.ro=[p({tipo:'tunica',c1:'#fffaf0',c2:'#a83a5a',c3:GI,hair:'corti',cap:'#3a241c',hat:'alloro',pelle:1,occhi:'gioia',bocca:'ride'}),p({tipo:'veste',c1:'#e8967a',c2:'#fffaf0',c3:GI,hair:'lunghi',cap:'#2a1712',pelle:0,occhi:'gioia'})];
 // gli dei alle finestre
 B.de=[p({tipo:'tunica',c1:'#fffaf0',c2:GI,c3:GI,hair:'corti',cap:'#e6e0d6',barba:'#e6e0d6',pelle:0,occhi:'aperti',hat:'alloro'}),
  p({tipo:'tunica',c1:'#2f8a9a',c2:'#8fd0d8',c3:GI,hair:'lunghi',cap:'#5fa08a',barba:'#5fa08a',pelle:1,occhi:'gioia',extra:cor('#79c3d6')}),
  p({tipo:'tunica',c1:'#7a2f7a',c2:'#c98ad6',c3:GI,hair:'ricci',cap:'#5a2413',barba:'#5a2413',pelle:1,occhi:'gioia',bocca:'ride',extra:function(x){for(var i=0;i<11;i++)circ(130+i*18,102-Math.sin(i/10*PI)*46+(i%2)*14,16,i%3?'#7a3f9a':'#5d8a3a',5)}}),
  p({tipo:'veste',c1:'#5b7a9a',c2:'#fffaf0',c3:GI,hair:'lunghi',cap:'#3a241c',pelle:3,occhi:'aperti',extra:elmo('#c9ced6',RO)}),
  p({tipo:'tunica',c1:'#e9c65e',c2:'#c2503a',c3:'#c2503a',hair:'corti',cap:'#c8741c',pelle:0,occhi:'gioia',bocca:'ride',extra:function(x){sag(P('M130 118 C132 52 310 52 312 118 C266 100 176 100 130 118 Z'),'#8a5a34',10);[-1,1].forEach(function(m){T(function(){g.translate(221+m*88,84);g.scale(m,1);sag(P('M0 10 C30 -20 74 -40 100 -34 C84 -14 80 0 60 6 C56 18 30 26 0 20 Z'),'#fffaf0',8)})})}}),
  p({tipo:'tunica',c1:'#4a6b8a',c2:'#c9ced6',c3:'#c9ced6',hair:'lunghi',cap:'#2a1712',pelle:2,occhi:'aperti',extra:function(x){sag(P('M176 74 C170 34 210 14 236 22 C214 30 208 56 226 74 C210 88 184 88 176 74 Z'),'#f3e6b0',8)}}),
  p({tipo:'veste',c1:'#f0a5b8',c2:'#fffaf0',c3:'#e2675a',hair:'lunghi',cap:'#e0a33a',pelle:0,occhi:'gioia',extra:function(x){for(var i=0;i<7;i++)circ(144+i*26,100-Math.sin(i/6*PI)*40,14,i%2?'#e2675a':'#fff',5)}}),
  p({tipo:'tunica',c1:'#a8282a',c2:'#4a3a3a',c3:GI,hair:'corti',cap:'#2a1712',barba:'#2a1712',pelle:1,occhi:'aperti',extra:elmo('#8f9bab','#a8282a')})];
 B.nuv=C.nuvola();B.pin=C.pino();B.pio=C.pioppo();B.targa=targa('VIA','FERONIA');
 B.alb=[0,1,2].map(function(k){return spr(300,560,function(x){sag(P('M132 556 C142 440 140 360 136 280 L166 280 C162 360 164 440 176 556 Z'),'#7a4a26',11);var c=[['#4f8a3a','#6ba54c'],['#3f7a4a','#5a9a60'],['#7a9a3a','#9ab84a']][k];[[150,190,110],[84,240,76],[218,236,80],[110,120,78],[192,118,82],[150,70,64]].forEach(function(q){circ(q[0],q[1],q[2],c[0],10)});[[150,190,104],[84,240,70],[218,236,74],[110,120,72],[192,118,76],[150,70,58]].forEach(function(q){circ(q[0],q[1],q[2],c[0],0)});[[120,100,34],[196,90,30],[90,214,30],[170,176,40],[222,216,28]].forEach(function(q){circ(q[0],q[1],q[2],c[1],0)})},{m:30})});
 B.spi=spr(70,300,function(x){lin([[35,296],[35,90]],'#c98a1e',7);for(var i=0;i<6;i++)[-1,1].forEach(function(m){T(function(){g.translate(35+m*13,92-i*14);g.rotate(m*.45);sag(P('M0 10 C-12 -4 -8 -24 0 -30 C8 -24 12 -4 0 10 Z'),GI,4)})})},{m:16,ombra:.2});
 S.scatto(scena)}
/* il palazzo visto da fuori */
var FI=[[215,905],[540,905],[865,905],[215,1150],[540,1150],[865,1150],[215,1395],[865,1395]];
function facciata(t,ap,chi){box(40,830,1000,1100,'#e39a5a',14);sag(P('M4 838 L60 770 L1020 770 L1076 838 Z'),'#a8432e',13);var R=L.rng(4),i;for(i=0;i<26;i++){g.fillStyle='rgba(120,50,20,.10)';g.beginPath();g.ellipse(80+R()*920,880+R()*900,30+R()*70,14+R()*30,R()*3,0,TAU);g.fill()}g.fillStyle='#fbf1da';[1112,1357,1604].forEach(function(y){g.fillRect(40,y,1000,12)});
 FI.forEach(function(q,i){var a=ap(i);T(function(){g.translate(q[0],q[1]);box(-82,-10,164,186,'#3a2a4a',10);if(a>.02)T(function(){g.beginPath();g.rect(-82,-10,164,186);g.clip();g.fillStyle='#ffe2a0';g.fillRect(-82,-10,164,186)});
   if(a>.3&&chi)T(function(){g.beginPath();g.rect(-160,-140,320,316);g.clip();chi(i,E.back(clamp((a-.3)/.7)))});
   [-1,1].forEach(function(m){T(function(){g.translate(m*82,0);g.scale(lerp(-1,.62,a)*m,1);box(0,-12,80,190,'#2f7a5a',6);for(var k=0;k<9;k++){g.fillStyle='rgba(0,0,0,.18)';g.fillRect(8,2+k*20,64,6)}})});box(-104,176,208,18,'#fbf1da',7)})});
 // portone e citofono
 T(function(){g.translate(540,1760);sag(P('M-120 0 L-120 -300 C-120 -420 120 -420 120 -300 L120 0 Z'),'#fbf1da',10);g.fillStyle='#5a3322';g.fill(P('M-96 0 L-96 -296 C-96 -390 96 -390 96 -296 L96 0 Z'));lin([[0,0],[0,-366]],'#3a2014',7);circ(18,-170,9,GI,4)});citofono(t,745,1590);
 C.striscia(-300,1400,1752,600,'#b9a58c',C.ondina(300,3,1));C.striscia(-300,1400,1850,600,'#9a8872',C.ondina(300,3,2))}
function citofono(t,x,y){T(function(){g.translate(x,y);box(-62,-96,124,190,'#c9ced6',7,10);g.fillStyle='#4a4a54';for(var i=0;i<4;i++)g.fillRect(-34,-82+i*7,68,3);[['FERONIA',1],['?',0],['?',0],['?',0]].forEach(function(q,i){var yy=-44+i*34,on=q[1]&&t>tEra-.1;g.fillStyle=on?'#ffe59a':'#fffaf0';g.beginPath();g.roundRect(-50,yy,74,25,4);g.fill();txt(q[0],-13,yy+18,15,INK,{f:'Osw',max:68});circ(40,yy+12,on?9:10,on?RO:'#8f9bab',3)})})}
function cieloF(t,c1,c2){C.raggi(c1,c2,540,700,t*.03,18,-700,-900,2500,3200);sole(880,520,96,'#fff3c8');[[190,560,.75],[620,470,.5]].forEach(function(n,i){C.put(B.nuv,n[0]+Math.sin(t*.4+i*2)*30,n[1],{k:n[2]})});C.striscia(-300,1400,1240,700,'#8fb27a',C.ondina(190,30,.5))}
/* portoni che si chiudono e si riaprono */
function porte(t,T_){var u=(t-T_)/.42;if(u<=-1||u>=1)return;var k=1-E.i(Math.abs(u));[-1,1].forEach(function(m){T(function(){g.translate(540+m*lerp(640,0,k),0);g.scale(m,1);g.fillStyle='rgba(28,10,30,.4)';g.fillRect(-16,-40,620,2000);box(0,-40,640,2000,'#5a3322',12);[[60,120],[60,760],[60,1400]].forEach(function(q){box(q[0],q[1],440,q[1]>1300?400:560,'#6b3f2a',7,14);box(q[0]+36,q[1]+36,368,(q[1]>1300?400:560)-72,'#4a2818',0,10)});circ(34,1010,24,GI,8)})})}
/* un piano: stanza tra due solai */
function piano(i,c,c2,num,f){T(function(){g.translate(0,-FH*i);g.fillStyle=c;g.fillRect(-200,218,1480,1420);if(c2){g.fillStyle=c2;for(var k=0;k<16;k++)g.fillRect(-200+k*96,218,46,1420)}f();
  [-1,1].forEach(function(m){T(function(){g.translate(540+m*560,0);box(-34,96,68,1720,'#c98a5a',9)})})});solaio(i,num)}
function solaio(i,num){T(function(){g.translate(0,-FH*i);var k;box(-240,96,1560,124,'#c98a5a',10);for(k=0;k<20;k++){g.fillStyle=k%2?'#b5703f':'#d99c6a';g.fillRect(-230+k*78,104,70,46);g.fillStyle=k%2?'#d99c6a':'#b5703f';g.fillRect(-192+k*78,160,70,48)}
  T(function(){g.translate(120,158);circ(0,0,46,GI,9);txt(num,0,21,58,INK,{})})})}
function pavimento(c,c2){g.fillStyle=c;g.fillRect(-200,1590,1480,230);g.fillStyle=BO;g.fillRect(-200,1582,1480,9);g.fillStyle=c2;for(var i=0;i<12;i++){g.beginPath();g.moveTo(540+(i-6)*120,1590);g.lineTo(540+(i-6)*150,1810);g.lineTo(552+(i-6)*150,1810);g.lineTo(546+(i-6)*120,1590);g.fill()}}
function anelli(x0,y0,x1,y1,n,rot){for(var i=0;i<n;i++){var u=(i+.5)/n;T(function(){g.translate(lerp(x0,x1,u),lerp(y0,y1,u)+Math.sin(u*PI)*26);g.rotate((i%2?.2:1.2)+(rot||0));g.strokeStyle=BO;g.lineWidth=17;g.beginPath();g.ellipse(0,0,19,12,0,0,TAU);g.stroke();g.strokeStyle='#8f9bab';g.lineWidth=9;g.stroke()})}}
function catenaRotta(t,t0,x,y,s){var u=t-t0;if(u<0||u>1.3)return;var R=L.rng(s||3);for(var i=0;i<12;i++){var a=-PI*(.08+.84*R()),v=350+R()*620;T(function(){g.translate(x+Math.cos(a)*v*u,y+Math.sin(a)*v*u+1300*u*u);g.rotate(u*9+i);g.strokeStyle=BO;g.lineWidth=16;g.beginPath();g.arc(0,0,17,.4,TAU-.5);g.stroke();g.strokeStyle='#8f9bab';g.lineWidth=9;g.stroke()})}}
function scena(t){
 if(t<DA||t>=DB){var fin=t>=DB,zi=fin?1:key([[0,1],[tMa-.15,1.03,'sine'],[tMa+.3,4.0,'io'],[DA,4.4]],t),zx=fin?540:key([[tMa-.15,540],[tMa+.3,745,'io']],t),zy=fin?960:key([[tMa-.15,960],[tMa+.3,1590,'io']],t);
  cam(t,{x:zx,y:zy,z:fin?[[DB,1.12],[tMol,1.0,'io'],[DUR,1.02,'sine']]:zi},function(){cieloF(t,fin?'#f3c46a':'#8fcadb',fin?'#f7d183':'#a0d5e3');
   facciata(t,function(i){return fin?clamp((t-(tMol-.35+[1,4,0,5,2,3,6,7].indexOf(i)*.17))/.4):i===1?clamp((t-0+.6)/.4):0},function(i,q){
     if(!fin||i===1){C.attore(t>tVor||t<tMa?B.feG:B.fe,0,lerp(560,356,q),430,{b1:2.6+Math.sin(t*5)*.2,b2:-.5+Math.sin(t*5+1)*.2,l:150});return}
     var k=[0,-1,1,2,3,4,5,6][i];C.attore(B.de[k],0,lerp(560,356,q),430,{b1:i%2?2.6+Math.sin(t*6+i)*.2:2.0,b2:i%2?1.1:-.5+Math.sin(t*6+i)*.2,l:150,mano:function(gg,m1,m2){if(!m2)return;T(function(){g.translate(m2[0],m2[1]);if(k===0)sag(P('M10 -190 L-46 -70 L-6 -76 L-40 40 L56 -104 L14 -100 L54 -190 Z'),GI,12);if(k===1){lin([[0,110],[0,-120]],GI,15);lin([[-54,-190],[-54,-120],[54,-120],[54,-190]],GI,14);lin([[0,-120],[0,-206]],GI,14)}if(k===5){g.strokeStyle=BO;g.lineWidth=24;g.beginPath();g.arc(-40,0,120,-1.1,1.1);g.stroke();g.strokeStyle='#8a5a34';g.lineWidth=13;g.stroke()}})}})});
   // lo schiavo liberato esulta davanti al portone
   if(!fin){var s=su(t,tSch-.35,tMa-.05);if(s>0){C.attore(t<tLi?B.scT[0]:B.sc[0],250,1830-(t>tLi?Math.abs(Math.sin((t-tLi)*7))*50:0),560,{sy:s,b1:t<tLi?2.0:2.7,b2:t<tLi?1.1:-.45});if(t<tLi)anelli(140,1612,372,1612,7);catenaRotta(t,tLi,255,1600,4)}}
   else{[[150,0],[930,1]].forEach(function(q){C.attore(B.sc[q[1]],q[0],1880,430,{sy:su(t,tE+q[1]*.15),b1:2.6+Math.sin(t*6)*.2,b2:-.5+Math.sin(t*6)*.2})})}
  });
 }else{
  var cy=key([[DA,960],[F1-.42,960],[F1+.42,960-FH,'io'],[F2-.42,960-FH],[F2+.42,960-FH*2,'io'],[F3-.42,960-FH*2],[F3+.42,960-FH*3,'io'],[F4-.42,960-FH*3],[F4+.42,960-FH*4,'io'],[DB,960-FH*4]],t);
  var sh=trema(t,tUcc,.3,9),s2=trema(t,tT3,.3,9),s3=trema(t,tVol,.35,12);
  cam(t,{y:cy,x:540+sh[0]+s2[0]+s3[0],z:1},function(){g.fillStyle='#8a5236';g.fillRect(-300,cy-1000,1700,2000);function vis(i){return Math.abs(cy-(960-FH*i))<1500}
   /* interno 1 · boschi e raccolti */
   if(vis(0))piano(0,'#f0d9a0','rgba(217,150,80,.16)','1',function(){box(120,560,230,280,'#9fd4e0',12);lin([[235,560],[235,840]],BO,9);sole(300,640,34);box(730,560,230,280,'#9fd4e0',12);lin([[845,560],[845,840]],BO,9);pavimento('#b5743e','rgba(60,25,10,.25)');
     [[90,1,1.7],[1000,0,1.75],[250,2,1.35],[850,1,1.4],[-10,0,1.5]].forEach(function(q,i){C.put(B.alb[q[1]],q[0],1610,{k:q[2],sy:su(t,tBos-.3+i*.08),sk:Math.sin(t*1.4+i)*.02})});
     for(var i=0;i<15;i++)C.put(B.spi,40+i*72,1840,{k:1.25+(i%3)*.15,sy:su(t,tRac-.4+i*.03),sk:Math.sin(t*2+i)*.06});
     C.attore(t>tBos-.2?B.feG:B.fe,540,1745,930,{sy:su(t,DA+.1),b1:t>tPrt?-2.55+Math.sin(t*4)*.08:2.0,b2:t>tPrt?-.6+Math.sin(t*4)*.08:1.05,r:Math.sin(t*1.8)*.012})});
   /* interno 2 · malati e schiavi */
   if(vis(1))piano(1,'#bfe0d8','rgba(80,150,140,.14)','2',function(){box(330,650,420,130,'#fffaf0',10,12);txt('SALA D’ATTESA',540,738,62,'#2f6b5a',{f:'Osw',max:380});pavimento('#e6ddc8','rgba(60,40,30,.16)');for(var i=0;i<3;i++){box(70+i*170,1420,140,26,'#c2503a',7,8);box(70+i*170,1240,140,150,'#c2503a',7,14);lin([[84+i*170,1446],[84+i*170,1600]],'#4a4a54',9);lin([[196+i*170,1446],[196+i*170,1600]],'#4a4a54',9)}
     var via=E.i(seg(t,tSc2-.45,tSc2-.05));if(via<1)[[140,0,tMal-.45],[375,1,tMal-.3]].forEach(function(q,i){C.attore(B.ma[q[1]],q[0]-via*620,1735,840,{sy:su(t,q[2]),b1:2.0,b2:.95,r:Math.sin(t*2+i)*.03,passo:via>0?t*9:0})});
     if(t>tSc2-.3){var ok=t>tLib-.02;[[140,0],[400,1]].forEach(function(q,i){C.attore((ok?B.sc:B.scT)[q[1]],q[0],1745-(ok?Math.abs(Math.sin((t-tLib)*7+i))*60:0),820,{sy:su(t,tSc2-.25+i*.12),b1:ok?2.75:2.05,b2:ok?-.4:1.05})});if(!ok&&t>tSc2+.1)anelli(60,1435,480,1435,12);catenaRotta(t,tLib,150,1420,5);catenaRotta(t,tLib,390,1420,8)}
     C.attore(B.feG,825,1745,930,{sy:su(t,F1+.05),b1:-2.75+Math.sin(t*3)*.05,b2:-.7+Math.sin(t*3)*.05});for(i=0;i<9;i++){var u=((t*.7+i*.21)%1);T(function(){g.translate(650-u*420,1230+Math.sin(u*7+i)*60-u*60);g.scale(1-u*.6,1-u*.6);g.rotate(u*5+i);sag(P('M0 -28 L7 -7 L28 0 L7 7 L0 28 L-7 7 L-28 0 L-7 -7 Z'),'#fff3b0',5)})}});
   /* interno 3 · il bosco sacro */
   if(vis(2))piano(2,'#2f4a3a','rgba(20,40,30,.25)','3',function(){sole(800,560,84,'#f3e6b0');for(var i=0;i<8;i++)C.put(B.alb[i%3],-20+i*155,1560,{k:1.5+(i%2)*.22,sk:Math.sin(t*1.2+i)*.015});C.striscia(-200,1280,1560,260,'#4f7a3a',C.ondina(150,10,1));
     // l'altare con il fumo
     T(function(){g.translate(790,1690);g.scale(1,su(t,tSan-.3));box(-120,-40,240,46,'#e3d6bb',9);box(-90,-220,180,190,'#efe4cf',9);box(-120,-256,240,44,'#fbf1da',9);circ(0,-130,34,'#c98a5a',6);[-34,0,34].forEach(function(z,i){fiamma0(z,-256,.42,t,i)})});if(t>tSan)for(i=0;i<5;i++){var u=((t*.45+i/5)%1);circ(790+Math.sin(u*6+i)*22,1390-u*480,18+u*46,'rgba(253,246,230,'+(.6*(1-u))+')',0)}
     C.attore(B.fe,370,1735,930,{sy:su(t,F2+.05),b1:2.2,b2:t>tSan?-.35+Math.sin(t*3)*.05:1.0});[[60,1],[1010,0],[170,2]].forEach(function(q,i){C.put(B.alb[q[1]],q[0],1840,{k:1.55,sy:su(t,tBo2-.35+i*.1),sk:Math.sin(t*1.4+i)*.02})});
     T(function(){var a=su(t,tCap-.35);if(a<=0)return;g.translate(620,1800);g.scale(1,a);box(-9,-300,18,300,'#7a5a3a',7);C.strip('Capena',0,-320,92,{bg:'#fbf1da',r:-.03})});
     var R=L.rng(8);for(i=0;i<16;i++){var X=R()*1080,Y=620+R()*900;circ(X+Math.sin(t*1.3+i)*24,Y+Math.cos(t*1.1+i)*18,6,'rgba(255,240,150,'+(.4+.6*Math.abs(Math.sin(t*2+i)))+')',0)}});
   /* interno 4 · arriva a Roma */
   if(vis(3))piano(3,'#f0b890','rgba(200,90,50,.12)','4',function(){box(90,470,900,700,'#8fcadb',14);T(function(){g.beginPath();g.rect(90,470,900,700);g.clip();C.raggi('#8fcadb','#a0d5e3',540,820,t*.03,16,0,400,1100,800);sole(250,620,60);C.striscia(60,1020,1030,200,'#8fb27a',C.ondina(130,26,.4));[[360,1],[640,1.25],[880,.85]].forEach(function(q,i){T(function(){g.translate(q[0],1130);g.scale(q[1]*su(t,tRom-.35+i*.1),q[1]*su(t,tRom-.35+i*.1));sag(P('M-110 -170 L0 -226 L110 -170 Z'),'#e9d9bc',8);box(-106,-172,212,22,'#f1e6d2',6);for(var k=0;k<5;k++)box(-98+k*45,-150,18,140,'#fbf1da',5);box(-116,-14,232,20,'#e9d9bc',6)})});C.put(B.pin,170,1130,{k:.7});C.put(B.pin,985,1130,{k:.8})});lin([[540,470],[540,1170]],BO,13);pavimento('#a8653e','rgba(60,25,10,.25)');
     var fx=key([[tCul-.2,-180],[tRom-.05,420,'sine']],t);C.attore(t>tRom?B.feG:B.fe,fx,1745,930,{sy:su(t,F3+.1),passo:t<tRom?t*8:0,b1:2.0,b2:t>tRom?-.55+Math.sin(t*5)*.12:1.1,mano:function(gg,m1,m2){if(m1)valigia(m1[0],m1[1]+100,1.1,.02,'#8a4a2f')}});
     [[770,0],[960,1]].forEach(function(q,i){C.attore(B.ro[q[1]],q[0],1755,800,{sy:su(t,tRom-.2+i*.12),b1:-2.6+Math.sin(t*7+i)*.2,b2:-.6+Math.sin(t*7+i)*.2})})});
   for(var z=0;z<5;z++)if(!vis(z)&&Math.abs(cy-(960-FH*z))<2700)solaio(z,String(z+1));
   /* interno 5 · Erilo, tre corpi e tre anime */
   if(vis(4))piano(4,'#6a4a7a','rgba(30,10,50,.20)','5',function(){T(function(){g.translate(540,730);box(-300,-190,600,330,'#8a5aa0',11,20);txt('ERILO',0,30,190,'rgba(255,255,255,.18)',{f:'Osw'})});pavimento('#4a3258','rgba(0,0,0,.22)');
     var ap=E.back(seg(t,tT1-.05,tCor+.2)),pos=[540,lerp(540,250,ap),lerp(540,830,ap)],mor=[tVol,tUcc,tT3];if(t>tCosi-.1){var q=E.io(seg(t,tCosi-.1,tCosi+.4));pos=[lerp(540,370,q),lerp(250,140,q),lerp(830,600,q)]}
     var es=su(t,tEri-.4);[1,2,0].forEach(function(i){if(i&&t<tT1-.05)return;var m=mor[i],giu=t>m?Math.max(.05,1-E.i(seg(t,m,m+.35))*.95):1;C.attore(t>tAni&&t<tCosi?B.erG:B.er,pos[i],1755-(i?18:0),i?800:850,{sy:es*giu,b1:t>tT2-.1&&t<tCosi+.3?2.6+Math.sin(t*6+i)*.2:2.0,b2:t>tT2-.1&&t<tCosi+.3?-.5+Math.sin(t*6+i)*.2:t>tEva?-.2+Math.sin(t*12+i)*.25:1.1,sy0:0});
       // l'anima: un fantasmino di carta
       var a=t>m?1:E.back(seg(t,tT2-.05+i*.14,tT2+.25+i*.14))*(t>tCosi?1-E.i(seg(t,tCosi-.1,tCosi+.2)):1),dy=t>m?-E.i(seg(t,m+.1,m+1.1))*900:0;if(a>0&&t>tT2-.1&&(t<tCosi+.25||t>m+.05))T(function(){g.translate(pos[i]+Math.sin(t*3+i)*12,(t>m?1330:838-(i?-30:0))+dy);g.scale(a,a);sag(P('M-46 50 C-56 -30 -40 -70 0 -72 C40 -70 56 -30 46 50 L24 30 L0 52 L-24 30 Z'),'#fffdf6',10);[-15,15].forEach(function(z){circ(z,-22,7,INK,0)});g.strokeStyle=INK;g.lineWidth=5;g.beginPath();t>m?g.arc(0,8,9,PI,TAU):g.arc(0,-4,10,.2,PI-.2);g.stroke()})});
     // la madre, poi Evandro
     var fm=su(t,tMad-.4,tCosi+.1);if(fm>0)C.attore(B.feG,t<tT1-.1?230:lerp(230,60,seg(t,tT1-.1,tCor)),1745,t<tT1-.1?930:lerp(930,760,seg(t,tT1-.1,tCor)),{sy:fm,b1:2.2,b2:-.35+Math.sin(t*4)*.1});
     var ev=su(t,tEva-.4);if(ev>0){var colpo=[tUcc,tT3,tVol].reduce(function(a,m){return a+(t>m-.16&&t<m+.16?1-Math.abs(t-m)/.16:0)},0);C.attore(B.ev,900-colpo*90,1755,900,{sy:ev,b1:lerp(-2.2,-3.05,colpo),b2:.9,mano:function(gg,m1,m2){if(m1)T(function(){g.translate(m1[0],m1[1]);g.rotate(lerp(-.55,-1.5,colpo));sag(P('M-16 -30 L-14 -250 L0 -286 L14 -250 L16 -30 Z'),'#d9b27a',9);box(-46,-36,92,20,'#8a5a34',7,8);box(-11,-22,22,62,'#6b3a24',6)})}})}
     [[tUcc,'1!',140],[tT3,'2!',680],[tVol,'3!',370]].forEach(function(q,i){var a=seg(t,q[0]-.03,q[0]+.12)*(1-seg(t,q[0]+(i===2?.85:.5),q[0]+(i===2?1:.68)));if(a>0)C.strip(q[1],q[2],1010,190,{a:a,bg:[GI,'#f0932b',RO][i],c:i===2?'#fff6dc':INK,r:[-.08,.06,-.04][i]})})});
  });}
 porte(t,DA);porte(t,DB);
 /* scritte */
 var v=E.i(seg(t,tPro-.4,tPro));if(v<1)T(function(){g.translate(0,-v*900);C.strip('Pietralata',540,408,100,{r:-.03});C.lettere('LA DEA DELLA',540,568,116,[RO,BL,'#2f7a4a'],{max:800,st:1.04,t:t,balla:1});C.lettere('PORTA ACCANTO',540,702,116,[BL,RO,'#2f7a4a'],{max:900,st:1.03,t:t,balla:1})});
 targh(t,'gli schiavi',480,440,116,tSch-.1,tVia-.12,{r:-.025});targh(t,'liberati!',600,565,124,tLi-.05,tVia-.12,{bg:GI,r:.02});
 var a=E.back(seg(t,tVia-.12,tVia+.4)),b=E.i(seg(t,tMa-.2,tMa+.1));if(t>tVia-.12&&b<1)T(function(){g.translate(540,lerp(-400,440,a)-b*900);g.rotate(Math.sin((t-tVia)*5)*.05*Math.exp(-(t-tVia)*1.2));C.put(B.targa,0,170,{k:.86})});
 targh(t,'dea dei boschi',500,440,110,tBos-.1,F1-.25,{r:-.02});targh(t,'e dei raccolti',590,560,110,tRac-.15,F1-.25,{bg:GI,r:.02});
 targh(t,'i malati',540,440,124,tMal-.1,tSc2-.15,{f:'Fel',it:1,r:-.02});targh(t,'gli schiavi',480,440,112,tSc2,F2-.25,{r:-.02});targh(t,'liberi!',600,565,136,tLib-.05,F2-.25,{bg:RO,c:'#fff6dc',r:.03});
 targh(t,'un bosco sacro',540,440,110,tBo2-.1,F3-.25,{r:-.02});targh(t,'Lucus Feroniae',560,560,104,tLuc-.05,F3-.25,{f:'Fel',it:1,bg:GI,r:.015});
 targh(t,'arriva a Roma',540,440,112,tArr,F4-.25,{r:-.02});targh(t,'III secolo a.C.',560,560,104,tTer-.05,F4-.25,{f:'Fel',it:1,bg:RO,c:'#fff6dc',r:.015});
 targh(t,'suo figlio Erilo',540,440,108,tEri-.2,tCosi-.1,{f:'Fel',it:1,r:-.02});targh(t,'tre corpi',290,570,84,tT1,tCosi-.1,{bg:GI,r:-.02});targh(t,'tre anime',780,582,84,tT2,tCosi-.1,{bg:RO,c:'#fff6dc',r:.025});targh(t,'il re Evandro',540,440,112,tEva-.1,tUcc-.12,{r:-.02});targh(t,'ucciso tre volte',540,440,112,tT3,DB-.05,{bg:INK,c:'#fff6dc',r:-.02});
 targh(t,'gli altri vicini',540,440,118,tMol-.1,tE-.12,{r:-.02});targh(t,'romani e greci',560,565,96,W('romane')-.05,tE-.12,{bg:GI,r:.02});
 if(t>tE-.05)domanda(t,[['Quale dio',tQua],['vorresti come',tVor],['vicino di casa?',tVic]],tCas+.75,440,106);
 S.anello(t,DUR)}
function fiamma0(x,y,s,t,i){var f=1+.16*Math.sin(t*13+i*2);T(function(){g.translate(x,y);g.scale(s,s*f);sag(P('M-60 0 C-96 -70 -40 -110 -34 -190 C10 -150 6 -110 26 -96 C34 -120 40 -140 38 -160 C92 -100 88 -40 60 0 Z'),i%2?'#f0632a':'#e2332b',16);g.fillStyle=GI;g.fill(P('M-34 0 C-52 -44 -14 -66 -8 -110 C26 -76 48 -40 32 0 Z'))})}
C.avvia(DUR,prepara,scena,{segui:tFe+.4,max:22,muti:function(w){return w[1]>=tE-.05}});
})();
