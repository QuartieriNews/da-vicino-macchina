"""Carica le seconde puntate senza confondere il modulo con v2/episodes.py (stesso nome di file)."""
import importlib.util


def load(EP):
    spec = importlib.util.spec_from_file_location("episodes_ep2", "/home/claude/davicino/ep2/episodes.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.make(EP)
