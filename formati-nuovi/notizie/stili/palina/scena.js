const DUR=18.6,FPS=30,W=1080,H=1920,c=document.getElementById('c'),g=c.getContext('2d');
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),seg=(t,a,b)=>cl((t-a)/(b-a)),eo=x=>1-(1-x)**3,ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-(-2*x+2)**3/2;
let S=7;const rnd=()=>(S=(S*16807)%2147483647)/2147483647;
// ---- display: 124 x 92 punti
const NX=130,NY=96,P=7.15,DX=(W-NX*P)/2,DY=402;
const o=document.createElement('canvas');o.width=NX;o.height=NY;const og=o.getContext('2d',{willReadFrequently:true});
const led=(col,r)=>{const k=document.createElement('canvas');k.width=k.height=16;const q=k.getContext('2d');const a=q.createRadialGradient(8,8,0,8,8,r);a.addColorStop(0,col[0]);a.addColorStop(.62,col[1]);a.addColorStop(1,col[2]);q.fillStyle=a;q.fillRect(0,0,16,16);return k};
const ON=led(['#fff0b8','#ffb21f','#ff9a0000'],4),BI=led(['#ffffff','#fff4dc','#ffffff00'],4),RO=led(['#ffd9c8','#ff5a36','#ff3a1000'],4),OFF=led(['#2a2116','#1d1710','#1d171000'],3.4);
const spento=document.createElement('canvas');spento.width=W;spento.height=H;{const q=spento.getContext('2d');for(let y=0;y<NY;y++)for(let x=0;x<NX;x++)q.drawImage(OFF,DX+x*P-4.2,DY+y*P-4.2)}
const luci=document.createElement('canvas');luci.width=W;luci.height=H;const lg=luci.getContext('2d');
const TAG={a:[18.6667,'J10'],b:[27,'J15'],c:[34,'J20'],B:[54,'J15'],C:[68,'J20'],A:[37.3333,'J10']};
function scrivi(s,y,k,col='#f00',al='c',x0){const [px,f]=TAG[k];og.font=px+'px '+f;og.textBaseline='alphabetic';const w=Math.round(og.measureText(s).width);if(w>NX)console.error('LARGO',s,k,w);const x=al==='c'?Math.round((NX-w+1)/2):al==='r'?NX-4-w:(x0??4);og.fillStyle=col;og.fillText(s,x,y);return w}
// colori: rosso=ambra, verde=bianco, blu=rosso
const A='#f00',B='#0f0',R='#00f';
function accendi(lim=1,riga=false){const d=og.getImageData(0,0,NX,NY).data;lg.clearRect(0,0,W,H);for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){const i=(y*NX+x)*4;if(d[i+3]<118)continue;const m=Math.max(d[i],d[i+1],d[i+2]);if(m<70)continue;const k=d[i+1]===m?BI:d[i+2]===m?RO:ON;lg.drawImage(k,DX+x*P-4.2,DY+y*P-4.2)}}
// ---- pagine del display
const PAG=[
 {a:0,b:2.35,f(t){scrivi('UN BENZINAIO',19,'b',B);scrivi('CHIUSO DA',41,'b',B);scrivi('20 ANNI',68,'c',A);scrivi('HA RIAPERTO',90,'b',B)}},
 {a:2.35,b:4.05,f(t){const on=(t*2.6%1)<.72||t>.9;og.fillStyle=A;if(on)og.fillRect(0,8,NX,80);og.globalCompositeOperation=on?'destination-out':'source-over';scrivi('SENZA',47,'B',A);scrivi('BENZINA!',76,'c',A);og.globalCompositeOperation='source-over'}},
 {a:4.05,b:5.6,f(t){scrivi('20',46,'C',A);scrivi('ANNI DI ABBANDONO',68,'a',B);scrivi('INCENDIO NEL 2022',84,'a',B)}},
 {a:5.6,b:7.15,f(t){scrivi('6',42,'C',A);scrivi('DICEMBRE',61,'b',A);scrivi('RIAPRE: ORA È',76,'a',B);scrivi('LA CASA DEL PARCO',90,'a',B)}},
 {a:7.15,b:8.5,f(t){scrivi('8',46,'C',A);scrivi('ASSOCIAZIONI',67,'b',A);scrivi('DARANNO UNA MANO',84,'a',B)}},
 {a:9.2,b:11.35,f(t){scrivi('IL TRAM',19,'b',B);scrivi('DELLA TOGLIATTI:',35,'a',B);scrivi('QUANDO',61,'c',A);scrivi('SI SALE?',86,'c',A)}},
 {a:11.35,b:15.5,f(t){const r=(k,y,s,v,col)=>{if(t<k)return;const u=Math.floor((t-k)*34);scrivi(s,y+12,'a',B,'l');og.font='27px J15';const w=Math.round(og.measureText(v).width);og.save();og.beginPath();og.rect(0,y+12,NX,18);og.clip();const x=NX-4-w;og.fillStyle=col;og.fillText(v.slice(0,u),x,y+28);og.restore();if(y>0){og.fillStyle='#850000';for(let q=4;q<NX-4;q+=3)og.fillRect(q,y,1,1)}};
   r(.1,0,'FINE DEI LAVORI','DICEMBRE',A);r(1.3,32,'PRIME PROVE','PRIMAVERA',A);if(t>2.5&&(t<3.0||(t*2.2%1)<.7))r(2.5,64,'SI SALE A BORDO?','SENZA DATA',R);else if(t>2.5){scrivi('SI SALE A BORDO?',76,'a',B,'l');og.fillStyle='#850000';for(let q=4;q<NX-4;q+=3)og.fillRect(q,64,1,1)}}},
 {a:15.5,b:99,f(t){scrivi('E DA TE, A',14,'a',B);scrivi('CENTOCELLE',39,'b',A);if(t>.7){scrivi('CHE È',66,'c',B);scrivi('SUCCESSO?',89,'b',B)}}}];
// ---- la strada
const ST=[];for(let i=0;i<150;i++)ST.push([rnd()*W,rnd()*760,rnd()*1.6+.5,rnd()*6]);
const CASE=[];{let x=-30;while(x<W+20){const w=150+rnd()*130,h=360+rnd()*330;CASE.push({x,w,h,c:['#26305c','#2a2f55','#1f2b57','#2d3160'][rnd()*4|0],f:[]});const k=CASE[CASE.length-1];for(let y=46;y<h-60;y+=72)for(let q=22;q<w-40;q+=54)k.f.push([q,y,rnd()<.42?1:0,rnd()*20]);x+=w+4}}
const TERRA=1545;
function strada(t){const s=g.createLinearGradient(0,0,0,TERRA);s.addColorStop(0,'#0c1236');s.addColorStop(.55,'#2a2560');s.addColorStop(.85,'#7a3d6b');s.addColorStop(1,'#d9764f');g.fillStyle=s;g.fillRect(0,0,W,H);
 for(const [x,y,r,f] of ST){g.globalAlpha=.35+.35*Math.sin(t*1.6+f);g.fillStyle='#fff';g.fillRect(x,y,r*1.6,r*1.6)}g.globalAlpha=1;
 for(const k of CASE){const y=TERRA-k.h;g.fillStyle=k.c;g.fillRect(k.x,y,k.w,k.h);g.fillStyle='#ffffff12';g.fillRect(k.x-5,y-10,k.w+10,14);for(const [q,yy,on,f] of k.f){const vivo=on&&!(Math.sin(t*.35+f)>.985);g.fillStyle=vivo?'#ffca6b':'#151c40';g.fillRect(k.x+q,y+yy,28,40);if(vivo){g.fillStyle='#ffca6b22';g.fillRect(k.x+q-7,y+yy-7,42,54)}}}
 const m=g.createLinearGradient(0,TERRA,0,H);m.addColorStop(0,'#20244a');m.addColorStop(1,'#0c1030');g.fillStyle=m;g.fillRect(0,TERRA,W,H-TERRA);g.fillStyle='#3a3f70';g.fillRect(0,TERRA,W,10);
 // riflesso ambra a terra
 const r=g.createRadialGradient(540,TERRA+60,20,540,TERRA+60,560);r.addColorStop(0,'#ffb12d40');r.addColorStop(1,'#ffb12d00');g.fillStyle=r;g.save();g.beginPath();g.rect(0,TERRA,W,H);g.clip();g.fillRect(0,TERRA,W,H-TERRA);g.restore()}
function rr(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=f;g.fill()}
function palina(t){ // palo e cassa
 rr(516,250,48,TERRA-250+26,10,'#0e1534');g.fillStyle='#3b478a';g.fillRect(522,250,7,TERRA-250+20);rr(470,TERRA+8,140,26,12,'#0e1534');
 const x=DX-30,y=DY-34,w=NX*P+60,h=NY*P+68;g.save();g.shadowColor='#000a';g.shadowBlur=50;g.shadowOffsetY=20;rr(x-10,y-10,w+20,h+20,40,'#16204f');g.restore();rr(x-10,y-10,w+20,h+20,40,'#1b2760');rr(x,y,w,h,32,'#0a0806');
 g.drawImage(spento,0,0);
 // targa
 g.font='800 40px Bar';const s1='CENTOCELLE',s3='CHE È SUCCESSO?';const w1=(g.font='800 34px Int',g.measureText(s1).width),w2=(g.font='italic 40px Ser',g.measureText('da vicino').width),w3=(g.font='800 32px Int',g.measureText(s3).width);const tot=w1+12+w2+34+w3+34+28,x0=540-tot/2,ty=292;
 rr(x0-4,ty-4,tot+8,72,36,'#0c1236');rr(x0,ty,tot,64,32,'#fff8ea');g.save();g.beginPath();g.roundRect(x0,ty,tot,64,32);g.clip();g.fillStyle='#ffb21f';g.fillRect(x0+28+w1+12+w2+18,ty,999,64);g.restore();
 g.textBaseline='middle';g.fillStyle='#0c1236';g.font='800 34px Int';g.fillText(s1,x0+28,ty+34);g.font='italic 40px Ser';g.fillText('da vicino',x0+28+w1+12,ty+32);g.font='800 32px Int';g.fillText(s3,x0+28+w1+12+w2+18+17,ty+34)}
// ---- chi aspetta, di spalle
const GENTE=[{x:150,s:1.06,g:'#c8533f',k:'#3a2418',t:0},{x:360,s:.9,g:'#e9b44c',k:'#1c1410',t:1},{x:800,s:1.12,g:'#3f7f77',k:'#d9d2c8',t:2},{x:980,s:.8,g:'#7a5fb0',k:'#6b3c1e',t:3}];
function gente(t,ecc){for(const p of GENTE){const sal=ecc>0?Math.abs(Math.sin(t*9+p.t))*22*ecc:0,y=H+20-sal+Math.sin(t*1.7+p.t)*4;g.save();g.translate(p.x,y);g.scale(p.s,p.s);g.rotate(Math.sin(t*.9+p.t*2)*.018);
  g.fillStyle=p.g;g.beginPath();g.moveTo(-135,60);g.quadraticCurveTo(-128,-150,-46,-166);g.lineTo(46,-166);g.quadraticCurveTo(128,-150,135,60);g.fill();g.fillStyle='#0002';g.beginPath();g.moveTo(60,60);g.quadraticCurveTo(100,-140,30,-166);g.lineTo(46,-166);g.quadraticCurveTo(128,-150,135,60);g.fill();
  g.fillStyle='#c98f6b';g.fillRect(-24,-200,48,46);g.fillStyle='#d9a07c';g.beginPath();g.ellipse(-64,-248,12,19,0,0,7);g.ellipse(64,-248,12,19,0,0,7);g.fill();g.fillStyle=p.k;g.beginPath();g.ellipse(0,-262,66,76,0,0,7);g.fill();
  if(p.t===1){g.beginPath();g.ellipse(0,-352,30,28,0,0,7);g.fill()}if(p.t===3){g.beginPath();g.roundRect(-70,-262,140,120,40);g.fill()}if(p.t===0){g.fillStyle='#20386e';g.beginPath();g.ellipse(0,-284,70,60,0,Math.PI,0);g.fill();g.fillRect(-70,-290,140,20);g.fillStyle='#fff8ea';g.beginPath();g.arc(0,-346,12,0,7);g.fill()}
  // luce ambra del display sui bordi
  g.strokeStyle='#ffbe4a66';g.lineWidth=5;g.beginPath();g.ellipse(0,-262,64,74,0,Math.PI*1.12,Math.PI*1.88);g.stroke();g.restore()}}
// ---- il mezzo che passa davanti
function mezzo(x,t){const y=600,h=960,w=2300;g.save();g.translate(x,0);const l=g.createLinearGradient(-900,0,0,0);
 rr(0,y,w,h,70,'#e9e2d2');g.fillStyle='#2b57c4';g.fillRect(0,y+h-300,w,120);g.fillStyle='#ffb21f';g.fillRect(0,y+h-176,w,20);
 for(let i=0;i<5;i++){rr(70+i*440,y+110,390,400,26,'#17224f');g.fillStyle='#ffd98a';g.globalAlpha=.85;g.beginPath();g.roundRect(82+i*440,y+122,366,376,20);g.fill();g.globalAlpha=1;for(let k=0;k<2;k++){const px=170+i*440+k*180;g.fillStyle=['#2d3160','#7b3b3b','#33574f','#4b3a6d'][(i+k)%4];g.beginPath();g.ellipse(px,y+400,46,54,0,0,7);g.fill();g.beginPath();g.roundRect(px-74,y+440,148,90,40);g.fill()}g.fillStyle='#e9e2d2';g.fillRect(70+i*440,y+498,390,60)}
 for(const q of [330,1780]){g.fillStyle='#10142c';g.beginPath();g.arc(q,y+h-30,130,0,7);g.fill();g.fillStyle='#8d93b0';g.beginPath();g.arc(q,y+h-30,62,0,7);g.fill();g.save();g.translate(q,y+h-30);g.rotate(-t*14);g.fillStyle='#10142c';for(let k=0;k<5;k++){g.rotate(Math.PI*2/5);g.fillRect(-6,-56,12,34)}g.restore()}
 rr(-6,y+h-250,40,70,16,'#fff6cf');const f=g.createLinearGradient(-900,0,0,0);f.addColorStop(0,'#fff3c000');f.addColorStop(1,'#fff3c0aa');g.fillStyle=f;g.beginPath();g.moveTo(0,y+h-250);g.lineTo(-900,y+h-420);g.lineTo(-900,y+h-20);g.lineTo(0,y+h-180);g.fill();g.restore()}
async function vai(i){const t=i/FPS;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
 const z=1.014+.012*Math.sin(t*.5)+.022*(1-eo(seg(t,0,.8)))+(t>2.35&&t<2.7?.02*Math.sin((t-2.35)*60)*(1-seg(t,2.35,2.7)):0);
 g.save();g.translate(540,760);g.scale(z,z);g.translate(-540,-760);strada(t);palina(t);
 let pg=PAG.find(p=>t>=p.a&&t<p.b);og.clearRect(0,0,NX,NY);if(pg){const u=t-pg.a;pg.f(u);
  if(pg.a>0&&u<.22){const k=u/.22,righe=Math.floor(k*NY);og.clearRect(0,righe,NX,NY-righe);if(righe<NY){og.fillStyle=A;og.fillRect(0,righe,NX,1)}}
  accendi();const fl=.94+.06*Math.sin(t*50);g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.55*fl;g.filter='blur(16px)';g.drawImage(luci,0,0);g.filter='blur(5px)';g.globalAlpha=.6*fl;g.drawImage(luci,0,0);g.restore();g.drawImage(luci,0,0)}
 g.restore();
 if(t>16.4){const a=eo(seg(t,16.4,16.8));g.globalAlpha=a;g.font='700 46px Int';g.textBaseline='middle';const s='Scrivilo nei commenti.',w=g.measureText(s).width;rr(540-w/2-34,1178+(1-a)*30,w+68,82,41,'#fff8ea');g.fillStyle='#0c1236';g.fillText(s,540-w/2,1221+(1-a)*30);g.globalAlpha=1}
 if(t>8.05&&t<10.0)mezzo(1500-4300*seg(t,8.05,9.95)**1.05,t);
 const ecc=t>5.7&&t<7.0?Math.sin(seg(t,5.7,7.0)*Math.PI):0;gente(t,ecc)}
(async()=>{await Promise.all(['20px J10','20px J15','20px J20','800 30px Int','700 30px Int','italic 30px Ser','800 30px Bar'].map(f=>document.fonts.load(f,'ÈàABC')));window.pronto=1})();
