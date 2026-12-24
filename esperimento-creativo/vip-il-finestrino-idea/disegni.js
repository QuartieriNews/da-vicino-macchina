var TAU=Math.PI*2,g;
var CR='#ffeccb',AM='#ffbf55',RO='#e2412b',NO='#0c1530',OT='#d9a04a';
function rnd(s){return function(){s=(s*16807)%2147483647;return s/2147483647}}
function lg(x0,y0,x1,y1,st){var q=g.createLinearGradient(x0,y0,x1,y1);st.forEach(function(s){q.addColorStop(s[0],s[1])});return q}
function rg(x,y,r0,r,st){var q=g.createRadialGradient(x,y,r0,x,y,r);st.forEach(function(s){q.addColorStop(s[0],s[1])});return q}
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function el(x,y,a,b,r){g.beginPath();g.ellipse(x,y,a,b===undefined?a:b,r||0,0,TAU)}
function f(c){g.fillStyle=c;g.fill()}
function st(c,w){g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke()}
function pa(d){return new Path2D(d)}
function tx(s,x,y,font,c,al,ls){g.font=font;g.fillStyle=c;g.textAlign=al||'center';g.letterSpacing=(ls||0)+'px';g.fillText(s,x,y);g.letterSpacing='0px'}
function luce(x,y,r,c,a){g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;g.fillStyle=rg(x,y,0,r,[[0,c],[.35,c.length==7?c+'88':c],[1,c+'00']]);g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function ombra(c,b,dx,dy){g.shadowColor=c;g.shadowBlur=b;g.shadowOffsetX=dx||0;g.shadowOffsetY=dy||0}
function no(){g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetX=g.shadowOffsetY=0}
function marchio(){g.save();rr(376,194,328,62,31);f('#141b4d');g.font='700 28px Osw';g.letterSpacing='1px';var a=g.measureText('MONTESACRO ').width;g.font='italic 32px Ser';g.letterSpacing='0px';var b=g.measureText('da vicino').width,x=540-(a+b)/2;tx('MONTESACRO',x,235,'700 28px Osw','#fff','left',1);tx('da vicino',x+a,235,'italic 32px Ser','#fff','left');g.restore()}
function titolo(r1,r2,y,px){g.save();ombra('rgba(0,0,0,.55)',26,0,5);tx(r1,540,y,'italic '+px+'px Ser',CR);if(r2)tx(r2,540,y+px*.98,'italic '+px+'px Ser',CR);g.restore()}
function fine(gr){g.save();g.fillStyle=rg(540,930,560,1300,[[0,'rgba(5,8,24,0)'],[1,'rgba(5,8,24,.62)']]);g.fillRect(0,0,1080,1920);g.globalCompositeOperation='multiply';g.globalAlpha=gr||.34;g.drawImage(GRANA,0,0,1080,1920);g.restore()}
function nube(x,y,s,c){g.fillStyle=c;g.beginPath();[[-150,10,78],[-70,-34,96],[36,-58,116],[140,-12,88],[214,22,58],[-212,34,50]].forEach(function(q){g.moveTo(x+q[0]*s+q[2]*s,y+q[1]*s);g.arc(x+q[0]*s,y+q[1]*s,q[2]*s,0,TAU)});g.rect(x-214*s,y+6*s,430*s,76*s);g.fill()}
function valigia(x,y,w,rot){g.save();g.translate(x,y);g.rotate(rot||0);var h=w*.64;ombra('rgba(0,0,0,.4)',14,0,6);rr(-w/2,-h/2,w,h,w*.07);f(lg(0,-h/2,0,h/2,[[0,'#f0553a'],[1,'#a92318']]));no();g.fillStyle='rgba(70,10,8,.55)';g.fillRect(-w*.32,-h/2,w*.075,h);g.fillRect(w*.245,-h/2,w*.075,h);rr(-w*.13,-h/2-w*.09,w*.26,w*.13,w*.05);st('#5d1510',w*.04);[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(function(q){el(q[0]*(w/2-w*.06),q[1]*(h/2-w*.06),w*.04);f('#ffcf7a')});g.fillStyle='#ffcf7a';g.fillRect(-w*.31,-h*.06,w*.055,h*.14);g.fillRect(w*.255,-h*.06,w*.055,h*.14);g.restore()}
var WX=230,WY=640,WW=620,WH=640,WR=64;
/* fiancata del vagone, uguale nelle prime due scene */
function vagone(){var R=rnd(7),i;g.fillStyle=lg(0,0,0,1920,[[0,'#2b1220'],[.3,'#5a2028'],[.62,'#47191f'],[.8,'#1b0c14'],[1,'#080610']]);g.fillRect(0,0,1080,1920);
  g.fillStyle=lg(0,0,0,190,[[0,'#0a1230'],[1,'#16244a']]);g.fillRect(0,0,1080,172);
  g.fillStyle=lg(0,120,0,300,[[0,'#120a18'],[.35,'#6b2b30'],[1,'rgba(90,32,40,0)']]);g.fillRect(0,150,1080,150);g.fillStyle='rgba(255,205,130,.28)';g.fillRect(0,172,1080,4);
  for(i=0;i<9;i++){g.fillStyle='rgba(10,4,10,.34)';g.fillRect(i*135-6,300,3,1130);g.fillStyle='rgba(255,190,140,.07)';g.fillRect(i*135-3,300,2,1130)}
  [600,1345].forEach(function(y){g.fillStyle='rgba(12,4,10,.5)';g.fillRect(0,y+9,1080,6);g.fillStyle=lg(0,y-9,0,y+9,[[0,'#f3c878'],[.5,'#b67a30'],[1,'#6c421c']]);g.fillRect(0,y-9,1080,18);for(var x=26;x<1080;x+=54){el(x,y,5);f('#ffe3a5');el(x+1,y+2,4);f('#8c5a24')}})
  /* sotto: telaio, ruote, rotaia */
  g.fillStyle='#0a0710';g.fillRect(0,1516,1080,404);g.fillStyle='#241019';g.fillRect(0,1500,1080,34);
  [150,470,900].forEach(function(x){ruota(x,1690,122)});g.fillStyle='#17101a';g.fillRect(60,1560,520,42);g.fillRect(790,1560,320,42);
  g.fillStyle=lg(0,1806,0,1838,[[0,'#ffd28a'],[.25,'#8f6b57'],[1,'#1c1420']]);g.fillRect(0,1808,1080,24);g.fillStyle='#05060f';g.fillRect(0,1832,1080,90)}
function ruota(x,y,r){g.save();el(x,y,r);f('#1a1520');st('#7a5a50',9);el(x,y,r-18);st('#3a2830',8);for(var k=0;k<10;k++){g.save();g.translate(x,y);g.rotate(k*TAU/10+.2);g.fillStyle='#4a343a';g.fillRect(-5,16,10,r-34);g.restore()}el(x,y,24);f('#9a7058');el(x-4,y-5,10);f('#ffd59a');g.restore()}
function scintille(x,y,n,s){var R=rnd(s);for(var i=0;i<n;i++){var a=-.05-R()*.75,l=30+R()*200,q=20+R()*90,x0=x-Math.cos(a)*l*1.2,y0=y+Math.sin(a)*l*.8;g.beginPath();g.moveTo(x0,y0);g.lineTo(x0-q*.6*Math.cos(a),y0+q*.35*Math.sin(a));st(R()<.5?'#ffe3a0':'#ff9b3d',1.5+R()*3)}luce(x,y,190,'#ff9a3c',.7)}
function cornice(x,y,w,h,r){g.save();ombra('rgba(0,0,0,.55)',26,0,10);rr(x-34,y-34,w+68,h+68,r+30);rr2(x,y,w,h,r);g.fillStyle=lg(x,y-34,x+w,y+h+34,[[0,'#ffdf9b'],[.25,'#c98f3e'],[.55,'#8a5524'],[.8,'#d9a04a'],[1,'#74431b']]);g.fill('evenodd');no();rr(x-34,y-34,w+68,h+68,r+30);st('rgba(40,14,10,.7)',4);rr(x,y,w,h,r);st('rgba(40,14,10,.8)',7);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(function(q){var X=x+w/2+q[0]*(w/2+4),Y=y+h/2+q[1]*(h/2+4);el(X,Y,8);f('#ffe9b8');el(X+1.5,Y+2,6);f('#8a5524')});g.restore()}
function rr2(x,y,w,h,r){g.roundRect(x,y,w,h,r)}
function targhetta(s,y){g.save();ombra('rgba(0,0,0,.5)',14,0,6);rr(440,y,200,84,14);f('#16307c');no();rr(448,y+8,184,68,9);st('#fff',4);tx(s,540,y+62,'700 56px Osw','#fff','center',2);g.restore()}
/* uomo col fez, solo sagoma */
function fez(x,y,s,c,o){o=o||{};g.save();g.translate(x,y);g.scale(s*(o.v?-1:1),s);g.fillStyle=c;
  g.fill(pa('M-168 420C-168 236 -138 176 -50 152L-38 96L38 96L50 152C138 176 168 236 168 420Z'));
  g.fill(pa('M-62 -34C-70 30 -54 74 -30 98C-10 114 18 112 38 94C58 72 66 34 62 8L80 -2C84 -8 78 -16 66 -20L62 -40Z'));
  g.save();g.rotate(-.07);g.fill(pa('M-66 -50L-50 -150C-20 -160 28 -160 54 -150L68 -50C30 -40 -28 -40 -66 -50Z'));g.strokeStyle=o.l||'rgba(255,205,120,.55)';g.lineWidth=4;g.stroke(pa('M-64 -48C-28 -38 30 -38 66 -48'));g.strokeStyle=c;g.lineWidth=8;g.lineCap='round';g.stroke(pa('M0 -154C-40 -176 -84 -160 -88 -108'));g.fillRect(-97,-112,18,44);g.restore();
  g.strokeStyle=o.l||'rgba(255,205,120,.45)';g.lineWidth=5;g.stroke(pa('M-160 380C-160 246 -132 192 -56 168'));g.restore()}
function interno(x,y,w,h,c){g.fillStyle=lg(x,y,x,y+h,c||[[0,'#ffdf8e'],[.45,'#f7a53c'],[1,'#a8461c']]);g.fillRect(x,y,w,h)}
/* il bambino */
function bimbo(x,y,s){g.save();g.translate(x,y);g.scale(s,s);
  g.fillStyle=lg(-200,150,200,340,[[0,'#3f5b86'],[1,'#1f3158']]);g.fill(pa('M-218 380C-214 236 -166 176 -84 160L84 160C166 176 214 236 218 380Z'));g.strokeStyle='#ffc66b';g.lineWidth=6;g.stroke(pa('M-214 330C-206 232 -164 182 -92 162'));g.stroke(pa('M214 330C206 232 164 182 92 162'));
  [[0,232],[0,300]].forEach(function(q){el(q[0]+22,q[1],11);f('#10203f')});g.strokeStyle='rgba(12,24,52,.7)';g.lineWidth=5;g.stroke(pa('M0 190L0 380'));
  /* viso */
  g.fillStyle='#c98a66';g.fill(pa('M-46 92L46 92L56 176L-56 176Z'));
  el(-126,16,25,34);f('#d8976f');el(126,16,25,34);f('#d8976f');
  var F=pa('M-122 -40C-128 60 -86 136 0 138C86 136 128 60 122 -40C118 -120 -118 -120 -122 -40Z');g.fillStyle=lg(-120,-80,120,140,[[0,'#f6c79d'],[.6,'#ecb287'],[1,'#cf8c67']]);g.fill(F);
  g.save();g.clip(F);g.fillStyle='rgba(120,52,40,.34)';g.fillRect(-140,-120,280,74);el(-74,52,34,24);f('rgba(232,92,70,.42)');el(74,52,34,24);f('rgba(232,92,70,.42)');g.restore();
  g.fillStyle='#2a1620';g.fill(pa('M-128 -26C-132 -70 -108 -92 -92 -96L-60 -78C-86 -66 -100 -48 -108 -8Z'));g.fill(pa('M128 -26C132 -70 108 -92 92 -96L20 -84C52 -84 40 -50 62 -44C84 -54 100 -40 108 -8Z'));
  [[-50],[50]].forEach(function(q){el(q[0],10,27,33);f('#fffaf0');el(q[0]+5,3,18,22);f('#2a1a24');el(q[0]+12,-6,7.5);f('#fff');el(q[0],13,3.5);f('rgba(255,255,255,.7)');g.strokeStyle='#2a1620';g.lineWidth=7;g.lineCap='round';g.beginPath();g.ellipse(q[0],8,30,34,0,Math.PI*1.1,Math.PI*1.9);g.stroke()});
  g.lineWidth=9;g.stroke(pa('M-84 -46C-68 -60 -44 -60 -28 -50'));g.stroke(pa('M28 -52C44 -62 68 -62 84 -46'));
  g.strokeStyle='#a8603f';g.lineWidth=6;g.stroke(pa('M-8 48C-2 56 8 56 13 47'));g.fillStyle='#8c3226';g.fill(pa('M-20 84C-8 78 10 78 22 84C14 100 -12 100 -20 84Z'));
  /* berretto */
  g.fillStyle=lg(-160,-190,160,-60,[[0,'#7d8a9c'],[1,'#454f66']]);g.fill(pa('M-150 -68C-176 -150 -92 -204 6 -202C112 -200 176 -144 146 -64C60 -96 -60 -98 -150 -68Z'));g.fillStyle='#2e364c';g.fill(pa('M-138 -72C-60 -104 60 -102 136 -68C120 -38 60 -62 0 -62C-60 -62 -118 -42 -138 -72Z'));g.strokeStyle='rgba(25,30,48,.55)';g.lineWidth=4;g.stroke(pa('M0 -202C-14 -160 -14 -120 -6 -92'));g.stroke(pa('M0 -202C60 -170 84 -130 90 -86'));g.stroke(pa('M0 -202C-64 -170 -92 -130 -98 -86'));el(2,-203,13,8);f('#2e364c');
  /* sciarpa */
  g.fillStyle=lg(0,120,0,220,[[0,'#f0553a'],[1,'#b3281a']]);g.fill(pa('M-92 128C-40 164 44 164 92 126C116 150 112 188 86 196C36 218 -40 218 -88 196C-112 186 -114 150 -92 128Z'));g.fill(pa('M34 190L96 186L112 330L54 340Z'));g.strokeStyle='rgba(90,14,10,.5)';g.lineWidth=5;g.stroke(pa('M-86 156C-30 188 40 186 92 156'));for(var i=0;i<4;i++)g.stroke(pa('M'+(60+i*15)+' '+(338-i*2)+'l3 20'));
  g.restore()}
function mano(x,y,s,v){g.save();g.translate(x,y);g.scale(s*(v?-1:1),s);g.fillStyle='#efb68a';for(var i=0;i<4;i++){rr(-42+i*21,-26+(i==0||i==3?6:0),19,54,9);f('#efb68a');st('rgba(150,80,50,.55)',2.5)}g.restore()}
/* l'uomo alla macchina da scrivere: occhiali che riflettono, non si vede chi e' */
function uomo(x,y,s){g.save();g.translate(x,y);g.scale(s,s);
  g.fillStyle=lg(-240,140,240,380,[[0,'#38425f'],[1,'#161d36']]);g.fill(pa('M-262 400C-256 236 -190 178 -92 156L92 156C190 178 256 236 262 400Z'));g.strokeStyle='#ffc66b';g.lineWidth=6;g.stroke(pa('M-256 340C-240 236 -186 184 -104 160'));g.stroke(pa('M256 340C240 236 186 184 104 160'));
  g.fillStyle='#fff1d6';g.fill(pa('M-62 148L0 236L62 148L40 128L-40 128Z'));g.fillStyle=RO;g.fill(pa('M-20 200L20 200L14 226L30 330L0 356L-30 330L-14 226Z'));
  g.fillStyle='#b97a58';g.fill(pa('M-52 80L52 80L56 150C30 178 -30 178 -56 150Z'));el(-122,6,22,36);f('#c48762');el(122,6,22,36);f('#c48762');
  var F=pa('M-116 -70C-124 20 -112 96 -58 134C-26 154 26 154 58 134C112 96 124 20 116 -70C100 -130 -100 -130 -116 -70Z');g.fillStyle=lg(-110,-80,110,140,[[0,'#e6b088'],[.6,'#d39a72'],[1,'#a96c4c']]);g.fill(F);g.save();g.clip(F);g.fillStyle='rgba(90,34,30,.35)';g.fillRect(-130,-140,260,86);g.restore();
  g.fillStyle='#23141c';g.fill(pa('M-124 -8C-142 -90 -132 -176 -40 -196C-10 -216 60 -212 92 -188C142 -164 142 -76 124 -8C116 -40 112 -66 98 -86C60 -74 8 -84 -26 -108C-52 -74 -92 -70 -104 -52Z'));g.strokeStyle='rgba(255,196,120,.5)';g.lineWidth=5;g.stroke(pa('M-96 -150C-60 -186 10 -200 70 -180'));g.stroke(pa('M-60 -138C-20 -166 30 -172 84 -150'));
  g.strokeStyle='#23141c';g.lineWidth=12;g.lineCap='round';g.stroke(pa('M-96 -40C-76 -54 -46 -54 -26 -42'));g.stroke(pa('M26 -42C46 -54 76 -54 96 -40'));
  [-58,58].forEach(function(q){rr(q-45,-30,90,70,28);g.fillStyle=lg(q-40,-30,q+40,40,[[0,'#fff6d8'],[.5,'#ffcf74'],[1,'#ff9f3f']]);g.fill();st('#1b1018',12);g.fillStyle='rgba(255,255,255,.75)';g.save();g.beginPath();g.moveTo(q-26,30);g.lineTo(q-4,-22);g.lineTo(q+10,-22);g.lineTo(q-12,30);g.fill();g.restore()});g.strokeStyle='#1b1018';g.lineWidth=11;g.stroke(pa('M-14 -2C-6 -10 6 -10 14 -2'));g.stroke(pa('M-104 -6L-122 -12'));g.stroke(pa('M104 -6L122 -12'));
  g.fillStyle='#b0714f';g.fill(pa('M-14 6C-20 34 -28 48 -18 58C-6 66 8 66 20 58C28 48 20 34 14 6Z'));g.fillStyle='#23141c';g.fill(pa('M-60 88C-40 62 -14 62 0 72C14 62 40 62 60 88C36 96 14 90 0 88C-14 90 -36 96 -60 88Z'));g.strokeStyle='#7c3a2c';g.lineWidth=6;g.stroke(pa('M-24 106C-8 112 10 112 24 105'));g.restore()}
function macchina(x,y,s){g.save();g.translate(x,y);g.scale(s,s);ombra('rgba(0,0,0,.45)',16,0,6);
  g.save();g.rotate(-.02);g.fillStyle='#fff8e6';g.fillRect(-92,-196,184,170);g.restore();no();g.fillStyle='rgba(40,40,70,.55)';for(var i=0;i<6;i++)g.fillRect(-70,-176+i*22,[140,120,136,96,130,60][i],6);
  rr(-196,-58,392,40,18);f('#10131f');rr(-226,-56,34,36,10);f('#c98f3e');rr(192,-56,34,36,10);f('#c98f3e');g.fillStyle=lg(0,-40,0,150,[[0,'#2f8f86'],[1,'#0c4247']]);g.fill(pa('M-164 -26L164 -26L206 140C206 156 -206 156 -206 140Z'));g.fillStyle='rgba(255,255,255,.18)';g.fill(pa('M-156 -20L156 -20L160 -4L-160 -4Z'));
  for(var r=0;r<3;r++)for(var k=0;k<9;k++){var X=(k-4)*(35+r*3)+(r%2?8:0),Y=34+r*36;el(X,Y+4,14,12);f('rgba(0,20,24,.7)');el(X,Y,13,11);f('#fff1d2')}g.restore()}
function foglio(x,y,w,r,k){g.save();g.translate(x,y);g.rotate(r);g.transform(1,k||0,0,1,0,0);var h=w*1.34;ombra('rgba(0,0,0,.42)',18,4,10);g.beginPath();g.moveTo(-w/2,-h/2);g.quadraticCurveTo(0,-h/2+w*.12,w/2,-h/2);g.lineTo(w/2,h/2);g.quadraticCurveTo(0,h/2+w*.14,-w/2,h/2);g.closePath();f(lg(-w/2,-h/2,w/2,h/2,[[0,'#fffaf0'],[1,'#f0d9ac']]));no();g.fillStyle='rgba(40,40,80,.5)';for(var i=0;i<8;i++)g.fillRect(-w*.36,-h*.34+i*h*.085,w*(.72-(i*37%5)*.07),w*.028);g.restore()}
function pioggia(n,s,a){var R=rnd(s);g.save();g.lineCap='round';for(var i=0;i<n;i++){var x=R()*1300-100,y=R()*1920,l=40+R()*110;g.strokeStyle='rgba(190,214,255,'+(a*(.35+R()*.65))+')';g.lineWidth=1+R()*2.4;g.beginPath();g.moveTo(x,y);g.lineTo(x-l,y+l*.42);g.stroke()}g.restore()}

/* ---- 1 · 1922, il treno ---- */
function scena1(){vagone();
  function fin(x,fn){g.save();rr(x,WY,WW,WH,WR);g.clip();interno(x,WY,WW,WH);fn();g.restore()}
  fin(-470,function(){fez(-60,930,.9,'#7a321b');fez(62,985,1.06,'#1d0b10')});
  fin(930,function(){fez(1130,930,.9,'#7a321b',{v:1});fez(1022,985,1.06,'#1d0b10',{v:1})});
  g.save();rr(WX,WY,WW,WH,WR);g.clip();interno(WX,WY,WW,WH);luce(540,690,330,'#fff0b8',.8);
    /* portabagagli */g.fillStyle='#5b2614';g.fillRect(WX,772,WW,10);for(var i=0;i<16;i++)g.fillRect(WX+i*42,752,5,22);
    fez(452,925,.62,'#a34a20');fez(664,925,.62,'#a34a20',{v:1});fez(300,960,.86,'#2a0f12');fez(790,960,.86,'#2a0f12',{v:1});
    valigia(558,716,150,0);
    bimbo(540,1068,.93);
    /* vetro appannato con la nuvola disegnata col dito */
    g.save();g.globalAlpha=.5;g.fillStyle=rg(716,1100,10,120,[[0,'rgba(236,244,255,.95)'],[.7,'rgba(220,232,255,.55)'],[1,'rgba(220,232,255,0)']]);g.fillRect(570,960,300,280);g.restore();g.strokeStyle='rgba(60,30,30,.85)';g.lineWidth=9;g.lineCap=g.lineJoin='round';g.save();g.translate(14,98);g.stroke(pa('M660 1040C632 1040 630 1002 660 1000C660 966 706 958 718 984C746 970 772 998 756 1018C772 1036 756 1042 744 1040Z'));g.restore();
    g.fillStyle='rgba(255,255,255,.10)';g.beginPath();g.moveTo(300,1300);g.lineTo(520,600);g.lineTo(610,600);g.lineTo(390,1300);g.fill();
  g.restore();
  [-470,WX,930].forEach(function(x){cornice(x,WY,WW,WH,WR)});mano(430,1282,1.0);mano(652,1282,1.0,1);
  luce(540,960,640,'#ff9a3c',.30);luce(0,960,360,'#ff9a3c',.3);luce(1080,960,360,'#ff9a3c',.3);
  scintille(470,1808,46,5);scintille(900,1808,34,9);pioggia(150,21,.34);
  targhetta('1922',1392);fine();marchio();titolo('Questo bambino','finirà a Montesacro.',392,112)}

/* ---- 2 · 1947, stesso finestrino ---- */
function scena2(){vagone();
  function buio(x){g.save();rr(x,WY,WW,WH,WR);g.clip();g.fillStyle=lg(x,WY,x+WW,WY+WH,[[0,'#0c1838'],[1,'#22375f']]);g.fillRect(x,WY,WW,WH);g.fillStyle='rgba(255,255,255,.07)';g.beginPath();g.moveTo(x+90,1300);g.lineTo(x+320,600);g.lineTo(x+420,600);g.lineTo(x+190,1300);g.fill();g.restore()}
  buio(-470);buio(930);
  g.save();rr(WX,WY,WW,WH,WR);g.clip();interno(WX,WY,WW,WH,[[0,'#8f3f24'],[.5,'#d9772c'],[1,'#7a2f1a']]);var R=rnd(3);for(var i=0;i<14;i++){g.fillStyle=['#5b2220','#28415e','#7c5a2c','#1f4d4a','#8a3a2a'][i%5];var h=78+R()*36;g.fillRect(WX+20+i*20,842-h,17,h)}g.fillStyle='#4a1d14';g.fillRect(WX,842,300,12);
    luce(730,800,420,'#ffe39a',1);valigia(728,716,150,0);g.fillStyle='#4a1d14';g.fillRect(620,766,240,10);
    uomo(520,945,.98);macchina(520,1226,1.0);g.fillStyle='rgba(255,255,255,.07)';g.beginPath();g.moveTo(300,1300);g.lineTo(520,600);g.lineTo(610,600);g.lineTo(390,1300);g.fill();g.restore();
  [-470,WX,930].forEach(function(x){cornice(x,WY,WW,WH,WR)});luce(540,960,640,'#ff9a3c',.32);
  foglio(700,1090,120,.35,.05);foglio(842,960,150,-.42,.12);foglio(980,1130,176,.5,-.1);foglio(948,760,132,.2,.1);foglio(1052,900,120,-.7,0);foglio(860,1330,150,-.25,.12);foglio(1030,1440,190,.3,.1);
  /* la coccarda del primo Strega */
  g.save();g.translate(196,1196);g.rotate(-.1);ombra('rgba(0,0,0,.5)',20,0,8);g.fillStyle='#b3281a';g.fill(pa('M-62 60L-96 236L-46 204L-20 248L4 70Z'));g.fill(pa('M62 60L96 236L46 204L20 248L-4 70Z'));no();for(i=0;i<18;i++){g.save();g.rotate(i*TAU/18);g.beginPath();g.moveTo(0,0);g.lineTo(-24,-128);g.lineTo(24,-128);g.closePath();f(i%2?'#ffcf6a':'#e79a30');g.restore()}el(0,0,94);f('#fff3d8');st('#c98020',7);tx('1°',0,18,'92px Bow','#7c1d14');tx('STREGA',0,56,'700 34px Osw','#7c1d14','center',2);g.restore();
  scintille(470,1808,22,15);pioggia(60,31,.22);targhetta('1947',1392);fine();marchio();titolo('Stesso finestrino.','Lui è cresciuto, e scrive.',392,104)}

/* ---- 3 · 1953, il treno diventa casa ---- */
function pino(x,y,s,c){g.fillStyle=c;g.fillRect(x-9*s,y,18*s,330*s);[[0,-10,190,62],[-92,18,120,44],[96,14,126,46],[10,-52,120,48]].forEach(function(q){el(x+q[0]*s,y+q[1]*s,q[2]*s,q[3]*s);f(c)})}
function scena3(){var i,j,R=rnd(11);g.fillStyle=lg(0,0,0,1920,[[0,'#0a1233'],[.45,'#1d3266'],[.78,'#4a4a83'],[1,'#1a1d44']]);g.fillRect(0,0,1080,1920);for(i=0;i<130;i++){el(R()*1080,R()*1100,.8+R()*2.4);f('rgba(255,246,220,'+(.25+R()*.7)+')')}
  nube(850,742,.98,'#4a5f98');nube(840,768,.9,'#c9d3ea');
  /* pini e colline di case */
  g.fillStyle='#151b45';g.beginPath();g.moveTo(0,1500);[[0,1330],[120,1330],[120,1290],[250,1290],[250,1360],[700,1360],[700,1250],[830,1250],[830,1310],[960,1310],[960,1240],[1080,1240],[1080,1600],[0,1600]].forEach(function(q){g.lineTo(q[0],q[1])});g.fill();for(i=0;i<16;i++){g.fillStyle='rgba(255,196,100,'+(R()<.35?.55:.08)+')';g.fillRect(720+R()*340,1280+R()*150,12,17)}
  pino(905,1130,1.15,'#0e1538');pino(1010,1210,.8,'#131b44');pino(62,1190,.9,'#0e1538');
  /* il palazzo con le ruote */
  g.save();g.translate(420,0);var X0=-300,LW=600,Y0=800,Y1=1560;ombra('rgba(5,8,30,.6)',40,0,10);g.fillStyle=lg(X0,0,X0+LW,0,[[0,'#8d4a3c'],[.5,'#c97a4c'],[1,'#6a3440']]);g.fillRect(X0,Y0,LW,Y1-Y0);no();
  g.fillStyle='#e8b27a';g.fillRect(X0-24,Y0-26,LW+48,30);g.fillStyle='#8a4a38';g.fillRect(X0-12,Y0+4,LW+24,12);[1030,1290].forEach(function(y){g.fillStyle='rgba(255,214,160,.35)';g.fillRect(X0,y-4,LW,9)});
  /* comignolo che fuma come una locomotiva */
  g.fillStyle='#5f2c30';g.fillRect(-232,Y0-118,66,96);g.fillStyle='#e8b27a';g.fillRect(-244,Y0-132,90,20);[[-204,-172,30],[-250,-206,42],[-316,-230,52],[-396,-240,60]].forEach(function(q,k){el(q[0],Y0+q[1]+20,q[2]);f('rgba(214,222,244,'+(.55-k*.085)+')')});
  function fin(x,y,w,h,on){g.fillStyle='rgba(60,20,24,.45)';g.fillRect(x-w/2-16,y-h/2-16,w+32,h+40);if(on){rr(x-w/2,y-h/2,w,h,26);f(lg(0,y-h/2,0,y+h/2,[[0,'#ffe9a4'],[1,'#ff9f3c']]))}else{g.fillStyle='#1b2247';g.fillRect(x-w/2,y-h/2,w,h);[-1,1].forEach(function(s){g.fillStyle='#23524c';g.fillRect(s<0?x-w/2:x+4,y-h/2,w/2-4,h);g.fillStyle='rgba(0,14,18,.4)';for(var k=0;k<9;k++)g.fillRect((s<0?x-w/2:x+4)+7,y-h/2+10+k*(h-16)/9,w/2-18,4)})}g.fillStyle='#e8b27a';g.fillRect(x-w/2-20,y+h/2+4,w+40,13)}
  [[-200,915],[0,915],[200,915],[-200,1160],[200,1160],[-200,1415],[200,1415]].forEach(function(q){fin(q[0],q[1],104,150)});
  fin(0,1150,150,186,1);g.save();rr(-75,1057,150,186,26);g.clip();valigia(34,1088,46,0);uomo(-4,1172,.27);macchina(-4,1232,.27);g.restore();rr(-75,1057,150,186,26);st('#c98f3e',11);
  /* portone e targa civica */
  g.fillStyle='#4a2028';g.beginPath();g.moveTo(-62,1560);g.lineTo(-62,1420);g.arc(0,1420,62,Math.PI,0);g.lineTo(62,1560);g.fill();g.fillStyle='#7c4a2c';g.fillRect(-46,1426,43,134);g.fillRect(3,1426,43,134);rr(78,1398,44,44,6);f('#16307c');st('#fff',3);tx('6',100,1433,'700 34px Osw','#fff');
  g.fillStyle='#2a1420';g.fillRect(X0-30,1556,LW+60,40);g.fillStyle=lg(0,1556,0,1564,[[0,'#ffd28a'],[1,'#b67a30']]);g.fillRect(X0-30,1556,LW+60,8);[-215,-85,85,215].forEach(function(x){ruota(x,1652,62)});g.restore();
  luce(420,1150,420,'#ffb64a',.45);
  /* il cinema sulle nuvole */
  
  g.save();g.globalCompositeOperation='screen';g.beginPath();g.moveTo(446,1080);g.lineTo(560,600);g.lineTo(1070,776);g.lineTo(480,1130);g.closePath();f(lg(450,1110,860,690,[[0,'rgba(255,220,130,.9)'],[.45,'rgba(255,214,120,.42)'],[1,'rgba(255,214,120,.12)']]));g.restore();
  g.save();g.translate(556,588);[['strada'],['fontana'],['otto']].forEach(function(q,k){g.save();g.translate(k*166,k*8);g.rotate(-.05+k*.03);ombra('rgba(8,14,50,.6)',18,0,8);rr(0,0,160,188,10);f('#141a3c');no();g.save();rr(12,14,136,160,6);g.clip();
    if(k==0){g.fillStyle=lg(0,14,0,174,[[0,'#f7b45a'],[1,'#7a3557']]);g.fillRect(12,14,136,160);g.fillStyle='#2c1c3c';g.beginPath();g.moveTo(12,120);g.lineTo(148,108);g.lineTo(148,180);g.lineTo(12,180);g.fill();g.fillStyle='#f5dcae';g.beginPath();g.moveTo(74,114);g.lineTo(82,114);g.lineTo(122,176);g.lineTo(38,176);g.fill();el(110,56,17);f('#fff2cf')}
    if(k==1){g.fillStyle='#0f5f6c';g.fillRect(12,14,136,160);g.strokeStyle='#d9fbff';g.lineWidth=5;g.lineCap='round';for(j=-3;j<=3;j++){g.beginPath();g.moveTo(80,122);g.quadraticCurveTo(80+j*10,40+Math.abs(j)*8,80+j*19,122);g.stroke()}el(80,128,58,13);f('#9fe6ee');g.fillStyle='#fff1d2';g.fillRect(66,138,28,30)}
    if(k==2){g.fillStyle='#d8432b';g.fillRect(12,14,136,160);tx('8',56,130,'100px Bow',CR);tx('½',110,96,'44px Bow','#141a3c')}
    g.restore();for(j=0;j<6;j++){g.fillStyle='#fff';g.fillRect(14+j*24,4,11,6);g.fillRect(14+j*24,178,11,6)}g.restore()});g.restore();
  /* rotaia che finisce, respingente e cartello della stazione */
  g.fillStyle='#171a3c';g.fillRect(0,1722,1080,200);g.fillStyle=lg(0,1712,0,1732,[[0,'#ffd9a0'],[1,'#5a4a68']]);g.fillRect(0,1712,846,15);for(i=0;i<15;i++){g.fillStyle='#3a2a3c';g.fillRect(12+i*58,1730,34,16)}
  g.fillStyle='#d8432b';g.fillRect(826,1590,34,140);g.fillStyle=CR;for(i=0;i<3;i++)g.fillRect(826,1606+i*46,34,20);rr(796,1612,34,46,8);f('#8f94ad');
  g.fillStyle='#8f94ad';g.fillRect(930,1470,12,250);g.save();ombra('rgba(0,0,0,.45)',14,0,6);rr(770,1420,300,78,8);f('#16307c');no();rr(778,1428,284,62,5);st('#fff',3);tx('MONTESACRO',920,1475,'700 42px Osw','#fff','center',1);g.restore();
  targhetta('1953',1788);fine(.3);marchio();titolo('Poi il treno si ferma.','E diventa casa.',392,108)}

/* ---- 4 · oggi ---- */
function scena4(){var i,R=rnd(5);g.fillStyle=lg(0,0,0,1920,[[0,'#f6b98a'],[.5,'#efc9a0'],[1,'#d99a72']]);g.fillRect(0,0,1080,1920);
  /* muro all'alba */
  g.fillStyle=lg(0,0,1080,1920,[[0,'#d98a5c'],[.5,'#e9a873'],[1,'#c06f4e']]);g.fillRect(0,0,1080,1920);for(i=0;i<900;i++){g.fillStyle=R()<.5?'rgba(255,232,196,.10)':'rgba(120,48,32,.09)';el(R()*1080,R()*1920,2+R()*16,1+R()*7,R()*3);g.fill()}
  g.save();g.globalAlpha=.32;g.fillStyle='#ffe7bd';g.beginPath();g.moveTo(1080,0);g.lineTo(1080,900);g.lineTo(0,1700);g.lineTo(0,900);g.fill();g.restore();
  /* la finestra, adesso chiusa */
  g.fillStyle='rgba(96,34,26,.4)';g.fillRect(106,596,330,420);rr(130,620,280,360,40);f(lg(130,620,410,980,[[0,'#a9d4de'],[1,'#4c7f97']]));g.save();rr(130,620,280,360,40);g.clip();nube(290,860,.62,'rgba(255,255,255,.75)');nube(190,740,.36,'rgba(255,255,255,.6)');g.fillStyle='rgba(255,255,255,.22)';g.beginPath();g.moveTo(170,1000);g.lineTo(300,600);g.lineTo(350,600);g.lineTo(220,1000);g.fill();g.restore();rr(130,620,280,360,40);st('#8a5524',20);rr(130,620,280,360,40);st('#e0ab55',9);g.fillStyle='#8a5524';g.fillRect(264,620,12,360);g.fillStyle='#ffe3bd';g.fillRect(94,1000,352,26);g.fillStyle='rgba(96,34,26,.35)';g.fillRect(94,1026,352,12);
  /* targa di marmo */
  g.save();g.translate(745,815);g.rotate(.008);ombra('rgba(80,24,16,.5)',24,0,12);g.fillStyle=lg(-240,-200,240,200,[[0,'#fbf7ee'],[.5,'#e9e4da'],[1,'#d4cdc3']]);g.fillRect(-245,-215,490,430);no();g.strokeStyle='rgba(120,112,108,.10)';g.lineWidth=12;for(i=0;i<5;i++){g.beginPath();g.moveTo(-245+R()*400,-215);g.bezierCurveTo(-200+R()*400,-60,-200+R()*400,60,-245+R()*480,215);g.stroke()}
  [[-218,-188],[218,-188],[-218,188],[218,188]].forEach(function(q){el(q[0],q[1],9);f('#a37a3a')});var c='#4b3b38';tx('QUI VISSE',0,-132,'600 34px Cin',c,'center',2);tx('ENNIO',0,-66,'600 62px Cin',c,'center',3);tx('FLAIANO',0,-4,'600 62px Cin',c,'center',3);tx('«CON I PIEDI FORTEMENTE',0,68,'600 27px Cin','#a03524');tx('POGGIATI SULLE NUVOLE»',0,106,'600 27px Cin','#a03524');tx('1953 · 1972',0,170,'600 28px Cin',c,'center',3);g.restore();
  /* nuvole al posto del marciapiede */
  nube(170,1590,1.35,'#f3cfae');nube(900,1570,1.5,'#f3cfae');nube(540,1660,1.5,'#fbe5cd');
  /* chi arriva oggi, di spalle, con la valigia rossa */
  g.save();g.translate(600,1290);ombra('rgba(90,30,30,.35)',26,-14,16);g.fillStyle='#22305e';g.fill(pa('M-74 250L-66 462L-10 462L0 290L12 462L68 462L76 250Z'));no();g.fillStyle='#fff';g.fill(pa('M-74 456L-6 456L-6 486L-86 486Z'));g.fill(pa('M8 456L76 456L86 486L8 486Z'));
  g.fillStyle=lg(-110,0,110,260,[[0,'#ffc549'],[1,'#e08a22']]);g.fill(pa('M-92 270L-104 60C-104 4 -62 -22 0 -22C62 -22 104 4 104 60L92 270C50 284 -50 284 -92 270Z'));g.strokeStyle='rgba(140,70,10,.5)';g.lineWidth=5;g.stroke(pa('M0 0L0 274'));g.lineWidth=46;g.lineCap='round';g.strokeStyle='#eea235';g.stroke(pa('M92 50C132 110 138 170 142 214'));g.stroke(pa('M-92 50C-116 110 -114 170 -104 226'));el(144,238,21);f('#d99a72');el(-104,250,21);f('#d99a72');
  g.fillStyle='#c98a66';g.fillRect(-24,-52,48,44);el(0,-106,70,76);f('#c98a66');g.fillStyle='#3a1c1c';g.fill(pa('M-80 -112C-88 -190 -44 -216 2 -216C60 -216 92 -172 84 -108C88 -70 104 -44 98 -14C84 -20 80 -14 70 2C56 -4 48 2 36 14C20 4 8 6 -6 16C-20 4 -34 4 -48 12C-58 -4 -72 -8 -92 -4C-100 -40 -78 -70 -80 -112Z'));g.strokeStyle='rgba(255,180,120,.35)';g.lineWidth=6;g.stroke(pa('M-14 -196C-52 -150 -50 -70 -52 -14'));g.stroke(pa('M14 -196C54 -150 46 -70 60 -20'));g.stroke(pa('M0 -190C6 -130 -4 -70 4 -8'));g.fillStyle='#e2412b';g.fill(pa('M-72 -16C-40 10 40 10 72 -16L80 18C40 44 -40 44 -80 18Z'));g.restore();
  g.save();g.translate(772,1690);g.strokeStyle='#5d1510';g.lineWidth=10;g.stroke(pa('M-34 -150L-34 -60'));g.stroke(pa('M34 -150L34 -60'));g.stroke(pa('M-34 -150L34 -150'));g.restore();valigia(772,1692,196,0);el(704,1762,14);f('#2a1420');el(840,1762,14);f('#2a1420');
  nube(150,1810,1.35,'#fff4e6');nube(560,1886,1.2,'#fff4e6');nube(960,1868,1.3,'#fff4e6');g.fillStyle='#fff4e6';g.fillRect(0,1880,1080,40);
  g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.3;g.drawImage(GRANA,0,0,1080,1920);g.restore();marchio();
  g.save();tx('E tu, come ci sei',540,398,'italic 110px Ser','#3a1220');tx('arrivato a Montesacro?',540,506,'italic 110px Ser','#3a1220');g.restore();
  g.save();g.translate(540,1180);g.rotate(-.018);ombra('rgba(80,24,16,.4)',14,0,6);g.restore()}
