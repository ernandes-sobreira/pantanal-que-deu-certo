# Pantanal que deu certo

Página com o que melhorou nos 94 municípios da Bacia do Alto Paraguai, em Mato Grosso e Mato Grosso do Sul. Ela mostra só o que deu certo: indicadores que melhoraram e casos, com gráficos, comparação entre municípios e os dados para conferir e baixar.

Endereço: https://ernandes-sobreira.github.io/pantanal-que-deu-certo/

Autor: Ernandes Sobreira Oliveira Junior (UNEMAT, Cáceres, MT).

## O que tem aqui

| Pasta ou arquivo | O que é |
|---|---|
| `index.html` | A página inteira, em um arquivo só. |
| `dados/` | Séries completas dos 94 municípios lidas pela rotina, inclusive as que não passaram na regra. `estado.json` diz quando cada fonte foi lida e `log.txt` guarda o relato da última rodada. |
| `fontes/` | Tudo o que a montagem usa: o modelo da página (`template3.html`), os casos (`data.py`), os arquivos de origem de cada indicador e os programas `build_packs.py` e `gen3.py`. |
| `scripts/` | A rotina de atualização (`atualiza.mjs`) e as funções que leem as fontes (`lib.mjs`). |
| `.github/workflows/atualiza.yml` | O agendamento da rotina. |

## Como os dados se atualizam

1. **A cada abertura da página.** Treze indicadores são lidos direto da API do IBGE: IDEB, mortalidade infantil, PIB per capita, pessoal ocupado, salário médio, receitas, creche, rebanho bovino, leite, mel, mandioca e peixe de cultivo.
2. **Uma vez por mês.** No dia 12, a rotina relê o IBGE e o Banco Central (crédito do Pronaf), grava as séries completas em `dados/`, atualiza o IPCA e refaz o `index.html`. Também dá para rodar na hora, na aba Actions, em Atualiza os dados, botão Run workflow.
3. **Cópias salvas.** Saneamento (SNIS), pré-natal e gravidez na adolescência (SINASC), área queimada, ar, água e vegetação secundária (MapBiomas), focos de calor e desmatamento (INPE) só mudam com nova leitura. A data de cada leitura está na página, em Dados e fontes, Origem e conferência.
4. **Censo.** Os quatro indicadores do Censo comparam 2010 e 2022 e ficam fixos até o próximo.

## Como conferir

- Na página, o botão **Dados e fontes** mostra cada série, a regra, o endereço da fonte e, para o IBGE, a consulta exata do dado.
- Cada arquivo de origem em `fontes/` tem o código SHA-256 mostrado na página. Se o arquivo mudar, o código muda.
- O histórico deste repositório registra cada mudança nos dados.

## Como refazer a página

```
cd fontes
python3 build_packs.py . atlas
python3 gen3.py . atlas
cp index.html ../index.html
```

## Limites

- Para as fontes de cópia salva, os arquivos guardam só as séries que passaram na regra de melhora. As séries completas existem aqui para o IBGE e para o Pronaf.
- `fontes/amb.txt` (focos de calor e desmatamento) veio de arquivos do INPE tratados em outro projeto do autor. Os arquivos brutos não estão neste repositório, e por isso `build_amb.py` fica só como registro do método.
- O mapa não tem relevo.

## Créditos

Dados: IBGE, INEP, Ministério da Saúde (DATASUS), Ministério das Cidades (SNIS), INPE, MapBiomas e Banco Central do Brasil. Rios: © colaboradores do OpenStreetMap, licença ODbL. Divisas e fronteiras: Natural Earth, domínio público. Malha municipal: IBGE, pelo Atlas Pantanal do mesmo autor.
