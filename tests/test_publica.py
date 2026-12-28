"""Testes de integração. O único transporte autorizado é o sistema de arquivos."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

PUBLICA = Path(__file__).resolve().parents[1] / "scripts/publica.py"

# O gerador de teste troca uma página e permite intercalar edições determinísticas.
GERA = """set -eu
git rev-parse HEAD >> "$TMP_CASE/bases"
cat fontes/entrada > index.html
case "$CASO" in
    igual) git restore index.html ;;
    conflito) echo rotina > dados/sinasc.csv ;;
    falha) exit 17 ;;
    excluir) rm dados/sinasc.csv ;;
    novo) echo erro > dados/inesperado.csv ;;
    fixos) echo erro > dados/arquivos_fixos.json ;;
    sonda)
        if [[ ! -e "$TMP_CASE/edicao" ]]; then
            cd "$TMP_CASE/autor"
            for arq in dados/sonda.txt scripts/sinasc.mjs dados/sonda.txt scripts/sinasc.mjs; do
                echo nova >> "$arq"
                git add "$arq"
                git commit -qm "sonda"
                git push -q origin main
            done
            git rev-parse HEAD > "$TMP_CASE/edicao"
        fi ;;
    sempre) bash "$TMP_CASE/editar" ;;
esac
if [[ "$CASO" = durante && ! -e "$TMP_CASE/edicao" ]]; then
    bash "$TMP_CASE/editar"
fi
"""

EDITAR = """set -eu
cd "$TMP_CASE/autor"
echo novo >> fontes/entrada
git commit -qam "edição concorrente"
git push -q origin main
git rev-parse HEAD > "$TMP_CASE/edicao"
"""

# Intercala um commit DEPOIS do último fetch. O push e a rejeição são do Git real.
GIT = """#!/bin/bash
set -eu
if [[ "$1" = push && "$PWD" = "$TMP_CASE/robo" ]]; then
    echo "$@" >> "$TMP_CASE/envios"
    if [[ "$CASO" = corrida && ! -e "$TMP_CASE/edicao" ]]; then
        bash "$TMP_CASE/editar"
    fi
fi
exec "$GIT_REAL" "$@"
"""


class Publicacao(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name).resolve()
        self.autor, self.robo = self.p / "autor", self.p / "robo"
        self.remoto = self.p / "remoto.git"
        self.env = dict(PATH=f"{self.p}:{os.environ['PATH']}", HOME=str(self.p),
                        TMP_CASE=str(self.p), GIT_REAL=shutil.which("git"),
                        GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_NOSYSTEM="1",
                        GITHUB_REF="refs/heads/main", LC_ALL="C.UTF-8")
        (self.p / "git").write_text(GIT)
        (self.p / "git").chmod(0o755)
        (self.p / "editar").write_text(EDITAR)
        self.git(self.p, "config", "--global", "user.name", "Teste")
        self.git(self.p, "config", "--global", "user.email", "teste@example.invalid")
        self.git(self.p, "init", "-q", "--bare", "-b", "main", "remoto.git")
        self.git(self.p, "init", "-q", "-b", "main", "autor")
        for nome, valor in {"scripts/gera.sh": GERA, "fontes/entrada": "entrada\n",
                            "dados/sinasc.csv": "original\n", "index.html": "anterior\n",
                            "dados/arquivos_fixos.json": "{}\n"}.items():
            self.escrever(nome, valor)
        self.git(self.autor, "remote", "add", "origin", str(self.remoto))
        self.inicial = self.enviar()
        self.git(self.p, "clone", "-q", "remoto.git", "robo")

    def git(self, pasta, *args):
        return subprocess.check_output(["git", *args], cwd=pasta, env=self.env,
                                       text=True).strip()

    def escrever(self, nome, valor):
        f = self.autor / nome
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(valor)

    def enviar(self):
        self.git(self.autor, "add", "-A")
        self.git(self.autor, "commit", "-qm", "edição")
        self.git(self.autor, "push", "-q", "origin", "main")
        return self.git(self.remoto, "rev-parse", "main")

    def executar(self, caso, sucesso=True):
        res = subprocess.run([sys.executable, "-I", str(PUBLICA)], cwd=self.robo,
                             env={**self.env, "CASO": caso}, text=True, timeout=30,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(res.returncode == 0, sucesso, res.stdout)
        if (self.p / "envios").exists():
            for comando in (self.p / "envios").read_text().splitlines():
                self.assertEqual(comando, "push --porcelain origin HEAD:refs/heads/main")
        return res.stdout

    def bases(self):
        return (self.p / "bases").read_text().splitlines()

    def test_normal(self):
        self.executar("normal")
        self.assertEqual(self.git(self.remoto, "rev-parse", "main^"), self.inicial)
        self.assertEqual(self.git(self.remoto, "show", "main:index.html"), "entrada")

    def test_sem_mudancas(self):
        self.executar("igual")
        self.assertFalse((self.p / "envios").exists())
        self.assertEqual(self.git(self.remoto, "rev-parse", "main"), self.inicial)

    def test_base_adiantada_antes_da_geracao(self):
        self.escrever("dados/indicadores.csv", "revisão")
        ponta = self.enviar()
        self.executar("normal")
        self.assertEqual(self.bases(), [ponta])
        self.assertEqual(self.git(self.remoto, "show", "main:dados/indicadores.csv"), "revisão")

    def conferir_corrida(self, caso):
        log = self.executar(caso)
        ponta = (self.p / "edicao").read_text().strip()
        self.assertEqual(self.bases(), [self.inicial, ponta])
        self.assertEqual(self.git(self.remoto, "rev-parse", "main^"), ponta)
        self.assertEqual(self.git(self.remoto, "show", "main:index.html"), "entrada\nnovo")
        self.assertEqual(self.git(self.remoto, "show", "main:dados/sinasc.csv"), "original")
        return log

    def test_avanco_durante_geracao(self):
        self.conferir_corrida("durante")

    def test_rejeicao_real_entre_fetch_e_push(self):
        self.assertIn("[rejected]", self.conferir_corrida("corrida"))

    def test_conflito_cientifico(self):
        self.escrever("dados/sinasc.csv", "conferido")
        ponta = self.enviar()
        self.assertIn("Edição concorrente", self.executar("conflito", False))
        self.assertEqual(self.git(self.remoto, "rev-parse", "main"), ponta)
        self.assertEqual(self.git(self.remoto, "show", "main:dados/sinasc.csv"), "conferido")

    def test_quatro_commits_da_sonda(self):
        self.executar("sonda")
        ponta = (self.p / "edicao").read_text().strip()
        self.assertEqual(self.bases(), [self.inicial, ponta])
        self.assertEqual(self.git(self.remoto, "rev-parse", "main^"), ponta)
        self.assertEqual(self.git(self.remoto, "rev-list", "--count", "main"), "6")
        for arq in ("dados/sonda.txt", "scripts/sinasc.mjs"):
            self.assertEqual(self.git(self.remoto, "show", "main:" + arq), "nova\nnova")

    def test_historico_divergente(self):
        self.git(self.robo, "commit", "--allow-empty", "-qm", "local")
        self.escrever("dados/indicadores.csv", "edição externa")
        ponta = self.enviar()
        self.assertIn("Histórico divergente", self.executar("normal", False))
        self.assertEqual(self.git(self.remoto, "rev-parse", "main"), ponta)
        self.assertFalse((self.p / "bases").exists())

    def test_limite(self):
        self.assertIn("Limite", self.executar("sempre", False))
        self.assertEqual(len(self.bases()), 3)
        self.assertFalse((self.p / "envios").exists())
        self.assertEqual(self.git(self.remoto, "rev-list", "--count", "main"), "4")

    def test_protecao_do_servidor(self):
        hook = self.remoto / "hooks/pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        self.assertIn("[remote rejected]", self.executar("normal", False))
        self.assertEqual(self.bases(), [self.inicial])
        self.assertEqual(self.git(self.remoto, "rev-parse", "main"), self.inicial)

    def test_outra_branch(self):
        self.env["GITHUB_REF"] = "refs/heads/ensaio"
        self.assertIn("Somente a main", self.executar("normal", False))
        self.assertFalse((self.p / "bases").exists())

    def test_rotina_alterada(self):
        self.escrever("scripts/gera.sh", "exit 0")
        self.enviar()
        self.assertIn("versão nova", self.executar("normal", False))
        self.assertFalse((self.p / "bases").exists())

    def conferir_bloqueio(self, caso, mensagem):
        self.assertIn(mensagem, self.executar(caso, False))
        self.assertFalse((self.p / "envios").exists())
        self.assertEqual(self.git(self.remoto, "rev-parse", "main"), self.inicial)

    def test_falha_da_geracao(self):
        self.conferir_bloqueio("falha", "exit status 17")

    def test_exclusao(self):
        self.conferir_bloqueio("excluir", "removido")

    def test_arquivo_novo(self):
        self.conferir_bloqueio("novo", "Arquivo novo")

    def test_registro_fixo(self):
        self.conferir_bloqueio("fixos", "dados/arquivos_fixos.json")


if __name__ == "__main__":
    unittest.main()
