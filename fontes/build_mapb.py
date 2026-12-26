# Refaz as cópias salvas do MapBiomas a partir de dados/mapbiomas.csv, que a rotina mensal grava.
# Guarda só as séries que passam na regra, com os dez últimos anos, no formato que build_packs.py confere.
# uso: python3 -I build_mapb.py <dir_fontes> <dir_atlas> <dir_dados>
import sys, os, csv, io, json
from decimal import Decimal, ROUND_HALF_UP
B, A, D = sys.argv[1], sys.argv[2], sys.argv[3]
p = D + "/mapbiomas.csv"
if not os.path.exists(p):
    print("build_mapb: dados/mapbiomas.csv ausente, cópias salvas mantidas"); sys.exit(0)
js = open(A + "/mapa.js", encoding="utf-8").read()
ids = sorted(c["id"] for c in json.loads(js[js.index("["):js.rindex("]") + 1]))
# indicador: (arquivo, letra, casas, melhora é queda, base mínima)
CFG = {"queim": ("fogo.txt", "q", 0, True, 10), "pm": ("pm.txt", "u", 1, True, 1), "asup": ("agua.txt", "w", 0, False, 10), "vsec": ("vsec.txt", "v", 0, False, 10)}
S = {k: {} for k in CFG}
for r in csv.DictReader(io.StringIO(open(p, "rb").read().decode("utf-8-sig")), delimiter=";"):
    if r["indicador"] in S:
        assert r["codigo_ibge"] in ids, r
        S[r["indicador"]].setdefault(r["codigo_ibge"], {})[int(r["ano"])] = r["valor"].replace(",", ".")
def arred(v, casas):
    s = format(Decimal(v).quantize(Decimal(1).scaleb(-casas), rounding=ROUND_HALF_UP), "f")
    return s.rstrip("0").rstrip(".") if "." in s else s
for k, (arq, letra, casas, queda, base) in CFG.items():
    assert len(S[k]) >= 90, (k, len(S[k]))
    ult = max(y for d in S[k].values() for y in d); out = []
    for i in ids:
        d = S[k].get(i, {})
        if not all(y in d for y in range(ult - 9, ult + 1)):
            continue
        v = [arred(d[y], casas) for y in range(ult - 9, ult + 1)]; f = [float(x) for x in v]
        a, b = sum(f[5:]) / 5, sum(f[:5]) / 5
        if b >= base and (a < b if queda else a > b):
            out.append("m" + i + " " + letra + ",".join("%02d:%s" % (y % 100, x) for y, x in zip(range(ult - 9, ult + 1), v)))
    open(B + "/mapb/" + arq, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("mapb", k, len(out), "de", len(S[k]), "até", ult)
