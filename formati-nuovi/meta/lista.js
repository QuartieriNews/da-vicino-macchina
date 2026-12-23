// lista.js: da valutare nella pagina «Content > Scheduled» (posts/scheduled_posts?asset_id=…&business_id=…).
// __elenco()        scorre la lista e la ricorda in __posts: {testo, data, dove: FB|IG, nuovo, fallito}
// __riassunto()    una riga per data: quanti nuovi, quanti vecchi; in fondo quanti posti senza didascalia
// __vecchi()       i post vecchi che hanno già accanto il reel nuovo (stessa data, stesso social)
// __inBozze(post)  sposta quel post nelle bozze; non tocca mai un reel nuovo, se non con forza=true (versione corretta dello stesso reel)
(function(){
  const attesa = ms => new Promise(r => setTimeout(r, ms));
  const visibile = e => e && e.getBoundingClientRect().width > 0;
  function righe(){
    const viste = new Set(), fuori = [];
    for (const bottone of document.querySelectorAll('[aria-haspopup="menu"]')) {
      const riga = bottone.closest('[role="row"]'); if (!riga || viste.has(riga)) continue; viste.add(riga);
      const testo = riga.innerText, d = testo.match(/\b(\d{1,2}) (January|December) (\d{2}:\d{2})\b/), l = testo.match(/\b\d{1,2} \w{3} 20\d\d\b/);
      if (!d && !l) continue;
      fuori.push({ riga, testo, data: d ? `${d[1]} ${d[2]} ${d[3]}` : l[0], dove: /da vicino\s*(\n|$)/.test(testo) || /Boost/.test(testo) ? 'FB' : 'IG', nuovo: /Disegni: Quartieri News/.test(testo), fallito: /Failed to publish/.test(testo), vuoto: /Your reel|This post has no text/.test(testo) });
    }
    return fuori;
  }
  window.__righeOra = righe;
  window.__elenco = async function(giri = 12){
    let prima = -1;
    for (let k = 0; k < giri; k++) {
      const r = righe(); if (r.length) r[r.length - 1].riga.scrollIntoView({ block: 'end' });
      await attesa(1300); if (righe().length === prima && k > 3) break; prima = righe().length;
    }
    window.__posts = righe(); return `${window.__posts.length} post`;
  };
  window.__riassunto = function(){
    const g = new Map();
    for (const p of window.__posts) { const x = g.get(p.data) || { nuovi: 0, vecchi: 0, falliti: 0 }; p.fallito ? x.falliti++ : p.nuovo ? x.nuovi++ : x.vecchi++; g.set(p.data, x); }
    return [...g].map(([d, x]) => `${d}: nuovi ${x.nuovi}, vecchi ${x.vecchi}, bozze ${x.falliti}`).join('; ') + ` | senza didascalia: ${window.__posts.filter(p => p.vuoto).length}`;
  };
  window.__vecchi = () => window.__posts.filter(p => !p.nuovo && !p.fallito && window.__posts.some(q => q.nuovo && !q.fallito && q.data === p.data && q.dove === p.dove));
  // «Manage post» è un role=button dentro il menu, le altre voci sono menuitem
  async function voce(nome, giri = 20){ for (let k = 0; k < giri; k++) { const v = [...document.querySelectorAll('[role="menuitem"],[role="menu"] [role="button"]')].find(e => visibile(e) && e.innerText.trim() === nome); if (v) return v; await attesa(150); } }
  window.__inBozze = async function(post, forza = false){
    if (/Disegni: Quartieri News/.test(post.riga.innerText) && !forza) return 'FERMO: è un reel nuovo';
    post.riga.scrollIntoView({ block: 'center' }); await attesa(500);
    if (!await voce('Manage post', 1)) post.riga.querySelector('[aria-haspopup="menu"]').click();
    const gestisci = await voce('Manage post'); if (!gestisci) return 'FERMO: menu non aperto';
    gestisci.click(); let bozze = await voce('Move to Drafts', 10);
    if (!bozze) { gestisci.click(); bozze = await voce('Move to Drafts'); } if (!bozze) return 'FERMO: «Move to Drafts» non trovato';
    bozze.click();
    const finestra = () => [...document.querySelectorAll('[role="dialog"]')].find(e => visibile(e) && /will be moved to drafts/i.test(e.innerText));
    for (let k = 0; k < 20 && !finestra(); k++) await attesa(200);
    const f = finestra(); if (!f) return 'FERMO: nessuna finestra di conferma, guardare la pagina';
    const si = [...f.querySelectorAll('[role="button"],button')].find(b => b.innerText.trim() === 'Move to drafts'); if (!si) return 'FERMO: pulsante non trovato'; si.click();
    for (let k = 0; k < 24 && finestra(); k++) await attesa(250);
    return finestra() ? 'FERMO: la finestra è ancora aperta' : `in bozze ${post.data} ${post.dove}`;
  };
})();
