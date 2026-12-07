# -*- coding: utf-8 -*-
"""Conteúdo do site: áreas de atuação e artigos do blog."""

AREAS = [
    {
        "slug": "tributario", "nome": "Tributário", "img": "documentos.webp",
        "resumo": "Planejamento tributário, defesa em autuações fiscais, recuperação de créditos e acompanhamento da reforma tributária.",
        "intro": "Atuamos na prevenção e na solução de questões tributárias, combinando visão contábil e jurídica para reduzir riscos e custos fiscais de forma legítima e segura.",
        "servicos": [
            ("Planejamento tributário", "Análise do regime e da estrutura do negócio para pagar o tributo correto, sem excessos e sem riscos."),
            ("Defesa administrativa", "Impugnações e recursos contra autos de infração nas esferas federal, estadual e municipal."),
            ("Contencioso judicial", "Ações e defesas tributárias nos tribunais, com estratégia definida desde o início."),
            ("Recuperação de créditos", "Revisão de recolhimentos dos últimos anos para identificar valores pagos a maior."),
            ("Reforma tributária", "Diagnóstico dos impactos do IBS, da CBS e do Imposto Seletivo e plano de transição."),
            ("Benefícios e regimes especiais", "Enquadramento e manutenção segura de incentivos fiscais."),
        ],
        "publico": ["Empresas de todos os portes", "Startups e empresas de tecnologia", "Organizações do terceiro setor", "Pessoas físicas com patrimônio relevante"],
        "categoria": "Tributário",
    },
    {
        "slug": "relacoes-governamentais", "nome": "Relações Governamentais", "img": "leitura.webp",
        "resumo": "Monitoramento de políticas públicas nos três Poderes e diálogo institucional transparente com o poder público.",
        "intro": "Acompanhamos a agenda pública e construímos um diálogo institucional legítimo e transparente entre a sua organização e o poder público.",
        "servicos": [
            ("Monitoramento legislativo", "Acompanhamento de projetos e normas nos três Poderes, com alertas sobre o que afeta o seu setor."),
            ("Análise de impacto", "Avaliação jurídica e econômica de propostas normativas antes que virem obrigação."),
            ("Notas técnicas", "Elaboração de posicionamentos fundamentados para órgãos e parlamentares."),
            ("Consultas públicas", "Participação qualificada em consultas, audiências e processos regulatórios."),
            ("Estratégia institucional", "Planejamento de agenda e interlocução ética com órgãos e agências reguladoras."),
            ("Integridade nas relações", "Protocolos de conduta para o relacionamento com agentes públicos."),
        ],
        "publico": ["Empresas de setores regulados", "Associações e entidades setoriais", "Startups e inovação", "Terceiro setor"],
        "categoria": "Relações Governamentais",
    },
    {
        "slug": "compliance", "nome": "Compliance", "img": "trabalho.webp",
        "resumo": "Programas de integridade, prevenção à corrupção, canais de relato e adequação regulatória.",
        "intro": "Estruturamos programas de integridade sob medida, que protegem a reputação da sua organização e atendem à Lei Anticorrupção e às normas do seu setor.",
        "servicos": [
            ("Diagnóstico de riscos", "Mapeamento dos riscos de integridade, regulatórios e reputacionais da operação."),
            ("Programa de integridade", "Desenho e implantação de políticas, controles e rotinas de monitoramento."),
            ("Código de conduta", "Elaboração de códigos e políticas internas claras e aplicáveis."),
            ("Canal de relatos", "Estruturação de canais e condução independente de investigações internas."),
            ("Treinamentos", "Capacitação de equipes e lideranças com linguagem acessível."),
            ("Due diligence de terceiros", "Avaliação de fornecedores, parceiros e alvos de investimento."),
        ],
        "publico": ["Empresas que contratam com o poder público", "Empresas em crescimento ou captação", "Organizações do terceiro setor", "Grupos familiares"],
        "categoria": "Compliance",
    },
    {
        "slug": "life-sciences", "nome": "Life Sciences", "img": "consulta.webp",
        "resumo": "Assessoria regulatória e contratual para empresas de saúde, farmacêuticas e de biotecnologia.",
        "intro": "Assessoramos empresas da saúde e das ciências da vida em temas regulatórios, contratuais e de compliance setorial, acompanhando a velocidade da inovação.",
        "servicos": [
            ("Assessoria regulatória", "Orientação em processos e exigências perante a Anvisa e demais órgãos de saúde."),
            ("Contratos do setor", "Contratos com profissionais, clínicas, laboratórios e fornecedores."),
            ("Dados de saúde", "Adequação à LGPD no tratamento de dados sensíveis de pacientes."),
            ("Compliance setorial", "Regras de relacionamento com profissionais de saúde e com o poder público."),
            ("Inovação", "Proteção de tecnologias, softwares e produtos desenvolvidos."),
            ("Defesa sanitária", "Atuação em processos administrativos sanitários."),
        ],
        "publico": ["Clínicas e hospitais", "Healthtechs", "Indústria farmacêutica e de dispositivos", "Laboratórios"],
        "categoria": "Compliance",
    },
    {
        "slug": "societario-ma", "nome": "Societário e M&A", "img": "acordo.webp",
        "resumo": "Estruturação societária, acordos de sócios, fusões, aquisições e due diligence.",
        "intro": "Estruturamos, protegemos e acompanhamos sociedades em todas as fases, da constituição às operações de fusão e aquisição.",
        "servicos": [
            ("Constituição e reorganização", "Escolha do tipo societário e reestruturações com segurança jurídica."),
            ("Acordos de sócios", "Regras claras para decisões, saída, sucessão e resolução de conflitos."),
            ("Fusões e aquisições", "Condução jurídica completa, da carta de intenções ao fechamento."),
            ("Due diligence", "Levantamento de riscos jurídicos antes de investir, comprar ou vender."),
            ("Governança", "Estruturação de conselhos, políticas e planejamento sucessório."),
            ("Contratos empresariais", "Contratos de investimento, parceria e operação."),
        ],
        "publico": ["Empresas familiares", "Startups em captação", "Investidores", "Grupos empresariais"],
        "categoria": "Societário",
    },
    {
        "slug": "propriedade-intelectual", "nome": "Propriedade Intelectual", "img": "documentos-escuro.webp",
        "resumo": "Registro e proteção de marcas, patentes, softwares e direitos autorais.",
        "intro": "Protegemos os ativos intangíveis que diferenciam o seu negócio: marcas, invenções, softwares e criações.",
        "servicos": [
            ("Registro de marcas", "Busca de anterioridade, pedido e acompanhamento do registro no INPI."),
            ("Patentes e desenhos", "Pedidos de patente de invenção, modelo de utilidade e desenho industrial."),
            ("Software e direito autoral", "Registro de programas de computador e proteção de obras."),
            ("Licenciamento", "Contratos de licença, cessão e transferência de tecnologia."),
            ("Defesa de direitos", "Combate à contrafação, ao uso indevido e à concorrência desleal."),
            ("Gestão de portfólio", "Acompanhamento de prazos, renovações e oposições."),
        ],
        "publico": ["Startups e empresas de tecnologia", "Indústria e varejo", "Criadores e produtoras", "Franquias"],
        "categoria": "Propriedade Intelectual",
    },
    {
        "slug": "penal-empresarial", "nome": "Penal Empresarial", "img": "documentos-escuro.webp",
        "resumo": "Prevenção e defesa em crimes econômicos, tributários e contra a administração pública.",
        "intro": "Atuamos na prevenção e na defesa de empresas e gestores em investigações e processos de natureza penal econômica, com discrição e técnica.",
        "servicos": [
            ("Crimes tributários", "Defesa em investigações e ações relacionadas a tributos."),
            ("Crimes econômicos", "Atuação em casos envolvendo a ordem econômica e o sistema financeiro."),
            ("Administração pública", "Defesa em casos relacionados a contratos e relações com o poder público."),
            ("Investigações", "Acompanhamento de inquéritos e procedimentos investigatórios."),
            ("Prevenção de riscos penais", "Orientação a gestores para decisões seguras."),
            ("Investigações internas", "Apuração defensiva de fatos dentro da organização."),
        ],
        "publico": ["Empresas", "Sócios e administradores", "Gestores públicos e privados"],
        "categoria": "Compliance",
    },
    {
        "slug": "direito-religioso", "nome": "Direito Religioso", "img": "documentos.webp",
        "resumo": "Constituição, regularização e governança de organizações religiosas e do terceiro setor.",
        "intro": "Apoiamos organizações religiosas e do terceiro setor na constituição, regularização e governança, com respeito à liberdade de crença.",
        "servicos": [
            ("Constituição e registro", "Criação e registro de organizações religiosas e associações."),
            ("Estatutos", "Elaboração e reforma de estatutos e regimentos internos."),
            ("Imunidade tributária", "Regularização fiscal e preservação das imunidades previstas na Constituição."),
            ("Governança", "Assembleias, mandatos, prestação de contas e transparência."),
            ("Patrimônio", "Contratos, imóveis e doações com segurança jurídica."),
            ("Relações de trabalho", "Vínculos, voluntariado e prevenção de passivos."),
        ],
        "publico": ["Igrejas e organizações religiosas", "Associações e ONGs", "Fundações", "Instituições de ensino confessionais"],
        "categoria": "Direito Religioso",
    },
    {
        "slug": "imobiliario", "nome": "Imobiliário", "img": "leitura.webp",
        "resumo": "Contratos, regularização, incorporações e segurança jurídica em operações imobiliárias.",
        "intro": "Garantimos segurança jurídica em compras, vendas, locações e empreendimentos imobiliários, do primeiro documento à escritura.",
        "servicos": [
            ("Due diligence imobiliária", "Análise de matrícula, certidões e riscos antes da compra."),
            ("Contratos", "Compra e venda, promessa, locação comercial e residencial."),
            ("Regularização", "Regularização de imóveis, inventários e usucapião."),
            ("Incorporações", "Estruturação jurídica de empreendimentos e loteamentos."),
            ("Disputas", "Distratos, despejos e conflitos contratuais."),
            ("Patrimônio", "Organização de imóveis em estruturas patrimoniais."),
        ],
        "publico": ["Famílias e investidores", "Incorporadoras", "Empresas", "Proprietários e locadores"],
        "categoria": "Sucessões",
    },
    {
        "slug": "pro-bono", "nome": "Pro Bono", "img": "consulta.webp",
        "resumo": "Atuação voluntária em causas de relevância social, dentro das regras da OAB.",
        "intro": "Dedicamos parte do nosso trabalho a causas de relevância social, em conformidade com as regras da OAB para a advocacia pro bono.",
        "servicos": [
            ("Organizações sociais", "Assessoria jurídica a entidades sem fins lucrativos."),
            ("Projetos comunitários", "Orientação a iniciativas de impacto social."),
            ("Regularização", "Apoio à formalização de associações e coletivos."),
            ("Educação jurídica", "Palestras e conteúdos sobre direitos e cidadania."),
        ],
        "publico": ["Associações e ONGs", "Projetos sociais", "Entidades comunitárias"],
        "categoria": "Direito Religioso",
    },
]

# Valor do campo "assunto" do formulário para cada categoria do blog
CATEGORIA_AREA = {
    "Tributário": "Tributário", "Compliance": "Compliance", "Proteção de dados": "Compliance",
    "Societário": "Societário e M&A", "Propriedade Intelectual": "Propriedade Intelectual",
    "Relações Governamentais": "Relações Governamentais", "Direito Religioso": "Direito Religioso",
    "Sucessões": "Imobiliário", "Atualidades": "Ainda não sei",
}

POSTS = [
    {
        "slug": "reforma-tributaria-ibs-cbs-transicao",
        "titulo": "Reforma tributária: o que muda para a sua empresa na transição para o IBS e a CBS",
        "categoria": "Tributário", "data": "24 nov 2026", "iso": "2026-11-24", "leitura": 7,
        "img": "documentos.webp", "destaque": True,
        "resumo": "A substituição de cinco tributos por um modelo de IVA dual acontece aos poucos até 2033. Entenda o cronograma e o que preparar desde já.",
        "corpo": """
<p class="lead">A reforma tributária do consumo, aprovada pela Emenda Constitucional 132/2023 e regulamentada pela Lei Complementar 214/2025, muda a forma como as empresas calculam, pagam e recuperam tributos. A boa notícia é que a transição é gradual. A má notícia é que quem deixar para depois vai conviver com dois sistemas ao mesmo tempo, sem planejamento.</p>

<h2>O que está sendo substituído</h2>
<p>O novo modelo segue a lógica de um imposto sobre valor agregado dividido em dois tributos:</p>
<ul>
  <li><strong>CBS (Contribuição sobre Bens e Serviços)</strong>, de competência federal, que substitui o PIS e a Cofins;</li>
  <li><strong>IBS (Imposto sobre Bens e Serviços)</strong>, compartilhado entre estados e municípios, que substitui o ICMS e o ISS;</li>
  <li><strong>Imposto Seletivo</strong>, que incide sobre bens e serviços prejudiciais à saúde ou ao meio ambiente.</li>
</ul>
<p>A ideia central é a não cumulatividade ampla: o tributo pago nas etapas anteriores vira crédito para quem compra, o que reduz o efeito cascata que hoje encarece produtos e serviços.</p>

<h2>Um cronograma em etapas</h2>
<p>A transição foi pensada para durar alguns anos. Em linhas gerais, 2026 funciona como um ano de teste, com alíquotas simbólicas destacadas nos documentos fiscais. Nos anos seguintes, a CBS passa a valer de forma plena, e o ICMS e o ISS vão sendo reduzidos gradualmente enquanto o IBS aumenta, até a substituição completa prevista para 2033.</p>
<blockquote>Durante a transição, sua empresa vai apurar tributos nos dois modelos. O custo de não se preparar aparece na operação, não só no imposto.</blockquote>

<h2>Onde estão os principais impactos</h2>
<p>Cada setor sente a mudança de um jeito, mas alguns pontos merecem atenção de todas as empresas:</p>
<ul>
  <li><strong>Preço e margem:</strong> a carga final pode subir ou cair conforme a cadeia de fornecedores e o aproveitamento de créditos;</li>
  <li><strong>Contratos de longo prazo:</strong> cláusulas de reajuste e de repasse de tributos precisam ser revistas;</li>
  <li><strong>Sistemas e documentos fiscais:</strong> o ERP e a emissão de notas terão de conviver com novos campos e regras;</li>
  <li><strong>Benefícios fiscais:</strong> incentivos de ICMS terão tratamento próprio na transição e exigem planejamento.</li>
</ul>

<h2>O que fazer agora</h2>
<p>O primeiro passo é um diagnóstico: mapear produtos e serviços, fornecedores, regimes especiais e contratos para simular a carga tributária no novo modelo. Com esse retrato, é possível ajustar preços, renegociar contratos e escolher fornecedores que gerem crédito.</p>
<div class="artigo__resumo">
  <h3>Em resumo</h3>
  <ul>
    <li>A CBS e o IBS substituem PIS, Cofins, ICMS e ISS de forma gradual.</li>
    <li>Durante a transição, os dois sistemas convivem.</li>
    <li>Contratos, preços e sistemas precisam ser revistos com antecedência.</li>
  </ul>
</div>
""",
    },
    {
        "slug": "programa-de-compliance-por-onde-comecar",
        "titulo": "Programa de compliance: por onde começar sem burocratizar a empresa",
        "categoria": "Compliance", "data": "10 nov 2026", "iso": "2026-11-10", "leitura": 5,
        "img": "trabalho.webp",
        "resumo": "Integridade não é um manual esquecido na gaveta. Veja como estruturar um programa proporcional ao tamanho e aos riscos do seu negócio.",
        "corpo": """
<p class="lead">Muitas empresas adiam o compliance por acreditar que ele exige uma estrutura grande e cara. Na prática, um bom programa de integridade é proporcional: começa pelos riscos reais do negócio e cresce junto com ele.</p>

<h2>Por que ter um programa de integridade</h2>
<p>A Lei 12.846/2013, conhecida como Lei Anticorrupção, responsabiliza empresas por atos lesivos à administração pública, mesmo sem intenção dos sócios. A existência de um programa de integridade efetivo é considerada na aplicação de eventuais sanções, e cada vez mais clientes, investidores e o próprio poder público exigem essa estrutura de seus parceiros.</p>

<h2>Os pilares essenciais</h2>
<ul>
  <li><strong>Comprometimento da liderança:</strong> o exemplo vem de cima e precisa ser visível;</li>
  <li><strong>Avaliação de riscos:</strong> entender onde a empresa está exposta antes de escrever qualquer política;</li>
  <li><strong>Políticas e código de conduta:</strong> regras claras, curtas e aplicáveis ao dia a dia;</li>
  <li><strong>Canal de relatos:</strong> um meio seguro e confidencial para relatar irregularidades;</li>
  <li><strong>Treinamento e monitoramento:</strong> comunicação contínua e revisão periódica dos controles.</li>
</ul>
<blockquote>Um programa que ninguém conhece não protege ninguém. Comunicação é parte do compliance.</blockquote>

<h2>Como começar na prática</h2>
<p>Comece com um diagnóstico de riscos de 30 a 60 dias. A partir dele, priorize poucas políticas de alto impacto, como relacionamento com agentes públicos, brindes e conflitos de interesse, e estruture o canal de relatos. O restante pode ser construído em etapas.</p>
<div class="artigo__resumo">
  <h3>Em resumo</h3>
  <ul>
    <li>Compliance deve ser proporcional aos riscos do negócio.</li>
    <li>O diagnóstico vem antes das políticas.</li>
    <li>Canal de relatos e treinamento tornam o programa efetivo.</li>
  </ul>
</div>
""",
    },
    {
        "slug": "registro-de-marca-no-inpi",
        "titulo": "Marca registrada: por que proteger o nome do seu negócio no INPI",
        "categoria": "Propriedade Intelectual", "data": "28 out 2026", "iso": "2026-10-28", "leitura": 4,
        "img": "documentos-escuro.webp",
        "resumo": "Ter CNPJ ou domínio na internet não garante o direito de uso exclusivo da sua marca. Entenda o que o registro protege.",
        "corpo": """
<p class="lead">É comum o empresário acreditar que, por ter o nome no contrato social ou um domínio registrado, a marca já é sua. No Brasil, porém, o direito de uso exclusivo de uma marca nasce do registro concedido pelo INPI.</p>

<h2>O que o registro garante</h2>
<p>A Lei 9.279/1996 assegura ao titular o uso exclusivo da marca em todo o território nacional, no ramo de atividade em que foi registrada. O registro vale por dez anos e pode ser prorrogado sucessivamente.</p>
<ul>
  <li>Impedir que concorrentes usem nome ou logotipo semelhantes;</li>
  <li>Licenciar ou franquear a marca com segurança;</li>
  <li>Valorizar o negócio em uma venda ou captação de investimento.</li>
</ul>

<h2>Os riscos de não registrar</h2>
<p>Sem o registro, outra empresa pode solicitar a mesma marca e, se obtiver a concessão primeiro, impedir o seu uso, mesmo que você use o nome há anos. O custo de um rebranding forçado costuma ser muito maior do que o investimento no registro.</p>
<blockquote>A busca de anterioridade antes do pedido evita indeferimentos e conflitos futuros.</blockquote>

<h2>Como funciona o processo</h2>
<p>O caminho envolve uma busca prévia de marcas semelhantes, a definição correta das classes de produtos e serviços, o depósito do pedido e o acompanhamento de publicações, oposições e exigências até a concessão.</p>
<div class="artigo__resumo">
  <h3>Em resumo</h3>
  <ul>
    <li>CNPJ e domínio não substituem o registro de marca.</li>
    <li>O registro vale por dez anos, prorrogáveis.</li>
    <li>A busca prévia reduz o risco de indeferimento.</li>
  </ul>
</div>
""",
    },
    {
        "slug": "acordo-de-socios-clausulas-essenciais",
        "titulo": "Acordo de sócios: as cláusulas que evitam conflitos no futuro",
        "categoria": "Societário", "data": "14 out 2026", "iso": "2026-10-14", "leitura": 5,
        "img": "acordo.webp",
        "resumo": "O melhor momento para combinar como os sócios vão decidir, sair ou resolver divergências é antes de o problema aparecer.",
        "corpo": """
<p class="lead">Sociedades começam com afinidade e objetivos comuns. Com o tempo, surgem divergências sobre investimentos, retirada de lucros ou a saída de um dos sócios. O acordo de sócios existe para que essas situações tenham regras definidas com antecedência.</p>

<h2>Para que serve o acordo</h2>
<p>O contrato social trata do básico da empresa. O acordo de sócios vai além e organiza a relação entre eles: como as decisões são tomadas, o que acontece em caso de saída, morte ou divórcio, e como os conflitos serão resolvidos.</p>

<h2>Cláusulas que merecem atenção</h2>
<ul>
  <li><strong>Direito de preferência:</strong> quem tem prioridade para comprar as quotas de um sócio que sai;</li>
  <li><strong>Tag along e drag along:</strong> regras de venda conjunta em caso de proposta de investidor;</li>
  <li><strong>Saída e avaliação:</strong> como calcular o valor das quotas de quem deixa a sociedade;</li>
  <li><strong>Não concorrência:</strong> limites para atuação em negócios concorrentes;</li>
  <li><strong>Resolução de conflitos:</strong> mediação ou arbitragem antes de uma disputa judicial.</li>
</ul>
<blockquote>Um acordo bem feito não prevê desconfiança. Ele protege a empresa e a relação entre os sócios.</blockquote>

<h2>Quando fazer</h2>
<p>O ideal é firmar o acordo na constituição da empresa ou na entrada de um novo sócio ou investidor. Empresas familiares também se beneficiam do acordo como ferramenta de planejamento sucessório.</p>
""",
    },
    {
        "slug": "relacoes-governamentais-com-etica",
        "titulo": "Relações governamentais com ética: como dialogar com o poder público com segurança",
        "categoria": "Relações Governamentais", "data": "30 set 2026", "iso": "2026-09-30", "leitura": 4,
        "img": "leitura.webp",
        "resumo": "Participar do debate público é legítimo e necessário. O que garante a segurança desse diálogo é a transparência.",
        "corpo": """
<p class="lead">Leis e regulamentos afetam diretamente a operação das empresas. Acompanhar e participar desse processo é uma atividade legítima, desde que feita com método, transparência e integridade.</p>

<h2>O que são relações governamentais</h2>
<p>É a atividade de monitorar a agenda pública, analisar impactos e apresentar informações técnicas aos tomadores de decisão nos Poderes Executivo, Legislativo e Judiciário, sempre por canais institucionais.</p>

<h2>Boas práticas</h2>
<ul>
  <li>Registrar reuniões e manter agendas formais;</li>
  <li>Apresentar posicionamentos por escrito, com fundamentação técnica;</li>
  <li>Evitar brindes, hospitalidades ou vantagens a agentes públicos;</li>
  <li>Alinhar a atuação ao programa de integridade da empresa.</li>
</ul>
<blockquote>Informação técnica de qualidade é o melhor argumento em qualquer mesa de diálogo institucional.</blockquote>

<h2>Monitoramento como prevenção</h2>
<p>Acompanhar projetos de lei e consultas públicas permite antecipar mudanças, ajustar o planejamento e contribuir com o debate antes que as regras sejam definidas.</p>
""",
    },
    {
        "slug": "regularizacao-de-organizacoes-religiosas",
        "titulo": "Organizações religiosas: o que é essencial para manter a regularidade",
        "categoria": "Direito Religioso", "data": "09 set 2026", "iso": "2026-09-09", "leitura": 5,
        "img": "documentos.webp",
        "resumo": "Estatuto atualizado, prestação de contas e atenção à imunidade tributária são a base de uma gestão segura.",
        "corpo": """
<p class="lead">Igrejas e organizações religiosas são pessoas jurídicas de direito privado e, como tal, precisam cumprir obrigações de registro, governança e contabilidade. A regularidade protege a instituição, seus líderes e seu patrimônio.</p>

<h2>Estatuto e registro</h2>
<p>O estatuto define a estrutura de governo, a forma de eleição dos dirigentes, a destinação do patrimônio e as regras de assembleia. Mantê-lo atualizado e registrado em cartório evita questionamentos sobre a validade de decisões.</p>

<h2>Imunidade tributária</h2>
<p>A Constituição garante imunidade de impostos aos templos de qualquer culto, relacionada às suas finalidades essenciais. A imunidade não dispensa obrigações acessórias, como escrituração contábil e declarações, e o descumprimento pode gerar autuações.</p>
<ul>
  <li>Manter contabilidade regular e separada do patrimônio pessoal dos líderes;</li>
  <li>Documentar doações e contribuições;</li>
  <li>Cumprir as declarações fiscais exigidas.</li>
</ul>
<blockquote>Transparência na gestão também é uma forma de cuidar da comunidade.</blockquote>

<h2>Relações de trabalho e voluntariado</h2>
<p>A distinção entre vínculo religioso, voluntariado e relação de emprego deve estar clara e documentada para prevenir passivos trabalhistas.</p>
""",
    },
    {
        "slug": "vazamento-e-roubo-de-dados",
        "titulo": "Vazamento e roubo de dados: como acontecem e como se precaver",
        "categoria": "Proteção de dados", "data": "16 jul 2025", "iso": "2025-07-16", "leitura": 5,
        "img": "trabalho.webp",
        "resumo": "Incidentes de segurança expõem empresas a prejuízos e sanções. Veja as causas mais comuns e as medidas de prevenção.",
        "corpo": """
<p class="lead">Vazamentos de dados deixaram de ser um risco apenas de grandes empresas. Pequenos negócios, clínicas e escritórios também são alvo, muitas vezes por falhas simples de processo.</p>

<h2>Como os vazamentos acontecem</h2>
<ul>
  <li><strong>Phishing:</strong> mensagens falsas que induzem colaboradores a entregar senhas;</li>
  <li><strong>Ransomware:</strong> programas que sequestram dados e exigem resgate;</li>
  <li><strong>Falhas de configuração:</strong> bancos de dados e arquivos expostos na internet;</li>
  <li><strong>Erro humano:</strong> envio de dados à pessoa errada ou uso de dispositivos pessoais sem proteção.</li>
</ul>

<h2>O que diz a LGPD</h2>
<p>A Lei Geral de Proteção de Dados (Lei 13.709/2018) exige que as empresas adotem medidas de segurança para proteger dados pessoais. Quando um incidente pode causar risco ou dano relevante aos titulares, ele deve ser comunicado à Autoridade Nacional de Proteção de Dados (ANPD) e aos titulares afetados.</p>
<blockquote>A forma como a empresa reage ao incidente pesa tanto quanto o próprio incidente.</blockquote>

<h2>Como se precaver</h2>
<ul>
  <li>Mapear quais dados a empresa coleta e onde eles ficam armazenados;</li>
  <li>Usar autenticação em dois fatores e controlar acessos;</li>
  <li>Treinar a equipe para reconhecer tentativas de golpe;</li>
  <li>Ter um plano de resposta a incidentes pronto antes de precisar dele.</li>
</ul>
<div class="artigo__resumo">
  <h3>Em resumo</h3>
  <ul>
    <li>A maioria dos vazamentos começa por falhas humanas ou de configuração.</li>
    <li>A LGPD exige medidas de segurança e comunicação de incidentes relevantes.</li>
    <li>Prevenção e plano de resposta reduzem prejuízos e sanções.</li>
  </ul>
</div>
""",
    },
    {
        "slug": "entenda-o-que-e-inventario",
        "titulo": "Entenda o que é inventário e para que serve esse processo",
        "categoria": "Sucessões", "data": "16 jul 2025", "iso": "2025-07-16", "leitura": 5,
        "img": "leitura.webp",
        "resumo": "O inventário organiza a transferência dos bens de quem faleceu aos herdeiros. Conheça as modalidades e os prazos.",
        "corpo": """
<p class="lead">Quando alguém falece, seus bens, direitos e dívidas precisam ser apurados e partilhados entre os herdeiros. Esse procedimento é o inventário, e sem ele os bens não podem ser vendidos ou transferidos regularmente.</p>

<h2>Judicial ou extrajudicial</h2>
<p>O inventário pode ser feito de duas formas:</p>
<ul>
  <li><strong>Extrajudicial:</strong> realizado em cartório, por escritura pública, quando há consenso entre os herdeiros e os requisitos legais são atendidos. Costuma ser mais rápido;</li>
  <li><strong>Judicial:</strong> necessário quando há conflito entre herdeiros ou em situações que a lei exige a participação do Judiciário.</li>
</ul>
<p>Em ambos os casos, a presença de advogado é obrigatória.</p>

<h2>Prazos e custos</h2>
<p>O Código de Processo Civil prevê que o inventário seja aberto em até dois meses após o falecimento. O atraso pode gerar multa sobre o ITCMD, imposto estadual sobre a transmissão, conforme a legislação de cada estado.</p>
<blockquote>Planejar a sucessão em vida reduz custos, prazos e conflitos familiares.</blockquote>

<h2>Documentos necessários</h2>
<p>Em geral, são exigidos certidão de óbito, documentos do falecido e dos herdeiros, comprovantes de propriedade dos bens e certidões negativas de débitos. A lista exata depende do caso e do tipo de bem.</p>
""",
    },
    {
        "slug": "seguro-obrigatorio-dpvat",
        "titulo": "Por que a volta do seguro obrigatório DPVAT vai pesar no seu bolso",
        "categoria": "Atualidades", "data": "16 jul 2025", "iso": "2025-07-16", "leitura": 4,
        "img": "documentos-escuro.webp",
        "resumo": "O seguro obrigatório para vítimas de trânsito voltou ao debate. Entenda o que ele cobre e como acompanhar as mudanças.",
        "corpo": """
<p class="lead">O seguro obrigatório de danos pessoais causados por veículos automotores, conhecido como DPVAT, foi criado em 1974 para indenizar vítimas de acidentes de trânsito, independentemente de quem tenha causado o acidente.</p>

<h2>O que o seguro cobre</h2>
<ul>
  <li>Indenização por morte;</li>
  <li>Indenização por invalidez permanente;</li>
  <li>Reembolso de despesas médicas e suplementares.</li>
</ul>
<p>A cobertura alcança motoristas, passageiros e pedestres, o que faz do seguro um instrumento de proteção social relevante.</p>

<h2>Por que o tema voltou ao debate</h2>
<p>Depois de anos com cobrança suspensa, o seguro foi reformulado por lei complementar em 2024, sob o nome de SPVAT, com previsão de retomada da cobrança junto ao licenciamento. Desde então, o tema passou por novas discussões no Congresso.</p>
<blockquote>Antes de pagar ou contestar uma cobrança, confira a regra em vigor no seu estado e no ano do licenciamento.</blockquote>

<h2>Como se organizar</h2>
<p>Para quem tem frota ou vários veículos, o impacto no orçamento pode ser relevante. Acompanhar a legislação e a regulamentação vigente evita cobranças indevidas e ajuda no planejamento de despesas anuais com veículos.</p>
""",
    },
]
