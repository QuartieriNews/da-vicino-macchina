// Viaggio «Sotto»: dalla strada si scende sottoterra, stanza dopo stanza, e alla fine si risale. Si aggiunge dopo sotto.js e attrezzi.js.
/* VIAGGIO.fai({DUR, tappe:[{T:arrivo in secondi, f:function(t){disegna in coordinate di schermo 1080x1920}, su:1 (in superficie) | c1,c2 (luce della stanza), z:ingrandimento, cy:centro del disegno (900), s:scala del disegno nella stanza (.93; di meno se una scritta esce dai bordi), liscia}],
   cols:[[0..1,colore]] terra, bordo:colore delle stanze, seme, reperti:['anfora','osso','moneta','conchiglia','chiave','vaso','ammonite','stivale','tubo','lisca'], marciapiede:colore, strada:quota del marciapiede (676 = a schermo 1576; 900-930 se i personaggi hanno i piedi in basso), sopra:function(t){scritte in coordinate di schermo}, anni:[[t0,t1,tf,da,a]], talpa:0|1})
   restituisce scena(t). La prima e l'ultima tappa di solito hanno su:1. */
window.VIAGGIO=(function(){var L=LAB,E=L.E,seg=L.seg,key=L.key,clamp=L.clamp,lerp=L.lerp,C=CARTA,P=C.P,S=SOTTO,V=S.V,TAU=Math.PI*2,PI=Math.PI,BO='#fdf6e6',INK='#1c1016',g;
var {cerchio,rr,poli,forma,pieno,linea,con}=AT;
function reperto(n,x,y,k,r){con(x,y,{k:k,r:r},function(){
 if(n==='anfora'){forma(P('M-26 -86 L26 -86 L20 -58 C70 -30 60 40 0 96 C-60 40 -70 -30 -20 -58 Z'),'#c2703a',10,0);g.strokeStyle='#c2703a';g.lineWidth=11;g.beginPath();g.moveTo(-22,-74);g.quadraticCurveTo(-72,-70,-48,-16);g.moveTo(22,-74);g.quadraticCurveTo(72,-70,48,-16);g.stroke();pieno(P('M-46 -8 L46 -8 L42 14 L-42 14 Z'),'#2a1a1c')}
 else if(n==='osso'){linea([-52,0,52,0],BO,34);linea([-52,0,52,0],'#e9dcc0',22);[[-58,-13],[-58,13],[58,-13],[58,13]].forEach(function(q){pieno(cerchio(q[0],q[1],19),'#e9dcc0')})}
 else if(n==='moneta'){forma(cerchio(0,0,42),'#e0a53a',9,0);g.strokeStyle='#a8701c';g.lineWidth=5;g.stroke(cerchio(0,0,31));pieno(poli([-10,14,-10,-16,0,-24,10,-16,10,14]),'#a8701c')}
 else if(n==='conchiglia'){forma(P('M0 50 C-76 30 -70 -50 0 -54 C70 -50 76 30 0 50 Z'),'#f0c0a8',9,0);for(var i=-3;i<4;i++)linea([0,44,i*17,-40+Math.abs(i)*8],'#c98a72',4)}
 else if(n==='chiave'){g.strokeStyle=BO;g.lineWidth=30;g.stroke(cerchio(-46,0,26));g.strokeStyle='#8a94a6';g.lineWidth=15;g.stroke(cerchio(-46,0,26));linea([-20,0,66,0],'#8a94a6',15);linea([46,0,46,26],'#8a94a6',13);linea([64,0,64,20],'#8a94a6',13)}
 else if(n==='vaso'){forma(P('M-46 -50 L46 -50 C30 -20 62 20 34 60 L-34 60 C-62 20 -30 -20 -46 -50 Z'),'#7a4a3c',9,0);linea([-40,4,-20,-10,0,4,20,-10,40,4],'#f3b73b',7)}
 else if(n==='ammonite'){forma(cerchio(0,0,54),'#b9a58a',9,0);g.strokeStyle='#7a6448';g.lineWidth=8;g.beginPath();for(i=0;i<70;i++){var a=i*.27,q=46-i*.62;g.lineTo(Math.cos(a)*q,Math.sin(a)*q)}g.stroke()}
 else if(n==='stivale'){forma(P('M-30 -70 L20 -70 L20 10 L64 26 L64 56 L-30 56 Z'),'#5a4636',9,0);pieno(rr(-30,-54,50,10),'#8a6a4a')}
 else if(n==='tubo'){linea([-600,0,600,0],BO,50);linea([-600,0,600,0],'#7a8494',36);linea([-600,-9,600,-9],'rgba(255,255,255,.3)',7);[-300,-60,220].forEach(function(q){forma(rr(q-15,-30,30,60,5),'#5a6474',7,0)})}
 else if(n==='lisca'){linea([-50,0,46,0],'#e9dcc0',8);for(i=0;i<5;i++)linea([-30+i*15,-20+i*2,-22+i*15,0,-30+i*15,20-i*2],'#e9dcc0',6);pieno(P('M46 -22 L84 0 L46 22 Z'),'#e9dcc0');pieno(poli([-50,0,-74,-20,-74,20]),'#e9dcc0')}})}
/* la talpa con la torcia, che segue la telecamera */
function talpa(x,y,k,t,su){con(x,y,{k:k,sx:su?-1:1},function(){g.save();g.globalAlpha=.30;g.fillStyle='#fff0b0';g.beginPath();g.moveTo(70,-30);g.lineTo(300,-130);g.lineTo(300,90);g.fill();g.restore();forma(P('M-92 40 C-112 -40 -60 -92 10 -88 C74 -84 104 -40 100 40 Z'),'#4a3f4c',12);forma(cerchio(96,-16,17),'#f0a0a8',8,0);pieno(cerchio(48,-36,9),INK);pieno(cerchio(51,-39,3),'#fff');for(var i=-1;i<2;i++)linea([84,-2+i*7,126,4+i*13],'rgba(253,246,230,.8)',3);forma(P('M-34 -70 C-34 -126 52 -126 56 -72 Z'),'#f3b73b',9,0);pieno(rr(-42,-78,106,11,4),'#d98a1a');pieno(cerchio(50,-88,10),'#fffbe0');var b=Math.sin(t*9)*8;forma(P('M-30 '+(28+b)+' C-44 '+(60+b)+' 0 '+(66+b)+' 4 '+(34+b)+' Z'),'#f0a0a8',7,0);forma(P('M44 '+(28-b)+' C32 '+(60-b)+' 76 '+(66-b)+' 78 '+(34-b)+' Z'),'#f0a0a8',7,0)})}
function verme(x,y,k,t){con(x,y,{k:k},function(){var a=[];for(var i=0;i<12;i++)a.push(-70+i*13,Math.sin(i*.9+t*5)*11);linea(a,BO,26);linea(a,'#e08a8a',16);pieno(cerchio(a[22]+3,a[23]-3,3.5),INK)})}
function fai(o){var N=o.tappe.length,TA=o.tappe,cols=o.cols||[[0,'#a5683c'],[.25,'#7c452f'],[.6,'#55303a'],[1,'#33203a']],prof=0,Y0=o.strada||676,CAM=[],i,R=L.rng(o.seme||7),TU,RE=[],W=500,H=600;
 TA.forEach(function(q,i){q.z=q.z||(q.su?1:.9);q.cy=q.cy||900;if(q.su){q.x=0;q.y=0}else{prof++;q.x=[0,420,-380,300,-420,360][prof%6];q.y=prof*1900+Y0-676;q.p=S.sala(q.x,q.y,W,H,3+i*2)}});var FON=prof*1900+1500+Y0-676;
 TA.forEach(function(q,i){var a=i?q.T+.42:0,b=i<N-1?TA[i+1].T-.42:o.DUR;if(i)CAM.push([a,[q.x,q.y,q.z],'io']);else CAM.push([0,[q.x,q.y,q.z]]);if(b-a>.4)CAM.push([b,[q.x,q.y,q.z*(i===N-1&&q.su?1:q.su?1.03:1.06)],'sine'])});
 var sotto=TA.filter(function(q){return!q.su});
 function galleria(){var p=new Path2D();p.moveTo(0,Y0+229);var px=0,py=Y0+229;sotto.forEach(function(q){p.bezierCurveTo(px,py+500,q.x,q.y-H-520,q.x,q.y-H+60);p.moveTo(q.x,q.y+H-60);px=q.x;py=q.y+H-60});TU=p}
 for(i=0;i<Math.floor(prof*9);i++){var rx=(R()-.5)*1500,ry=Y0+324+R()*(prof*1900);if(sotto.every(function(q){return Math.abs(rx-q.x)>W+110||Math.abs(ry-q.y)>H+110}))RE.push([rx,ry,(o.reperti||['anfora','osso','moneta','ammonite','vaso'])[i%(o.reperti||[1,2,3,4,5]).length],.8+R()*.5,(R()-.5)*1.6])}
 sotto.forEach(function(q,j){[[-250,H+150],[220,H+200],[-90,H+330],[330,H+380],[-380,H+330]].forEach(function(z,m){RE.push([q.x+z[0]+(R()-.5)*60,q.y+z[1],(o.reperti||['anfora','osso','moneta','ammonite','vaso'])[(j*5+m)%(o.reperti||[1,2,3,4,5]).length],.85+R()*.45,(R()-.5)*1.4])})});
 /* disegna una scena di schermo dentro la sua cornice */
 function dentro(q,t){var s={x0:V.x0,x1:V.x1,y0:V.y0,y1:V.y1,z:V.z,c:V.c};V.x0=-200;V.x1=1280;V.y0=-200;V.y1=2120;V.z=1;g.save();var ds=q.s||(q.su?1:(o.scala||.93));g.scale(ds,ds);g.translate(-540,-q.cy);q.f(t);g.restore();for(var k in s)V[k]=s[k]}
 function attiva(i,t){return t>TA[i].T-.5&&(i===N-1||t<TA[i+1].T+.55)}
 return function(t){g=C.K.g;AT.tempo(t);var cam=key(CAM,t),su=TA[0].su&&t<TA[1].T+.5?0:N-1;
  g.fillStyle='#33203a';g.fillRect(0,0,1080,1920);
  S.vista(CAM,t,function(){
   if(!TU)galleria();
   /* la strada */if(V.y0<Y0+224){var q=TA[su];if(q.su&&attiva(su,t)){g.save();g.beginPath();g.rect(-900,-1100,1800,1124+Y0);g.clip();dentro(q,t);g.restore()}}
   S.suolo(Y0+24,FON,cols,function(x){return Math.sin(x/190)*8},{st:430});
   if(V.y0<Y0+224){pieno(rr(V.x0-40,Y0,V.x1-V.x0+80,56),o.marciapiede||'#cbb9a6');pieno(rr(V.x0-40,Y0,V.x1-V.x0+80,12),'rgba(255,255,255,.35)');for(var X=Math.floor(V.x0/170)*170;X<V.x1+170;X+=170)pieno(rr(X,Y0+4,6,50),'rgba(60,40,40,.35)')}
   RE.forEach(function(r){if(r[1]>V.y0-120&&r[1]<V.y1+120)reperto(r[2],r[0],r[1],r[3],r[4])});
   S.buco(TU,230,{b:o.bordo||'#c08a56'});if(V.y0<Y0+224){con(0,Y0+66,{},function(){forma(P('M-150 0 C-150 -36 150 -36 150 0 C150 36 -150 36 -150 0 Z'),'#5a6474',12,0);pieno(cerchio(0,0,118,20),'#2c1720')});con(210,Y0+40,{r:-.5},function(){forma(cerchio(0,0,86,22),'#7a8494',9,0);for(var i=-2;i<3;i++)linea([i*26,-14,i*26,14],'#5a6474',6)})}
   TA.forEach(function(q,i){if(q.su||!S.vede(q.y-H-150,q.y+H+150))return;S.stanza({x:q.x,y:q.y,w:W,h:H,p:q.p,c1:q.c1||'#f3d9a0',c2:q.c2||'#c98a4a',b:o.bordo,liscia:q.liscia===undefined?1:q.liscia},function(){g=C.K.g;if(attiva(i,t))dentro(q,t)})});
   sotto.forEach(function(q,j){if(!S.vede(q.y+H,q.y+H+500))return;verme(q.x+150+Math.sin(t*.7+j)*50,q.y+H+110,1,t)});
   if(o.talpa!==0){var sc=V.c[1]<(key(CAM,Math.max(0,t-.05))[1])-2,near=null;sotto.forEach(function(q){if(Math.abs(q.y-V.c[1])<700)near=q});if(near)talpa(near.x-170+Math.sin(t*1.1)*46,near.y+H+74,1.15,t,Math.cos(t*1.1)<0)}
  });
  (o.anni||[]).forEach(function(a){S.anni(t,a[0],a[1],a[2],a[3],a[4],a[5]||470)});
  if(o.sopra)o.sopra(t)}}
return{fai:fai,reperto:reperto,talpa:talpa}})();
