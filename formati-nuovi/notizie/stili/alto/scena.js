const $=i=>document.getElementById(i),{key,seg,E,clamp,lerp}=LAB;
const DUR=20.0,FPS=30;window.DUR=DUR;window.FPS=FPS;
const POSTO=[7.085,-2.345];                       // ex Agip, via Casilina, metro Parco di Centocelle
const LINEA=[[6.86,2.72],[7.06,2.50],[7.24,2.10],[7.40,1.80],[7.50,1.50],[7.62,1.20],[7.68,.95],[7.70,.60],[7.69,.30],[7.67,0],[7.64,-.30]];   // viale Togliatti, Ponte Mammolo - via Ostuni
const SEGUE=[[7.64,-.30],[7.60,-.60],[7.565,-1.0],[7.55,-1.4],[7.51,-1.8],[7.46,-2.0],[7.36,-2.2],[7.22,-2.42]];
const R=Roma($('c'),'roma/');window.R=R;R.quanti=1;R.dpr=1;
/* ---- telecamera: [secondi, valore] ---- */
const C={x:[[0,6.75],[3.4,7.10],[8.7,7.095],[11.0,7.42],[15.4,7.56],[17.8,7.10],[20,7.05]],
 y:[[0,-3.3],[3.4,-2.31],[8.7,-2.30],[11.0,1.30],[15.4,-.15],[17.8,-1.5],[20,-1.32]],
 d:[[0,5.4],[3.4,.46],[8.7,.37],[11.0,2.1],[15.4,1.25],[17.8,1.85],[20,2.05]],
 p:[[0,29],[3.4,20],[8.7,17],[11.0,30],[15.4,24],[17.8,21],[20,21]],
 yaw:[[0,-.55],[3.4,.02],[8.7,.46],[11.0,2.72],[15.4,2.95],[17.8,3.5],[20,3.57]],
 m:[[0,955],[8.7,978],[11.0,1050],[15.4,1072],[20,1090]]};
const val=(k,t)=>key(C[k],t);
/* ---- testi che salgono da dietro una riga ---- */
function righe(el,L,o){el.innerHTML=L.map(r=>`<span class=riga style="font-size:${r[1]}px"><b>${r[0]}</b></span>`).join('');const B=[...el.querySelectorAll('b')];
 return t=>{if(t<o.a-.1||t>o.b+.5){el.style.display='none';return}el.style.display='';B.forEach((b,i)=>{const s=o.a+(L[i][2]??i*.13),p=o.a<=0&&i<(o.subito||0)?1:E.o5(seg(t,s,s+.55)),q=E.i(seg(t,o.b+i*.05,o.b+.32+i*.05));b.style.transform=`translateY(${(1-p)*108-q*112}%)`})}}
const su1=document.createElement('div'),su2=document.createElement('div');[su1,su2].forEach(e=>{e.className='ab';e.style.cssText='left:0;width:1080px';$('su').append(e)});
const T1=righe(su1,[['UN BENZINAIO',176],['CHIUSO DA 20 ANNI',131,0],['HA RIAPERTO.',150,0]],{a:0,b:1.95,subito:3});
const su3=document.createElement('div');su3.className='ab';su3.style.cssText='left:0;width:1080px;top:40px';$('su').append(su3);
const T3=righe(su3,[['SENZA',210],['<span class=oro>BENZINA.</span>',262]],{a:2.15,b:3.95});
const T2=righe(su2,[['IL TRAM DELLA',150],['TOGLIATTI:',178],['QUANDO SI SALE?',150]],{a:9.0,b:11.35});
$('su').style.top='384px';
/* ---- fatti ---- */
function fatto(n,t,a,b,o={}){const e=document.createElement('div');e.className='ab fatto';e.style.top=(o.y||985)+'px';e.innerHTML=(n!=null?`<div class=n style="${o.fs?`font-size:${o.fs}px`:''}">${n}</div>`:'')+`<div class=t>${t}</div>`;$('fatti').append(e);const N=e.querySelector('.n');
 return q=>{const i=E.back(seg(q,a,a+.38)),u=E.i(seg(q,b,b+.22));if(q<a||q>b+.24){e.style.display='none';return}e.style.display='';e.style.opacity=clamp((q-a)/.12)*(1-u);e.style.transform=`translateY(${(1-i)*60-u*40}px) scale(${.9+.1*i})`;if(o.conta&&N)N.textContent=Math.round(lerp(o.conta[0],o.conta[1],E.o(seg(q,a+.05,a+.75))))}}
const F=[fatto('20 ANNI','di abbandono, e un incendio nel 2022',4.35,5.85,{y:408,fs:250}),fatto('6 DICEMBRE','riapre: adesso è la Casa del Parco',6.0,7.35,{y:408,fs:230}),fatto('8 ASSOCIAZIONI','daranno una mano a tenerla viva',7.5,8.6,{y:408,fs:196}),
 fatto('DICEMBRE','la fine prevista dei lavori, primo tratto',11.75,13.1,{y:408,fs:240}),fatto('PRIMAVERA','le prove dei tram, senza passeggeri',13.25,14.6,{y:408,fs:240}),fatto('A BORDO?','Una data ancora non c’è.',14.75,16.0,{y:408,fs:240})];
/* ---- etichette attaccate al posto ---- */
function eti(html,x,y,h,a,b){const e=document.createElement('div');e.className='ab eti';e.innerHTML=html;$('eti').append(e);return t=>{const q=t>a&&t<b+.25&&R.proietta(x,y,h);if(!q){e.style.display='none';return}e.style.display='';const p=E.back(seg(t,a,a+.35)),u=seg(t,b,b+.2);e.style.left=clamp(q[0],190,890)+'px';e.style.top=(q[1])+'px';e.style.opacity=clamp((t-a)/.1)*(1-u);e.style.transform=`translate(-50%,-100%) scale(${p*(1-.2*u)})`}}
const L=[eti('via Casilina<small>metro Parco di Centocelle</small>',POSTO[0],POSTO[1],.050,3.2,8.5),eti('Ponte Mammolo<small>metro B</small>',LINEA[0][0],LINEA[0][1],.07,10.9,13.0),eti('via Ostuni<small>al Quarticciolo</small>',7.64,-.30,.06,13.2,16.0)];
/* ---- luce sul posto e linea del tram ---- */
const NS='http://www.w3.org/2000/svg',sv=$('sv');sv.innerHTML=`<defs><linearGradient id=lu x1=0 y1=1 x2=0 y2=0><stop offset=0 stop-color="#ffcf4d" stop-opacity=1 /><stop offset=.4 stop-color="#ffb52e" stop-opacity=.45 /><stop offset=1 stop-color="#ffcf4d" stop-opacity=0 /></linearGradient><filter id=al x=-40% y=-40% width=180% height=180%><feGaussianBlur stdDeviation=14 /></filter><filter id=mo x=-80% y=-10% width=260% height=120%><feGaussianBlur stdDeviation="9 2" /></filter></defs>`;
const el=(n,a)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);sv.append(e);return e};
const fascio=el('path',{fill:'url(#lu)',filter:'url(#mo)'}),anelli=[0,1,2].map(()=>el('path',{fill:'none',stroke:'#ffcf4d','stroke-width':5}));
const seg2=el('path',{fill:'none',stroke:'#fff8ea','stroke-width':5,'stroke-dasharray':'3 17','stroke-linecap':'round',opacity:.8}),alone=el('path',{fill:'none',stroke:'#ffb52e','stroke-width':30,'stroke-linecap':'round','stroke-linejoin':'round',filter:'url(#al)',opacity:.85}),lin=el('path',{fill:'none',stroke:'#ffe39a','stroke-width':11,'stroke-linecap':'round','stroke-linejoin':'round'}),tram=el('circle',{r:17,fill:'#fff',stroke:'#ff5a3c','stroke-width':9});
const cerchio=(x,y,r)=>{let s='';for(let i=0;i<=40;i++){const a=i/40*Math.PI*2,q=R.proietta(x+Math.cos(a)*r,y+Math.sin(a)*r,.001);if(!q)return'';s+=(i?'L':'M')+q[0].toFixed(1)+' '+q[1].toFixed(1)}return s};
function lungo(P,k){const l=[0];for(let i=1;i<P.length;i++)l.push(l[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const T=l[l.length-1]*k,o=[];for(let i=1;i<P.length;i++){const n=8;for(let j=0;j<=n;j++){const u=l[i-1]+(l[i]-l[i-1])*j/n;if(u>T){const v=(T-l[i-1])/(l[i]-l[i-1]);o.push([lerp(P[i-1][0],P[i][0],v),lerp(P[i-1][1],P[i][1],v)]);return o}o.push([lerp(P[i-1][0],P[i][0],j/n),lerp(P[i-1][1],P[i][1],j/n)])}}return o}
const via=P=>{let s='',m=1;for(const p of P){const q=R.proietta(p[0],p[1],.004);if(!q||q[1]>2600||q[1]<-600){m=1;continue}s+=(m?'M':'L')+q[0].toFixed(1)+' '+q[1].toFixed(1);m=0}return s};
/* ---- cielo ---- */
const rgb=c=>`rgb(${c.map(v=>v|0)})`;{const x=$('stelle').getContext('2d');let s=11;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<360;i++){const b=r();x.globalAlpha=.25+.75*b*b;x.fillStyle='#fff';x.beginPath();x.arc(r()*1080,r()*900,.9+b*b*2,0,7);x.fill()}}
function cielo(){const V=R.V,c=V.col,h=V.oriz*100,al=V.al,az=R.sole(R.minuti).az-R.cam.yaw,dif=Math.atan2(Math.sin(az),Math.cos(az));const ros=Math.exp(-Math.pow((al-.5)/6.5,2))*.62;
 let g=`linear-gradient(${rgb(c.alto)} 0%,${rgb(c.alto.map((v,i)=>(v*.55+c.oriz[i]*.45)*(1-ros)+[222,124,150][i]*ros))} ${(h*.62).toFixed(1)}%,${rgb(c.oriz)} ${(h+1).toFixed(1)}%)`;
 if(Math.abs(dif)<1.35&&al>-7){const x=50+Math.tan(dif*.72)*62,y=h-Math.max(al,-2)*1.15;g=`radial-gradient(circle at ${x.toFixed(1)}% ${y.toFixed(1)}%,rgba(255,250,228,${al>-1.5?.95:0}) 0,rgba(255,236,186,.7) 26px,rgba(255,190,110,.32) 190px,rgba(255,170,100,0) 620px),`+g}
 $('cielo').style.background=g;$('stelle').style.opacity=Math.max(0,c.notte*1.4-.5)}
/* ---- nome che sorge dietro i tetti, alla fine ---- */
$('dietro').innerHTML='<div style="font:italic 400 92px/1 Ser;margin-bottom:16px">E da te, a</div><div style="font-size:268px">CENTOCELLE</div>';
const fin=document.createElement('div');fin.className='ab fatto';fin.style.top='905px';fin.innerHTML='<div class=n style="font-size:178px;color:#fff8ea">CHE È SUCCESSO?</div><div class=t style="margin-top:10px">Scrivilo nei commenti.</div>';$('fatti').append(fin);
window.vai=async function(i){const t=i/FPS;const D=Math.exp(key(C.d.map(a=>[a[0],Math.log(a[1]),a[2]]),t));Object.assign(R.cam,{x:val('x',t),y:val('y',t),d:D,p:val('p',t),yaw:val('yaw',t)});R.minuti=val('m',t);R.disegna(1/FPS);cielo();
 T1(t);T2(t);T3(t);F.forEach(f=>f(t));L.forEach(f=>f(t));
 const a=E.o(seg(t,2.4,3.3))*(1-seg(t,8.4,8.9)),q=R.proietta(...POSTO,.004),s=R.proietta(...POSTO,.17);if(a>0&&q&&s){const w=clamp(13/R.cam.d,8,40),top=Math.max(700,s[1]);fascio.setAttribute('d',`M${q[0]-w} ${q[1]}L${q[0]-w*1.5} ${top}L${q[0]+w*1.5} ${top}L${q[0]+w} ${q[1]}Z`);fascio.setAttribute('opacity',a)}else fascio.setAttribute('opacity',0);
 anelli.forEach((e,k)=>{const u=((t-2.9)/1.8+k/3)%1;if(a>0&&t>2.9&&u>=0){e.setAttribute('d',cerchio(...POSTO,.012+u*.085));e.setAttribute('opacity',a*(1-u))}else e.setAttribute('opacity',0)});
 const k=E.sine(seg(t,10.6,14.0)),v=1-seg(t,16.0,16.6),P=k>0?via(lungo(LINEA,Math.max(k,.001))):'';lin.setAttribute('d',P);alone.setAttribute('d',P);[lin,alone].forEach(e=>e.setAttribute('opacity',v));const kk=seg(t,14.0,15.4);seg2.setAttribute('d',kk>0?via(lungo(SEGUE,kk)):'');seg2.setAttribute('opacity',.85*v);
 const pt=lungo(LINEA,Math.max(k,.001)).pop(),z=R.proietta(pt[0],pt[1],.006);if(k>0&&v>0&&z){tram.setAttribute('cx',z[0]);tram.setAttribute('cy',z[1]);tram.setAttribute('opacity',v*clamp(k*20))}else tram.setAttribute('opacity',0);
 const sf=E.o5(seg(t,16.6,17.8));$('dietro').style.top=(R.V.oriz*1920-306+(1-sf)*424)+'px';$('dietro').style.opacity=t>16.5?1:0;const ff=E.back(seg(t,17.7,18.1));fin.style.display=t>17.7?'':'none';fin.style.transform=`translateY(${(1-ff)*50}px)`;fin.style.opacity=clamp((t-17.7)/.15);
 const luce=clamp(1-Math.abs(0));$('alto2').style.opacity=t>16.2?1-seg(t,16.2,16.8):1;
 const pe=t>16.3?1-E.i(seg(t,16.3,16.6)):1;$('pil').style.opacity=pe};
(async()=>{await document.fonts.ready;await Promise.all([document.fonts.load('100px Bebas'),document.fonts.load('italic 40px Ser'),document.fonts.load('800 40px Inter')]);await R.carica();await new Promise(r=>setTimeout(r,1500));
 for(const p of [POSTO,[7.4,1.4],[7.5,0],[7.1,-1.5],[7.6,-1],[7.1,2.6]])await R.prepara(...p);Object.assign(R.cam,{x:7.1,y:-2.3,d:1,p:25,yaw:0});R.minuti=962;for(let i=0;i<6;i++)R.disegna(1);R.orologio(20);await window.vai(0);window.pronto=1})();
