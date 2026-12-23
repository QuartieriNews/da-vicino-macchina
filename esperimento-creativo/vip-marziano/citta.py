# da OpenStreetMap (ODbL) a citta.js: edifici, strade, verde e alberi in metri, centro = via Montecristo
import xml.etree.ElementTree as ET, math, json, random
random.seed(4); r=ET.parse('../src/osm-montesacro.xml').getroot(); LA,LO=41.93889,12.53440; kx=111320*math.cos(math.radians(LA)); ky=110574
N={n.get('id'):((float(n.get('lon'))-LO)*kx,-(float(n.get('lat'))-LA)*ky) for n in r.findall('node')}
B=[];S=[];V=[];T=[];RI=[]
def pts(w): return [N[k.get('ref')] for k in w.findall('nd') if k.get('ref') in N]
def simp(p,e):
    if len(p)<3: return p
    (x1,y1),(x2,y2)=p[0],p[-1]; d=math.hypot(x2-x1,y2-y1) or 1e-6; m,i=max((abs((y2-y1)*q[0]-(x2-x1)*q[1]+x2*y1-y2*x1)/d,i) for i,q in enumerate(p[1:-1],1))
    return simp(p[:i+1],e)[:-1]+simp(p[i:],e) if m>e else [p[0],p[-1]]
for w in r.findall('way'):
    t={k.get('k'):k.get('v') for k in w.findall('tag')}; p=pts(w)
    if len(p)<2: continue
    cx=sum(q[0] for q in p)/len(p); cy=sum(q[1] for q in p)/len(p); R=lambda q:[round(q[0],1),round(q[1],1)]
    if 'building' in t:
        if p[0]==p[-1]: p=p[:-1]
        A=sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
        if abs(A)<25: continue
        if A<0: p=p[::-1]
        q=simp(p+[p[0]],.9)[:-1]
        if len(q)<3: q=p
        try: l=float(t.get('building:levels'))
        except: l=random.choice([3,3,4,4,4,5,5,6]) if abs(A)>90 else random.choice([1,1,2])
        B.append({'p':[R(k) for k in q],'h':round(l*3.2+1,1),'c':R((cx,cy)),'d':round(math.hypot(cx,cy))})
    elif 'highway' in t and t['highway'] in('residential','tertiary','secondary','primary','tertiary_link','primary_link','service','living_street','unclassified'):
        S.append({'p':[R(k) for k in simp(p,.6)],'w':{'primary':13,'secondary':11,'tertiary':10,'residential':7.5}.get(t['highway'],5),'n':t.get('name','')})
    elif t.get('leisure') in('park','garden') or t.get('natural') in('wood','scrub') or t.get('landuse') in('grass','allotments'): V.append([R(k) for k in simp(p,1)])
    elif t.get('waterway')=='river': RI.append([R(k) for k in p])
for n in r.findall('node'):
    if any(k.get('v')=='tree' for k in n.findall('tag')): T.append([round(v,1) for v in N[n.get('id')]])
M=[s for s in S if s['n']=='Via Montecristo']; print(len(B),len(S),len(V),len(T),len(RI),M); print(sorted(B,key=lambda b:b['d'])[:6])
xs=[b['c'][0] for b in B]; ys=[b['c'][1] for b in B]; print(min(xs),max(xs),min(ys),max(ys))
open('assets/citta.js','w').write('window.CITTA='+json.dumps({'B':B,'S':S,'V':V,'T':T,'R':RI},separators=(',',':'))+';')
