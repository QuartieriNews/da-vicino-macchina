"""Cartelle e date comuni al codice del calcio di quartiere.

Le cartelle si cambiano con variabili d'ambiente, così il codice gira su qualsiasi macchina:

  QN_CALCIO_LAVORO  cartella di lavoro (dati scaricati, stemmi, progetti HyperFrames, video)  [~/calcio-lavoro]
  QN_CALCIO_LND     file scaricati da gare.lnd.it                                            [$QN_CALCIO_LAVORO/lnd]
  QN_CALCIO_COMUNI  font e gsap.min.js (li prepara prepara_comuni.sh)                         [$QN_CALCIO_LAVORO/comuni]
  QN_MATERIALI      copia del repository privato QuartieriNews/da-vicino-materiali            [~/da-vicino-materiali]

Musiche ed effetti stanno solo nel repository privato dei materiali: questo repository è pubblico.
"""
import datetime as dt
import os

QUI = os.path.dirname(os.path.abspath(__file__))
DATI_FISSI = os.path.join(QUI, 'dati')                 # elenchi stabili, nel repository
MODELLI = os.path.join(QUI, 'modelli')

LAVORO = os.path.expanduser(os.environ.get('QN_CALCIO_LAVORO', '~/calcio-lavoro'))
LND = os.path.expanduser(os.environ.get('QN_CALCIO_LND', os.path.join(LAVORO, 'lnd')))
COMUNI = os.path.expanduser(os.environ.get('QN_CALCIO_COMUNI', os.path.join(LAVORO, 'comuni')))
MATERIALI = os.path.expanduser(os.environ.get('QN_MATERIALI', '~/da-vicino-materiali'))

DATI = os.path.join(LAVORO, 'dati')                    # dati/<slug>.json, uno per account
IMG = os.path.join(LAVORO, 'img')                      # stemmi delle società (scaricati, non nel repository)
LOTTO = os.path.join(LAVORO, 'lotto')                  # progetti HyperFrames e righe del render
CONSEGNA = os.path.join(LAVORO, 'consegna')            # i video finiti

MUSICA = os.path.join(MATERIALI, 'musica')
EFFETTI = os.path.join(MATERIALI, 'effetti')

# firma delle richieste automatiche (gare.lnd.it, geocodifica)
UA = 'DaVicinoBot/1.0 (Quartieri News; info@quartierinews.it)'

GIORNI = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']
MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre',
        'novembre', 'dicembre']


def data(s):
    return s if isinstance(s, dt.date) else dt.date.fromisoformat(str(s)[:10])


def finestra_venerdi(oggi=None):
    """Il weekend che sta per arrivare, da venerdì a lunedì (un giovedì dà il venerdì dopo; un venerdì dà sé stesso)."""
    oggi = data(oggi or dt.date.today())
    ven = oggi + dt.timedelta((4 - oggi.weekday()) % 7)
    return ven, ven + dt.timedelta(3)


def finestra_martedi(oggi=None):
    """Il weekend appena giocato, da venerdì a lunedì (un martedì dà il venerdì di quattro giorni prima)."""
    oggi = data(oggi or dt.date.today())
    ven = oggi - dt.timedelta((oggi.weekday() - 4) % 7 or 7)
    return ven, ven + dt.timedelta(3)


def giorno_mese(d):
    d = data(d)
    return f'{d.day} {MESI[d.month - 1]}'
