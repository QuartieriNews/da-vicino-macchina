# I VIP del quartiere nella macchina (in lavorazione)

Primo passo del 18/12 (regia): il codice di produzione dei VIP estratto così com'è dal documento di progetto `claude/vip-del-quartiere-codice.md` (38 file, 13-16 novembre), con lo stesso albero delle cartelle sotto `/home/claude/` (`albero/vip/`, `albero/rubriche/scripts/`, `albero/davicino/align_words.py`). Nessuna chiave nei file: Gemini da `GEMINI_API_KEY` o `~/.config/davicino/gemini.key`, Wikimedia da variabili o file protetto.

Da fare prima che l'officina li produca da sola:

1. Togliere la riga «realizzati con l'IA» (decisione di Riccardo del 26/11): `vip/v2/storia.py` (`AI_LINE`), `vip/v2/v2.py` (`AI`), `vip/reels/vipreel.py`, `rubriche/scripts/davicino_style.py`, `rubriche/scripts/chiera2.py`.
2. Musica (Riccardo, 18/12: «preferibilmente ma non esclusivamente» quelle presenti; «con i VIP la musica può essere utile a descrivere il personaggio»): prima il magazzino (`music.reuse`, `musica/catalogo-vip.csv` e gli altri cataloghi); se nessun brano racconta la persona, un brano nuovo con ElevenLabs (eccezione approvata), registrato nelle spese e caricato nel magazzino. Lyria, che il codice usa, non è tra le eccezioni approvate: resta spenta.
3. Foto della persona obbligatoria per i personaggi recenti (decisione del 18/12, `rubriche/vip-del-quartiere.yaml`): anche foto non libere, con credito.
4. Impianto e dati: `vip/v2/ripristino.py impianto`, poi i dati dalla pagina «Tutti i reel VIP» (vedi il documento), e una scheda per puntata scritta dall'officina dalle schede della ricerca VIP (pagina «Soggetti da vicino», `dati/<pagina>-vip.json`).
5. Prova senza spesa su un reel già fatto, poi una puntata nuova in una sessione nuova.
