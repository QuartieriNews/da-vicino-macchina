"""citta.py <nome> <lat> <lon> [--via "Via X"] [--raggio 380]: palazzi, strade, verde e acqua veri attorno a un punto, da OpenStreetMap (ODbL), in metri.
Scrive citta/<nome>.js. Il punto e' il centro (0,0): li' si posa il raggio del disco. Una sola richiesta all'API, tenuta in /home/claude/lab/osm per non rifarla."""
import argparse,json,math,os,random,sys,time,urllib.request,xml.etree.ElementTree as ET
UA="DaVicinoBot/1.0 (Quartieri News; Riccardo Benvenuti; info@quartierinews.it) reel di quartiere"
a=argparse.ArgumentParser(); a.add_argument("nome"); a.add_argument("lat",type=float); a.add_argument("lon",type=float); a.add_argument("--via",default=""); a.add_argument("--raggio",type=float,default=380); a=a.parse_args()
Q=os.path.dirname(os.path.abspath(__file__)); C="/home/claude/lab/osm"; os.makedirs(C,exist_ok=True); f=f"{C}/{a.nome}-{a.lat:.5f}-{a.lon:.5f}-{a.raggio:.0f}.xml"
kx=111320*math.cos(math.radians(a.lat)); ky=110574
if not os.path.exists(f):
    dx,dy=a.raggio/kx,a.raggio/ky; u=f"https://api.openstreetmap.org/api/0.6/map?bbox={a.lon-dx:.5f},{a.lat-dy:.5f},{a.lon+dx:.5f},{a.lat+dy:.5f}"
    d=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=180).read(); open(f,"wb").write(d); time.sleep(1)
random.seed(4); r=ET.parse(f).getroot(); N={n.get("id"):((float(n.get("lon"))-a.lon)*kx,-(float(n.get("lat"))-a.lat)*ky) for n in r.findall("node")}
WP={w.get("id"):[N[k.get("ref")] for k in w.findall("nd") if k.get("ref") in N] for w in r.findall("way")}
R=lambda q:[round(q[0],1),round(q[1],1)]
def simp(p,e):
    if len(p)<3: return p
    (x1,y1),(x2,y2)=p[0],p[-1]; d=math.hypot(x2-x1,y2-y1) or 1e-6; m,i=max((abs((y2-y1)*q[0]-(x2-x1)*q[1]+x2*y1-y2*x1)/d,i) for i,q in enumerate(p[1:-1],1))
    return simp(p[:i+1],e)[:-1]+simp(p[i:],e) if m>e else [p[0],p[-1]]
B=[];S=[];V=[];T=[];RI=[];A=[]; vicino=lambda p:min(math.hypot(*q) for q in p)<a.raggio*1.25
def palazzo(p,t):
    if len(p)<4: return
    if p[0]==p[-1]: p=p[:-1]
    ar=sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
    if abs(ar)<20 or not vicino(p): return
    if ar<0: p=p[::-1]
    q=simp(p+[p[0]],.9)[:-1]; q=q if len(q)>2 else p; cx=sum(z[0] for z in p)/len(p); cy=sum(z[1] for z in p)/len(p)
    try: h=float(t["height"].split()[0])
    except: 
        try: l=float(t.get("building:levels"))
        except: l=1.2 if t.get("building")=="ruins" or t.get("historic") or t.get("ruins") else random.choice([3,3,4,4,4,5,5,6]) if abs(ar)>90 else random.choice([1,1,2])
        h=l*3.2+1
    B.append(dict(p=[R(k) for k in q],h=round(min(h,60),1),c=R((cx,cy)),d=round(math.hypot(cx,cy))))
tag=lambda e:{k.get("k"):k.get("v") for k in e.findall("tag")}
for w in r.findall("way"):
    t=tag(w); p=WP[w.get("id")]
    if len(p)<2: continue
    if "building" in t: palazzo(p,t)
    elif t.get("highway") in("residential","tertiary","secondary","primary","trunk","tertiary_link","primary_link","service","living_street","unclassified","pedestrian") and vicino(p): S.append(dict(p=[R(k) for k in simp(p,.6)],w={"trunk":15,"primary":13,"secondary":11,"tertiary":10,"residential":7.5}.get(t["highway"],5),n=t.get("name","")))
    elif t.get("natural")=="water" or t.get("waterway")=="riverbank": A.append([R(k) for k in simp(p,1)])
    elif t.get("leisure") in("park","garden","pitch") or t.get("natural") in("wood","scrub","grassland") or t.get("landuse") in("grass","allotments","forest","meadow","farmland","cemetery") or t.get("historic")=="archaeological_site":
        if len(p)>3: V.append([R(k) for k in simp(p,1)])
    elif t.get("waterway") in("river","canal"): RI.append([R(k) for k in p])
for x in r.findall("relation"):
    t=tag(x)
    if "building" in t: [palazzo(WP[m.get("ref")],t) for m in x.findall("member") if m.get("role")=="outer" and m.get("ref") in WP]
for n in r.findall("node"):
    if any(k.get("v")=="tree" for k in n.findall("tag")): T.append([round(v,1) for v in N[n.get("id")]])
B=sorted(B,key=lambda b:b["d"])[:900]; T=T[:500]; via=[]
if a.via:
    M=[s["p"] for s in S if s["n"].lower()==a.via.lower()]
    if not M: raise SystemExit(f"«{a.via}» non c'e'. Vie vicine: "+", ".join(sorted({s['n'] for s in S if s['n']})))
    via=M.pop(max(range(len(M)),key=lambda i:len(M[i]))); ok=True   # unisce i tratti della stessa via
    while ok and M:
        ok=False
        for i,m in enumerate(M):
            for z in(m,m[::-1]):
                if math.dist(via[-1],z[0])<3: via=via+z[1:]; ok=True
                elif math.dist(via[0],z[-1])<3: via=z[:-1]+via; ok=True
                if ok: M.pop(i); break
            if ok: break
open(f"{Q}/citta/{a.nome}.js","w").write("window.CITTA="+json.dumps(dict(B=B,S=S,V=V,T=T,R=RI,A=A,via=via),separators=(",",":"))+";")
print(f"{a.nome}: {len(B)} palazzi, {len(S)} strade, {len(V)} aree verdi, {len(T)} alberi, {len(A)} specchi d'acqua; via {len(via)} punti; {os.path.getsize(f'{Q}/citta/{a.nome}.js')//1024} KB; palazzo piu' vicino a {B[0]['d'] if B else '-'} m")
if len(B)<60: print("!! pochi palazzi: la citta' sembrera' vuota, scegliere un punto vicino piu' abitato")
