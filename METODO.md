# Método

Este arquivo descreve como a página decide o que mostrar e como cada número pode ser refeito. Tudo o que está aqui roda com os programas deste repositório.

## 1. O que a página mostra

A página mostra duas coisas. A primeira são indicadores municipais que melhoraram, com série temporal de fonte pública. A segunda são casos: leis, obras, ações e estudos com fonte pública.

A página é uma seleção. Ela não mostra o que piorou. O balanço completo está em `dados/tendencias.csv` e em `dados/tendencias_resumo.csv`.

## 2. Indicadores

São 32 indicadores para os 94 municípios da Bacia do Alto Paraguai. O arquivo `dados/indicadores.csv` traz, para cada um, a fonte e a coleção, o endereço, a unidade, o que mede, a regra, os limites, o arquivo no repositório, a data da leitura, a forma de atualização e o código SHA-256 do arquivo.

### Regra de melhora

A regra é descritiva. Existem três formas.

| Forma | Quando passa | Indicadores |
|---|---|---|
| Último contra primeiro | O último ponto é melhor que o primeiro. Pede 3 pontos ou mais e último ano de 2018 em diante. Em porcentagens pede 1 ponto de diferença. | IDEB, mortalidade infantil, PIB, pessoal ocupado, salário, rebanho, receitas, saneamento do SNIS, leite, mel, mandioca, peixe, pré-natal, mães adolescentes, creche |
| Médias | A média dos últimos n anos é melhor que a dos n anos anteriores, com uma base mínima. | Focos de calor e área queimada (5 anos), desmatamento e Pronaf (3 anos), ar, superfície de água e vegetação secundária (5 anos) |
| Dois censos | O Censo de 2022 fica 1 ponto ou mais acima do de 2010. | Alfabetização, lixo coletado, água da rede, esgoto na rede |

PIB per capita, receitas e Pronaf são corrigidos pelo IPCA médio de cada ano (IBGE, tabela 1737), a preços do último ano da série. O IPCA mede preços ao consumidor e não é o deflator oficial do PIB.

### SINASC

O arquivo `dados/sinasc.csv` guarda três contagens por município e ano: nascidos vivos, nascidos vivos de mães com sete consultas de pré-natal ou mais, e nascidos vivos de mães de 10 a 19 anos. A consulta é por município de residência da mãe e ano do nascimento. As contagens são somadas de três em três anos a partir de 2011, e a página só usa triênios fechados. O formulário do TabNet oferece também o ano em curso, ainda incompleto, e a rotina deixa esse ano de fora. O Ministério da Saúde pode revisar os anos mais recentes, e a revisão aparece em `dados/mudancas.txt` quando muda o número de séries.

A primeira leitura pela rotina, em 26 de dezembro de 2026, refez a cópia anterior sem nenhuma diferença, nas 176 séries que passam na regra.

### Zero e dado ausente

Nas tabelas do IBGE o traço quer dizer zero e entra como zero em leite, mel e mandioca. Reticências e X querem dizer dado não disponível ou sigiloso, e o ano fica fora da série. No peixe de cultivo o valor é a soma de 18 espécies, e o ano só vale zero quando todas trazem traço.

### Tendência

Passar na regra não prova tendência. O programa `scripts/tendencias.py` testa cada série com 8 pontos ou mais.

1. Teste de Mann-Kendall bilateral, com variância corrigida para empates e correção de continuidade (Mann, 1945; Kendall, 1938).
2. Com 10 pontos ou mais, a variância é inflada pela autocorrelação dos postos da série sem tendência (Hamed e Rao, 1998). O fator nunca fica abaixo de 1, para a correção só tirar confiança.
3. Inclinação de Sen, com intervalo de 95% (Sen, 1968).
4. Correção de Benjamini e Hochberg a 5%, com uma família de testes por indicador (Benjamini e Hochberg, 1995). Cada indicador responde a uma pergunta própria, e assim a entrada de uma fonte nova não muda o resultado dos outros.
5. Sensibilidade: a regra é refeita sem o primeiro ano e sem o último ano da série.

Séries com menos de 8 pontos não são testadas. É o caso dos quatro indicadores do Censo, com 2 pontos.

Nos dois indicadores do SINASC a regra compara triênios, e o teste usa a taxa de cada ano, de 2011 ao último ano do último triênio fechado. A coluna `pontos_no_teste` de `dados/tendencias.csv` diz quantos pontos entraram no teste de cada série.

Cada série recebe uma classe.

| Classe | Quando |
|---|---|
| Melhora com evidência estatística | Passa na regra, e o teste confirma tendência no sentido bom depois da correção. |
| Melhora descritiva | Passa na regra, e o teste não confirma ou a série é curta. |
| Comparabilidade comprometida | Passa na regra, mas a medida mudou no meio. Vale para esgoto na rede no Censo e para superfície de água com degrau em 2022. |
| Estabilidade ou evidência insuficiente | Não passa na regra, e o teste não mostra tendência. |
| Deterioração | Não passa na regra, e o teste confirma tendência no sentido ruim. |
| Dados insuficientes | Menos de 3 pontos, ou último ano antes de 2018. |
| Sem série no repositório | O repositório só guarda as séries que passaram, e esta não passou. |

O degrau da superfície de água é detectado assim: o menor valor de 2022 a 2025 fica acima do maior valor de 2016 a 2020.

### Limites do teste

- Tendência não prova causa. Nenhum teste daqui liga uma melhora a uma política.
- As séries que entram na página já passaram numa regra de sinal. Isso favorece um pouco os valores baixos de p.
- Com 8 a 12 pontos o teste tem pouco poder. Uma melhora real pode ficar como descritiva.
- Nos indicadores em que o repositório só tem as séries que passaram, a correção para muitos testes cobre só essas séries.
- O teste usa a série inteira guardada. Nos indicadores de médias, a regra olha só os últimos anos.

## 3. Casos

Cada caso tem texto, ressalva, fontes com endereço, nível de evidência e tipo.

| Tipo | O que é |
|---|---|
| Efeito medido em estudo | Estudo revisado por pares que compara a situação com e sem a ação. |
| Resultado observado | Número de resultado, como população, área ou visitantes, sem comparação controlada. |
| Ação realizada | Lei, título, área protegida criada, comitê, obra de campo feita. Quilômetros de terraço e número de barraginhas são ação, não resultado. |
| Investimento ou obra | Dinheiro aplicado ou obra pública entregue. |
| Obra em andamento | Obra ainda não entregue. |

Meta não é resultado. Quando a fonte traz uma meta, o texto diz que é meta.

## 4. Atualização e testes

A rotina mensal (`.github/workflows/atualiza.yml`) faz, nesta ordem:

1. `scripts/atualiza.mjs` lê o IBGE, o Banco Central, o MapBiomas e o SINASC e grava as séries completas em `dados/`. O leitor do SINASC está em `scripts/sinasc.mjs`.
2. `fontes/build_ibge.py`, `fontes/build_mapb.py` e `fontes/build_sinasc.py` refazem as cópias salvas do IBGE, do MapBiomas e do SINASC a partir de `dados/`. Assim a página mostra o mesmo com ou sem a leitura ao vivo.
3. `fontes/build_packs.py` monta os pacotes das demais fontes.
4. `scripts/tendencias.py` roda o teste de tendência.
5. `fontes/gen3.py` monta a página.
6. `scripts/testes.py` confere tudo. Se falha, a rotina para e a página fica como estava.

O que os testes conferem:

- Cabeçalho, município, ano e faixa possível de cada valor em `dados/`, e linhas duplicadas.
- Número mínimo de municípios por indicador.
- No SINASC, contagens inteiras e nenhuma parte maior que o total de nascidos vivos.
- Porcentagens entre 0 e 100 e anos em ordem nas cópias salvas.
- A regra refeita em `tendencias.py` dá a mesma contagem, indicador por indicador, que os pacotes que a página carrega.
- A tabela de tendências tem 3.008 linhas, classes conhecidas e p entre 0 e 1.
- Cada caso tem identificador único, tipo, texto, ressalva e fonte com endereço.
- A página montada não tem marcador vazio.
- As cópias salvas à mão não mudam sem registro (`dados/arquivos_fixos.json`).
- Mudanças desde a rotina anterior vão para `dados/mudancas.txt`. Se uma fonte perde mais de 10 séries, a rotina para.

Algumas ressalvas dos cartões citam contagens, como quantos municípios têm degrau na água. Quando a contagem de um indicador muda, o aviso sai em `dados/mudancas.txt` e a frase precisa ser revista.

Mudança de método numa fonte não é detectada por teste automático. O sinal disponível é a mudança no número de séries ou de anos.

## 5. Referências

- Benjamini, Y.; Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal Statistical Society: Series B, 57(1), 289-300.
- Hamed, K. H.; Rao, A. R. (1998). A modified Mann-Kendall trend test for autocorrelated data. Journal of Hydrology, 204(1-4), 182-196.
- Kendall, M. G. (1938). A new measure of rank correlation. Biometrika, 30(1-2), 81-93.
- Mann, H. B. (1945). Nonparametric tests against trend. Econometrica, 13(3), 245-259.
- Sen, P. K. (1968). Estimates of the regression coefficient based on Kendall's tau. Journal of the American Statistical Association, 63(324), 1379-1389.
