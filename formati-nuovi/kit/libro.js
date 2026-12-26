// Libro pop-up: tavolo, pagine, piega, volta pagina, copertina finale. Si aggiunge a carta.js.
(function(){var C=CARTA,L=LAB,E=L.E,seg=L.seg,clamp=L.clamp,lerp=L.lerp,K=C.K,TAU=Math.PI*2;
// scena in piedi sulla piega: k = quanto è aperta (0..1, con rimbalzo); y0 = altezza della piega
C.inpiedi=function(k,y0,f){var g=K.g;if(k<=.01)return;g.save();g.translate(0,y0);g.scale(1,k);g.transform(1,0,(1-Math.min(k,1))*-.10,1,0,0);g.translate(0,-y0);f();if(k<.97){}g.restore()};
// quanto è aperta la scena che va da a a b (secondi), con salita e discesa
C.apertura=function(t,a,b,su,giu){su=su||.55;giu=giu||.26;if(t<a||t>b)return 0;var p=seg(t,a,a+su),q=1-E.i(seg(t,b-giu,b));return(a<=0?1:E.back(p))*q};
// pagina che gira: da T a T+d
C.volta=function(t,T,d,c1,c2){d=d||.62;var u=(t-T)/d;if(u<=0||u>=1)return;var g=K.g,a=E.io(u)*Math.PI,x=Math.cos(a),h=Math.sin(a)*150,y=1330;g.save();var xb=540+600*x,sk=h;function foglio(dx,dy,col){g.beginPath();g.moveTo(540+dx,y+dy);g.lineTo(xb*.98+dx+10,y-sk*2.4+dy);g.lineTo(540+760*x+dx,y+590-sk*2.4+dy);g.quadraticCurveTo(540+360*x,y+540-sk*1.4+dy,540+dx,y+596+dy);g.closePath();g.fillStyle=col;g.fill()}
 foglio(0,26,'rgba(28,10,30,.28)');foglio(0,0,'#fbf1da');var gr=g.createLinearGradient(540,0,540+700*x,0);gr.addColorStop(0,'rgba(80,40,30,.45)');gr.addColorStop(.25,'rgba(80,40,30,.08)');gr.addColorStop(1,'rgba(255,255,255,.25)');foglio(0,0,gr);g.restore()};
// fondale dritto dietro la scena (la «pagina di dietro» con il cielo ritagliato)
C.fondale=function(k,c1,c2,cx,cy,rot,n){var g=K.g;C.inpiedi(k,1330,function(){g.save();g.beginPath();g.rect(-700,-900,2480,2232);g.clip();C.raggi(c1,c2,cx||540,cy||900,rot||0,n||18,-700,-1000,2500,2400);g.restore()})};
// copertina del romanzo: titolo, autore, anno (grafica nostra, non quella dell'editore)
C.copertina=function(t,T,o){var g=K.g,p=seg(t,T,T+.55);if(p<=0)return;var q=E.back(p),W=640,H=820;g.save();g.translate(540,lerp(2300,o.y||790,q));g.rotate(lerp(.5,-.03,q)+Math.sin(t*1.6)*.008);
 g.fillStyle='rgba(28,10,30,.40)';g.fillRect(-W/2+22,-H/2+34,W+16,H);g.fillStyle='#e9dcc0';g.fillRect(-W/2+8,-H/2+10,W+14,H);g.strokeStyle='#b7a47c';g.lineWidth=2;for(var i=0;i<6;i++){g.beginPath();g.moveTo(W/2+2+i*3.4,-H/2+12);g.lineTo(W/2+2+i*3.4,H/2+8);g.stroke()}
 g.fillStyle=o.c1;g.fillRect(-W/2,-H/2,W,H);g.save();g.beginPath();g.rect(-W/2,-H/2,W,H);g.clip();if(o.disegno)o.disegno(g,W,H,t);g.restore();g.fillStyle='rgba(0,0,0,.20)';g.fillRect(-W/2,-H/2,34,H);g.fillStyle='rgba(255,255,255,.16)';g.fillRect(-W/2+34,-H/2,5,H);
 var ta=seg(t,T+.35,T+.6);g.textAlign='center';C.strip(o.titolo,14,-H/2+(o.ty||150),o.sz||112,{a:ta,r:-.02});if(o.titolo2)C.strip(o.titolo2,30,-H/2+(o.ty||150)+(o.sz||112)*1.12,o.sz||112,{a:seg(t,T+.42,T+.67),r:.015});C.strip(o.autore,14,H/2-118,64,{a:seg(t,o.ta||T+.7,(o.ta||T+.7)+.25),f:'Fel',it:1,bg:C.GI,r:.012});C.strip(o.anno,14,H/2-42,44,{a:seg(t,(o.ta||T+.7)+.1,(o.ta||T+.7)+.35),f:'Fel'});g.restore()};
// token tondo di carta con dentro un disegno
C.gettone=function(x,y,r,k,rot,col,f){var g=K.g;if(k<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(k,k);g.fillStyle='rgba(28,10,30,.30)';g.beginPath();g.arc(8,13,r,0,TAU);g.fill();g.fillStyle=C.BO;g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.fillStyle=col;g.beginPath();g.arc(0,0,r*.9,0,TAU);g.fill();f(g,r);g.restore()};
// rondine: ali che battono; s=1 circa 300 px
C.rondine=function(x,y,s,rot,bat,mir){var g=K.g;g.save();g.translate(x,y);g.rotate(rot);g.scale(mir?-s:s,s);var b=bat,P=C.P;function pez(p,c){g.lineJoin='round';g.fillStyle='rgba(28,10,30,.22)';g.save();g.translate(5,10);g.fill(p);g.restore();g.strokeStyle=C.BO;g.lineWidth=11;g.stroke(p);g.fillStyle=c;g.fill(p)}
 pez(P('M-60 6 C-110 -4 -150 -34 -196 -30 C-160 -14 -140 4 -128 12 C-160 18 -190 30 -204 48 C-150 44 -100 36 -56 20 Z'),'#1b2347');
 g.save();g.translate(0,-6);g.scale(1,b);pez(P('M34 -6 C30 -70 -20 -140 -120 -176 C-90 -120 -70 -50 -34 2 Z'),'#16204a');g.restore();
 pez(P('M-70 14 C-40 -22 40 -34 84 -20 C104 -14 112 -4 134 2 C112 10 104 20 84 26 C36 40 -30 34 -70 14 Z'),'#24306a');g.fillStyle='#fbf1da';g.beginPath();g.moveTo(-50,18);g.quadraticCurveTo(10,42,78,24);g.quadraticCurveTo(20,16,-50,18);g.fill();g.fillStyle='#c2413a';g.beginPath();g.ellipse(92,12,20,12,.1,0,TAU);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(92,-6,6,0,TAU);g.fill();g.fillStyle='#120c1c';g.beginPath();g.arc(94,-6,3.6,0,TAU);g.fill();
 g.save();g.translate(6,-4);g.scale(1,-b*.9);pez(P('M34 -6 C30 -70 -20 -140 -110 -170 C-86 -116 -64 -50 -34 2 Z'),'#1f2a5c');g.restore();g.restore()};
// scene del Teatrino dentro il libro pop-up (26/12): F = funzioni di scena, T = tempi di passaggio. Il cielo e i fondali stanno in piedi sulla piega (y 1330), da li' in giu' ci sono le pagine;
// le strisce di terra sotto la piega spariscono (C.libera=1 per disegnarle lo stesso, per esempio l'acqua); a ogni passaggio la scena si chiude, la pagina gira, la nuova si alza
C.nelLibro=function(t,F,T,o){o=o||{};if(window.EV)T.forEach(function(x){EV.v[(x-.12).toFixed(2)]=1});var g=K.g,i=0,tv=o.tavolo||'#4a2a3a';while(i<T.length&&t>=T[i])i++;g.fillStyle=tv;g.fillRect(0,0,1080,1920);C.pagine(1330,{tavolo:tv});var k=C.apertura(t,i?T[i-1]:-1,i<T.length?T[i]:1e6,.5,.24),r0=C.raggi,s0=C.striscia;
 function su(f){return function(x0,x1,y){if(!C.libera&&f===s0&&y>=1330)return;if(C.libera)return f.apply(null,arguments);g.save();g.beginPath();g.rect(-700,-900,2480,2232);g.clip();f.apply(null,arguments);g.restore()}}
 C.raggi=su(r0);C.striscia=su(s0);try{C.inpiedi(k,1330,function(){F[i](t)})}finally{C.raggi=r0;C.striscia=s0;C.libera=0}T.forEach(function(x){C.volta(t,x-.34,.62)})};
})();
