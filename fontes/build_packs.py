# Monta snis.txt e prod.txt a partir das linhas conferidas por checksum (snis/all.txt e prod/all.txt).
# uso: python3 -I build_packs.py <dir_build> <dir_atlas>
import sys,re,json
B,A=sys.argv[1],sys.argv[2]
js=open(A+"/mapa.js",encoding="utf-8").read()
ids=[c["id"] for c in json.loads(js[js.index("["):js.rindex("]")+1])]
six={i[:6]:i for i in ids};assert len(ids)==94 and len(six)==94
out=[]
for l in open(B+"/snis/all.txt",encoding="utf-8").read().strip().split("\n"):
    p=l.split(" ");assert re.fullmatch(r"m\d{6}",p[0]) and p[0][1:] in six,l
    for s in p[1:]:
        assert re.fullmatch(r"[twelck](\d\d:\d+(\.\d+)?)(,\d\d:\d+(\.\d+)?){2,}",s),s
        v=[float(q.split(":")[1]) for q in s[1:].split(",")];y=[int(q.split(":")[0]) for q in s[1:].split(",")]
        assert all(0<=x<=100 for x in v) and y==sorted(y) and 10<=y[0] and y[-1]<=22 and y[-1]>=18 and v[-1]-v[0]>=1,s
    out.append(six[p[0][1:]]+" "+" ".join(p[1:]))
open(B+"/snis.txt","w",encoding="utf-8").write("\n".join(sorted(out))+"\n")
n={k:sum(1 for l in out for s in l.split(" ")[1:] if s[0]==k) for k in "twelck"}
print("snis",len(out),n,sum(n.values()))
out=[]
for l in open(B+"/prod/all.txt",encoding="utf-8").read().strip().split("\n"):
    p=l.split(" ");assert re.fullmatch(r"m\d{7}",p[0]) and p[0][1:] in ids,l
    for s in p[1:]:
        assert re.fullmatch(r"[lhnx](\d\d:\d+)(,\d\d:\d+){2,5}",s),s
        v=[int(q.split(":")[1]) for q in s[1:].split(",")];y=[int(q.split(":")[0]) for q in s[1:].split(",")]
        assert y==sorted(y) and y[-1]>=18 and y[-1]<=25 and v[-1]>v[0],s
    out.append(p[0][1:]+" "+" ".join(p[1:]))
open(B+"/prod.txt","w",encoding="utf-8").write("\n".join(sorted(out))+"\n")
n={k:sum(1 for l in out for s in l.split(" ")[1:] if s[0]==k) for k in "lhnx"}
print("prod",len(out),n,sum(n.values()))
# Saúde (SINASC, triênios) e MapBiomas (área queimada e MP2,5, 2016 a 2025)
out=[]
for l in open(B+"/sinasc/all.txt",encoding="utf-8").read().strip().split("\n"):
    p=l.split(" ");assert re.fullmatch(r"m\d{7}",p[0]) and p[0][1:] in ids,l
    for s in p[1:]:
        assert re.fullmatch(r"[pa]\d\d:\d+(\.\d+)?(,\d\d:\d+(\.\d+)?){4,}",s),s
        ys=[int(q.split(":")[0]) for q in s[1:].split(",")];assert ys==list(range(13,13+3*len(ys),3)),s
        v=[float(q.split(":")[1]) for q in s[1:].split(",")]
        assert all(0<=x<=100 for x in v) and ((v[-1]-v[0]>=1) if s[0]=="p" else (v[0]-v[-1]>=1)),s
    out.append(p[0][1:]+" "+" ".join(p[1:]))
open(B+"/saude.txt","w",encoding="utf-8").write("\n".join(sorted(out))+"\n")
n={k:sum(1 for l in out for s in l.split(" ")[1:] if s[0]==k) for k in "pa"}
print("saude",len(out),n)
import os
M={}
for fn,k in (("fogo.txt","q"),("pm.txt","u"),("agua.txt","w"),("vsec.txt","v")):
    f=B+"/mapb/"+fn
    if not os.path.exists(f):continue
    for l in open(f,encoding="utf-8").read().strip().split("\n"):
        p=l.split(" ");assert re.fullmatch(r"m\d{7}",p[0]) and p[0][1:] in ids and len(p)==2 and p[1][0]==k,l
        qs=p[1][1:].split(",");y=[int(q.split(":")[0]) for q in qs];v=[float(q.split(":")[1]) for q in qs]
        assert len(y)==10 and y==list(range(y[0],y[0]+10)) and (sum(v[5:])>sum(v[:5]) if k in "wv" else sum(v[5:])<sum(v[:5])),l
        M.setdefault(p[0][1:],[]).append(p[1])
open(B+"/mapb.txt","w",encoding="utf-8").write("\n".join(i+" "+" ".join(M[i]) for i in sorted(M))+"\n")
n={k:sum(1 for i in M for s in M[i] if s[0]==k) for k in "quwv"}
print("mapb",len(M),n)
# Censo 2010 e 2022, creche (INEP via IBGE) e Pronaf (SICOR, R$ mil correntes): rodada de 25 dez 2026
IPCA={int(a):float(v) for a,v in json.load(open(B+"/ipca/avg.json",encoding="utf-8")).items()};LAST=max(IPCA)
C={};n={k:0 for k in "zxwecf"}
for l in open(B+"/censo/all.txt",encoding="utf-8").read().strip().split("\n"):
    p=l.split(" ");assert re.fullmatch(r"m\d{7}",p[0]) and p[0][1:] in ids,l
    for s in p[1:]:
        assert re.fullmatch(r"[zxwe]10:\d+(\.\d+)?,22:\d+(\.\d+)?",s),s
        a,b=[float(q.split(":")[1]) for q in s[1:].split(",")];assert 0<=a<=100 and 0<=b<=100,s
        if b-a>=1:C.setdefault(p[0][1:],[]).append(s);n[s[0]]+=1
for l in open(B+"/creche/all.txt",encoding="utf-8").read().strip().split("\n"):
    p=l.split(" ");assert re.fullmatch(r"m\d{7}",p[0]) and p[0][1:] in ids and len(p)==2,l
    s=p[1];assert re.fullmatch(r"c(\d\d:\d+)(,\d\d:\d+){2,5}",s),s
    v=[int(q.split(":")[1]) for q in s[1:].split(",")];y=[int(q.split(":")[0]) for q in s[1:].split(",")]
    assert y==sorted(y) and y[-1]>=18 and v[-1]>v[0],s
    C.setdefault(p[0][1:],[]).append(s);n["c"]+=1
if os.path.exists(B+"/pronaf/all.txt"):
    for l in open(B+"/pronaf/all.txt",encoding="utf-8").read().strip().split("\n"):
        p=l.split(" ");assert re.fullmatch(r"m\d{7}",p[0]) and p[0][1:] in ids and len(p)==2,l
        s=p[1];assert re.fullmatch(r"f(\d\d:\d+)(,\d\d:\d+)*",s),s
        d={2000+int(q.split(":")[0]):int(q.split(":")[1]) for q in s[1:].split(",")}
        assert all(2013<=y<=LAST+1 for y in d),s
        if not all(y in d for y in range(LAST-5,LAST+1)):continue
        r={y:d[y]*IPCA[LAST]/IPCA[y] for y in range(LAST-5,LAST+1)}
        a=sum(r[y] for y in (LAST-2,LAST-1,LAST))/3;b=sum(r[y] for y in (LAST-5,LAST-4,LAST-3))/3
        if b>=100 and a>b:C.setdefault(p[0][1:],[]).append(s);n["f"]+=1
open(B+"/censo.txt","w",encoding="utf-8").write("\n".join(i+" "+" ".join(C[i]) for i in sorted(C))+"\n")
print("censo",len(C),n,sum(n.values()))
