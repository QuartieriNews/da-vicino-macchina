"""Officina: controllo dei tempi di una puntata nuova senza montare (come dry_check.py, ma senza build_materials)."""
import sys
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
for s in sys.argv[1:]:
    try:
        r = reel.Reel(f"/home/claude/davicino/material/{s}.json"); rep = reel.check(r)
    except SystemExit as e:
        print(s, "ERRORE", e); continue
    long = [f"{x['scena']}:{x['durata']}" for x in rep["scene"] if x["durata"] > 6.5]
    print(f"{s:14s} {rep['durata']:5.1f} s problemi: {rep['problemi'] or 'nessuno'} lunghe: {long}", flush=True)
