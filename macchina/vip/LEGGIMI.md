# I VIP del quartiere nella macchina (in lavorazione)

## Montaggio su HyperFrames (dal 18/12, `hf/`)

- `hf/produci_vip.py <slug> <lavoro>`: copione v2 → scheda pronta (`hf/da_v2.py`) → mappe (`hf/mappe.py`, dal vecchio motore) → progetto HyperFrames (`hf/crea_hf_vip.py`) → `hyperframes check` (zero errori) → render → −14 LUFS → `foglio.jpg` → `zona_sicura.py`. Prepara da solo l'impianto del vecchio motore da `albero/` se manca.
- Copioni: magazzino, `copioni/vip/` (specs, nomi, parole, kit, pics). Foto che mancano: `hf/recupera_foto.py <slug>`.
- Grafica: etichetta «I VIP del quartiere · <pagina>» in alto su fondo scuro (da 296 px); cartellino del nome sul nome detto; sottotitoli di due righe da 30 caratteri, con la parola detta in oro, fino a 1236 px; credito della foto sopra i sottotitoli; la domanda finale da sola sul colore della pagina per 2,8 s dopo la voce; cartello finale senza la riga dell'IA.
- Prova senza spesa del 18/12: Zizola (Garbatella), 54 s, check con zero errori.

## Vecchio motore (estratto il 18/12)


Primo passo del 18/12 (regia): il codice di produzione dei VIP estratto così com'è dal documento di progetto `claude/vip-del-quartiere-codice.md` (38 file, 13-16 novembre), con lo stesso albero delle cartelle sotto `/home/claude/` (`albero/vip/`, `albero/rubriche/scripts/`, `albero/davicino/align_words.py`). Nessuna chiave nei file: Gemini da `GEMINI_API_KEY` o `~/.config/davicino/gemini.key`, Wikimedia da variabili o file protetto.

Da fare prima che l'officina li produca da sola:

1. Togliere la riga «realizzati con l'IA» (decisione di Riccardo del 26/11): `vip/v2/storia.py` (`AI_LINE`), `vip/v2/v2.py` (`AI`), `vip/reels/vipreel.py`, `rubriche/scripts/davicino_style.py`, `rubriche/scripts/chiera2.py`.
2. Musica (Riccardo, 18/12: «preferibilmente ma non esclusivamente» quelle presenti; «con i VIP la musica può essere utile a descrivere il personaggio»): prima il magazzino (`music.reuse`, `musica/catalogo-vip.csv` e gli altri cataloghi); se nessun brano racconta la persona, un brano nuovo con ElevenLabs (eccezione approvata), registrato nelle spese e caricato nel magazzino. Lyria, che il codice usa, non è tra le eccezioni approvate: resta spenta.
3. Foto della persona obbligatoria per i personaggi recenti (decisione del 18/12, `rubriche/vip-del-quartiere.yaml`): anche foto non libere, con credito.
4. Impianto e dati: `vip/v2/ripristino.py impianto`, poi i dati dalla pagina «Tutti i reel VIP» (vedi il documento), e una scheda per puntata scritta dall'officina dalle schede della ricerca VIP (pagina «Soggetti da vicino», `dati/<pagina>-vip.json`).
5. Prova senza spesa su un reel già fatto, poi una puntata nuova in una sessione nuova.
