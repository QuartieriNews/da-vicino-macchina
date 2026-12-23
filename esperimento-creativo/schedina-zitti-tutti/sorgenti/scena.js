/* ================= inquadratura ================= */
var W0=function(k,i){return T[k]+PA[k][i][1]};
// [tempo, x, y del punto guardato, altezza sullo schermo, ingrandimento]
var KA=[[0,540,960,960,1.0],[T.r1-.44,540,960,960,1.0],[T.r1+.04,543,RY(0),580,1.27],[T.r2-.05,543,RY(0)+14,590,1.27],[T.r2+.3,543,RY(1),600,1.27],[T.r2+3.0,543,RY(3),640,1.27],[T.quattro+.35,540,RY(2),590,1.14],[T.r3-.10,540,RY(2),590,1.14],[T.r3+.40,543,RY(4),640,1.28],[T.gorilla-.1,543,RY(4),640,1.28],[T.gorilla+.2,548,RY(5),670,1.15],[T.r4-.08,545,RY(5),650,1.15],[T.r4+.25,543,RY(5),640,1.28],[T.dorce,543,RY(5),640,1.28],[T.dorce+.45,555,RY(8),760,1.08],[T.r5+.35,555,RY(8),760,1.08],[T.r5+1.0,545,RY(7),700,1.18],[T.undici,543,RY(6),650,1.26],[T.r6-.05,543,RY(6),650,1.26],[T.r6+.45,543,RY(7),640,1.28],[T.brave+.1,543,RY(7),640,1.28],[T.r7-.1,543,RY(8),660,1.24],[T.r7+.35,543,RY(9),660,1.24],[T.r7+3.7,543,RY(11),680,1.24],[T.rifanno+.45,540,960,960,1.0],[T.magna-.02,540,960,960,1.0],[T.magna+.42,790,1420,1010,1.56],[T.att-.10,795,1420,1010,1.62],[T.att+.16,262,1430,960,1.95],[DUR,262,1420,960,2.12]];
function cam(t){var i=0;while(i<KA.length-2&&t>KA[i+1][0])i++;var a=KA[i],b=KA[i+1],p=seg(t,a[0],b[0]);p=p*p*(3-2*p);return[1,2,3,4].map(function(k){return lerp(a[k],b[k],p)})}

/* ================= fumetti ================= */
var URLI=[
 urlo([['ZITTI',226,-34,RO],['TUTTI!',226,176,RO]],540,700,405,238,-.2,T.parla+.02,RO,-.05),
 urlo([['PARLA',120,-66],['MONTESACRO!',190,100,GI]],540,690,440,205,T.parla+.04,T.fredda-.02,IN,.03),
 urlo([['MA SE FREDDA',112,-30],['’A PASTA!',150,102,RO]],430,1040,330,165,T.fredda,T.r1-.30,IN,-.03,0,[190,400,250]),
 urlo([['DAJE!',240,84,GI]],540,1040,300,150,T.daje-.02,T.r2-.02,IN,-.06),
 urlo([['4 VITTORIE',150,-26,GI],['FORI CASA!',118,100]],540,1000,380,180,T.quattro-.02,T.r3-.02,IN,.03),
 urlo([['ER GORILLA?',138,-24,RO],['E ’NDO STA?',112,96]],470,1090,360,170,T.gorilla-.02,T.r4+.02,IN,-.03,0,[210,440,240]),
 urlo([['’A SBOFARDA?',112,-22,RO],['E CH’È, ’N DORCE?',88,74]],338,800,300,140,T.dorce-.02,T.r5+.02,IN,-.03,0,[120,360,200]),
 urlo([['11 GOL!',215,76,RO]],540,1010,350,150,T.undici-.02,T.r6,IN,-.05),
 urlo([['BRAVE,',130,-26],['’E REGAZZE!',142,96,RO]],470,960,350,165,T.brave-.02,T.r7+.02,IN,.03,0,[200,430,230]),
 urlo([['’A PROSSIMA',122,-26],['SE RIFANNO!',132,92,GI]],540,1360,370,165,T.rifanno,T.squadra-.02,IN,-.03),
 urlo([['ALLORA, SE MAGNA?',128,44,RO]],540,400,420,115,T.magna-.02,T.att-.12,IN,-.03),
 urlo([['TOC!',190,66,GI]],250,690,185,115,T.toc+.01,T.att-.06,IN,-.12),
 urlo([['ATTENZIONE!',150,52,GI]],540,560,400,120,T.att+.02,DUR+1,IN,-.04)];
function domanda(t){var p=E.back(seg(t,T.squadra+.45,T.squadra+.72))*(1-E.i(seg(t,T.magna-.12,T.magna+.05)));if(p<=0)return;g.save();g.translate(540,1262);g.rotate(-.02);g.scale(p,p);rr(-440,-74,880,142,40);g.save();g.shadowColor='rgba(36,8,60,.4)';g.shadowBlur=22;g.shadowOffsetY=12;g.fillStyle=IN;g.fill();g.restore();g.textAlign='center';g.font='92px Ban';g.letterSpacing='2px';g.fillStyle='#ffcf3f';g.fillText('E ’A SQUADRA TUA?',0,8);g.font='800 34px Bri';g.letterSpacing='-.5px';g.fillStyle='#fffdf5';g.fillText('scrivi il risultato nei commenti',0,50);g.letterSpacing='0px';g.restore()}
function undiciPalle(t){var u=t-T.undici;if(u<-.05||u>1.35)return;for(var i=0;i<11;i++){var a=i/11*TAU+.3,p=E.back(seg(u,.02+i*.035,.22+i*.035))*(1-E.i(seg(u,1.0,1.3))),r=360+(i%3)*46;if(p<=0)continue;palla(540+Math.cos(a)*r*1.10,1030+Math.sin(a)*r*.62,46*p,t*3+i,i,t,1,1)}}
function botto(x,y,p,r0,r1,c){if(p<=0||p>=1)return;g.save();g.translate(x,y);g.beginPath();for(var i=0;i<44;i++){var a=i/44*TAU,r=lerp(r0,r1,p)*(i%2?1:.60);g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.globalAlpha=1-p*p;g.fillStyle=c;g.fill();riga(IN,7);g.restore()}

/* ================= tutto insieme ================= */
var pronto=false,GR,cap=L.didascalie(document.getElementById('cap'),PAROLE.map(function(w){return[w[0],w[1],w[2]]}),{max:17}),cE=document.getElementById('cap'),br=document.getElementById('brand'),inv=document.getElementById('invito');
function mondo(t){var d=function(i){return salto(t,i)};g.drawImage(FON,-OX,-OX);
  bottiglia(1002,120,d(2));pane(72,96,d(4));bicchiere(1010,1216,d(3),70);posata(486,1500,d(1),-.10,'f');posata(1008,1520,d(5),.09,'c');
  g.save();g.translate(540,702);g.rotate(-.010+Math.sin(Math.min(1,seg(t,0,.4))*Math.PI)*.012);g.translate(-540,-702);g.drawImage(PAP,PX-80,PY-60);righe(t);g.restore();
  radio(t,d(2));
  // la pasta: arriva sul foglio, il nonno la tira via
  var a=T.fredda-.26,b=T.fredda+.03,x,y,r=0,c=T.r1-.52,e=T.r1-.18;if(t>a){if(t<b){var p=E.o(seg(t,a,b));x=lerp(1520,560,p);y=lerp(1040,720,p);r=(1-p)*.5;piattoPasta(x,y,(1-p)*1.1,r,t)}else{var q=E.b?E.o(seg(t,c,e)):E.o(seg(t,c,e)),ds=t>T.toc?Math.exp(-(t-T.toc)*9)*Math.sin((t-T.toc)*70)*7:0;x=lerp(560,748,q)+ds;y=lerp(720,1462,q);piattoPasta(x,y,0,q*.35,t)}
    if(t<T.fredda+.62){var h=E.i(seg(t,T.fredda+.16,T.fredda+.60));braccio('nonna',lerp(x+250,1700,h),lerp(y+40,1100,h),300,-1.32)}
    if(t>c-.24&&t<e+.30){var k=E.o(seg(t,c-.24,c)),kv=E.i(seg(t,e+.02,e+.28));braccio('nonno',x-40,lerp(2300,y+236,k)+kv*1100,270,.02)}}
  // maritozzo e zampata
  var ma=T.dorce+PA.dorce[2][1]-.16,mb=ma+.26,zx=zampa.x;if(t>ma&&t<T.r5+1.6){var pp=E.o(seg(t,ma,mb)),mx=lerp(1500,790,pp),my=lerp(1180,1030,pp);if(t>T.r5+1.05)mx=lerp(790,1400,E.i(seg(t,T.r5+1.05,T.r5+1.55)));maritozzo(mx,my,(1-pp)*1.0,(1-pp)*.6);if(t<mb+.55){var hh=E.i(seg(t,mb+.10,mb+.50));braccio('nonna',lerp(mx+170,1700,hh),lerp(my+30,1320,hh),290,-1.30)}}
  zampa(t);
  // il nonno scrive
  scrive(t);
  // la nonna indica il Gorilla
  var ga=T.gorilla-.14,gb=T.r4-.02;if(t>ga&&t<gb+.3){var gh=E.back(seg(t,ga,ga+.28))*(1-E.i(seg(t,gb,gb+.26)));braccio('nonna',lerp(1750,800,gh),lerp(1150,RY(4)+92+Math.sin(t*16)*9,gh),250,-1.12+Math.sin(t*16)*.05)}
  // forchetta sul ghiaccio
  var fa=T.toc-.46;if(t>fa){var fh=E.o(seg(t,fa,T.toc-.20)),giu=t<T.toc-.10?0:t<T.toc?seg(t,T.toc-.10,T.toc):1-.40*E.o(seg(t,T.toc,T.toc+.10)),fx=lerp(1600,984,fh)+(1-giu)*46,fy=lerp(900,1262,fh)-(1-giu)*92,vib=t>T.toc?Math.sin((t-T.toc)*95)*.12*Math.exp(-(t-T.toc)*7):0;
    g.save();g.translate(fx,fy);g.rotate(.72+vib);g.scale(1.2,1.2);g.rotate(Math.PI);posata(0,0,0,0,'f');g.restore();braccio('nonna',fx+128,fy-128,240,-2.08+vib*.3);botto(858,1410,seg(t,T.toc,T.toc+.22),24,104,'#fffdf5')}
}
function scrive(t){var R0=T.righe,i=-1;for(var k=0;k<13;k++)if(t>=R0[k][0]-.42)i=k;if(i<0)return;var a=R0[i][0],d=R0[i][1],u=seg(t,a,a+d),x=lerp(XT-8,XC+10,u),y=RY(i)-14+Math.sin(t*46)*8*(u>0&&u<1?1:0),fine=a+d+.10,via=0,pre=i&&t<a?i-1:null;
  // da una riga all'altra
  if(t<a){var p=seg(t,Math.max(a-.42,i?R0[i-1][0]+R0[i-1][1]:0),a);p=p*p*(3-2*p);if(i&&a-(R0[i-1][0]+R0[i-1][1])<.9){x=lerp(XC+10,XT-8,p);y=lerp(RY(i-1)-14,RY(i)-14,p)-Math.sin(p*Math.PI)*26}else via=1-E.o(seg(t,i?a-.40:a-.02,i?a:a+.16))}
  var pr=i<12?R0[i+1][0]-.42:99;if(t>fine)via=pr-fine>.5||i===12?E.i(seg(t,fine+.05,fine+.42)):0;
  if(via>=1)return;penna(x+via*260,y+via*1500,232,-.50+via*.2)}
function paint(t){if(!pronto)return;t=clamp(t,0,DUR-.001);G0.setTransform(1,0,0,1,0,0);G0.globalAlpha=1;g=G0;var K=cam(t),Q=function(t0,a,f,v){return t<t0||t>t0+.9?0:Math.exp(-(t-t0)*(v||8))*Math.sin((t-t0+.012)*(f||62))*a};
  var sy=Q(-.03,46,58,7)+Q(T.daje+.03,14)+Q(T.righe[4][0]+T.righe[4][1]+.2,16)+Q(T.undici+.03,14)+Q(T.toc,24),sx=Q(-.03,26,75,7)+Q(T.toc,12,80),z=K[3]*(1+.09*Math.exp(-(t+.03)*6)*(t<1?1:0));
  g.save();g.translate(540+sx,K[2]+sy);g.scale(z,z);g.translate(-K[0],-K[1]);mondo(t);
  // il pugno che fa tremare il tavolo
  if(t<T.fredda-.3){var via=E.i(seg(t,T.parla-.10,T.parla+.34)),bz=Math.abs(Math.sin(Math.min(1,seg(t,T.parla-.55,T.parla-.2))*Math.PI))*0;botto(560,1240,seg(t,-.10,.22),230,820,'#ffcf3f');braccio('nonno',560,1290+via*1500,430*(1+.10*Math.exp(-(t+.02)*16)),-.05)}
  g.restore();
  var sc=seg(t,T.r2+.2,T.r2+.8)*(1-seg(t,T.rifanno+.05,T.rifanno+.4));if(sc>0){var sf=g.createLinearGradient(0,150,0,300);sf.addColorStop(0,'rgba(36,13,70,.96)');sf.addColorStop(.62,'rgba(36,13,70,.90)');sf.addColorStop(1,'rgba(36,13,70,0)');g.save();g.globalAlpha=sc;g.fillStyle=sf;g.fillRect(0,0,1080,300);g.restore()}
  undiciPalle(t);URLI.forEach(function(f){f(t)});domanda(t);
  var v=g.createRadialGradient(540,900,760,540,960,1300);v.addColorStop(0,'rgba(60,8,60,0)');v.addColorStop(1,'rgba(60,8,60,.36)');g.fillStyle=v;g.fillRect(0,0,1080,1920);g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.10;g.drawImage(GR,0,0,1080,1920);g.restore();
  var i0=T.quattro+.25,i1=T.r3+1.3,o=E.o(seg(t,i0,i0+.25))*(1-seg(t,i1,i1+.15)),nas=t>T.magna+.1||t<.22,do_=t>T.squadra+.40&&t<T.magna;inv.style.opacity=o;inv.style.transform='translateX(-50%) translateY('+(1-o)*-60+'px) rotate(-1deg)';br.style.opacity=nas?0:1-o;cE.style.opacity=do_?0:1;cE.style.top=(t<T.parla||t>T.rifanno-.05&&t<T.squadra?1500:t>T.magna?1650:1300)+'px';cap(t)}
window.PAINT=paint;
var s={t:0},tl=gsap.timeline({paused:true,onUpdate:function(){paint(s.t)}});tl.to(s,{t:DUR,duration:DUR,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;
