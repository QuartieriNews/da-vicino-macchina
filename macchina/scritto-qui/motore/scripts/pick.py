"""Add hunted candidates to the download queue: python3 -I pick.py <need> <index> <key> [<need> <index> <key> ...]
Writes work/hunt/queue.tsv lines key<TAB>File:title (for fetchq.py) and prints licence and author for the record."""
import json
import sys

H = "/home/claude/scritto-qui/work/hunt"
a = sys.argv[1:]
with open(f"{H}/queue.tsv", "a") as q:
    for need, idx, key in zip(a[0::3], a[1::3], a[2::3]):
        c = json.load(open(f"{H}/{need}.json"))[int(idx)]
        q.write(f"{key}\t{c['title']}\n")
        print(key, "|", c["title"][5:], "|", c["license"], "|", c["artist"], "|", c["w"], "x", c["h"])
