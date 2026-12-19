"""Check every episode against the measurable points of the reel guidelines (no rendering):
  python3 -I audit.py [ep ...]
Length 40-45 s, closing card 5-6.5 s, tail <= 3 s, every image <= 8 s, words said in the first 2 s.
Prints OK or the list of problems for each episode."""
import sys

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import episodes  # noqa: E402
from render import Episode, norm  # noqa: E402

HOODS = ["garbatella", "centocelle", "primavalle", "pietralata", "trieste", "cassia", "monteverde", "prati",
         "torre-angela", "marconi", "aurelio", "cinecitta", "ostia", "montesacro", "torrino"]


def audit(k):
    e = episodes.EP[k]
    ep = Episode(e, light=True)
    probs = []
    if not 40.0 <= ep.dur <= 45.0:
        probs.append(f"durata {ep.dur}")
    card = round(ep.dur - ep.t_card, 1)
    if not 5.0 <= card <= 6.5:
        probs.append(f"scheda {card} s")
    if ep.tail > 3.0:
        probs.append(f"coda {ep.tail}")
    for key, a, b in ep.spans:
        if b - a > 8.0:
            probs.append(f"{key} {b - a:.1f} s ({a:.1f}-{b:.1f})")
    first = " ".join(t for t, (s, _) in zip(ep.toks, ep.times) if s < 2.0)
    hood = [h for h in HOODS if e["slug"].startswith(f"scritto-qui-{h}")][0]
    on_screen = norm(e["place"] + e["hook"] + e["sub"])
    if norm(hood)[:6] not in on_screen and norm(hood)[:6] not in norm(first):
        probs.append(f"quartiere non nominato in apertura ({hood})")
    return ep, card, first, probs


if __name__ == "__main__":
    ks = sys.argv[1:] or sorted(episodes.EP, key=int)
    bad = 0
    for k in ks:
        try:
            ep, card, first, probs = audit(k)
        except Exception as ex:  # noqa: BLE001
            print(f"{k:>2} ERRORE {ex!r}")
            bad += 1
            continue
        bad += bool(probs)
        print(f"{k:>2} {ep.c['slug'][12:44]:32} {ep.dur:5.1f} s  scheda {card} s  immagini {len(ep.spans)}  "
              f"[{first}]  {'OK' if not probs else '; '.join(probs)}")
    print(f"{len(ks) - bad}/{len(ks)} senza problemi misurabili")
