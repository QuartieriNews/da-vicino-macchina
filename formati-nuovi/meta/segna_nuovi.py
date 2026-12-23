"""segna_nuovi.py <AAAA-MM-GG> id:account:HH:MM ... : segna in programmazioni.json i reel nuovi programmati a mano (dentro il ramo uscite)"""
import json,sys,datetime
G=sys.argv[1]; f="programmazioni.json"; raw=open(f,encoding="utf8").read(); d=json.loads(raw); fin="\n" if raw.endswith("\n") else ""; ind=1 if json.dumps(d,ensure_ascii=False,indent=1)+fin==raw else None; assert ind,"formato diverso"
q=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime("%Y-%m-%dT%H:%M+01:00")
for a in sys.argv[2:]:
    i,acc,h,m=a.split(":"); d[f"{i}|{G}|{acc}"]={"stato":"programmato","quando":q,"nota":f"formato nuovo al posto del reel di prima (spostato in bozze); a mano dal laboratorio dei formati nuovi, Edge del PC PERSONALE, Facebook e Instagram alle {h}:{m}"}; print(i,acc)
open(f,"w",encoding="utf8").write(json.dumps(d,ensure_ascii=False,indent=1)+fin)
