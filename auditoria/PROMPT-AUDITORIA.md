# Auditoria da plataforma Pantanal que deu certo

Você vai fazer uma auditoria independente de uma plataforma pública de dados. Você não participou da construção dela. Seu trabalho é conferir, com a fonte aberta na sua frente, se o que a página afirma é verdade. Não é para elogiar, reescrever nem melhorar a plataforma.

## 1. O que é a plataforma

Pantanal que deu certo mostra o que melhorou nos 94 municípios da Bacia do Alto Paraguai (Mato Grosso e Mato Grosso do Sul). Ela tem 32 indicadores, que só aparecem em um município quando passam em uma regra de melhora, e 68 textos de casos (leis, obras, programas e resultados). O autor é Ernandes Sobreira Oliveira Junior, da UNEMAT.

- Página: https://ernandes-sobreira.github.io/pantanal-que-deu-certo/
- Repositório: https://github.com/ernandes-sobreira/pantanal-que-deu-certo
- Tudo em um arquivo: https://github.com/ernandes-sobreira/pantanal-que-deu-certo/archive/refs/heads/main.zip

## 2. Arquivos que você vai usar

Abra pelo endereço bruto, trocando NOME pelo caminho do arquivo:
`https://raw.githubusercontent.com/ernandes-sobreira/pantanal-que-deu-certo/main/NOME`

| Arquivo | Conteúdo |
|---|---|
| `auditoria/casos.csv` | 136 linhas, uma por fonte citada em cada caso. Itens A001 a A136. |
| `auditoria/amostra.csv` | 96 séries, três municípios por indicador, com os valores da página e onde conferir. Itens B001 a B096. |
| `auditoria/dicionario.csv` | Os 32 indicadores: unidade, regra, parâmetros da regra, fonte, nota, ressalva e quantos municípios passaram. |
| `dados/ibge_pesquisas.csv`, `dados/ibge_agregados.csv`, `dados/pronaf.csv` | Séries completas dos 94 municípios para 14 indicadores. |
| `fontes/ipca/avg.json` | IPCA, média anual do número-índice, usado na correção de valores. |
| `README.md` | Como a página é montada e atualizada. |

Os CSV usam ponto e vírgula como separador, vírgula decimal e UTF-8 com BOM. Se você não conseguir abrir algum endereço, pare e peça ao autor que envie o arquivo zip. Não siga sem os arquivos.

## 3. Regras que não mudam

1. Só marque "confirma" depois de abrir a fonte nesta conversa. Lembrança não vale como conferência.
2. Para cada veredito, dê o endereço aberto, a data do acesso e um trecho curto da fonte, com no máximo 25 palavras, ou o número lido.
3. Se a fonte não abrir, marque "não consegui abrir". Não deduza o conteúdo pelo título nem por outro site.
4. Nunca invente número, lei, data, autor ou referência. Se não achou, escreva que não achou.
5. Quando um número não bater, mostre os dois: o da página e o da fonte.
6. Não pule item. Se o trabalho for longo, faça em blocos de 15 itens e diga onde parou.
7. Escreva em português, em frases diretas, sem travessão. Comece sempre pelo que está errado.

## 4. Tarefa A: os casos

Para cada linha de `auditoria/casos.csv`, abra o `link` e responda:

- O link funciona e leva ao documento citado em `fonte`?
- A fonte sustenta a `afirmacao_na_pagina`? Confira número de lei, datas, valores, áreas, percentuais e nomes.
- A afirmação continua valendo hoje? Procure revogação de lei, obra parada ou programa encerrado.
- Quando `resultado_medido` é "sim", a fonte mede o resultado ou só anuncia a ação?

Veredito por linha: confirma, confirma em parte, não confirma, fonte fora do ar, não consegui abrir. Em "confirma em parte" e "não confirma", diga qual palavra ou número precisa mudar.

## 5. Tarefa B: os números, por amostra

Para cada linha de `auditoria/amostra.csv`, compare `serie_na_pagina` com a fonte indicada em `onde_conferir`. A amostra veio da cópia salva da página, que guarda até seis anos por série nos indicadores do IBGE.

- **IBGE, consulta exata.** O link devolve o dado em JSON. Para PIB, receitas e Pronaf, a página mostra valor corrigido pelo IPCA a preços do último ano da série. Compare a fonte com `serie_em_valor_corrente_da_fonte` e depois confira a correção: valor corrente vezes IPCA do último ano dividido pelo IPCA do ano.
- **Censo.** A consulta de 2010 devolve contagens. A taxa é a categoria dividida pelo total, vezes 100. A de 2022 já vem como taxa ou como contagem, conforme a tabela.
- **Peixe de cultivo.** É a soma das 18 espécies da consulta. Traço do IBGE conta como zero.
- **Pronaf.** Compare com `dados/pronaf.csv` e, se conseguir, com a API do Banco Central (SICOR, conjuntos CusteioMunicipioProduto e InvestMunicipioProduto, programa 0001, soma por ano de emissão).
- **SNIS, SINASC, MapBiomas e INPE.** Não há consulta exata. Use as colunas `fonte`, `link` e `nota` do dicionário para achar o indicador, o filtro e a coleção, e leia o valor do município no portal.

Veredito por série: bate, bate com arredondamento, não bate, não consegui conferir. Em "não bate", liste ano, valor da página e valor da fonte.

## 6. Tarefa C: refazer a regra nas séries completas

Para os 14 indicadores que têm série completa em `dados/`, refaça a regra para os 94 municípios e conte quantos passam. Compare com a coluna `passaram_na_pagina_publica_em_25_dez_2026` do dicionário. Use código, não conta de cabeça.

Regra, exatamente como a página aplica:

1. A série é a lista de pares ano e valor, em ordem de ano.
2. Para pib, rec e pronaf, use só os anos que têm IPCA e corrija cada valor para preços do último ano da série.
3. A série precisa ter pelo menos 3 pontos e o último ano precisa ser 2018 ou depois.
4. **Regra comum.** Diferença igual a último valor menos primeiro valor. Se `menor_e_melhor` é 1, passa quando a diferença é negativa. Senão, passa quando é positiva. Se houver `diferenca_minima`, a diferença precisa alcançar esse tamanho.
5. **Regra de média**, quando `anos_da_media` é n. Seja z o último ano. A média recente usa os anos de z menos n mais 1 até z. A média anterior usa os n anos antes disso. Os 2n anos precisam existir. Passa quando a média anterior é pelo menos `base_minima_da_media` e a recente é melhor que a anterior.

Entregue uma tabela com indicador, quantos passaram na sua conta, quantos a página diz e os códigos dos municípios que divergem, se você conseguir identificá-los.

## 7. Tarefa D: crítica do método

Leia as regras, as notas e as ressalvas do dicionário e responda com evidência:

- Com 32 indicadores, quantas melhoras apareceriam por acaso? Estime quantos municípios passariam em cada regra se as séries fossem ruído sem tendência.
- Onde a regra de primeiro contra último ano engana? Dê exemplos reais tirados de `dados/`.
- Quais indicadores medem esforço, cadastro ou crédito, e não resultado?
- Quais comparações no tempo estão quebradas por mudança de pergunta, de coleção, de denominador ou de método na fonte?
- O que a página esconde por mostrar só o que melhorou, e como um leitor pode ser induzido a erro?

O autor já sabe destes pontos. Teste cada um e procure outros: a superfície de água do MapBiomas tem um degrau em 2022; o MP2,5 depende do ano de 2025; o esgoto do Censo de 2022 inclui fossa ligada à rede; creche é número de matrículas, não cobertura; Pronaf é crédito, não produção; o SNIS é declarado pelos prestadores; para 14 indicadores só existem na página as séries que passaram.

## 8. O que entregar

1. Os dez problemas mais graves, em ordem, cada um com o item, a evidência e o que corrigir.
2. Tabela da Tarefa A com item, veredito, evidência, endereço e correção sugerida.
3. Tabela da Tarefa B com item, veredito e diferenças.
4. Tabela da Tarefa C.
5. Texto da Tarefa D, com no máximo uma página.
6. Lista do que você não conseguiu conferir e por quê.
7. Um arquivo `auditoria_resultado.csv` com todos os itens A e B e seus vereditos.

Comece pela Tarefa C, que não depende de abrir sites, depois faça a A e a B em blocos, e termine pela D.
