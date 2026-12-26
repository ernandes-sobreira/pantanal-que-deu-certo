C = {"Barão de Melgaço": (-16.82, -56.032), "Cáceres": (-16.538, -57.838), "Poconé": (-16.784, -56.948),
     "Reserva do Cabaçal": (-14.929, -58.459), "Bonito": (-21.007, -56.46), "Corumbá": (-18.733, -56.728),
     "Miranda": (-20.12, -56.598), "Porto Murtinho": (-21.237, -57.368)}

def case(id, t, m, uf, reg, cats, ev, res, warn, src, dx=0, s=None):
    lat, lon = C.get(m, (0, 0))
    return dict(s=s, id=id, t=t, mun=f"{m}, {uf}", reg=reg, cats=cats, ev=ev, res=res, warn=warn, src=src, lat=lat, lon=lon, dx=dx)

CASES = [
case("kadiweu", "Brigadas indígenas Kadiwéu e manejo integrado do fogo", "Porto Murtinho", "MS", "Planície sul", ["amb", "soc"], 3,
 "Queda média de 53% na área queimada na Terra Indígena Kadiwéu com o manejo do fogo feito pelas brigadas indígenas. O estudo compara 18 anos de registros, com e sem atuação das brigadas.",
 "O estudo compara períodos, antes e depois das brigadas, que atuam desde 2009. A terra indígena fica no norte do município e o ponto está no centroide municipal.",
 [["Oliveira et al. 2022, Journal of Applied Ecology 59: 1279-1290, resumo", "https://britishecologicalsociety.org/applied-ecology-resources/document/20220276473"],
  ["eCycle, reportagem sobre o Projeto Noleedi", "https://www.ecycle.com.br/projeto-noleedi-abre-caminho-para-uma-nova-maneira-de-lidar-com-o-fogo-no-pantanal/"],
  ["Correio Braziliense, set. 2024", "https://www.correiobraziliense.com.br/brasil/2024/09/6933511-manejo-integrado-do-fogo-uma-estrategia-de-combate-aos-incendios.html"]]),
case("arara", "Recuperação da arara-azul com ninhos artificiais", "Miranda", "MS", "Planície sul", ["amb"], 3,
 "População de arara-azul no Pantanal passou de 2.500 para 6.000 indivíduos entre 1990 e 2018, com ninhos artificiais e monitoramento do Instituto Arara Azul, sediado no Refúgio Ecológico Caiman.",
 "A mesma fonte dos números informa que a população voltou a cair a partir de 2019. Depois dos incêndios, o Instituto relata menos casais reprodutivos e pior sucesso reprodutivo.",
 [["Pesquisa FAPESP, estudo sobre araras-azuis", "https://revistapesquisa.fapesp.br/estudo-confirma-existencia-de-araras-azuis-anas/"],
  ["Bem Paraná, números de 1990 a 2018", "https://www.bemparana.com.br/ciencia-meio-ambiente/cientistas-brasileiros-descobrem-araras-azuis-anas/"],
  ["Campo Grande News, efeito dos incêndios", "https://www.campograndenews.com.br/meio-ambiente/big-day-reune-registros-da-arara-azul-especie-ameacada-de-extincao"]]),
case("caiman", "Onças-pintadas monitoradas na Caiman", "Miranda", "MS", "Planície sul", ["amb", "eco"], 3,
 "Estudo no Journal of Mammalogy acompanhou a reprodução de 180 onças-pintadas em vida livre na fazenda Caiman, de 53 mil hectares, que também recebe turistas. As fêmeas criam os filhotes até a independência.",
 "O estudo descreve reprodução. Ele não compara com área sem turismo.",
 [["Pesquisa FAPESP, maio de 2023", "https://revistapesquisa.fapesp.br/quantos-filhotes-tem-uma-onca/"]], dx=0.14),
case("turismo", "Turismo de onça rende mais que a perda de gado", "Poconé", "MT", "Planície norte", ["eco", "amb"], 3,
 "Receita bruta anual de US$ 6.827.392 com turismo de observação de onça, contra perda hipotética de US$ 121.500 em gado na mesma área, na região do Parque Estadual Encontro das Águas.",
 "É valoração econômica. O estudo não mede tamanho da população de onças.",
 [["Tortato et al. 2017, Global Ecology and Conservation 11: 106-114", "https://doi.org/10.1016/j.gecco.2017.05.003"]]),
case("parna", "Ampliação do Parque Nacional do Pantanal Mato-grossense", "Poconé", "MT", "Planície norte", ["gov", "amb"], 2,
 "Parque ampliado de 135.922 para 183.182 hectares em março de 2026, com acréscimo de 47.260 hectares.",
 "Há projeto no Senado para sustar o decreto. Área protegida no papel ainda não é resultado ecológico.",
 [["Agência Gov, 22 mar. 2026", "https://agenciagov.ebc.com.br/noticias/202603/na-cop15-lula-e-marina-alertam-para-os-riscos-a-vida"],
  ["Senado, PDL 186/2026", "https://www25.senado.leg.br/web/atividade/materias/-/materia/173557"]], dx=0.14),
case("taiama", "Ampliação da Estação Ecológica de Taiamã", "Cáceres", "MT", "Planície norte", ["gov", "amb"], 2,
 "O Decreto 12.887, de 23 de março de 2026, ampliou a estação em 56.959 hectares. A área total passou a ser de cerca de 68.502 hectares, em Cáceres e Poconé.",
 "Há projeto no Senado para sustar o decreto. Área protegida no papel ainda não é resultado ecológico.",
 [["Decreto 12.887/2026, texto oficial", "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12887.htm"],
  ["Decreto 12.887/2026, cópia da Câmara dos Deputados", "https://www2.camara.leg.br/legin/fed/decret/2026/decreto-12887-23-marco-2026-798843-publicacaooriginal-178571-pe.html"],
  ["MPF Cáceres, nota técnica de ago. 2026", "https://www.mpf.mp.br/atuacao/ccr4/coordenacao/notas-tecnicas/prm-cac-mt-00003681-2026.pdf"]]),
case("barraginhas", "Barraginhas no assentamento Rancho da Saudade", "Cáceres", "MT", "Planície norte", ["soc", "amb"], 2,
 "A Nota Técnica Incra e Unemat 03/2024 registra o Plantando Água, com 128 barraginhas para 42 famílias do assentamento, em 2011 e 2023. A tecnologia social também está descrita em livro da Editora Unemat.",
 "Reportagem de 2023 cita 68 barraginhas e 23 quebra-molas na primeira etapa e previa duas barraginhas por lote, para 20 famílias, na segunda. Essa soma não chega às 128 da nota técnica. Os indicadores de resultado precisam ser transcritos do livro.",
 [["Silva, Muniz e Oliveira Junior 2021, Editora Unemat", "https://cms.unemat.br/storage/arquivos/editora/gr45Y9eKUzX7iowVZQxwY1LypW7rU2c9SRcUtr4R.pdf"],
  ["Nota Técnica Incra e Unemat 03/2024", "https://cms.unemat.br/download/documentos/bloco-documento-arquivo/DzqlJkWQ5bgBD8inj0qrjV2Sb9w1t2dgjC1GrZbE/Nota-Tecnica-Incra-Unemat-03-2024-Implementacao-de-Tecnologias-Sociais-e-Educacao-Ambiental-em-Comunidades-do-Alto-Pantanal-Mato-Grossense.pdf"],
  ["Agência Gov, jul. 2023", "https://agenciagov.ebc.com.br/noticias/202307/projeto-de-gestao-de-aguas-recebe-recursos-para-segunda-etapa-em-mato-grosso"]], dx=0.14),
case("sesc", "RPPN Sesc Pantanal", "Barão de Melgaço", "MT", "Planície norte", ["amb", "gov"], 3,
 "Reserva privada de 106.644 hectares em antigas fazendas de gado. Estudo em área ripária da reserva descreve vegetação estruturalmente estável e funcionalmente preservada.",
 "A reserva foi atingida pelo fogo de 2020. O estudo descreve o estado da vegetação, não uma comparação antes e depois.",
 [["Brazilian Journal of Biology, SciELO", "https://scielo.br/j/bjb/a/9GgBFQxXVptPjQ8Sc3xLFmq/?ilang=es"],
  ["O Eco, pesquisa na RPPN", "https://oeco.org.br/wp-content/uploads/wp-post-to-pdf-enhanced-cache/1/16388-oeco-16178.pdf"]]),
case("cabacal", "Recuperação de nascentes em Reserva do Cabaçal", "Reserva do Cabaçal", "MT", "Cabeceiras", ["soc", "amb"], 1,
 "Relato de mais de 30 anos de recuperação de nascentes e transição agroecológica por José Aparecido Macedo, com autores da Unemat. O município foi o ponto de partida do Pacto das Cabeceiras do Pantanal.",
 "É relato de experiência. Não há série de vazão ou de qualidade da água nas fontes consultadas.",
 [["Macedo et al., Cadernos de Agroecologia", "https://cadernos.aba-agroecologia.org.br/cadernos/article/download/9608/7166/34730"],
  ["WWF-Brasil, origem do Pacto das Cabeceiras", "https://wwfbr.awsassets.panda.org/downloads/pantanal___ativistas_lutam_para_preservar_as_planicies_alagadas_intactas_do_brasi.pdf"]]),
case("bonito", "Conservação de solo nas bacias do Formoso e do Prata", "Bonito", "MS", "Cabeceiras", ["amb", "gov", "eco"], 1,
 "O Decreto 15.197, de março de 2019, passou a exigir projeto técnico de manejo e conservação de solo e água antes de novas atividades agrícolas na região de Bonito e Jardim. A câmara técnica criada no mesmo mês, depois do turvamento dos rios Formoso e da Prata em 2018, analisou 256 projetos até 2022. Em janeiro de 2020 o secretário de Meio Ambiente de Bonito relatou que o rio levou cerca de três dias para limpar depois de uma chuva.",
 "Os três dias são relato de um gestor, sem série de turbidez. Vale conferir com as dissertações da UFMS.",
 [["Semadesc MS, resultados da Câmara Técnica", "https://www.semadesc.ms.gov.br/?p=104945"],
  ["Imasul, histórico da Câmara Técnica", "https://www.imasul.ms.gov.br/?p=99674"]]),
case("amolar", "Brigada Alto Pantanal na Serra do Amolar", "Corumbá", "MS", "Planície sul", ["amb", "soc"], 1,
 "De janeiro a 19 de junho de 2026 a brigada não precisou combater incêndio ativo na Serra do Amolar. No período fez 15 operações de prevenção e mais de 33 km de aceiros com a comunidade.",
 "É balanço da própria instituição, divulgado em 19 de junho. Não ter combate não quer dizer que não houve fogo. A serra fica no norte do município.",
 [["Campo Grande News, 19 jun. 2026", "https://www.campograndenews.com.br/meio-ambiente/com-ajuda-da-comunidade-brigada-previne-incendios-na-serra-do-amolar"]]),
case("bocaiuva", "Mulheres extrativistas da bocaiuva e rede CerraPan", "Corumbá", "MS", "Planície sul", ["soc", "eco"], 1,
 "A rede CerraPan reúne 8 grupos e cerca de 100 mulheres produtoras do Cerrado e do Pantanal. O catálogo da rede apresenta a comunidade tradicional Antônio Maria Coelho, fundada em 1890, e os doces e molhos feitos com a polpa da bocaiuva.",
 "As fontes consultadas não trazem valor de renda gerada.",
 [["Ecoa, Catálogo CerraPan 2021", "https://ecoa.org.br/wp-content/uploads/2022/04/Catalogo-Rev-Ecoa-Cerrapan-2021-vpaginas.pdf"]], dx=0.14),
]

def gen(id, t, m, reg, cats, ev, res, warn, src):
    return dict(id=id, t=t, mun=m, reg=reg, cats=cats, ev=ev, res=res, warn=warn, src=src)

GENERAL = [
gen("desmat", "Desmatamento caiu quase pela metade em 2025", "Bioma Pantanal", "Bioma inteiro", ["amb"], 2,
 "O Pantanal perdeu 12.260 hectares de vegetação nativa em 2025, queda de 48,4% em relação a 2024. Foi a maior redução proporcional entre os biomas brasileiros, segundo o MapBiomas.",
 "O relatório não atribui a queda a uma ação específica.",
 [["O Povo e Agência Brasil, RAD 2025", "https://www.opovo.com.br/noticias/brasil/2026/05/27/desmatamento-no-brasil-registra-queda-de-206-em-2025.html"]]),
gen("fogo", "Área queimada no menor nível da série", "Bioma Pantanal", "Bioma inteiro", ["amb"], 2,
 "Em 2025 o Pantanal teve 121 mil hectares queimados, a menor área em 41 anos de monitoramento do MapBiomas. Em setembro de 2026 o Boletim do Fogo do Ministério do Meio Ambiente apontava área queimada 77,6% abaixo da média de 2012 a 2025.",
 "Chuva e prevenção atuam juntas, e nenhuma fonte consultada separa os dois efeitos. O número de 2026 é parcial, de setembro.",
 [["Campo Grande News, jul. 2026", "https://www.campograndenews.com.br/meio-ambiente/pantanal-tem-menor-area-queimada-em-41-anos"],
  ["Correio do Estado, boletim de set. 2026", "https://correiodoestado.com.br/cidades/produtores-atribuem-queda-de-77-nos-incendios-do-pantanal-a-prevencao/473288/"]]),
gen("ucs", "Mais área em unidades de conservação federais", "Bioma Pantanal", "Bioma inteiro", ["gov"], 2,
 "A área do bioma protegida por unidades de conservação federais passou de 4,5% para 5,2% com as ampliações de março de 2026.",
 "Os decretos enfrentam pedido de sustação no Senado.",
 [["Midiamax, mar. 2026", "https://midiamax.com.br/cotidiano/2026/lula-assina-medidas-ecologicas-pantanal-durante-cop15/"]]),
gen("psa", "Pagamento por serviços ambientais no Pantanal de MS", "Pantanal sul-mato-grossense", "Planície sul", ["eco", "gov"], 2,
 "A primeira etapa do PSA pagou R$ 2.961.274,95 pela proteção de 112.098,79 hectares de vegetação nativa excedente. A segunda chamada selecionou 17 propriedades, com 32.423 hectares.",
 "O programa paga por vegetação que já estava em pé. A adicionalidade ainda não foi demonstrada.",
 [["Campo Grande News, primeira etapa", "https://www.campograndenews.com.br/meio-ambiente/inscricoes-em-programa-de-pagamento-por-conservacao-do-pantanal-terminam-amanha"],
  ["A Crítica, segunda chamada", "https://acritica.net/agro/programa-seleciona-propriedades-pagamento-pantanal/"]]),
gen("carne", "Pecuária com certificação orgânica e sustentável", "Pantanal sul-mato-grossense", "Planície sul", ["eco"], 2,
 "A área certificada passou de 713.612 para 1.103.712 hectares entre 2021 e 2022. O programa estadual repassou R$ 63,1 milhões a produtores até junho de 2025.",
 "Os números medem adoção e incentivo. Não medem desfecho ambiental nas fazendas.",
 [["Forbes Agro, fev. 2023", "https://forbes.com.br/forbesagro/2023/02/entre-organicos-e-sustentaveis-pantaneiros-abatem-80-mil-bovinos/"],
  ["Forbes Agro, jun. 2025", "https://forbes.com.br/forbesagro/2025/06/voce-pagaria-mais-por-uma-carne-com-selo-do-pantanal-so-147-fazendas-no-pais-tem-esse-diferencial/"]]),
gen("oncasfogo", "Onças-pintadas aumentaram em área protegida após o fogo de 2020", "Pantanal de Mato Grosso", "Planície norte", ["amb"], 3,
 "Pesquisa de cientistas do Brasil e dos Estados Unidos identificou aumento de onças-pintadas em área alagada e protegida de 14.851 hectares depois do incêndio de 2020.",
 "A reportagem consultada não informa a localização exata, por isso o caso não tem ponto no mapa.",
 [["Campo Grande News, jul. 2025", "https://www.campograndenews.com.br/meio-ambiente/pesquisa-mostra-forca-de-recuperacao-e-aumento-das-oncas-apos-incendios-e-seca"]]),
gen("ariranha", "Ariranha voltou depois do fim da caça de peles", "Bioma Pantanal", "Bioma inteiro", ["amb"], 2,
 "A espécie quase foi extinta no Pantanal pela caça para o comércio de peles e depois se recuperou. Segundo a Embrapa, o bioma abriga uma das populações mais importantes da espécie.",
 "A Embrapa atribui a recuperação ao período de cheias de 1974 a meados dos anos 1990. Não foi resultado de um programa.",
 [["Embrapa Pantanal, folder Ariranha", "https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1064178/1/FOL185.pdf"]]),
gen("sunsas", "Reserva municipal da Serra de Sunsás", "San Matías, Bolívia", "Bolívia", ["gov"], 2,
 "O município de San Matías designou a Serra de Sunsás como reserva de vida selvagem, com mais de 86.509 hectares, ligada a outras áreas protegidas da região.",
 "É ato de proteção recente. Ainda não há resultado ecológico medido.",
 [["Pew, abr. 2026", "https://www.pew.org/pt/research-and-analysis/articles/2026/04/09/bolivia-protects-key-corridor-linking-dry-forests-and-wetlands"]]),
]

for g in GENERAL:
    if g["id"] == "desmat":
        g["cats"] = ["amb", "gov"]

CASES += [
case("orla", "Requalificação da Orla da Baía de Cáceres", "Cáceres", "MT", "Planície norte", ["gov", "eco", "soc"], 2,
 "Investimento público de cerca de R$ 10 milhões do Governo de Mato Grosso na orla do rio Paraguai, na baía de Cáceres. As obras começaram em 28 de julho de 2025.",
 "A obra ainda não foi entregue. Em dezembro de 2026 parte da contenção cedeu depois das chuvas e o Ministério Público abriu apuração.",
 [["Prefeitura de Cáceres, início das obras", "https://www.caceres.mt.gov.br/Noticias/Obras-da-nova-orla-de-caceres-comecaram-hoje-28-e-vao-transformar-a-cidade-em-referencia-turistica-10472/"],
  ["Cenário MT, dez. 2026", "https://cenariomt.com.br/mato-grosso/desabamento-apos-chuvas-atinge-obra-de-r-10-milhoes-na-orla-de-caceres/"]], s="Orla de Cáceres"),
case("pdcaceres", "Plano Diretor Participativo de Cáceres", "Cáceres", "MT", "Planície norte", ["gov"], 2,
 "A Lei 3.301, de 8 de agosto de 2024, instituiu o Plano Diretor Participativo de Desenvolvimento Sustentável do município.",
 "A Lei Complementar 240, de abril de 2025, revogou parte dos dispositivos do plano.",
 [["Câmara de Cáceres, Lei 3.301/2024", "https://sapl.caceres.mt.leg.br/norma/1375"],
  ["Expressão Notícias, abr. 2025", "https://www.expressaonoticias.com.br/camara-aprova-projeto-da-prefeitura-que-revoga-dispositivos-do-plano-diretor-de-caceres/"]], s="Plano Diretor de Cáceres"),
case("coletacaceres", "Coleta seletiva porta a porta com catadores", "Cáceres", "MT", "Planície norte", ["soc", "amb", "gov"], 2,
 "Em 2022 a prefeitura contratou três organizações de catadores para a coleta seletiva porta a porta, por edital de credenciamento. O serviço de 2023 foi descrito em trabalho técnico com relatórios mensais.",
 "As fontes consultadas não trazem a série de toneladas coletadas por ano.",
 [["Assemae, trabalho técnico sobre a coleta de 2023", "https://assemae.org.br/artigos/item/download/2961_2d26ae5268bf8d953681ec58e47f77b0"],
  ["Revista FT, Programa Cáceres Recicla", "https://revistaft.com.br/politicas-publicas-e-inclusao-socioprodutiva-de-catadores-as-de-materiais-reciclaveis/"]], s="Coleta seletiva em Cáceres"),
case("orlamurtinho", "Orla do Rio em Porto Murtinho", "Porto Murtinho", "MS", "Planície sul", ["gov", "eco"], 2,
 "Investimento de R$ 5 milhões em espaço de 600 m2 com receptivo, pista de caminhada de 2 km e mirante para o rio Paraguai. A inauguração estava na agenda do governador em 6 de fevereiro de 2026.",
 "As fontes mostram o início da obra e a inauguração na agenda do governador, não o registro da entrega. Não há medida de resultado.",
 [["Campo Grande News, início da obra", "https://www.campograndenews.com.br/cidades/interior/murtinho-comeca-obra-da-orla-do-rio-para-atender-turistas-da-rota-bioceanica"],
  ["Campo Grande News, inauguração", "https://www.campograndenews.com.br/politica/riedel-lanca-ramal-ferroviario-e-inaugura-orla-do-rio-paraguai"]], dx=0, s="Orla de Porto Murtinho"),
case("banhados", "Lei que protege os banhados do Formoso e do Prata", "Bonito", "MS", "Cabeceiras", ["gov", "amb"], 2,
 "Lei estadual sancionada em 16 de dezembro de 2021 protege os banhados das nascentes dos rios da Prata e Formoso, em Bonito e Jardim. O projeto foi aprovado por unanimidade.",
 "A lei é um ato de proteção. O efeito sobre a água precisa de monitoramento.",
 [["Campo Grande News, dez. 2021", "https://www.campograndenews.com.br/meio-ambiente/sancionada-lei-que-torna-rios-da-prata-e-formoso-em-areas-de-preservacao"]], s="Banhados de Bonito"),
case("pdtangara", "Revisão do Plano Diretor de Tangará da Serra", "Tangará da Serra", "MT", "Cabeceiras", ["gov"], 2,
 "A Lei Complementar 317, de 18 de julho de 2024, revisou o Plano Diretor Participativo do município, que era de 2015.",
 "Plano em vigor não garante execução. Falta indicador de resultado.",
 [["Prefeitura de Tangará da Serra, LC 317/2024", "https://tangaradaserra.mt.gov.br/wp-content/uploads/2024/08/APRESENTACAO_CONEXAO_URBANA_22_08.pdf"]], s="Plano Diretor de Tangará"),
]

GENERAL += [
gen("diario", "Dia do Rio Paraguai, 14 de novembro", "Mato Grosso", "Mato Grosso", ["gov", "soc"], 2,
 "A Lei Estadual 7.570, de 2001, instituiu o Dia do Rio Paraguai no calendário oficial de Mato Grosso. A Assembleia Legislativa realiza sessões da data em Cáceres.",
 "É uma data comemorativa. Ela dá visibilidade, mas não cria obrigação de proteção.",
 [["Assembleia Legislativa de MT, requerimento de 2025", "https://www.al.mt.gov.br/storage/webdisco/cp/20250927151449155700.pdf"]]),
gen("diapantanal", "Dia do Pantanal, 12 de novembro", "Brasil e Mato Grosso do Sul", "Bioma inteiro", ["gov", "soc"], 2,
 "A data vem de resolução do Conama de 2008 e homenageia o ambientalista Francisco Anselmo de Barros. Em Mato Grosso do Sul virou lei estadual, a 5.518 de 2020, e ganhou uma semana oficial por lei de fevereiro de 2026.",
 "É uma data comemorativa. Ela dá visibilidade, mas não cria obrigação de proteção.",
 [["Imasul, Lei 5.518", "https://www.imasul.ms.gov.br/?p=81903"],
  ["Imasul, resolução do Conama", "https://www.imasul.ms.gov.br/?p=18966"],
  ["A Crítica, Semana do Pantanal", "https://acritica.net/meio-ambiente/semana-conscientizacao-valorizacao-pantanal-ms/"]]),
gen("estatuto", "Estatuto do Pantanal", "Brasil", "Bioma inteiro", ["gov", "amb"], 2,
 "A Lei Federal 15.228, de 30 de setembro de 2025, trata do uso, da conservação, da proteção e da recuperação do bioma. A Constituição de 1988 previa uma lei para o uso do Pantanal. Em 2024 o Supremo reconheceu a falta dela e deu 18 meses ao Congresso.",
 "A lei foi sancionada com vetos. O efeito depende de regulamentação e de fiscalização.",
 [["Câmara dos Deputados, texto da lei", "https://www2.camara.leg.br/legin/fed/lei/2025/lei-15228-30-setembro-2025-798052-publicacaooriginal-176575-pl.html"],
  ["Agência Senado, out. 2025", "https://www12.senado.leg.br/noticias/materias/2025/10/01/estatuto-do-pantanal-agora-e-lei"],
  ["Senado, acórdão da ADO 63, de 2024", "https://legis.senado.leg.br/norma/38630467"]]),
gen("leims", "Lei do Pantanal de Mato Grosso do Sul", "Mato Grosso do Sul", "Planície sul", ["gov", "amb"], 2,
 "A Lei 6.160, de 18 de dezembro de 2023, regula a conservação e o uso sustentável de cerca de 9,7 milhões de hectares da planície e criou o Fundo Clima Pantanal. O decreto de regulamentação prevê embargo de propriedade com desmatamento irregular.",
 "A queda do desmatamento veio depois da lei, mas nenhuma fonte consultada isola o efeito dela.",
 [["Imasul, texto da Lei 6.160", "https://www.imasul.ms.gov.br/wp-content/uploads/2023/12/LEI-6160-2023-PANTANAL.pdf"],
  ["Campo Grande News, regulamentação", "https://www.campograndenews.com.br/meio-ambiente/lei-preve-embargo-de-fazenda-que-desmatar-em-ms"]]),
gen("leimt", "Política de proteção da Bacia do Alto Paraguai em MT", "Mato Grosso", "Mato Grosso", ["gov", "amb"], 2,
 "A Lei 8.830, de 2008, estabelece a política estadual de gestão e proteção da Bacia do Alto Paraguai. Em 2024 o Supremo mandou aplicar essa lei e a de Mato Grosso do Sul enquanto não houvesse lei federal para o Pantanal.",
 "Alteração feita em 2022 foi questionada na Justiça pelo Ministério Público estadual.",
 [["FAOLEX, Lei 8.830", "https://leap.unep.org/en/countries/br/national-legislation/law-no-8830-providing-state-policy-management-and-protection"],
  ["Senado, acórdão da ADO 63", "https://legis.senado.leg.br/norma/38630467"]]),
gen("unesco", "Patrimônio Natural da Humanidade", "Pantanal de Mato Grosso", "Planície norte", ["gov", "amb"], 2,
 "A Unesco inscreveu em 2000 a Área de Conservação do Pantanal, com quatro áreas protegidas e 187.818 hectares. O sítio representa 1,3% do Pantanal brasileiro.",
 "O título cobre uma fração pequena do bioma.",
 [["Unesco, sítio 999", "https://whc.unesco.org/en/list/999"]]),
gen("ramsar", "Sítios Ramsar no Pantanal", "Pantanal de Mato Grosso", "Planície norte", ["gov", "amb"], 2,
 "O Parque Nacional do Pantanal Mato-grossense é zona úmida de importância internacional desde 1993. A RPPN Sesc Pantanal recebeu o mesmo reconhecimento em 2002.",
 "O reconhecimento internacional não traz recurso nem fiscalização por si só.",
 [["Ficha do sítio do Patrimônio Mundial", "https://yichuans.github.io/datasheet/output/site/pantanal-conservation-area"]]),
gen("biosfera", "Reserva da Biosfera do Pantanal", "MT, MS e parte de Goiás", "Bioma inteiro", ["gov", "amb"], 2,
 "A Unesco manteve o título de Reserva da Biosfera do Pantanal depois da primeira revisão periódica. A reserva tem 264.176 km2 e era a terceira maior do mundo na época.",
 "O relatório da própria revisão registra que pouco se fez com o título entre 2000 e 2015.",
 [["O Eco, manutenção do título", "https://www.oeco.org.br/wp-content/uploads/wp-post-to-pdf-enhanced-cache/1/unesco-mantem-titulo-de-reserva-da-biosfera-ao-pantanal.pdf"]]),
]

CASES += [
case("sangradouro", "Recuperação da mata ciliar do córrego Sangradouro", "Cáceres", "MT", "Planície norte", ["amb", "gov"], 1,
 "A prefeitura apresentou em encontro nacional de recursos hídricos, em dezembro de 2026, o trabalho de recomposição da mata ciliar do córrego Sangradouro, afluente do rio Paraguai.",
 "É relato da própria prefeitura. A fonte não informa área recuperada.",
 [["Folha do Estado, dez. 2026", "https://folhaestado.com.br/caceres-apresenta-acoes-de-protecao-ao-rio-paraguai-em-encontro-nacional-de-recursos-hidricos/"]], s="Mata ciliar do Sangradouro"),
]
GENERAL += [
gen("pnmif", "Política Nacional de Manejo Integrado do Fogo", "Brasil", "Bioma inteiro", ["gov", "amb"], 2,
 "A Lei 14.944 foi sancionada em Corumbá em 31 de julho de 2024, diante de brigadistas do Pantanal. Ela organiza prevenção, queima prescrita e combate em todo o país.",
 "A lei é nacional. O efeito no Pantanal depende de brigadas e de orçamento.",
 [["Correio Braziliense, jul. 2024", "https://www.correiobraziliense.com.br/politica/2024/07/6910523-lula-sanciona-lei-que-endurece-controle-do-fogo-na-agricultura.html"]]),
]
for g in GENERAL:
    if g["id"] == "leims":
        g["res"] = "A Lei 6.160, de 18 de dezembro de 2023, regula o uso de cerca de 9,7 milhões de hectares da planície e criou o Fundo Estadual de Desenvolvimento Sustentável do Bioma Pantanal, chamado de Fundo Clima Pantanal. O Ministério do Meio Ambiente apontou a lei como marco da queda de 77,2% no desmate entre agosto e novembro de 2024. Em Mato Grosso do Sul a parcela do desmate com licença passou de 31,6% em 2019 para 94,3% em 2025."
        g["warn"] = "A atribuição é do governo. Nenhum estudo consultado isola o efeito da lei do efeito da chuva e do mercado. O percentual com licença é do estado inteiro e mede legalidade, não conservação."
        g["src"] += [["Campo Grande News, queda de 77,2%", "https://www.campograndenews.com.br/meio-ambiente/pantanal-registra-queda-de-77-2-no-desmate-de-vegetacao-nativa"], ["A Crítica, desmate com licença", "https://acritica.net/meio-ambiente/menor-desmatamento-ms-pantanal-2026/"]]
    if g["id"] == "desmat":
        g["res"] += " Pelo Inpe, a queda foi de 65% entre agosto de 2024 e julho de 2025, com 291 km2 desmatados."
        g["src"] += [["Campo Grande News, dados do Inpe", "https://www.campograndenews.com.br/meio-ambiente/pantanal-reduz-desmatamento-em-65-e-cerrado-tem-queda-de-11-5"]]
    if g["id"] == "diapantanal":
        g["res"] = g["res"].replace("por lei de fevereiro de 2026", "pela Lei 6.548, de 27 de fevereiro de 2026")
NEW = {"parna", "taiama", "ucs", "sunsas", "orlamurtinho", "amolar", "fogo", "lc841", "sangradouro", "diapantanal", "desmat"}
MED = {"kadiweu", "arara", "caiman", "turismo", "sesc", "oncasfogo", "desmat", "fogo", "leims"}
for x in CASES + GENERAL:
    x["n"] = 1 if x["id"] in NEW else 0
    x["m"] = 1 if x["id"] in MED else 0

for x in CASES:
    if x["id"] == "pdcaceres":
        x["cats"] = ["gov", "amb", "soc"]
        x["res"] = "A Lei 3.301, de 8 de agosto de 2024, instituiu o Plano Diretor Participativo de Desenvolvimento Sustentável do município. Os trechos acima são compromissos escritos na lei."
        x["warn"] = "A Lei Complementar 240, de abril de 2025, revogou o Anexo V e os artigos 24 §2º, 48, 121 §3º, 124 IV, 129, 137 e 139. Nenhum trecho citado aqui foi revogado. Compromisso em lei ainda não é obra entregue."
        x["src"] = [["Lei 3.301/2024, texto integral", "https://sapl.caceres.mt.leg.br/media/sapl/public/normajuridica/2024/1375/lei_no_3.301_de_08_de_agosto_de_2024.pdf"], ["Lei Complementar 240/2025", "https://sapl.caceres.mt.leg.br/norma/1718"]] + x["src"]
        x["q"] = [
         ["Rios e Pantanal", "Recuperar e manter as matas ciliares dos Córregos urbanos.", "Art. 86, X"],
         ["Rios e Pantanal", "criação de unidades de conservação no Pantanal", "Art. 86, XVIII"],
         ["Rios e Pantanal", "Preservar áreas de interesse, ecossistemas naturais e paisagens notáveis.", "Art. 84, IV"],
         ["Cidade verde", "Implantar Programa Municipal de Arborização Urbana.", "Art. 78, V"],
         ["Cidade verde", "Ampliar e qualificar os espaços verdes e de lazer.", "Art. 14, IV"],
         ["Saneamento", "universalizar o acesso aos serviços de saneamento básico", "Art. 70"],
         ["Saneamento", "Adotar um Plano Preventivo de Drenagem Urbana.", "Art. 71, II"],
         ["Saneamento", "Implantar a coleta seletiva gradativamente.", "Art. 73, XVIII"],
         ["Ruas para pessoas", "Implantar ciclovias na malha viária do Município.", "Art. 69, VII"],
         ["Ruas para pessoas", "Dotar os espaços de circulação de pedestres com características de acessibilidade.", "Art. 69, IV"],
         ["História e turismo", "Recuperação do conjunto arquitetônico resguardando as principais características originais.", "Art. 29, III"],
         ["História e turismo", "turismo ecológico e cultural", "Art. 6, VI"],
         ["Moradia", "destinadas prioritariamente à regularização fundiária e urbanística", "Art. 25"],
         ["Moradia", "terão prioridade para atendimento as famílias deslocadas", "Art. 94"],
         ["Voz da população", "Garantir a participação de toda a população.", "Art. 5, IV"],
         ["Voz da população", "Acompanhar e avaliar a implementação do Plano Diretor.", "Art. 109, I"],
        ]

_novos = [
case("centrohist", "Centro histórico tombado pelo Iphan", "Cáceres", "MT", "Planície norte", ["gov", "soc"], 2,
 "O Iphan tombou o conjunto arquitetônico, urbanístico e paisagístico de Cáceres em 2010, com homologação em 26 de junho de 2012. Um levantamento de 2020 contou 191 imóveis no centro tombado, e 97 estavam em bom estado.",
 "No mesmo levantamento, 65 imóveis estavam em estado regular e 29 em estado ruim. Há estudos sobre conflitos entre proprietários e as regras do tombamento.",
 [["Levantamento dos imóveis do centro histórico, 2020", "https://core.ac.uk/download/524767056.pdf"],
  ["Estudo sobre a norma do centro tombado, 2021", "https://publicacoes.amigosdanatureza.org.br/index.php/rlaac_sustentabilidade/article/download/2858/2673/7471"]], s="Centro histórico"),
case("fipe", "Festival Internacional de Pesca Esportiva", "Cáceres", "MT", "Planície norte", ["eco", "soc", "amb"], 2,
 "O regulamento de 2026 é o do 43º torneio de pesca esportiva. Ele adota o pesque e solte, com o peixe medido e devolvido ao rio, e prevê torneio infantojuvenil e de canoa a remo.",
 "O regulamento mostra as regras, não o balanço do evento. As fontes não trazem o público nem o número de peixes devolvidos.",
 [["Regulamento geral do 43º torneio, 2026", "https://fipe.caceres.mt.gov.br/wp-content/uploads/2026/06/REGULAMENTO-GERAL-43-FIPE.pdf"],
  ["Regulamento do 39º festival, de 2022", "https://fipe.caceres.mt.gov.br/wp-content/uploads/2023/08/Regulamento.pdf"]], s="Festival de Pesca"),
case("zpe", "Zona de Processamento de Exportação de Cáceres", "Cáceres", "MT", "Planície norte", ["eco", "gov"], 2,
 "A ZPE de Cáceres foi inaugurada em 24 de outubro de 2025, em área de 240 hectares, com R$ 51,3 milhões em infraestrutura e área administrativa. Na inauguração já havia uma empresa em operação, de placas de madeira de teca.",
 "Na inauguração havia só uma empresa operando. Ainda não há balanço de empregos nem de exportações.",
 [["Legisweb, inauguração da ZPE", "https://www.legisweb.com.br/noticia/?id=31699"],
  ["Compre Rural, área e investimento", "https://comprerural.com/alckmin-inaugura-zona-de-processamento-de-exportacao-no-mato-grosso/"]], s="ZPE de Cáceres"),
]
for x in _novos:
    x["n"] = 1 if x["id"] == "fipe" else 0
    x["m"] = 0
CASES += _novos

_INDE = ["ICMBio, limites das unidades de conservação federais, dez. 2026", "https://geoservicos.inde.gov.br/geoserver/ICMBio/ows?service=WFS&version=1.0.0&request=GetCapabilities"]
_ucs = [
case("araras", "Estação Ecológica da Serra das Araras", "Porto Estrela", "MT", "Cabeceiras", ["amb", "gov"], 2,
 "Unidade federal de proteção integral com 27.159 hectares, criada pelo Decreto 87.222, de 31 de maio de 1982. Ela fica nos municípios de Porto Estrela e Cáceres.",
 "Área protegida em lei. O cadastro não informa o estado de conservação.",
 [_INDE], s="Serra das Araras"),
case("chapada", "Parque Nacional da Chapada dos Guimarães", "Chapada dos Guimarães", "MT", "Cabeceiras", ["amb", "gov", "eco"], 2,
 "Parque federal criado pelo Decreto 97.656, de 12 de abril de 1989, com cerca de 33.000 hectares. O cadastro do ICMBio registra 32.766 hectares. Ele fica em Chapada dos Guimarães e Cuiabá e teve a poligonal revisada em novembro de 2026.",
 "Área protegida em lei. O cadastro não informa visitação nem estado de conservação.",
 [["Decreto 97.656/1989, texto oficial", "https://www.planalto.gov.br/ccivil_03/decreto/1980-1989/D97656.htm"], _INDE], s="Chapada dos Guimarães"),
case("bodoquena", "Parque Nacional da Serra da Bodoquena", "Bodoquena", "MS", "Cabeceiras", ["amb", "gov"], 2,
 "Parque federal com 76.973 hectares, criado por decreto de 21 de setembro de 2000. Ele tem dois blocos e alcança Bodoquena, Bonito, Jardim e Porto Murtinho.",
 "Área protegida em lei. O cadastro não informa a situação fundiária.",
 [_INDE], s="Serra da Bodoquena"),
]
for x in _ucs:
    x["n"] = 0; x["m"] = 0
CASES += _ucs
for x in CASES:
    if x["id"] == "parna":
        x["res"] = "Parque criado em 1981 e ampliado pelo Decreto 12.886, de 23 de março de 2026, para uma área total aproximada de 183.095 hectares. É o mesmo número do cadastro do ICMBio em dezembro de 2026. A ampliação foi anunciada como de 135.922 para 183.182 hectares."
        x["src"] = [["Decreto 12.886/2026, texto oficial", "https://planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12886.htm"]] + x["src"] + [_INDE]
    if x["id"] == "taiama":
        x["src"] = x["src"] + [_INDE]

_reg = {c["mun"]: c["reg"] for c in CASES}
_b1 = [
case("banhosj", "Banho de São João, patrimônio do Brasil", "Corumbá", "MS", _reg["Corumbá, MS"], ["soc", "gov"], 2,
 "O Iphan reconheceu o Banho de São João de Corumbá e Ladário como Patrimônio Cultural do Brasil em 19 de maio de 2021. A festa já era patrimônio imaterial de Mato Grosso do Sul desde 2010, e em 2025 o dia 24 de junho virou feriado municipal.",
 "O registro protege a celebração. Ele não mede público nem renda da festa.",
 [["Correio do Estado, reconhecimento pelo Iphan", "https://correiodoestado.com.br/noticia/detalhe/banho-de-sao-joao-de-corumba-e-reconhecido-como-patrimonio/386031/"],
  ["Campo Grande News, feriado municipal de 2025", "https://www.campograndenews.com.br/cidades/interior/com-devocao-e-festa-que-e-patrimonio-corumba-torna-sao-joao-feriado-municipal"]], s="Banho de São João"),
case("carbono", "Ecoturismo com certificação carbono neutro", "Bonito", "MS", _reg["Bonito, MS"], ["amb", "eco", "gov"], 2,
 "Bonito foi certificado pela Green Initiative como destino de ecoturismo carbono neutro. O certificado do inventário de 2021, emitido em março de 2023 e válido por um ano, registra 9.486 toneladas de CO2 equivalente emitidas e 1.000 toneladas compensadas. A certificação foi renovada em março de 2025.",
 "O certificado registra compensação de 1.000 das 9.486 toneladas inventariadas. A certificadora é uma empresa privada, e as fontes não trazem auditoria independente.",
 [["Agência Gov, certificação", "https://agenciagov.ebc.com.br/noticias/202308/bonito-ms-recebe-certificacao-de-sustentabilidade-reconhecida-pela-onu"],
  ["Green Initiative, certificado do inventário de 2021", "https://greeninitiative.eco/wp-content/uploads/2025/06/Carbon-Neutral-Certificate-2021.pdf"],
  ["Panrotas, renovação em 2025", "https://www.panrotas.com.br/destinos/eventos/2025/03/bonito-ms-recebe-profissionais-de-15-paises-para-discutir-destinos-inteligente_215532.html"]], s="Bonito carbono neutro"),
case("transpant", "Pontes de concreto na Transpantaneira", "Poconé", "MT", _reg["Poconé, MT"], ["gov", "eco"], 2,
 "A Transpantaneira tem 147 km entre Poconé e Porto Jofre. Em 2020 a Sinfra contava 120 pontes, 83 delas de madeira. Até 2024, 36 pontes de madeira tinham sido trocadas por concreto.",
 "Parte das pontes ainda é de madeira. Os números são da Sinfra, citados em reportagem de 2026.",
 [["Estado de Minas, jul. 2026", "https://www.em.com.br/emfoco/2026/07/23/estrada-de-terra-atravessa-o-pantanal-sobre-dezenas-de-pontes-e-termina-numa-regiao-conhecida-pelos-encontros-com-oncas/"]], s="Transpantaneira"),
]
for x in _b1:
    x["n"] = 0; x["m"] = 1 if x["id"] == "carbono" else 0
CASES += _b1

_reg = {c["mun"]: c["reg"] for c in CASES}
_b2 = [
case("pontebio", "Ponte Internacional da Rota Bioceânica", "Porto Murtinho", "MS", _reg["Porto Murtinho, MS"], ["eco", "gov"], 2,
 "A ponte sobre o rio Paraguai liga Porto Murtinho a Carmelo Peralta, no Paraguai. Ela tem 1.294 metros de comprimento. Os dois lados se uniram em 15 de julho de 2026, e a conclusão da estrutura estava prevista para o fim de novembro.",
 "O acesso brasileiro de 13,1 km estava com cerca de 40% da obra. A operação comercial plena pode ficar para 2028, e a travessia segue por balsa até lá.",
 [["A Crítica, união dos dois lados em 15 jul. 2026", "https://acritica.net/economia/beijo-das-aduelas-une-ponte-rota-bioceanica-porto-murtinho-carmelo-peralta/"],
  ["Campo Grande News, comprimento da ponte", "https://www.campograndenews.com.br/brasil/cidades/trecho-da-bioceanica-no-chaco-paraguaio-bate-40-e-comeca-a-receber-asfalto"],
  ["Correio do Estado, nov. 2026", "https://correiodoestado.com.br/economia/2026/11/23/ponte-fica-pronta-mas-acesso-a-rota-bioceanica-segue-inacabado.html"],
  ["Correio do Estado, acesso em 40%", "https://correiodoestado.com.br/cidades/dnit-obras-ponte-rota-bioceanica/475817/"]], s="Ponte Bioceânica"),
case("ceramica", "Cerâmica Terena, patrimônio de Mato Grosso do Sul", "Miranda", "MS", _reg["Miranda, MS"], ["soc", "eco", "gov"], 2,
 "O Decreto 12.847, de 16 de novembro de 2009, registrou a cerâmica Terena como patrimônio imaterial do estado. Foi o primeiro bem imaterial inscrito pela lei estadual de 2008. As ceramistas da Aldeia Cachoeirinha, em Miranda, vendem as peças principalmente a turistas.",
 "Um estudo aponta falta de políticas públicas eficazes de apoio às ceramistas, mesmo depois do registro.",
 [["Interações, texto do decreto de 2009", "https://interacoes.ucdb.br/interacoes/article/download/1518/pdf/5585"],
  ["Estudo sobre a produção na Aldeia Cachoeirinha", "https://revistaensinoeeducacao.pgsscogna.com.br/ensino/article/view/6806/4551"],
  ["Estudo sobre os valores da cerâmica Terena", "https://periodicos.ufpel.edu.br/index.php/lepaarq/article/download/6530/4681"]], s="Cerâmica Terena"),
case("viola", "Viola de cocho, patrimônio do Brasil", "Cuiabá", "MT", "Cabeceiras", ["soc", "gov"], 2,
 "O modo de fazer a viola de cocho foi registrado pelo Iphan como Patrimônio Cultural do Brasil em janeiro de 2005 e teve o título revalidado em dezembro de 2021. O saber se concentra na Baixada Cuiabana e também aparece em Mato Grosso do Sul.",
 "Estudos apontam que a matéria-prima vem sendo comprometida pela devastação ambiental.",
 [["Iphan, cadastro do bem registrado", "https://bcr.iphan.gov.br/bens-culturais/modo-de-fazer-viola-de-cocho/"],
  ["Iphan, parecer de revalidação em Mato Grosso", "https://www.gov.br/iphan/pt-br/assuntos/noticias/aberta-consulta-publica-sobre-o-modo-artesanal-de-fazer-queijo-minas-e-o-modo-de-fazer-a-viola-de-cocho/ParecerTcnicoRevalidaoMododeFazerVioladeCochoMatoGrosso.pdf/@@download/file"]], s="Viola de cocho"),
]
for x in _b2:
    x["n"] = 1 if x["id"] == "pontebio" else 0; x["m"] = 0
CASES += _b2

_b3 = [
case("piraputanga", "Estrada Parque de Piraputanga", "Aquidauana", "MS", "Planície sul", ["amb", "eco", "gov"], 2,
 "A Estrada Parque é uma Área de Proteção Ambiental criada em 2000, com 42,5 km contínuos entre Aquidauana e Dois Irmãos do Buriti, ao longo da MS-450. O asfalto do último trecho, de 18,7 km, tinha conclusão prevista para agosto de 2018. Em 2025 o estado licitou o projeto de uma ciclovia de 33 km.",
 "A ciclovia ainda é projeto. As fontes não trazem número de visitantes.",
 [["A Crítica, a Estrada Parque como APA de 2000", "https://acritica.net/politica/projeto-quer-criar-rota-turistica-na-ms-450-entre-aquidauana-e-dois-irmaos-do-buriti/"],
  ["Campo Grande News, asfalto do último trecho", "https://www.campograndenews.com.br/cidades/interior/asfalto-entre-piraputanga-e-camisao-vai-impulsionar-ecoturismo-na-regiao"],
  ["Campo Grande News, projeto da ciclovia", "https://www.campograndenews.com.br/cidades/interior/estudo-para-ciclovia-interestadual-e-acesso-a-piraputanga-tera-r-1-1-milhao"]], s="Estrada Parque"),
case("coopertan", "Coopertan, do lixão à cooperativa", "Tangará da Serra", "MT", "Cabeceiras", ["soc", "amb", "eco"], 2,
 "A Cooperativa de Produção de Material Reciclável de Tangará da Serra foi fundada em 2007 por pessoas que trabalhavam no lixão da cidade, com incubação de um núcleo universitário. Ela faz a coleta seletiva por contrato de 2022 com o serviço municipal de água e esgoto, prorrogado até 28 de outubro de 2026. Pesquisa de campo de 2022 contou 64 cooperados, 38 deles mulheres.",
 "Não conferi se o contrato foi renovado depois de outubro de 2026. As fontes não trazem a série de toneladas recicladas por ano.",
 [["Diário Oficial dos Municípios de MT, aditivo do contrato, jul. 2026", "https://amm.diariomunicipal.org/publicacao/1878294/"],
  ["Trabalho Necessário, fundação em 2007", "https://periodicos.uff.br/trabalhonecessario/article/download/62526/37418/227770"],
  ["DRd, perfil dos cooperados", "https://www.periodicos.unc.br/index.php/drd/article/view/5599/2467"],
  ["O Social em Questão, coleta seletiva em Tangará e Cáceres", "https://www.redalyc.org/journal/5522/552277440007/552277440007.epub"]], s="Coopertan"),
]
for x in _b3:
    x["n"] = 0; x["m"] = 0
CASES += _b3

_b4 = [
case("stoffel", "Parques de cerrado em Rondonópolis", "Rondonópolis", "MT", "Cabeceiras", ["amb", "gov"], 2,
 "O Parque Estadual Dom Osório Stoffel protege 6.422 hectares de cerrado ao sul do rio Vermelho e foi criado pelo Decreto 5.437, de 12 de novembro de 2002. Em dezembro de 2023 o município criou o Parque Natural Municipal Izabel Dias Goulart, pelo Decreto 11.826.",
 "Em 2014 os proprietários de terras dentro do parque estadual ainda eram chamados a apresentar documentos. A regularização fundiária não está descrita nas fontes. Os dados do parque estadual vêm da Wikipedia, e falta trocar essa fonte pelo decreto.",
 [["Wikipedia, com dados do Instituto Socioambiental", "https://en.wikipedia.org/wiki/Dom_Os%C3%B3rio_Stoffel_State_Park"],
  ["Decreto municipal 11.826/2023, no cadastro nacional", "https://cnuc-backend.mma.gov.br/api/v1/anexo/atolegal/42731"]], s="Parques de Rondonópolis"),
case("pontinha", "Terraços no córrego Pontinha, bacia do Taquari", "Coxim", "MS", "Cabeceiras", ["amb", "eco", "gov"], 2,
 "A microbacia do córrego Pontinha foi escolhida em novembro de 2021 para o projeto piloto do plano estadual de conservação de solo e água. O balanço do governo registra 1.265 hectares de lavouras e pastagens recuperados, com 247 km de terraços, de uma meta de 2.400 hectares.",
 "O balanço é do governo estadual. As fontes não medem o efeito sobre o assoreamento do rio Taquari.",
 [["Semadesc, balanço do projeto piloto", "https://www.semadesc.ms.gov.br/?p=123666"],
  ["Imasul, recuperação do rio Taquari", "https://www.imasul.ms.gov.br/?p=102001"]], s="Córrego Pontinha"),
]
for x in _b4:
    x["n"] = 0; x["m"] = 1 if x["id"] == "pontinha" else 0
CASES += _b4

_b5 = [
case("estrada21", "Estrada do 21 com túneis para a fauna", "Anastácio", "MS", "Planície sul", ["gov", "eco", "amb"], 2,
 "A MS-345, a Estrada do 21, liga Anastácio a Bonito. Os 100 km de asfalto foram entregues em 2024, com 45 túneis para a travessia de animais silvestres. O caminho entre Campo Grande e Bonito ficou 40 km mais curto.",
 "Reportagem posterior registra buracos e deformações no asfalto depois da entrega. As fontes não trazem contagem de atropelamentos de fauna.",
 [["Campo Grande News, asfalto concluído com 45 túneis", "https://www.campograndenews.com.br/brasil/cidades/asfalto-da-estrada-do-21-e-concluido-com-45-tuneis-para-animais-silvestres"],
  ["Campo Grande News, 40 km a menos", "https://www.campograndenews.com.br/brasil/cidades/para-completar-rota-turistica-governo-espera-duplicacao-da-br-262"],
  ["A Crítica, entrega em 2024 e defeitos", "https://acritica.net/meio-ambiente/ibama-delega-imasul-licenciamento-ms-345-aquidauana/"]], s="Estrada do 21"),
case("taquariproj", "Projeto Taquari: cercas, terraços e cursos", "Coxim", "MS", "Cabeceiras", ["amb", "gov", "soc"], 2,
 "O Projeto Taquari começou em 2017 nos 11 municípios cortados pelo rio. Até outubro de 2018 havia 172 km de cercas protegendo nascentes e encostas, terraços em 8,6 mil hectares e obras de emergência em 27 pontos de erosão. Os cursos tiveram 127 pessoas na primeira fase e 103 na recuperação de solo.",
 "O balanço é de 2018 e do próprio governo estadual. As fontes não medem o efeito sobre o assoreamento do rio.",
 [["Imasul, balanço de outubro de 2018", "https://www.imasul.ms.gov.br/?p=17974"]], s="Projeto Taquari"),
case("climapos", "Passeios de Jardim com selo Climate Positive", "Jardim", "MS", "Cabeceiras", ["amb", "eco"], 1,
 "O Recanto Ecológico Rio da Prata e a Lagoa Misteriosa receberam a certificação Climate Positive, da Green Initiative, a mesma entidade que certificou Bonito. O selo indica que o passeio compensa mais carbono do que emite.",
 "A fonte lida não informa o ano nem os números do inventário. O selo é de uma certificadora privada.",
 [["Mercado e Eventos, certificação dos passeios de Jardim", "https://www.mercadoeeventos.com.br/?p=528856"]], s="Climate Positive em Jardim"),
case("lixozero", "Primeiro atrativo turístico Lixo Zero", "Bonito", "MS", "Cabeceiras", ["amb", "eco"], 1,
 "O Parque Ecológico Rio Formoso recebeu em março de 2025 a certificação do Instituto Lixo Zero Brasil, descrita como a primeira dada a um atrativo turístico. Só 8% do lixo gerado vai para o aterro, e o resíduo orgânico vira adubo para reflorestamento.",
 "O dado de 8% vem da reportagem, sem auditoria pública citada.",
 [["Panrotas, mar. 2025", "https://www.panrotas.com.br/destinos/alternativo/2025/03/parque-ecologico-rio-formoso-ms-se-torna-primeiro-atrativo-lixo-zero-do-brasil_215608.html"]], s="Lixo Zero em Bonito"),
]
for x in _b5:
    x["n"] = 0; x["m"] = 1 if x["id"] in ("taquariproj", "lixozero") else 0
CASES += _b5
ALSO = {
 "bodoquena": ["Bonito, MS", "Jardim, MS", "Porto Murtinho, MS"],
 "araras": ["Cáceres, MT"], "chapada": ["Cuiabá, MT"], "taiama": ["Poconé, MT"],
 "banhosj": ["Ladário, MS"], "piraputanga": ["Dois Irmãos do Buriti, MS"], "banhados": ["Jardim, MS"],
 "estrada21": ["Bonito, MS"],
 "viola": ["Várzea Grande, MT", "Poconé, MT", "Barão de Melgaço, MT", "Nossa Senhora do Livramento, MT", "Santo Antônio de Leverger, MT", "Nobres, MT", "Rosário Oeste, MT", "Jangada, MT", "Diamantino, MT"],
 "taquariproj": ["Alcinópolis, MS", "Camapuã, MS", "Costa Rica, MS", "Figueirão, MS", "Pedro Gomes, MS", "São Gabriel do Oeste, MS", "Sonora, MS", "Rio Verde de Mato Grosso, MS", "Corumbá, MS", "Ladário, MS"],
}
ONDE = {"viola": "Baixada Cuiabana · 10 municípios", "taquariproj": "Bacia do rio Taquari · 11 municípios"}
for x in CASES:
    x["also"] = ALSO.get(x["id"], []); x["onde"] = ONDE.get(x["id"])
    if x["id"] == "viola":
        x["res"] = "O modo de fazer a viola de cocho foi registrado pelo Iphan como Patrimônio Cultural do Brasil em janeiro de 2005 e teve o título revalidado em dezembro de 2021. Em março de 2025 o nome oficial passou a ser Modo de Fazer Viola-de-Cocho Associado ao Complexo Cultural do Cururu e do Siriri. O parecer do Iphan aponta maior presença em dez municípios da Baixada Cuiabana, e o saber também aparece em Mato Grosso do Sul."

_PACTO = ["Alto Paraguai", "Araputanga", "Arenápolis", "Barra do Bugres", "Cáceres", "Curvelândia", "Denise", "Diamantino", "Figueirópolis D'Oeste", "Glória D'Oeste", "Indiavaí", "Jauru", "Lambari D'Oeste", "Mirassol d'Oeste", "Nortelândia", "Nova Marilândia", "Nova Olímpia", "Porto Esperidião", "Porto Estrela", "Rio Branco", "Santo Afonso", "São José dos Quatro Marcos", "Salto do Céu", "Tangará da Serra"]
_MIRANDA = ["Terenos", "São Gabriel do Oeste", "Campo Grande", "Bandeirantes", "Dois Irmãos do Buriti", "Aquidauana", "Rochedo", "Maracaju", "Bodoquena", "Bonito", "Nioaque", "Sidrolândia", "Corguinho", "Jardim", "Corumbá", "Ponta Porã", "Rio Negro", "Guia Lopes da Laguna", "Porto Murtinho", "Anastácio"]
_FOLHETO = ["WWF-Brasil, folheto do Pacto", "https://wwfbr.awsassets.panda.org/downloads/pacto_folheto.pdf"]
_b6 = [
case("pacto", "Pacto em Defesa das Cabeceiras do Pantanal", "Reserva do Cabaçal", "MT", "Cabeceiras", ["gov", "amb", "soc"], 2,
 "Aliança entre prefeituras, governo estadual, empresas e sociedade civil para proteger as nascentes dos rios Paraguai, Sepotuba, Cabaçal e Jauru. Os 25 prefeitos assinaram até setembro de 2015, e o total chegou a 48 signatários. O balanço do WWF de 2017 registra 82 nascentes em recuperação em 16 municípios, contra a meta de 30. O pacto também previa garantir a qualidade da água em 747 km de rios, e houve verba para instalar 40 biofossas.",
 "O balanço é do próprio WWF e vai até 2017. Os 747 km são meta, e as fontes não confirmam a instalação das 40 biofossas. Em 2023, só cinco das 100 nascentes mapeadas na bacia do Jauru estavam em recuperação.",
 [_FOLHETO, ["WWF-UK, estudo de caso de 2017", "https://www.wwf.org.uk/sites/default/files/2017-08/170803_Pantanal-Pact_CS_external.pdf"],
  ["IHU, set. 2023, nascentes do Jauru", "https://www.ihu.unisinos.br/632438"]], s="Pacto das Cabeceiras"),
case("prodagua", "Nascentes e Produtor de Água em Mirassol d'Oeste", "Mirassol d'Oeste", "MT", "Cabeceiras", ["amb", "eco", "gov"], 2,
 "O folheto do Pacto das Cabeceiras registra 18 nascentes em recuperação em Mirassol d'Oeste. Ele também registra R$ 2,2 milhões para o projeto Produtor de Água, de pagamento por serviços ambientais, em Mirassol d'Oeste e Tangará da Serra, com a Agência Nacional de Águas, a Sema de Mato Grosso e o WWF-Brasil.",
 "O documento é de cerca de 2015 e não informa quantos produtores receberam pagamento. O valor é verba prevista.",
 [_FOLHETO, ["IHU, curso sobre o Produtor de Água", "https://www.ihu.unisinos.br/543019-os-beneficios-de-produzir-agua"]], s="Produtor de Água"),
case("cbhmiranda", "Comitê da Bacia do Rio Miranda", "Miranda", "MS", _reg["Miranda, MS"], ["gov", "amb"], 2,
 "O comitê foi criado pela Resolução 002 do Conselho Estadual de Recursos Hídricos, de 23 de novembro de 2005. Ele reúne poder público, usuários de água e sociedade civil dos municípios da bacia. Em 2023 fez reuniões ordinárias e extraordinárias e aprovou o plano de trabalho e o relatório anual.",
 "O relatório de 2023 lista 21 municípios e a ata de outubro de 2025 fala em 22. O relatório não cita plano de recursos hídricos nem enquadramento dos rios.",
 [["Imasul, relatório anual de 2023 do comitê", "https://www.imasul.ms.gov.br/wp-content/uploads/2024/03/Relatorio-Miranda-2023.pdf"],
  ["Imasul, ata da 38ª reunião, out. 2025", "https://www.imasul.ms.gov.br/wp-content/uploads/2026/04/ATA-38a-REUNIAO-ORDINARIA-ASSINADA.pdf"]], s="Comitê do Miranda"),
]
for x in _b6:
    x["n"] = 0; x["m"] = 1 if x["id"] in ("pacto", "prodagua") else 0
    x["also"] = {"pacto": [n + ", MT" for n in _PACTO], "prodagua": ["Tangará da Serra, MT"], "cbhmiranda": [n + ", MS" for n in _MIRANDA]}[x["id"]]
    x["onde"] = {"pacto": "Cabeceiras do Pantanal · 25 municípios", "cbhmiranda": "Bacia do rio Miranda · 21 municípios"}.get(x["id"])
CASES += _b6

_b7 = [
case("saolourenco", "Comitê da Bacia do Rio São Lourenço", "Rondonópolis", "MT", "Cabeceiras", ["gov", "amb"], 2,
 "O comitê reúne os 14 municípios com área representativa na bacia do rio São Lourenço. O regimento prevê até 30 representantes, 15 de usuários de água e sociedade civil e 15 do poder público. Dez das cadeiras públicas são das prefeituras. Cabe ao comitê propor o plano diretor de recursos hídricos da bacia e acompanhar sua execução.",
 "O regimento lido não traz a data de criação do comitê nem resultados medidos.",
 [["Imprensa Oficial de MT, regimento interno do comitê", "https://iomat.mt.gov.br/legislacao/diario_oficial/download/92784"]], s="Comitê do São Lourenço"),
case("cbhjauru", "Comitê da Bacia do Rio Jauru", "Jauru", "MT", "Cabeceiras", ["gov", "amb"], 2,
 "O comitê foi instituído pela Resolução 86 do conselho estadual de recursos hídricos, em 19 de setembro de 2016. Em 2023 fez o terceiro processo eleitoral, com 15 inscrições avaliadas. A bacia tem 11.697,72 km² e alcança 14 municípios, dois deles inteiros dentro dela.",
 "Pontes e Lacerda e Vale de São Domingos têm menos de 1% do território na bacia. O artigo traz 66% para Tangará da Serra, valor incompatível com a área total da bacia, e ele ficou fora da figura. O processo eleitoral de 2023 foi prorrogado por falta de representações. Naquele ano, só cinco das 100 nascentes mapeadas ali estavam em recuperação.",
 [["Imprensa Oficial de MT, edital do comitê, 2023", "https://iomat.mt.gov.br/legislacao/diario_oficial/download/27755"],
  ["Imprensa Oficial de MT, ata do processo eleitoral, 2023", "https://iomat.mt.gov.br/legislacao/diario_oficial/download/27750"],
  ["Miranda, Neves e Ramos, Caderno de Geografia, 2019", "https://doi.org/10.5752/p.2318-2962.2019v29n58p765"],
  ["IHU, set. 2023, nascentes do Jauru", "https://www.ihu.unisinos.br/632438"]], s="Comitê do Jauru"),
case("etnoparesi", "Etnoturismo Haliti-Paresi", "Campo Novo do Parecis", "MT", "Cabeceiras", ["soc", "eco"], 1,
 "Oito aldeias Haliti-Paresi recebem visitantes com roteiros montados com o Sebrae e a prefeitura desde 2021. O registro do Sebrae aponta 2.570 turistas em 2022 e 10.100 em 2025. O faturamento passou de R$ 308,4 mil para R$ 2,02 milhões no período. Os postos de trabalho diretos de indígenas foram de 38 para 165. O método chegou depois a duas aldeias em Tangará da Serra e a seis aldeias Balatiponé em Barra do Bugres.",
 "Os números são declarados pelo próprio Sebrae. As aldeias ficam em afluentes do rio Juruena, fora da drenagem do Pantanal, ponto que ainda não conferi em fonte.",
 [["Fundação Banco do Brasil, ficha da tecnologia social do Sebrae", "https://transforma.fbb.org.br/metodologia-de-formatacao-e-posicionamento-de-mercado-do-etnoturismo/generate-pdf?id=27401"],
  ["Agência Sebrae, dez. 2023", "https://agenciasebrae.com.br/?p=18877"]], s="Etnoturismo Paresi"),
case("festanca", "Festança de Vila Bela, patrimônio de Mato Grosso", "Vila Bela da Santíssima Trindade", "MT", "Cabeceiras", ["soc", "gov"], 2,
 "A Lei estadual 12.657, de 19 de setembro de 2024, reconhece a Festança de Vila Bela como patrimônio imaterial de interesse cultural. A festa reúne a Dança do Congo e o Chorado, mantidos pela população negra da primeira capital de Mato Grosso. O centro antigo é tombado pelo estado e dois prédios são tombados pelo Iphan. Um deles é a ruína da Igreja Matriz.",
 "Li a ficha da lei, não o texto integral. Um diagnóstico da UFMT pede medidas rápidas para proteger a ruína da Matriz.",
 [["Assembleia Legislativa de MT, ficha da Lei 12.657/2024", "https://www.al.mt.gov.br/norma-juridica/urn:lex:br;mato.grosso:estadual:lei.ordinaria:2024-09-19;12657/ficha-tecnica/gerar-pdf"],
  ["Mascaro, revista E&S da UFMT, diagnóstico da ruína", "https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/12192/8347/50835"],
  ["Artigo sobre a festança, o congo e o chorado", "https://www.redalyc.org/journal/5998/599866662014/599866662014.pdf"]], s="Festança de Vila Bela"),
case("apacuiaba", "APA das Cabeceiras do Rio Cuiabá", "Rosário Oeste", "MT", "Cabeceiras", ["amb", "gov"], 2,
 "A Área de Proteção Ambiental das Cabeceiras do Rio Cuiabá foi criada pela Lei 7.161, de 23 de agosto de 1999. O cadastro mundial de áreas protegidas registra 4.732 km². A unidade alcança seis municípios. O conselho consultivo foi reativado em 2022, junto com o do Parque Estadual Águas do Cuiabá.",
 "APA é categoria de uso sustentável, com regras mais brandas que as de um parque. A Lei 10.713, de 2018, alterou as restrições do artigo 4º e eu não li o novo texto.",
 [["Sema-MT, Portaria 761/2022", "https://iomat.mt.gov.br/legislacao/diario_oficial/download/58440"],
  ["Protected Planet, ficha 115768", "https://www.protectedplanet.net/115768"],
  ["Assembleia Legislativa de MT, Lei 10.713/2018", "https://www.al.mt.gov.br/norma-juridica/urn:lex:br;mato.grosso:estadual:lei.ordinaria:2018-07-12;10713/gerar-pdf-redacao"]], s="APA Cabeceiras do Cuiabá"),
case("apa", "Acordo Brasil e Paraguai pelo rio Apa", "Bela Vista", "MS", "Cabeceiras", ["gov", "amb"], 2,
 "Brasil e Paraguai assinaram em 11 de setembro de 2006 um acordo para o desenvolvimento sustentável e a gestão integrada da bacia do rio Apa. O Decreto 7.170, de 6 de maio de 2010, promulgou o texto, que cria uma comissão mista dos dois países. A Agência Câmara o descreve como o primeiro tratado bilateral de gestão de águas de fronteira no Mercosul. Do lado brasileiro a bacia alcança sete municípios.",
 "Não encontrei balanço do que a comissão mista já fez. Bonito e Jardim têm menos de 10% do território na bacia.",
 [["Presidência da República, Decreto 7.170/2010", "https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2010/decreto/D7170.htm"],
  ["Agência Câmara, jun. 2009", "https://www.camara.leg.br/noticias/130517-parlamentares-aprovam-gestao-de-bacia-por-brasil-e-paraguai"],
  ["Garcia, Masson e Lira, gestão integrada da bacia do Apa", "https://core.ac.uk/download/524699601.pdf"]], s="Acordo do rio Apa"),
case("furnas", "Furnas do Dionísio, quilombo que vive do que produz", "Jaraguari", "MS", "Cabeceiras", ["soc", "eco"], 2,
 "A comunidade quilombola foi fundada em 1890 e titulada pela Fundação Cultural Palmares em 2000, uma das primeiras do país. Em 2018 recebeu o selo federal de identificação da agricultura familiar para seus produtos, entre eles rapadura, mandioca e hortaliças. Eram 96 famílias naquele ano. A associação de produtores organiza o turismo de base comunitária.",
 "Reportagem de 2026 relata pressão de agrotóxicos sobre a comunidade. As fontes não trazem número de visitantes nem renda.",
 [["Governo de MS, entrega do selo, fev. 2018", "https://www.semadesc.ms.gov.br/?p=28173"],
  ["Alma Preta, fev. 2026", "https://almapreta.com.br/?p=68162"],
  ["Cadernos de Agroecologia, relato da comunidade", "https://cadernos.aba-agroecologia.org.br/cadernos/article/download/8287/6057/32559"]], s="Furnas do Dionísio"),
case("nascentestaquari", "Nascentes do Taquari: parque e reflorestamento", "Costa Rica", "MS", "Cabeceiras", ["amb", "gov"], 2,
 "O Parque Estadual das Nascentes do Rio Taquari foi criado em 1999 por iniciativa da comunidade de Costa Rica. Em março de 2023 o estado comprou 2.765 hectares de uma fazenda dentro do parque, área com nascentes de dois córregos e 39 voçorocas. O projeto Sementes do Taquari pretende reflorestar 6 mil hectares com até 2 milhões de mudas. Outro projeto, o Pró-Águas Taquari, tem meta de restaurar 2 mil hectares em dez municípios, entre eles Alto Araguaia e Alto Taquari.",
 "São metas e obras em andamento. As fontes lidas não trazem a área já restaurada nem o que o Pró-Águas executou.",
 [["Imasul, projeto Sementes do Taquari", "https://www.imasul.ms.gov.br/?p=104826"],
  ["Canal Rural, plantio no parque", "https://www.canalrural.com.br/sustentabilidade/plantio-de-mudas-nativas-e-recuperacao-do-solo-mudam-cenario-de-parque/"],
  ["Ministério do Desenvolvimento Regional, projeto Pró-Águas Taquari", "https://www.gov.br/mdr/pt-br/assuntos/seguranca-hidrica/programa-semeando-aguas/projetos/bacia-do-taquari/Projeto44ProAguasTaquariProgramaAguasBrasileiras.pdf"],
  ["Imasul, nascentes do rio Taquari", "https://www.imasul.ms.gov.br/?p=21530"]], s="Nascentes do Taquari"),
]
_A7 = {
 "saolourenco": ["Barão de Melgaço, MT", "Santo Antônio de Leverger, MT", "Campo Verde, MT", "Jaciara, MT", "Dom Aquino, MT", "Poxoréu, MT", "Guiratinga, MT", "Alto Garças, MT", "São Pedro da Cipa, MT", "Pedra Preta, MT", "São José do Povo, MT", "Juscimeira, MT", "Itiquira, MT"],
 "cbhjauru": ["Araputanga, MT", "Barra do Bugres, MT", "Cáceres, MT", "Glória D'Oeste, MT", "Mirassol d'Oeste, MT", "Pontes e Lacerda, MT", "Porto Esperidião, MT", "São José dos Quatro Marcos, MT", "Reserva do Cabaçal, MT", "Vale de São Domingos, MT", "Tangará da Serra, MT", "Figueirópolis D'Oeste, MT", "Indiavaí, MT"],
 "etnoparesi": ["Tangará da Serra, MT", "Barra do Bugres, MT"],
 "apacuiaba": ["Nova Brasilândia, MT", "Nobres, MT", "Santa Rita do Trivelato, MT", "Chapada dos Guimarães, MT", "Planalto da Serra, MT"],
 "apa": ["Antônio João, MS", "Caracol, MS", "Bonito, MS", "Jardim, MS", "Ponta Porã, MS", "Porto Murtinho, MS"],
 "nascentestaquari": ["Alcinópolis, MS", "Alto Araguaia, MT", "Alto Taquari, MT", "Camapuã, MS", "Coxim, MS", "Figueirão, MS"],
}
_O7 = {"saolourenco": "Bacia do rio São Lourenço · 14 municípios", "cbhjauru": "Bacia do rio Jauru · 14 municípios", "apacuiaba": "Cabeceiras do rio Cuiabá · 6 municípios", "apa": "Bacia do rio Apa · 7 municípios", "nascentestaquari": "Nascentes do rio Taquari · MS e MT"}
for x in _b7:
    x["n"] = 0; x["m"] = 1 if x["id"] == "etnoparesi" else 0
    x["also"] = _A7.get(x["id"], []); x["onde"] = _O7.get(x["id"])
CASES += _b7

# Tipo de cada caso, pedido pela auditoria de dezembro de 2026.
# i efeito medido em estudo; r resultado observado; a ação realizada; v investimento ou obra; p obra em andamento.
# A LC 841/2026 de Mato Grosso saiu: a fonte não permite afirmar que ela ampliou a proteção (ver auditoria/matriz.csv).
TIPO = dict(
 kadiweu="i", arara="r", caiman="r", turismo="r", sesc="r", etnoparesi="r",
 desmat="r", fogo="r", carne="r", oncasfogo="r", ariranha="r",
 orlamurtinho="v", zpe="v", transpant="v", estrada21="v", psa="v",
 orla="p", pontebio="p",
)
for x in CASES + GENERAL:
    x["k"] = TIPO.get(x["id"], "a")
    x["m"] = 1 if x["k"] in "ir" else 0
assert set(TIPO) <= {x["id"] for x in CASES + GENERAL}
