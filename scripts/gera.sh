#!/usr/bin/env bash
# Rodar na raiz. Uma falha em qualquer etapa impede a publicação.
set -euo pipefail
node scripts/atualiza.mjs
cd fontes
python3 build_ibge.py . atlas ../dados
python3 -I build_mapb.py . atlas ../dados
python3 -I build_sinasc.py . atlas ../dados
python3 build_packs.py . atlas
python3 -I ../scripts/tendencias.py ..
python3 gen3.py . atlas
python3 -I ../scripts/testes.py ..
cp index.html ../index.html
