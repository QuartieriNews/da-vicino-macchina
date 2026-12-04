// Piano B quando gare.lnd.it non risponde al server: lo scarico gira nel Chrome di Riccardo (con il suo permesso),
// in una scheda aperta su https://gare.lnd.it/competizione/lazio, con lo strumento JavaScript del browser.
// Tiene solo ciò che serve ai video (partite delle squadre dei quartieri nella finestra, classifica ridotta), così il
// risultato è piccolo; lnd_importa.py lo trasforma nel formato di lnd_scarica.py.
//
// 1) incollare questo file, poi lanciare (LISTA = [[campionato, girone, [nomi LND delle squadre]], ...] da
//    dati/gironi-quartieri.json, per esempio con python3 lnd_importa.py --lista):
//      lndScarica(LISTA, '2026-12-11', '2026-12-14').then(n => 'pronto: ' + n)
//    (una pagina ogni 2,2 secondi: 158 gironi ≈ 8-10 minuti; si può controllare l'avanzamento con window.__lndStato)
// 2) leggere il risultato a pezzi: lndParte(0), lndParte(1), ... finché non torna '' ;
//    unire i pezzi in un file e lanciare python3 lnd_importa.py <file>.
// Se LND risponde «servizio non raggiungibile» per 5 pagine di fila, si ferma: guasto loro, si riprova più tardi.

async function lndScarica(LISTA, DAL, AL, pausa = 2200) {
  const dorme = (ms) => new Promise((r) => setTimeout(r, ms));
  const norm = (s) => (s || '').toUpperCase().replace(/\s*SQ\s*\.?\s*[A-Z]\s*$/, '').replace(/[^A-Z0-9]/g, '');
  let errori = 0;
  const leggi = async (q) => {
    for (let prova = 0; prova < 3; prova++) {
      await dorme(pausa * (1 + prova));
      const h = await (await fetch('/competizione/lazio?' + new URLSearchParams(q), { credentials: 'same-origin' })).text();
      const el = new DOMParser().parseFromString(h, 'text/html').querySelector('script[data-page="app"]');
      if (!el) continue;
      const p = JSON.parse(el.textContent).props;
      if (p.step === 'error') { if (++errori >= 5) throw new Error('LND: ' + (p.message || 'errore')); continue; }
      errori = 0;
      return p.step === 'dashboard' ? p : null;
    }
    return null;
  };
  const logo = (u) => (u && !/generico/.test(u) ? u.replace(/^https:\/\/play\.lnd\.it\/lndimg\//, '') : null);
  const out = [];
  window.__lndStato = { fatti: 0, di: LISTA.length };
  for (const [c, g, squadre] of LISTA) {
    const chiavi = squadre.map(norm).map((k) => k.slice(0, 18));
    const nostra = (t) => { const n = norm(t); return n && chiavi.some((k) => n.startsWith(k) || k.startsWith(n.slice(0, 18))); };
    const p = await leggi({ campionato: c, girone: g });
    window.__lndStato.fatti++;
    if (!p) { out.push({ c, g, vuoto: 1 }); continue; }
    const cur = p.currentMatchday || {};
    let ms = p.matches || [];
    for (const md of p.matchdays || []) {
      const a = md.startDate, b = md.endDate || md.startDate;
      if (!a || a > AL || b < DAL || (cur.number === md.number && cur.leg === md.leg)) continue;
      const q = await leggi({ campionato: c, girone: g, giornata: md.number, leg: md.leg });
      ms = ms.concat((q && q.matches) || []);
    }
    const tieni = ms.filter((m) => !m.isRest && m.date && m.date.slice(0, 10) >= DAL && m.date.slice(0, 10) <= AL && (nostra(m.home) || nostra(m.away)));
    const n2 = (s) => (s || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
    const nomi = tieni.flatMap((m) => [n2(m.home), n2(m.away)]);
    const stessa = (t) => nomi.some((x) => x === t || (x.length >= 18 && t.startsWith(x.slice(0, 18))));
    const st = p.standings || [];
    out.push({
      c, g, n: st.length,
      gd: (p.matchdays || []).map((md) => [md.number, md.leg, md.startDate, md.endDate]),
      st: st.filter((r) => stessa(n2(r.team))).map((r) => [r.position, r.team, r.points]),
      m: tieni.map((m) => [m.id, m.date, m.time, m.home, m.away, m.homeGoals, m.awayGoals, m.isPlayed ? 1 : 0, m.resultState,
        m.field, m.fieldAddress, logo(m.homeLogo), logo(m.awayLogo)]),
    });
  }
  window.__lnd = JSON.stringify({ dal: DAL, al: AL, scaricato: new Date().toISOString().slice(0, 19), gironi: out });
  return window.__lnd.length;
}

function lndParte(i, misura = 30000) {
  return (window.__lnd || '').slice(i * misura, (i + 1) * misura);
}
