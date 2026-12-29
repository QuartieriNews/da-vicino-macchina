// motore.js: carica e programma un reel nel composer di Business Suite. Dati in cap.json: {c,pag,d:'25/12/2026',dl:'25 December 2026',h,m,n,peso}
window.__w=ms=>new Promise(r=>setTimeout(r,ms));
window.__b=(t,giu)=>[...document.querySelectorAll('[role=button],button,[role=radio]')].find(e=>e.innerText.trim()===t&&(!giu||e.getBoundingClientRect().top>innerHeight*.6));
window.__leggi=()=>[...document.querySelectorAll('input')].filter(i=>/\d\d\/\d\d\/\d{4}|\d Jan|\d Dec/.test(i.value)).map(i=>i.value).join(' ')+' | '+[...document.querySelectorAll('[role=spinbutton]')].map(e=>e.getAttribute('aria-valuenow')).join(' ');
window.__carica=async()=>{ window.__cok=false; window.__atteso='-'; try{
  window.__q=JSON.parse(await __p['cap.json'].text()); const q=__q;
  const k=Object.keys(__p).filter(x=>x.startsWith('part_')).sort(); const f=new File(k.map(x=>__p[x]),'reel.mp4',{type:'video/mp4'});
  if(!__pag.startsWith(q.pag))return 'STOP pagina '+__pag; if(k.length!==q.n||f.size!==q.peso)return 'STOP pezzi '+k.length+' '+f.size;
  __b('Add video').click(); await __w(700); const inp=__qnInputs.at(-1); const dt=new DataTransfer(); dt.items.add(f); inp.files=dt.files;
  inp.dispatchEvent(new Event('input',{bubbles:true})); inp.dispatchEvent(new Event('change',{bubbles:true})); document.getElementById('qn-chunk').style.display='none';
  let t=0; while(t<25&&__b('Next').getAttribute('aria-disabled')==='true'){await __w(1000);t++} await __w(1500);
  const e=document.querySelector('[contenteditable=true]'); e.scrollIntoView({block:'center'}); e.focus(); await __w(400);
  const d2=new DataTransfer(); d2.setData('text/plain',q.c); e.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d2,bubbles:true,cancelable:true})); await __w(1300);
  e.blur(); await __w(1200); /* senza blur la didascalia si vede ma NON viene salvata (errore del 23/12) */ const n=s=>s.replace(/\s+/g,''); window.__cok=n(e.innerText)===n(q.c); return q.pag+' '+q.dl+' '+q.h+':'+q.m+' video dopo '+t+' s, didascalia '+__cok}catch(e){return 'STOP '+e.message}};
window.__data=async()=>{try{const q=__q; if(!__cok)return 'STOP didascalia';
  for(let i=0;i<14&&!__b('Schedule');i++){const x=__b('Next'); if(x&&x.getAttribute('aria-disabled')!=='true')x.click(); await __w(2500)} await __w(1000); [...document.querySelectorAll('*')].filter(e=>e.scrollTop>0).forEach(e=>{e.scrollTop=0});
  let s; for(let i=0;i<10&&!(s=__b('Schedule'));i++)await __w(700); if(!s)return 'STOP manca Schedule'; s.click(); await __w(1500);
  const set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;
  for(const i of [...document.querySelectorAll('input')].filter(i=>/\d\d\/\d\d\/\d{4}|\d Jan|\d Dec/.test(i.value))){i.focus();await __w(300);set.call(i,q.d);i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}));await __w(300);i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true}));await __w(300);i.blur();await __w(300)}
  const V=[q.h,q.m,q.h,q.m]; for(let j=0;j<4;j++)for(let k=0;k<70;k++){const e=[...document.querySelectorAll('[role=spinbutton]')][j];const v=+e.getAttribute('aria-valuenow');if(v===V[j])break;e.focus();const g=v<V[j]?'ArrowUp':'ArrowDown';e.dispatchEvent(new KeyboardEvent('keydown',{key:g,code:g,keyCode:g==='ArrowUp'?38:40,which:g==='ArrowUp'?38:40,bubbles:true,cancelable:true}));await __w(40)}
  document.activeElement.blur(); await __w(700); window.__atteso=`${q.dl} ${q.dl} | ${q.h} ${q.m} ${q.h} ${q.m}`; return (__leggi()===__atteso?'OK ':'DIVERSO ')+__leggi()}catch(e){return 'STOP '+e.message}};
window.__programma=async()=>{ if(__leggi()!==__atteso||!__cok)return 'NON PROGRAMMATO '+__leggi(); const s=__b('Schedule',true); s.click();
  for(let i=0;i<20;i++){await __w(800); const d=[...document.querySelectorAll('[role=dialog]')].find(e=>/Reel scheduled/.test(e.innerText)); if(d){const t=d.innerText.replace(/\s+/g,' ').slice(0,130); const b=[...d.querySelectorAll('[role=button],button')].find(e=>e.innerText.trim()==='Done'); b&&setTimeout(()=>b.click(),400); return __q.pag+' '+t}} return 'NESSUNA CONFERMA '+[...document.querySelectorAll('[role=dialog]')].map(d=>d.innerText.slice(0,200)).join('|')};
