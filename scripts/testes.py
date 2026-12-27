# Testes automáticos. Rodam na rotina depois de montar a página e antes de gravar.
# Se um teste falha, a rotina para e a página pública fica como estava.
# uso: python3 -I scripts/testes.py <raiz do repositório> [--registra]
#   --registra grava as impressões digitais das cópias salvas à mão (use depois de uma nova leitura conferida).
import sys, os, re, csv, io, json, math, hashlib, subprocess, datetime, importlib.util
R = sys.argv[1]; F, D = R + "/fontes", R + "/dados"
falhas, avisos = [], []
def confere(ok, msg):
    if not ok:
        falhas.append(msg)
js = open(F + "/atlas/mapa.js", encoding="utf-8").read()
ids = {c["id"] for c in json.loads(js[js.index("["):js.rindex("]") + 1])}
confere(len(ids) == 94, "a malha não tem 94 municípios")
ANO = datetime.date.today().year

# 1. Séries completas em dados/: cabeçalho, municípios, duplicatas, valores impossíveis
FAIXA = {"ideb_ai": (0, 10), "ideb_af": (0, 10), "mort": (0, 1000), "sal": (0, 60), "pm": (0, 500)}
MINIMO = {"peixe": 80, "pronaf": 85, "queim": 90, "pm": 90, "asup": 90, "vsec": 90}
vistos = {}
ARQS = ["ibge_pesquisas.csv", "ibge_agregados.csv", "pronaf.csv"] + [a for a in ("mapbiomas.csv", "sinasc.csv") if os.path.exists(D + "/" + a)]
nasc = {}
for arq in ARQS:
    t = open(D + "/" + arq, "rb").read().decode("utf-8-sig")
    L = list(csv.reader(io.StringIO(t), delimiter=";"))
    confere(L[0] == ["codigo_ibge", "municipio", "uf", "indicador", "ano", "valor", "fonte"], arq + ": cabeçalho mudou")
    chaves = set()
    for r in L[1:]:
        if len(r) != 7:
            falhas.append(arq + ": linha com colunas a mais ou a menos: " + ";".join(r)[:80]); continue
        cod, _, uf, k, ano, v, fonte = r
        ch = (cod, k, ano)
        confere(ch not in chaves, arq + ": linha duplicada " + str(ch)); chaves.add(ch)
        confere(cod in ids and uf in ("MT", "MS"), arq + ": município fora da bacia " + cod)
        confere(re.fullmatch(r"\d{4}", ano) and 1990 <= int(ano) <= ANO, arq + ": ano impossível " + str(ch))
        try:
            x = float(v.replace(",", "."))
        except ValueError:
            falhas.append(arq + ": valor não numérico " + str(ch)); continue
        a, b = FAIXA.get(k, (0, float("inf")))
        confere(math.isfinite(x) and a <= x <= b, arq + ": valor fora da faixa possível " + str(ch) + " = " + v)
        if k.startswith("nasc"):
            confere(x == int(x), arq + ": contagem de nascimentos com fração " + str(ch)); nasc[ch] = x
for (cod, k, ano), x in nasc.items():
    if k != "nasc":
        confere(x <= nasc.get((cod, "nasc", ano), -1), "sinasc.csv: parte maior que o total de nascidos vivos em " + cod + " " + k + " " + ano)
        confere(fonte.strip() != "", arq + ": linha sem fonte " + str(ch))
        vistos.setdefault(k, set()).add(cod)
for k, m in vistos.items():
    confere(len(m) >= MINIMO.get(k, 88), "poucos municípios em " + k + ": " + str(len(m)))

# 2. Cópias salvas: faixas de porcentagem e anos
def pacote(arq):
    for l in open(F + "/" + arq, encoding="utf-8").read().strip().split("\n"):
        ps = l.split(" ")
        for s in ps[1:]:
            yield ps[0].lstrip("m"), s[0], [(2000 + int(q.split(":")[0]), float(q.split(":")[1])) for q in s[1:].split(",")]
for arq in ("snis/all.txt", "sinasc/all.txt", "censo/all.txt"):
    for i, l, s in pacote(arq):
        confere(all(0 <= v <= 100 for _, v in s), arq + ": porcentagem fora de 0 a 100 em " + i + " " + l)
        confere([y for y, _ in s] == sorted({y for y, _ in s}), arq + ": anos repetidos ou fora de ordem em " + i + " " + l)
for arq in ("mapb/fogo.txt", "mapb/pm.txt", "mapb/agua.txt", "mapb/vsec.txt", "amb.txt"):
    for i, l, s in pacote(arq):
        confere(all(v >= 0 for _, v in s) and all(2000 <= y <= ANO for y, _ in s), arq + ": valor negativo ou ano impossível em " + i + " " + l)

# 3. A regra refeita em tendencias.py tem de dar a mesma contagem que as cópias que a página carrega
T = json.load(open(F + "/tend.json", encoding="utf-8"))
porT = {}
for i in T:
    for k in T[i]:
        porT[k] = porT.get(k, 0) + 1
LET = {"ibge.txt": dict(a="ideb_ai", f="ideb_af", m="mort", p="pib", o="ocup", s="sal", b="boi", r="rec"),
       "prod.txt": dict(l="leite", h="mel", n="mand", x="peixe"), "amb.txt": dict(g="fogo", d="desm"),
       "snis.txt": dict(t="trat", w="agua", e="esg", l="lixo", c="selet", k="recic"), "saude.txt": dict(p="pn", a="adol"),
       "mapb.txt": dict(q="queim", u="pm", w="asup", v="vsec"), "censo.txt": dict(z="alfa", x="clixo", w="cagua", e="cesg", c="creche", f="pronaf")}
porP = {}
for arq, M in LET.items():
    for i, l, s in pacote(arq):
        porP[M[l]] = porP.get(M[l], 0) + 1
for k in sorted(set(porT) | set(porP)):
    confere(porT.get(k) == porP.get(k), "contagem de " + k + " difere: regra refeita " + str(porT.get(k)) + ", cópia da página " + str(porP.get(k)))
confere(len(porT) == 32, "esperava 32 indicadores com melhora, achei " + str(len(porT)))

# 4. Tabela de tendências
t = open(D + "/tendencias.csv", "rb").read().decode("utf-8-sig")
L = list(csv.DictReader(io.StringIO(t), delimiter=";"))
confere(len(L) == 94 * 32, "tendencias.csv deveria ter 3.008 linhas, tem " + str(len(L)))
CL = {"melhora com evidência estatística", "melhora descritiva", "estabilidade ou evidência insuficiente", "deterioração",
      "dados insuficientes", "comparabilidade comprometida", "sem série no repositório"}
for r in L:
    confere(r["classe"] in CL, "classe desconhecida: " + r["classe"])
    if r["mann_kendall_p"]:
        confere(0 <= float(r["mann_kendall_p"].replace(",", ".")) <= 1, "p fora de 0 a 1 em " + r["codigo_ibge"] + " " + r["indicador"])
        confere(int(r["pontos_no_teste"] or 0) >= 8, "teste em série curta: " + r["codigo_ibge"] + " " + r["indicador"])

# 5. Casos: identificadores únicos, tipo, fontes e texto
spec = importlib.util.spec_from_file_location("data", F + "/data.py"); data = importlib.util.module_from_spec(spec); spec.loader.exec_module(data)
todos = data.CASES + data.GENERAL
confere(len({c["id"] for c in todos}) == len(todos), "caso com identificador repetido")
for c in todos:
    confere(c.get("k") in tuple("iravp"), "caso sem tipo: " + c["id"])
    confere(c["res"].strip() and c["warn"].strip(), "caso sem texto ou sem ressalva: " + c["id"])
    confere("\u2014" not in c["res"] + c["warn"], "travessão no texto de " + c["id"])
    confere(len(c["src"]) >= 1 and all(u.startswith("https://") for _, u in c["src"]), "caso sem fonte com endereço https: " + c["id"])
    confere(len({u for _, u in c["src"]}) == len(c["src"]), "fonte repetida em " + c["id"])

# 6. Página montada
p = F + "/index.html"
if os.path.exists(p):
    h = open(p, encoding="utf-8").read()
    confere(not re.search(r"__[A-Z]{3,}__", h), "sobrou marcador sem preencher na página")
    confere(len(h) > 500000, "página pequena demais: " + str(len(h)))
    confere(h.count("<script") >= 1 and "const TEND=" in h and "const CACHE=" in h, "falta bloco de dados na página")

# 7. Cópias salvas à mão não podem mudar sem registro
FIXOS = ["amb.txt", "snis/all.txt", "sinasc/all.txt", "mapb/fogo.txt", "mapb/pm.txt", "mapb/agua.txt", "mapb/vsec.txt", "censo/all.txt", "prodes/all.txt"]
if os.path.exists(D + "/mapbiomas.csv"):
    FIXOS = [f for f in FIXOS if not f.startswith("mapb/")]
if os.path.exists(D + "/sinasc.csv"):
    FIXOS = [f for f in FIXOS if not f.startswith("sinasc/")]
agora = {f: hashlib.sha256(open(F + "/" + f, "rb").read()).hexdigest() for f in FIXOS}
reg = D + "/arquivos_fixos.json"
if "--registra" in sys.argv or not os.path.exists(reg):
    json.dump(agora, open(reg, "w", encoding="utf-8"), indent=1); open(reg, "a").write("\n")
else:
    antes = json.load(open(reg, encoding="utf-8"))
    for f in FIXOS:
        confere(antes.get(f) == agora[f] or f not in antes, "a cópia salva " + f + " mudou sem registro. Se a nova leitura foi conferida, rode testes.py com --registra")

# 8. Mudanças desde a última rotina: avisa, e para se uma fonte perdeu muitas séries
def resumo(txt):
    return {r["indicador"]: r for r in csv.DictReader(io.StringIO(txt.lstrip("\ufeff")), delimiter=";")}
novo = resumo(open(D + "/tendencias_resumo.csv", "rb").read().decode("utf-8-sig"))
try:
    velho = resumo(subprocess.run(["git", "-C", R, "show", "HEAD:dados/tendencias_resumo.csv"], capture_output=True, check=True).stdout.decode("utf-8-sig"))
except Exception:
    velho = {}
for k, r in novo.items():
    a = velho.get(k)
    if not a:
        continue
    for col in ("series_no_repositorio", "passaram_na_regra", "melhora_com_evidencia_estatistica", "deterioracao"):
        if a[col] != r[col]:
            avisos.append(k + ": " + col + " foi de " + a[col] + " para " + r[col])
    confere(int(r["series_no_repositorio"]) >= int(a["series_no_repositorio"]) - 10, k + " perdeu mais de 10 séries de uma rotina para outra")
open(D + "/mudancas.txt", "w", encoding="utf-8").write("Mudanças desde a rotina anterior, em " + datetime.date.today().isoformat() + "\n" + ("\n".join(avisos) if avisos else "nenhuma") + "\n")

for a in avisos:
    print("aviso  " + a)
if falhas:
    for f in falhas[:40]:
        print("FALHA  " + f)
    print(len(falhas), "falhas")
    sys.exit(1)
print("testes certos: dados, cópias salvas, regra, tendências, casos e página")
