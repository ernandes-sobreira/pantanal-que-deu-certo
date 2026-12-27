# Relatório das correções

Rodada de 25 e 26 de dezembro de 2026. A auditoria externa foi feita pelo ChatGPT com o pedido em `PROMPT-AUDITORIA.md`. Ela conferiu 232 itens: 136 fontes de casos e 96 séries de indicadores. Este relatório diz o que foi refeito depois dela. O detalhe de cada item está em `matriz.csv`.

## Resumo

| Situação | Itens |
|---|---|
| Corrigido | 67 |
| Validado | 140 |
| Pendente | 24 |
| Retirado | 1 |
| Total | 232 |

Corrigido quer dizer que o texto ou a fonte do caso mudou. Validado quer dizer que a fonte foi reaberta e confere, ou que o ChatGPT conferiu contra a fonte oficial. Pendente quer dizer que ninguém conseguiu abrir a fonte por leitor automático, ou que a série ainda não foi refeita no portal de origem.

## O que mudou nos casos

Eram 68 casos e ficaram 67. O texto mudou em 29.

| Caso | Mudança |
|---|---|
| Lei Complementar 841 de MT | Retirado. A fonte não permite dizer que a lei ampliou a proteção. |
| Carbono neutro em Bonito | O certificado registra 1.000 toneladas compensadas de 9.486 inventariadas. Saiu dezembro de 2022. |
| Pacto das Cabeceiras | Os 747 km de rios e as 40 biofossas eram meta, não resultado. |
| Estação Ecológica de Taiamã | Números trocados pelos do decreto: mais 56.959 hectares, total de 68.502. |
| Serra do Amolar | O período é de janeiro a 19 de junho de 2026, não o semestre inteiro. |
| Bocaiuva e CerraPan | Saiu a frase dos picolés, que não está no catálogo. |
| Orla de Cáceres | Saíram os 860 metros, que não estão na fonte. |
| Plano Diretor de Cáceres | Saiu a frase dos planos de 1995 e de 2010, que não está na lei. |
| Banho de São João | Saiu por unanimidade. |
| Ponte da Rota Bioceânica | Saiu o vão central de 350 metros. |
| Viola de cocho | Entrou o nome oficial de março de 2025. |
| Coopertan | Entraram os números da pesquisa de 2022 e a vigência do contrato. |
| Comitê do Miranda | A ata é de outubro de 2025, não de 2026. |
| Área queimada | O número de 2026 é parcial, do boletim de setembro. |
| Lei do Pantanal de MS | Entrou o nome jurídico do fundo. O percentual com licença é do estado inteiro. |
| Estatuto do Pantanal | Saiu a frase da primeira lei federal. Entrou a decisão do Supremo de 2024. |
| Demais | Ajustes de data, atribuição e ressalva. Ver `matriz.csv`. |

O selo Resultado medido deu lugar ao tipo do caso. Antes, 16 casos tinham o selo. Agora 1 é efeito medido em estudo, 10 são resultado observado, 49 são ação realizada, 5 são investimento ou obra e 2 são obra em andamento.

## Onde a auditoria errou

Três correções pedidas não foram feitas, porque a fonte diz o contrário.

1. Brigadas Kadiwéu. A auditoria pediu trocar com e sem brigadas por com e sem queima prescrita. O resumo do artigo de Oliveira e colaboradores (Journal of Applied Ecology, 2022) diz que compara períodos com e sem atuação das brigadas.
2. Arara-azul. A auditoria disse que a fonte não delimita 1990 a 2018. A reportagem do Bem Paraná traz o período e os dois números. O ChatGPT não abriu esse endereço.
3. Barraginhas. A auditoria pediu não afirmar 128. O número está na Nota Técnica Incra e Unemat 03/2024. O ChatGPT não abriu esse arquivo.

A divergência do rebanho bovino, 54 contra 55, não era erro de conta. A página aberta sem acesso ao IBGE usava a cópia salva, que ia até 2024. Com o dado de 2025, Rio Negro, MS, deixa de passar. A rotina agora refaz a cópia salva a cada rodada, e as duas leituras dão 54.

## Dados e rotina

- A cópia salva das séries do IBGE passou a ser gerada de `dados/` (`fontes/build_ibge.py`). A página mostra o mesmo com ou sem a leitura ao vivo.
- O MapBiomas entrou na rotina mensal, com a série completa dos 94 municípios para área queimada, ar, superfície de água e vegetação secundária (`dados/mapbiomas.csv`). A releitura confirmou as séries da página: área queimada e vegetação secundária são iguais valor por valor, e água e MP2,5 diferem em até 2%, porque a API devolve valores um pouco diferentes de uma consulta para outra. Com a releitura, um município a mais passou no ar e um na vegetação secundária.
- O SINASC entrou na rotina mensal. A rotina lê no TabNet do DATASUS os nascidos vivos de cada ano, de 2011 em diante, nos 94 municípios (`dados/sinasc.csv`). A cópia refeita com essa leitura saiu igual à anterior, sem nenhuma diferença nas 176 séries de pré-natal e de mães adolescentes. O ano em curso fica de fora, porque ainda está incompleto.
- As contagens citadas nas ressalvas do MapBiomas passaram a ser calculadas pela página.
- Entraram os testes automáticos (`scripts/testes.py`). Se um falha, a rotina para.
- Entrou `dados/indicadores.csv`, com fonte, endereço, regra e limites de cada indicador.
- Entraram dois avisos nos indicadores: rede de esgoto não garante tratamento, e superfície de água não mede água disponível.

## Tendência

A regra da página continua a mesma. Entrou um teste de tendência por série, descrito em `METODO.md`.

| Grupo | Séries |
|---|---|
| Melhoras mostradas | 1.826 |
| Tendência confirmada (Mann-Kendall, com correção para muitos testes por indicador) | 799 |
| Testadas, sem confirmação | 627 |
| Série curta, sem teste | 305 |
| Comparação frágil | 95 |

No SINASC a regra compara triênios, e o teste usa a taxa de cada ano. O teste confirmou tendência em 53 das 87 melhoras de pré-natal e em 73 das 89 de mães adolescentes.

Nos 24 indicadores com série completa dos 94 municípios, o teste também mostra o outro lado: 544 séries estáveis ou sem evidência e 137 com piora confirmada. A piora se concentra em leite (58), vegetação secundária (26), rebanho (18), peixe (9), mel (9) e mandioca (7).

Sensibilidade: 77 melhoras não passariam sem o primeiro ano da série, e 124 não passariam sem o último. Nos focos de calor são 36 das 55.

## Antes e depois

| Item | Antes | Depois |
|---|---|---|
| Casos | 68 | 67 |
| Casos com resultado medido | 16 | 11, como efeito em estudo ou resultado observado |
| Melhoras na cópia salva | 1.825 | 1.826, igual à leitura ao vivo |
| Melhoras com tendência confirmada | sem teste | 799 |
| Indicadores com série completa no repositório | 18 | 24 |
| Indicadores atualizados pela rotina | 14 | 20 |
| Testes automáticos | nenhum | 8 grupos |
| Fontes de casos com endereço | 130 | 134 |

## O que ficou pendente

1. Seis séries do INPE sem conferência no portal de origem. Para SNIS e INPE falta também gravar a série completa dos 94 municípios, e não só as que passaram.
2. Dezoito fontes de casos que nenhum leitor automático abriu. A lista está em `matriz.csv`, com o motivo.
3. Focos de calor não têm data de leitura registrada. A série veio de outro projeto do autor.
4. Parque Estadual Dom Osório Stoffel ainda usa a Wikipedia. Duas unidades federais, Serra das Araras e Serra da Bodoquena, usam só o serviço de mapas do ICMBio.
5. Faltam registros posteriores para a orla de Porto Murtinho, para a ponte da Rota Bioceânica e para o contrato da Coopertan depois de outubro de 2026.
6. Mudança de método numa fonte não tem teste automático. O sinal é a mudança no número de séries.
