# Pantanal que deu certo

Página com o que melhorou nos 94 municípios da Bacia do Alto Paraguai, em Mato Grosso e Mato Grosso do Sul. Ela mostra só o que deu certo: indicadores que melhoraram e casos, com gráficos, comparação entre municípios e os dados para conferir e baixar.

Endereço: https://ernandes-sobreira.github.io/pantanal-que-deu-certo/

Autor: Ernandes Sobreira Oliveira Junior (UNEMAT, Cáceres, MT).

## O que tem aqui

| Pasta ou arquivo | O que é |
|---|---|
| `index.html` | A página inteira, em um arquivo só. |
| `dados/` | Séries completas dos 94 municípios lidas pela rotina, inclusive as que não passaram na regra. `tendencias.csv` traz o teste de tendência de cada série e `tendencias_resumo.csv` o balanço por indicador. `indicadores.csv` lista fonte, endereço, regra e limites dos 32 indicadores. `estado.json` diz quando cada fonte foi lida, `log.txt` guarda o relato da última rodada e `mudancas.txt` o que mudou desde a anterior. |
| `fontes/` | Tudo o que a montagem usa: o modelo da página (`template3.html`), os casos (`data.py`), os arquivos de origem de cada indicador e os programas `build_ibge.py`, `build_mapb.py`, `build_sinasc.py`, `build_packs.py` e `gen3.py`. |
| `scripts/` | A rotina de atualização (`atualiza.mjs`), as funções que leem as fontes (`lib.mjs` e `sinasc.mjs`), o teste de tendência (`tendencias.py`) e os testes automáticos (`testes.py`). |
| `METODO.md` | O método completo: regra de melhora, teste de tendência, tipos de caso e limites. |
| `auditoria/` | A auditoria externa de dezembro de 2026: o pedido, a matriz dos 232 itens conferidos e o relatório das correções. |
| `.github/workflows/atualiza.yml` | O agendamento da rotina. |

## Como os dados se atualizam

1. **A cada abertura da página.** Treze indicadores são lidos direto da API do IBGE: IDEB, mortalidade infantil, PIB per capita, pessoal ocupado, salário médio, receitas, creche, rebanho bovino, leite, mel, mandioca e peixe de cultivo.
2. **Uma vez por mês.** No dia 12, a rotina relê o IBGE, o Banco Central (crédito do Pronaf), o MapBiomas (área queimada, ar, água e vegetação secundária) e o SINASC (pré-natal e mães adolescentes, pelo TabNet do DATASUS), grava as séries completas em `dados/`, atualiza o IPCA, refaz as cópias salvas dessas fontes, roda o teste de tendência e os testes automáticos e refaz o `index.html`. Se um teste falha, a rotina para e a página fica como estava. Também dá para rodar na hora, na aba Actions, em Atualiza os dados, botão Run workflow. A rotina também roda sozinha quando um programa dela muda na versão principal.
3. **Cópias salvas.** Saneamento (SNIS), focos de calor e desmatamento (INPE) só mudam com nova leitura. A data de cada leitura está na página, em Dados e fontes, Origem e conferência.
4. **Censo.** Os quatro indicadores do Censo comparam 2010 e 2022 e ficam fixos até o próximo.

## Como conferir

- Na página, o botão **Dados e fontes** mostra cada série, a regra, o endereço da fonte e, para o IBGE, a consulta exata do dado.
- Cada arquivo de origem em `fontes/` tem o código SHA-256 mostrado na página. Se o arquivo mudar, o código muda.
- O histórico deste repositório registra cada mudança nos dados.

## Como refazer a página

```
cd fontes
python3 build_ibge.py . atlas ../dados
python3 -I build_mapb.py . atlas ../dados
python3 -I build_sinasc.py . atlas ../dados
python3 build_packs.py . atlas
python3 -I ../scripts/tendencias.py ..
python3 gen3.py . atlas
python3 -I ../scripts/testes.py ..
cp index.html ../index.html
```

## Melhora descritiva e tendência

Passar na regra da página é melhora descritiva: o último valor ficou melhor que o primeiro, ou a média recente ficou melhor que a anterior. Isso não prova tendência nem efeito de política. Por isso cada série com 8 pontos ou mais passa pelo teste de Mann-Kendall, com correção para autocorrelação e para muitos testes, e ganha a inclinação de Sen. A página marca a série como tendência confirmada, melhora descritiva ou comparação frágil. O arquivo `dados/tendencias.csv` traz todas as séries, e nos indicadores com série completa mostra também as que ficaram estáveis e as que pioraram. O método está em `METODO.md`.

## Limites

- Para as fontes de cópia salva, os arquivos guardam só as séries que passaram na regra de melhora. As séries completas existem aqui para o IBGE, o Pronaf, o MapBiomas e o SINASC.
- `fontes/amb.txt` (focos de calor e desmatamento) veio de arquivos do INPE tratados em outro projeto do autor. Os arquivos brutos não estão neste repositório, e por isso `build_amb.py` fica só como registro do método.
- Em 8 indicadores (SNIS e INPE) o repositório só tem as séries que passaram na regra. Neles não dá para dizer quantos municípios ficaram estáveis ou pioraram.
- A auditoria de dezembro de 2026 deixou 24 itens pendentes. Eles estão em `auditoria/matriz.csv`.
- O mapa não tem relevo.

## Créditos

Dados: IBGE, INEP, Ministério da Saúde (DATASUS), Ministério das Cidades (SNIS), INPE, MapBiomas e Banco Central do Brasil. Rios: © colaboradores do OpenStreetMap, licença ODbL. Divisas e fronteiras: Natural Earth, domínio público. Malha municipal: IBGE, pelo Atlas Pantanal do mesmo autor.
