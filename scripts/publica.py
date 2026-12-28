"""Publicação exclusiva da Actions em uma cópia limpa e descartável."""
import datetime
import os
import subprocess
import sys

MAIN = "refs/heads/main"
LIMITE = 3
CONTROLE = {".github/workflows/atualiza.yml", "scripts/publica.py",
            "scripts/gera.sh", "tests/test_publica.py"}


# Apenas saídas já rastreadas. Exclui programas, modelos, indicadores.csv
# e as cópias manuais, inclusive o registro de suas impressões digitais.
SAIDAS = {"index.html"}
SAIDAS.update("dados/" + nome for nome in (
    "estado.json", "log.txt", "mudancas.txt", "ibge_pesquisas.csv",
    "ibge_agregados.csv", "mapbiomas.csv", "pronaf.csv", "sinasc.csv",
    "tendencias.csv", "tendencias_resumo.csv"))
SAIDAS.update("fontes/" + nome for nome in (
    "lido.json", "ipca/avg.json", "creche/all.txt", "pronaf/all.txt",
    "mapb/territorios.json", "mapb/fogo.txt", "mapb/agua.txt", "mapb/pm.txt",
    "mapb/vsec.txt", "sinasc/all.txt", "ibge.txt", "prod/all.txt", "cache.json",
    "snis.txt", "prod.txt", "saude.txt", "mapb.txt", "censo.txt", "tend.json"))


def git(*args):
    return subprocess.check_output(["git", *args], text=True).rstrip("\n")


def arquivos(*args):
    return set(git("diff", "--no-renames", "--name-only", "-z", *args).split("\0")) - {""}


def atualiza_base(base, concorrentes):
    git("fetch", "--no-tags", "origin", MAIN)
    nova = git("rev-parse", "FETCH_HEAD")
    if nova != base:
        if git("merge-base", base, nova) != base:
            sys.exit("Histórico divergente. Confira a main antes de publicar.")
        concorrentes.update(arquivos(base, nova))
        if concorrentes & CONTROLE:
            sys.exit("A rotina de publicação mudou. Execute a versão nova.")
        print(f"main avançou de {base[:10]} para {nova[:10]}.", flush=True)
    return nova


def gerar(base, concorrentes):
    # HEAD é a referência usada por testes.py para a comparação entre rodadas.
    if git("status", "--porcelain"):
        sys.exit("A cópia de trabalho precisa estar limpa.")
    git("switch", "--detach", base)
    subprocess.run(["bash", "scripts/gera.sh"], check=True)
    if git("rev-parse", "HEAD") != base or arquivos("--cached"):
        sys.exit("A geração alterou HEAD ou o índice.")
    if git("ls-files", "--others", "--exclude-standard") or arquivos("--diff-filter=DT"):
        sys.exit("Arquivo novo, removido ou com tipo alterado. Revise antes de publicar.")
    alterados = arquivos()
    if alterados - SAIDAS:
        sys.exit(f"Arquivo fora do escopo da rotina: {sorted(alterados - SAIDAS)}")
    conflito = concorrentes & alterados
    if conflito:
        sys.exit(f"Edição concorrente em {sorted(conflito)}. Revisão manual necessária.")
    if alterados:
        git("add", "-u", "--", *sorted(alterados))
        dia = datetime.datetime.now(datetime.timezone.utc).date()
        print(git("commit", "-m", f"Atualiza os dados em {dia}"), flush=True)
    return bool(alterados)


def publicar():
    if os.environ.get("GITHUB_REF") != MAIN:
        sys.exit("Somente a main pode publicar.")
    concorrentes = set()
    base = atualiza_base(git("rev-parse", "HEAD"), concorrentes)
    for numero in range(1, LIMITE + 1):
        print(f"Tentativa {numero}/{LIMITE} sobre {base}", flush=True)
        mudou = gerar(base, concorrentes)
        nova = atualiza_base(base, concorrentes)
        if nova == base:
            if not mudou:
                print("Sem mudanças. Nada a publicar.")
                return
            # A main ainda pode avançar entre fetch e push.
            envio = subprocess.run(
                ["git", "push", "--porcelain", "origin", "HEAD:" + MAIN],
                stdout=subprocess.PIPE, text=True, env={**os.environ, "LC_ALL": "C"})
            print(envio.stdout, flush=True)
            if envio.returncode == 0:
                return
            motivos = {"[rejected] (fetch first)", "[rejected] (non-fast-forward)"}
            if not any(linha.startswith("!\t") and linha.split("\t")[-1] in motivos
                       for linha in envio.stdout.splitlines()):
                sys.exit(envio.returncode)
            nova = atualiza_base(base, concorrentes)
            if nova == base:
                sys.exit("Push rejeitado sem avanço confirmado da main.")
        # Não reaproveitar saídas obsoletas, mesmo quando um merge seria limpo.
        base = nova
    sys.exit("A main continuou avançando. Limite de tentativas atingido.")


if __name__ == "__main__":
    publicar()
