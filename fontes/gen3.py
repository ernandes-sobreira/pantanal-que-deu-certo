import os
import json,sys,base64,re
sys.path.insert(0,sys.argv[1]);A=sys.argv[2]
import data
js=open(A+"/mapa.js",encoding="utf-8").read()
arr=js[js.index("["):js.rindex("]")+1]
cid=json.loads(arr)
assert all(set(c)>={"id","nome","uf","d","x","y"} and re.fullmatch(r"[MLZ0-9 .\-]+",c["d"]) for c in cid),"mesh"
idx={(c["nome"],c["uf"]):c["id"] for c in cid}
SHORT={"kadiweu":"Brigadas Kadiwéu","arara":"Arara-azul","caiman":"Onças da Caiman","turismo":"Turismo de onça","parna":"Parque Nacional ampliado","taiama":"Taiamã ampliada","barraginhas":"Barraginhas","sesc":"RPPN Sesc Pantanal","cabacal":"Nascentes do Cabaçal","bonito":"Rios de Bonito","amolar":"Brigada do Amolar","bocaiuva":"Mulheres da bocaiuva"}
cases=[]
for c in data.CASES:
    n,uf=c["mun"].split(", ");d={k:c[k] for k in("id","t","mun","reg","cats","ev","res","warn","src","n","m","k")};d["q"]=c.get("q")
    d["ibge"]=idx[(n,uf)];d["also"]=[idx[tuple(z.split(", "))] for z in c.get("also",[])];d["onde"]=c.get("onde");d["s"]=c.get("s") or SHORT[c["id"]];cases.append(d)
css=open(A+"/atlas.css",encoding="utf-8").read()
assert "<" not in css
logo="data:image/svg+xml;base64,"+base64.b64encode(open(sys.argv[1]+"/logo.svg","rb").read().strip()).decode()
base=json.load(open(sys.argv[1]+"/base.json",encoding="utf-8"))
assert set(base)>={"st","co","rv","rp","rr","lab","cid"} and all(re.fullmatch(r"[M0-9. \-]+",base[k]) for k in ("st","co","rv","rp","rr")),"base"
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
t=open("template3.html",encoding="utf-8").read()
pack=open(sys.argv[1]+"/ibge.txt",encoding="utf-8").read().strip()
assert re.fullmatch(r"[0-9afmposbr:,. \n]+",pack) and len(pack.split("\n"))==94,"ibge"
amb=open(sys.argv[1]+"/amb.txt",encoding="utf-8").read().strip()
assert re.fullmatch(r"[0-9gd:,. \n]+",amb),"amb"
snis=open(sys.argv[1]+"/snis.txt",encoding="utf-8").read().strip()
assert re.fullmatch(r"[0-9twelck:,. \n]+",snis),"snis"
prod=open(sys.argv[1]+"/prod.txt",encoding="utf-8").read().strip()
assert re.fullmatch(r"[0-9lhnx:, \n]+",prod),"prod"
saude=open(sys.argv[1]+"/saude.txt",encoding="utf-8").read().strip()
assert re.fullmatch(r"[0-9pa:,. \n]+",saude),"saude"
mapb=open(sys.argv[1]+"/mapb.txt",encoding="utf-8").read().strip()
assert re.fullmatch(r"[0-9quwv:,. \n]+",mapb),"mapb"
plan=[l.split(" ")[0] for l in open(sys.argv[1]+"/prodes/all.txt",encoding="utf-8").read().strip().split("\n") if "P" in l.split(" ")[1]]
assert len(plan)==22 and all(re.fullmatch(r"\d{7}",x) for x in plan),plan
t=t.replace("__PLAN__",json.dumps(sorted(plan)))
censo=open(sys.argv[1]+"/censo.txt",encoding="utf-8").read().strip()
assert re.fullmatch(r"[0-9zxwecf:,. \n]+",censo),"censo"
t=t.replace("__CENSO__",censo)
t=t.replace("__BASE__",j(base))
cache=json.load(open(sys.argv[1]+"/cache.json",encoding="utf-8"))
assert list(cache)==["5102504"] and set(cache["5102504"])>={"ideb_ai","pib","rec","boi"},"cache"
t=t.replace("__CACHE__",j(cache))
tend=json.load(open(sys.argv[1]+"/tend.json",encoding="utf-8"))
assert len(tend)==94 and all(re.fullmatch(r"\d{7}",k) for k in tend),"tend"
t=t.replace("__TEND__",j(tend))
import hashlib
aud={}
for f in ("amb.txt","ibge.txt","snis/all.txt","prod/all.txt","sinasc/all.txt","mapb/fogo.txt","mapb/pm.txt","mapb/agua.txt","mapb/vsec.txt","censo/all.txt","creche/all.txt","pronaf/all.txt"):
    b=open(sys.argv[1]+"/"+f,"rb").read();aud[f]=[hashlib.sha256(b).hexdigest(),len(b)]
t=t.replace("__AUD__",j(aud))
ip=json.load(open(sys.argv[1]+"/ipca/avg.json",encoding="utf-8"))
t=t.replace("__IPCA__","{"+",".join(str(int(y))+":"+repr(float(ip[y])) for y in sorted(ip,key=int))+"}")
lp=sys.argv[1]+"/lido.json"
t=t.replace("__LIDO__",j(json.load(open(lp,encoding="utf-8")) if os.path.exists(lp) else {}))
rp=sys.argv[1]+"/repo.txt"
t=t.replace("__REPO__",open(rp,encoding="utf-8").read().strip() if os.path.exists(rp) else "")
t=t.replace("__SAUDE__",saude).replace("__MAPB__",mapb).replace("__SNIS__",snis).replace("__PROD__",prod).replace("__AMB__",amb).replace("__PACK__",pack).replace("__ATLASCSS__",css).replace("__LOGO__",logo).replace("__MESH__",j(cid)).replace("__CASES__",j(cases)).replace("__GENERAL__",j(data.GENERAL))
open("index.html","w",encoding="utf-8").write(t);print(len(cid),len(cases),len(t))
