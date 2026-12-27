# Tendência das séries: Mann-Kendall, inclinação de Sen e correção de Benjamini-Hochberg.
# Lê dados/*.csv (94 municípios, séries completas) e as cópias salvas em fontes/ (só as séries que passaram na regra).
# Grava dados/tendencias.csv, com todas as séries e a classe de cada uma, e fontes/tend.json, que a página mostra.
# uso: python3 -I scripts/tendencias.py <raiz do repositório>
#
# Método
#  Mann-Kendall bilateral, variância com correção de empates e correção de continuidade (Mann 1945; Kendall 1975).
#  Só entra série com 8 pontos ou mais. Com 10 ou mais, a variância é inflada pela autocorrelação dos postos
#  da série sem tendência (Hamed e Rao 1998), e o fator nunca fica abaixo de 1, para a correção só tirar confiança.
#  Inclinação de Sen (1968) com intervalo de 95%.
#  Benjamini e Hochberg (1995) a 5%, com uma família de testes por indicador.
#  Sensibilidade: a regra é refeita sem o primeiro ano e sem o último ano da série.
import sys, os, re, csv, io, json, math
from statistics import median, NormalDist
R = sys.argv[1]; F, D = R + "/fontes", R + "/dados"
PHI = NormalDist()
js = open(F + "/atlas/mapa.js", encoding="utf-8").read()
CID = {c["id"]: c for c in json.loads(js[js.index("["):js.rindex("]") + 1])}
ids = sorted(CID); six = {i[:6]: i for i in ids}; assert len(ids) == 94
IPCA = {int(a): float(v) for a, v in json.load(open(F + "/ipca/avg.json", encoding="utf-8")).items()}

# Indicadores, na ordem da página. regra: ('pri',) último contra primeiro; ('med', n, base mínima) médias de n anos.
# baixo: melhora é queda. mind: diferença mínima em pontos. completa: o repositório tem os 94 municípios.
IND = [
 ("fogo", "Focos de calor", ("med", 5, 5), 1, 0, 0), ("desm", "Desmatamento por ano", ("med", 3, 1), 1, 0, 0),
 ("ideb_ai", "IDEB, anos iniciais", ("pri",), 0, 0, 1), ("ideb_af", "IDEB, anos finais", ("pri",), 0, 0, 1),
 ("mort", "Mortalidade infantil", ("pri",), 1, 0, 1), ("pib", "PIB per capita real", ("pri",), 0, 0, 1),
 ("ocup", "Pessoal ocupado", ("pri",), 0, 0, 1), ("sal", "Salário médio mensal", ("pri",), 0, 0, 1),
 ("boi", "Rebanho bovino", ("pri",), 0, 0, 1), ("rec", "Receitas reais do município", ("pri",), 0, 0, 1),
 ("agua", "Gente atendida com água", ("pri",), 0, 1, 0), ("esg", "Gente atendida com esgoto", ("pri",), 0, 1, 0),
 ("trat", "Esgoto tratado", ("pri",), 0, 1, 0), ("lixo", "Coleta de lixo", ("pri",), 0, 1, 0),
 ("selet", "Coleta seletiva porta a porta", ("pri",), 0, 1, 0), ("recic", "Recicláveis recuperados", ("pri",), 0, 1, 0),
 ("leite", "Produção de leite", ("pri",), 0, 0, 1), ("mel", "Produção de mel", ("pri",), 0, 0, 1),
 ("mand", "Produção de mandioca", ("pri",), 0, 0, 1), ("peixe", "Peixe de cultivo", ("pri",), 0, 0, 1),
 ("pn", "Pré-natal com 7 consultas ou mais", ("pri",), 0, 1, 0), ("adol", "Mães adolescentes", ("pri",), 1, 1, 0),
 ("queim", "Área queimada", ("med", 5, 10), 1, 0, 0), ("pm", "Poeira fina e fumaça no ar", ("med", 5, 1), 1, 0, 0),
 ("asup", "Superfície de água", ("med", 5, 10), 0, 0, 0), ("vsec", "Vegetação em regeneração", ("med", 5, 10), 0, 0, 0),
 ("alfa", "Gente que sabe ler e escrever", ("pri",), 0, 1, 1), ("clixo", "Casas com lixo coletado", ("pri",), 0, 1, 1),
 ("cagua", "Casas que usam água da rede", ("pri",), 0, 1, 1), ("cesg", "Casas ligadas à rede de esgoto", ("pri",), 0, 1, 1),
 ("creche", "Crianças na creche", ("pri",), 0, 0, 1), ("pronaf", "Crédito do Pronaf", ("med", 3, 100000), 0, 0, 1),
]
DOIS = {"alfa", "clixo", "cagua", "cesg"}
ALERTA = {
 "agua": "A população do cálculo mudou em 2022, quando entrou a do Censo.",
 "esg": "A população do cálculo mudou em 2022, quando entrou a do Censo.",
 "lixo": "A população do cálculo mudou em 2022, quando entrou a do Censo.",
 "cagua": "A pergunta do Censo mudou em 2022.",
 "cesg": "Em 2022 a categoria passou a incluir a fossa ligada à rede.",
 "pm": "Estimativa de modelo global. O resultado depende do ano de 2025.",
 "vsec": "Erros dos mapas anuais geram falsos eventos de regeneração.",
 "mel": "Parte das séries parte de zero e pode refletir início de registro.",
}

S = {k[0]: {} for k in IND}
def csvdados(arq):
    t = open(D + "/" + arq, "rb").read().decode("utf-8-sig")
    for r in csv.DictReader(io.StringIO(t), delimiter=";"):
        if r["indicador"] in S:
            S[r["indicador"]].setdefault(r["codigo_ibge"], {})[int(r["ano"])] = float(r["valor"].replace(",", "."))
for a in ("ibge_pesquisas.csv", "ibge_agregados.csv", "pronaf.csv"):
    csvdados(a)
def pacote(arq, letras, seis=False):
    p = F + "/" + arq
    if not os.path.exists(p):
        return
    for l in open(p, encoding="utf-8").read().strip().split("\n"):
        ps = l.split(" "); i = ps[0].lstrip("m"); i = six[i] if seis else i
        assert i in CID, l
        for s in ps[1:]:
            if s[0] in letras:
                S[letras[s[0]]][i] = {2000 + int(q.split(":")[0]): float(q.split(":")[1]) for q in s[1:].split(",")}
pacote("amb.txt", {"g": "fogo", "d": "desm"})
pacote("snis/all.txt", {"t": "trat", "w": "agua", "e": "esg", "l": "lixo", "c": "selet", "k": "recic"}, seis=True)
# SINASC: com dados/sinasc.csv a regra usa os triênios dos 94 municípios, e o teste usa a taxa de cada ano.
ANUAL = {}
SIN = os.path.exists(D + "/sinasc.csv")
if SIN:
    from decimal import Decimal, ROUND_HALF_UP
    N = {"nasc": {}, "nasc_pn7": {}, "nasc_adol": {}}
    for r in csv.DictReader(io.StringIO(open(D + "/sinasc.csv", "rb").read().decode("utf-8-sig")), delimiter=";"):
        if r["indicador"] in N:
            N[r["indicador"]].setdefault(r["codigo_ibge"], {})[int(r["ano"])] = int(r["valor"])
    fim = 2013 + 3 * ((max(y for d in N["nasc"].values() for y in d) - 2013) // 3)
    for k, parte in (("pn", "nasc_pn7"), ("adol", "nasc_adol")):
        for i in ids:
            t, q = N["nasc"].get(i), N[parte].get(i)
            if not t or not q:
                continue
            d = {}
            for z in range(2013, fim + 1, 3):
                den = sum(t[y] for y in (z - 2, z - 1, z))
                if den:
                    d[z] = float((Decimal(100 * sum(q[y] for y in (z - 2, z - 1, z))) / Decimal(den)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
            if len(d) == (fim - 2010) // 3:
                S[k][i] = d
                ANUAL[(k, i)] = [(y, 100 * q[y] / t[y]) for y in range(2011, fim + 1) if t[y] > 0]
    IND = [(k, n, r, b, m, 1 if k in ("pn", "adol") else c) for k, n, r, b, m, c in IND]
else:
    pacote("sinasc/all.txt", {"p": "pn", "a": "adol"})
MAPB = os.path.exists(D + "/mapbiomas.csv")
if MAPB:
    # Série completa dos 94 municípios, com o mesmo arredondamento da página: hectares inteiros e MP2,5 com uma casa.
    from decimal import Decimal, ROUND_HALF_UP
    csvdados("mapbiomas.csv")
    for k, casas in (("queim", 0), ("pm", 1), ("asup", 0), ("vsec", 0)):
        ult = max(y for d in S[k].values() for y in d)
        for i in list(S[k]):
            d = {y: float(Decimal(repr(v)).quantize(Decimal(1).scaleb(-casas), rounding=ROUND_HALF_UP)) for y, v in S[k][i].items() if ult - 9 <= y <= ult}
            S[k][i] = d
    IND = [(k, n, r, b, m, 1 if k in ("queim", "pm", "asup", "vsec") else c) for k, n, r, b, m, c in IND]
else:
    for a, k in (("fogo.txt", "queim"), ("pm.txt", "pm"), ("agua.txt", "asup"), ("vsec.txt", "vsec")):
        pacote("mapb/" + a, {"q": "queim", "u": "pm", "w": "asup", "v": "vsec"})
pacote("censo/all.txt", {"z": "alfa", "x": "clixo", "w": "cagua", "e": "cesg"})

def serie(k, d):
    s = sorted(d.items())
    if k in ("pib", "rec", "pronaf"):
        s = [(y, v) for y, v in s if y in IPCA]
        if s:
            b = IPCA[s[-1][0]]; s = [(y, v * b / IPCA[y]) for y, v in s]
    return s
def regra(ind, s):
    k, _, rg, baixo, mind, _ = ind
    if len(s) < (2 if k in DOIS else 3) or s[-1][0] < 2018:
        return None
    if rg[0] == "med":
        n, base = rg[1], rg[2]; m = dict(s); z = s[-1][0]
        try:
            a = sum(m[z - j] for j in range(n)) / n; b = sum(m[z - n - j] for j in range(n)) / n
        except KeyError:
            return None
        return b >= base and (a < b if baixo else a > b)
    d = s[-1][1] - s[0][1]
    if baixo:
        return d <= -1 if mind else d < 0
    return d >= 1 if mind else d > 0

def mk(s):
    y = [p[0] for p in s]; x = [p[1] for p in s]; n = len(x)
    Sx = sum((x[j] > x[i]) - (x[j] < x[i]) for i in range(n) for j in range(i + 1, n))
    emp = {}
    for v in x:
        emp[v] = emp.get(v, 0) + 1
    var = (n * (n - 1) * (2 * n + 5) - sum(t * (t - 1) * (2 * t + 5) for t in emp.values())) / 18
    incl = sorted((x[j] - x[i]) / (y[j] - y[i]) for i in range(n) for j in range(i + 1, n))
    sen = median(incl); fator = 1.0
    if n >= 10 and var > 0:
        res = [x[i] - sen * y[i] for i in range(n)]
        ordem = sorted(range(n), key=lambda i: res[i]); posto = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and res[ordem[j + 1]] == res[ordem[i]]:
                j += 1
            for q in range(i, j + 1):
                posto[ordem[q]] = (i + j) / 2 + 1
            i = j + 1
        m = sum(posto) / n; den = sum((p - m) ** 2 for p in posto)
        if den > 0:
            lim = 1.96 / math.sqrt(n); soma = 0.0
            for lag in range(1, n):
                r = sum((posto[t] - m) * (posto[t + lag] - m) for t in range(n - lag)) / den
                if abs(r) > lim:
                    soma += (n - lag) * (n - lag - 1) * (n - lag - 2) * r
            fator = max(1.0, 1 + 2 / (n * (n - 1) * (n - 2)) * soma)
    var *= fator
    if var <= 0 or Sx == 0:
        z = 0.0
    else:
        z = (Sx - 1) / math.sqrt(var) if Sx > 0 else (Sx + 1) / math.sqrt(var)
    p = 2 * (1 - PHI.cdf(abs(z)))
    N = len(incl); C = 1.96 * math.sqrt(var) if var > 0 else 0
    lo = incl[min(N, max(1, round((N - C) / 2))) - 1]; up = incl[min(N, max(1, round((N + C) / 2 + 1))) - 1]
    return Sx, p, sen, lo, up, fator

L = []
for ind in IND:
    k, nome, rg, baixo, mind, completa = ind
    for i in ids:
        d = S[k].get(i)
        s = serie(k, d) if d else []
        o = dict(i=i, k=k, nome=nome, n=len(s), completa=completa, baixo=baixo)
        if not s:
            o["classe"] = "dados insuficientes" if completa else "sem série no repositório"
            L.append(o); continue
        o.update(y0=s[0][0], y1=s[-1][0], v0=s[0][1], v1=s[-1][1], passou=regra(ind, s))
        if rg[0] == "pri" and len(s) >= 4:
            o["sem_primeiro"] = regra(ind, s[1:]); o["sem_ultimo"] = regra(ind, s[:-1])
        elif rg[0] == "med":
            o["sem_ultimo"] = regra(ind, s[:-1])
        st = ANUAL.get((k, i), s)   # no SINASC o teste usa a taxa de cada ano, e a regra usa os triênios
        if len(st) >= 8:
            o["S"], o["p"], o["sen"], o["lo"], o["up"], o["fator"] = mk(st); o["nt"] = len(st)
        L.append(o)

# Benjamini-Hochberg a 5%, uma família por indicador: as séries testadas daquele indicador.
# Assim a entrada de uma fonte nova não muda o resultado dos outros indicadores.
m = corte = 0
for ind in IND:
    T = sorted((o for o in L if o["k"] == ind[0] and "p" in o), key=lambda o: o["p"]); c = 0
    for j, o in enumerate(T, 1):
        if o["p"] <= 0.05 * j / len(T):
            c = j
    for j, o in enumerate(T, 1):
        o["bh"] = j <= c
    m += len(T); corte += c
for o in L:
    if "classe" in o:
        continue
    bom = "bh" in o and o["bh"] and ((o["S"] < 0) if o["baixo"] else (o["S"] > 0))
    ruim = "bh" in o and o["bh"] and ((o["S"] > 0) if o["baixo"] else (o["S"] < 0))
    if o["passou"] is None:
        o["classe"] = "dados insuficientes"
    elif o["k"] == "cesg" and o["passou"]:
        o["classe"] = "comparabilidade comprometida"
    elif o["k"] == "asup" and o["passou"] and all(y in S[o["k"]][o["i"]] for y in range(2016, 2026)):
        dd = S[o["k"]][o["i"]]
        # degrau: de 2022 em diante, todos os anos acima do maior valor de 2016 a 2020
        degrau = min(v for y, v in dd.items() if y >= 2022) > max(dd[y] for y in range(2016, 2021))
        o["degrau"] = degrau
        o["classe"] = "comparabilidade comprometida" if degrau else ("melhora com evidência estatística" if bom else "melhora descritiva")
    elif o["passou"]:
        o["classe"] = "melhora com evidência estatística" if bom else "melhora descritiva"
    else:
        o["classe"] = "deterioração" if ruim else "estabilidade ou evidência insuficiente"

num = lambda v, c=4: "" if v is None else (("%." + str(c) + "g") % v).replace(".", ",")
sn = lambda b: "" if b is None else ("sim" if b else "não")
cab = ["codigo_ibge", "municipio", "uf", "indicador", "nome", "primeiro_ano", "ultimo_ano", "pontos", "primeiro_valor", "ultimo_valor",
       "passou_na_regra", "regra_sem_primeiro_ano", "regra_sem_ultimo_ano", "mann_kendall_S", "mann_kendall_p", "fator_autocorrelacao",
       "sen_por_ano", "sen_ic95_inferior", "sen_ic95_superior", "significativo_bh_5", "classe", "alerta", "serie_no_repositorio", "pontos_no_teste"]
out = [";".join(cab)]
for o in L:
    c = CID[o["i"]]
    out.append(";".join([o["i"], '"' + c["nome"] + '"', c["uf"], o["k"], '"' + o["nome"] + '"',
        str(o.get("y0", "")), str(o.get("y1", "")), str(o["n"]), num(o.get("v0"), 8), num(o.get("v1"), 8),
        sn(o.get("passou")) if o["n"] else "", sn(o.get("sem_primeiro")), sn(o.get("sem_ultimo")),
        str(o["S"]) if "S" in o else "", num(o.get("p"), 3), num(o.get("fator"), 4), num(o.get("sen")), num(o.get("lo")), num(o.get("up")),
        (sn(o["bh"]) if "bh" in o else ("sem teste" if o["n"] else "")), '"' + o["classe"] + '"',
        '"' + ALERTA.get(o["k"], "") + '"', "completa" if o["completa"] else "só as que passaram", str(o.get("nt", ""))]))
open(D + "/tendencias.csv", "w", encoding="utf-8").write("\ufeff" + "\r\n".join(out) + "\r\n")

# O que a página mostra: só as séries que passaram. [classe, p, Sen por ano, pontos, sem primeiro ano, sem último ano]
# classe: 1 tendência confirmada; 0 testada, sem evidência; 2 série curta, sem teste; 3 comparação frágil
P = {}
for o in L:
    if not o.get("passou"):
        continue
    cl = 3 if o["classe"] == "comparabilidade comprometida" else (2 if "p" not in o else (1 if o["classe"] == "melhora com evidência estatística" else 0))
    f = lambda b: None if b is None else int(bool(b))
    P.setdefault(o["i"], {})[o["k"]] = [cl, (float("%.2g" % o["p"]) if "p" in o else None), (float("%.4g" % o["sen"]) if "sen" in o else None),
                                         o["n"], f(o.get("sem_primeiro")), f(o.get("sem_ultimo"))]
json.dump(P, open(F + "/tend.json", "w", encoding="utf-8"), separators=(",", ":"))

# Resumo no terminal e em dados/tendencias_resumo.csv
res = [";".join(["indicador", "nome", "series_no_repositorio", "passaram_na_regra", "melhora_com_evidencia_estatistica", "melhora_descritiva",
                 "comparabilidade_comprometida", "estabilidade_ou_evidencia_insuficiente", "deterioracao", "dados_insuficientes",
                 "sem_serie_no_repositorio", "nao_resistem_sem_o_primeiro_ano", "nao_resistem_sem_o_ultimo_ano", "serie_no_repositorio"])]
tot = {}
for ind in IND:
    k = ind[0]; X = [o for o in L if o["k"] == k]
    c = lambda nome: sum(1 for o in X if o["classe"] == nome)
    ps = [o for o in X if o.get("passou")]
    lin = [k, '"' + ind[1] + '"', sum(1 for o in X if o["n"]), len(ps), c("melhora com evidência estatística"), c("melhora descritiva"),
           c("comparabilidade comprometida"), c("estabilidade ou evidência insuficiente"), c("deterioração"), c("dados insuficientes"),
           c("sem série no repositório"), sum(1 for o in ps if o.get("sem_primeiro") is False), sum(1 for o in ps if o.get("sem_ultimo") is False),
           "completa" if ind[5] else "só as que passaram"]
    res.append(";".join(str(v) for v in lin))
    for a, b in zip(res[0].split(";")[2:13], lin[2:13]):
        tot[a] = tot.get(a, 0) + b
open(D + "/tendencias_resumo.csv", "w", encoding="utf-8").write("\ufeff" + "\r\n".join(res) + "\r\n")
print("testadas", m, "significativas", corte)
print(json.dumps(tot, ensure_ascii=False))
print({k[0]: sum(1 for o in L if o["k"] == k[0] and o.get("passou")) for k in IND})
