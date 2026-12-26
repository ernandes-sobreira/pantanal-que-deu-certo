# Refaz as cópias salvas das séries do IBGE a partir de dados/, que a rotina mensal grava.
# Assim a página mostra a mesma coisa com ou sem a leitura ao vivo do IBGE.
# Grava ibge.txt (a f m p o s b r), prod/all.txt (l h n x) e cache.json (séries completas de Cáceres).
# uso: python3 -I build_ibge.py <dir_fontes> <dir_atlas> <dir_dados>
import sys, re, json, csv, io, os, math
from decimal import Decimal, ROUND_HALF_UP
B, A, D = sys.argv[1], sys.argv[2], sys.argv[3]
js = open(A + "/mapa.js", encoding="utf-8").read()
ids = sorted(c["id"] for c in json.loads(js[js.index("["):js.rindex("]") + 1]))
assert len(ids) == 94
IPCA = {int(a): float(v) for a, v in json.load(open(B + "/ipca/avg.json", encoding="utf-8")).items()}

def le(arq):
    S = {}
    p = D + "/" + arq
    if not os.path.exists(p):
        return None
    t = open(p, "rb").read().decode("utf-8-sig")
    for r in csv.DictReader(io.StringIO(t), delimiter=";"):
        assert r["codigo_ibge"] in ids and re.fullmatch(r"\d{4}", r["ano"]), r
        v = float(r["valor"].replace(",", "."))
        assert math.isfinite(v) and v >= 0, r
        d = S.setdefault(r["indicador"], {}).setdefault(r["codigo_ibge"], {})
        assert int(r["ano"]) not in d, ("linha repetida", r)
        d[int(r["ano"])] = v
    return S

P, G = le("ibge_pesquisas.csv"), le("ibge_agregados.csv")
if P is None or G is None:
    print("build_ibge: dados/ ausente, cópias salvas mantidas")
    sys.exit(0)

rnd = lambda x: int(Decimal(repr(x)).quantize(Decimal(1), rounding=ROUND_HALF_UP))
def fmt(v, casas):
    s = format(Decimal(repr(v)).quantize(Decimal(1).scaleb(-casas), rounding=ROUND_HALF_UP), "f")
    return s.rstrip("0").rstrip(".") if "." in s else s
def melhorou(k, d):
    s = sorted(d.items())
    if k in ("pib", "rec"):
        s = [(y, v) for y, v in s if y in IPCA]
        if s:
            b = IPCA[s[-1][0]]
            s = [(y, v * b / IPCA[y]) for y, v in s]
    if len(s) < 3 or s[-1][0] < 2018:
        return False
    dif = s[-1][1] - s[0][1]
    return dif < 0 if k == "mort" else dif > 0
def seis(d):
    # Até seis pontos: o primeiro, os dois últimos e três no meio. Os dois últimos pontos reais ficam sempre,
    # para o selo de recuo sair igual na cópia salva e na leitura ao vivo.
    s = sorted(d.items()); n = len(s)
    if n <= 6:
        return s
    idx = {0, rnd((n - 2) / 4), rnd(2 * (n - 2) / 4), rnd(3 * (n - 2) / 4), n - 2, n - 1}
    return [s[j] for j in sorted(idx)]

# ibge.txt
LET = [("a", "ideb_ai", 1), ("f", "ideb_af", 1), ("m", "mort", 2), ("p", "pib", 0), ("o", "ocup", 0), ("s", "sal", 1), ("b", "boi", 0), ("r", "rec", 0)]
out = []; cont = {}
for i in ids:
    ps = []
    for l, k, casas in LET:
        d = (G if k == "boi" else P).get(k, {}).get(i)
        if not d or not melhorou(k, d):
            continue
        cont[k] = cont.get(k, 0) + 1
        ps.append(l + ",".join("%02d:%s" % (y % 100, fmt(v / 1000 if k == "rec" else v, casas)) for y, v in seis(d)))
    out.append(" ".join([i] + ps))
open(B + "/ibge.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ibge", len(out), cont)

# prod/all.txt, no formato que build_packs.py confere
out = []; cont = {}
for i in ids:
    ps = []
    for l, k in (("l", "leite"), ("h", "mel"), ("n", "mand"), ("x", "peixe")):
        d = G.get(k, {}).get(i)
        if not d or not melhorou(k, d):
            continue
        cont[k] = cont.get(k, 0) + 1
        ps.append(l + ",".join("%02d:%d" % (y % 100, rnd(v)) for y, v in seis(d)))
    if ps:
        out.append(" ".join(["m" + i] + ps))
open(B + "/prod/all.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("prod", len(out), cont)

# cache.json: Cáceres com as séries completas
C = "5102504"; cache = {}
for l, k, casas in LET:
    d = (G if k == "boi" else P).get(k, {}).get(C)
    if d:
        cache[k] = {str(y): fmt(v, 2) for y, v in sorted(d.items())}
json.dump({C: cache}, open(B + "/cache.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("cache", {k: len(v) for k, v in cache.items()})

# Data da leitura: a rotina grava em dados/estado.json quando leu o IBGE.
MES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
def dia(iso):
    y, m, d = iso.split("-")
    return "%d %s %s" % (int(d), MES[int(m) - 1], y)
ep, lp = D + "/estado.json", B + "/lido.json"
if os.path.exists(ep):
    e = json.load(open(ep, encoding="utf-8")).get("fontes", {})
    lido = json.load(open(lp, encoding="utf-8")) if os.path.exists(lp) else {}
    if e.get("ibge_pesquisas", {}).get("lido_em"):
        lido["ibge.txt"] = dia(e["ibge_pesquisas"]["lido_em"])
    if e.get("ibge_agregados", {}).get("lido_em"):
        lido["prod/all.txt"] = dia(e["ibge_agregados"]["lido_em"])
    json.dump(lido, open(lp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(lp, "a", encoding="utf-8").write("\n")
