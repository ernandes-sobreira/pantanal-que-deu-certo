# Camada de contexto do mapa: divisas de estado, fronteiras, rios principais, rotulos e sedes.
# Fontes: Natural Earth 1:10m (dominio publico), arquivos geojson do repositorio nvkelso/natural-earth-vector,
# e sedes municipais do repositorio kelvins/municipios-brasileiros (coordenadas do IBGE).
# Uso: python3 -I build_base.py <pasta build> <pasta ne>
import json,sys,math,csv
B,NE=sys.argv[1],sys.argv[2]
P=json.load(open(B+"/proj.json"));k,tx,ty=P["k"],P["tx"],P["ty"]
M=lambda t:math.degrees(math.log(math.tan(math.pi/4+math.radians(t)/2)))
pr=lambda lo,la:(k*lo+tx,-k*M(la)+ty)
X0,X1,Y0,Y1=-310,760,-110,650   # janela em unidades do viewBox
def dp(pts,tol):
    if len(pts)<3:return pts
    keep=[False]*len(pts);keep[0]=keep[-1]=True;st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop();ax,ay=pts[a];bx,by=pts[b];dx,dy=bx-ax,by-ay;L=math.hypot(dx,dy);mx=0;mi=None
        for i in range(a+1,b):
            px,py=pts[i]
            d=abs(dy*(px-ax)-dx*(py-ay))/L if L else math.hypot(px-ax,py-ay)
            if d>mx:mx=d;mi=i
        if mi is not None and mx>tol:keep[mi]=True;st+=[(a,mi),(mi,b)]
    return [p for p,q in zip(pts,keep) if q]
def clip(line):
    # corta a linha em trechos que ficam dentro da janela
    out=[];cur=[]
    for p in line:
        if X0<=p[0]<=X1 and Y0<=p[1]<=Y1:cur.append(p)
        else:
            if len(cur)>1:out.append(cur)
            cur=[]
    if len(cur)>1:out.append(cur)
    return out
def fmt(v):
    s=("%.1f"%v);return s[:-2] if s.endswith(".0") else s
def path(lines,tol):
    d=[];n=0
    for l in lines:
        for seg in clip([pr(p[0],p[1]) for p in l]):
            s=dp(seg,tol)
            if len(s)<2:continue
            n+=len(s);d.append("M"+" ".join(fmt(x)+" "+fmt(y) for x,y in s))
    return "".join(d),n
def lines(f):
    g=f["geometry"]
    if not g:return []
    return g["coordinates"] if g["type"]=="MultiLineString" else [g["coordinates"]]
out={}
a=json.load(open(NE+"/admin1_lines.geojson",encoding="utf-8"))
out["st"],n1=path([l for f in a["features"] for l in lines(f)],0.6)
b=json.load(open(NE+"/admin0_lines.geojson",encoding="utf-8"))
out["co"],n0=path([l for f in b["features"] for l in lines(f)],0.5)
r=json.load(open(NE+"/rivers.geojson",encoding="utf-8"))
out["rv"],nr1=path([l for f in r["features"] for l in lines(f)],0.7);nr2=0
# Rios principais dentro da bacia: OpenStreetMap (ODbL), lidos pela API Overpass em 25 dez 2026 e ja projetados (rios/all.txt)
rp=[];rr=[]
for l in open(B+"/rios/all.txt",encoding="utf-8").read().strip().split("\n"):
    import re
    assert re.fullmatch(r"[pr] (M[0-9. ]+)+",l),l[:60]
    (rp if l[0]=="p" else rr).append(l[2:])
out["rp"]="".join(rp);out["rr"]="".join(rr)
LAB=[("BOLÍVIA",-59.95,-17.7),("PARAGUAI",-58.75,-21.75),("MATO GROSSO",-53.2,-14.35),("MATO GROSSO|DO SUL",-53.25,-21.95),
     ("GOIÁS",-51.2,-16.6),("SÃO PAULO",-50.6,-21.3),("MINAS GERAIS",-49.3,-18.9)]
out["lab"]=[[t]+[round(v,1) for v in pr(lo,la)] for t,lo,la in LAB if Y0<pr(lo,la)[1]<Y1]
SEDES=["5103403","5102504","5107602","5003207","5003306","5002704"]
rows={x["codigo_ibge"]:x for x in csv.DictReader(open(NE+"/municipios.csv",encoding="utf-8"))}
out["cid"]=[[rows[i]["nome"]]+[round(v,1) for v in pr(float(rows[i]["longitude"]),float(rows[i]["latitude"]))] for i in SEDES]
json.dump(out,open(B+"/base.json","w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
print("pontos",n1,n0,nr1,nr2,"bytes",{k_:len(v) for k_,v in out.items() if isinstance(v,str)});print(out["lab"]);print(out["cid"])
