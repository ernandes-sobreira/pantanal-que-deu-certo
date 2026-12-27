# Refaz a cópia salva do SINASC a partir de dados/sinasc.csv, que a rotina mensal grava com as contagens anuais.
# Soma os nascimentos de três em três anos, a partir de 2011, e só usa triênios fechados.
# Guarda só as séries que passam na regra da página: o último triênio pelo menos 1 ponto melhor que o primeiro.
# uso: python3 -I build_sinasc.py <dir_fontes> <dir_atlas> <dir_dados>
import sys, os, csv, io, json
from decimal import Decimal, ROUND_HALF_UP
B, A, D = sys.argv[1], sys.argv[2], sys.argv[3]
p = D + "/sinasc.csv"
if not os.path.exists(p):
    print("build_sinasc: dados/sinasc.csv ausente, cópia salva mantida"); sys.exit(0)
js = open(A + "/mapa.js", encoding="utf-8").read()
ids = sorted(c["id"] for c in json.loads(js[js.index("["):js.rindex("]") + 1]))
N = {"nasc": {}, "nasc_pn7": {}, "nasc_adol": {}}
for r in csv.DictReader(io.StringIO(open(p, "rb").read().decode("utf-8-sig")), delimiter=";"):
    if r["indicador"] in N:
        assert r["codigo_ibge"] in ids, r
        N[r["indicador"]].setdefault(r["codigo_ibge"], {})[int(r["ano"])] = int(r["valor"])
assert all(len(N[k]) == 94 for k in N), {k: len(N[k]) for k in N}
anos = sorted({y for d in N["nasc"].values() for y in d})
assert anos[0] == 2011 and anos == list(range(2011, anos[-1] + 1)), anos
fim = 2013 + 3 * ((anos[-1] - 2013) // 3)   # último ano do último triênio fechado
assert fim >= 2025, fim
def pct(parte, total, z):
    n = sum(parte[y] for y in (z - 2, z - 1, z)); d = sum(total[y] for y in (z - 2, z - 1, z))
    if d == 0:
        return None
    s = format((Decimal(n * 100) / Decimal(d)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f")
    return s.rstrip("0").rstrip(".")
out = []; cont = {"p": 0, "a": 0}
for i in ids:
    ps = []
    for letra, k, queda in (("p", "nasc_pn7", False), ("a", "nasc_adol", True)):
        v = [pct(N[k][i], N["nasc"][i], z) for z in range(2013, fim + 1, 3)]
        if None in v:
            continue
        d = float(v[-1]) - float(v[0])
        if (d <= -1) if queda else (d >= 1):
            ps.append(letra + ",".join("%02d:%s" % (z % 100, x) for z, x in zip(range(2013, fim + 1, 3), v))); cont[letra] += 1
    if ps:
        out.append("m" + i + " " + " ".join(ps))
open(B + "/sinasc/all.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("sinasc", len(out), cont, "triênios de 2011 a", fim, "| anos lidos até", anos[-1])
