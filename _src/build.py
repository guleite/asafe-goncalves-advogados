# -*- coding: utf-8 -*-
"""Gera as páginas estáticas do site a partir de um layout compartilhado.

Uso:  python _src/build.py   (a partir da raiz do projeto)
"""
import html
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from dados import AREAS, POSTS, CATEGORIA_AREA  # noqa: E402

AREA_POR_SLUG = {a["slug"]: a for a in AREAS}
POSTS = sorted(POSTS, key=lambda p: p["iso"], reverse=True)


def ler(*partes):
    with open(os.path.join(AQUI, *partes), encoding="utf-8") as f:
        return f.read()


def esc(t):
    return html.escape(t, quote=True)


# ---------------------------------------------------------------- layout

MENU = [
    ("escritorio", "O escritório", "escritorio.html"),
    ("atuacao", "Atuação", "atuacao.html"),
    ("dr-asafe", "Dr. Asafe", "dr-asafe.html"),
    ("blog", "Notícias", "blog.html"),
    ("contato", "Contato", "contato.html"),
]


def layout(titulo, descricao, corpo, r="", atual="", og_img="documentos-escuro.webp", classe_body=""):
    marca_atual = ' class="atual" aria-current="page"'
    menu = "\n".join(
        f'        <a href="{r}{href}"{marca_atual if chave == atual else ""}>{nome}</a>'
        for chave, nome, href in MENU
    )
    titulo_completo = f"{titulo} | Asafe Gonçalves Advogados" if titulo else "Asafe Gonçalves Advogados | A advocacia que evolui com a sociedade e com a sua empresa"
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(titulo_completo)}</title>
  <meta name="description" content="{esc(descricao)}">
  <meta name="theme-color" content="#072B35">
  <meta property="og:title" content="{esc(titulo or 'Asafe Gonçalves Advogados')}">
  <meta property="og:description" content="{esc(descricao)}">
  <meta property="og:image" content="{r}assets/img/{og_img}">
  <link rel="icon" type="image/png" href="{r}assets/img/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body class="{classe_body}">

  <a class="skip" href="#conteudo">Pular para o conteúdo</a>

  <header class="topo" id="topo">
    <div class="topo__barra" aria-hidden="true"><span></span></div>
    <div class="topo__inner wrap">
      <a href="{r}index.html" class="marca" aria-label="Asafe Gonçalves Advogados, página inicial">
        <img src="{r}assets/img/logo-branco.webp" alt="Asafe Gonçalves Advogados" width="174" height="56">
      </a>
      <nav class="menu" id="menu" aria-label="Navegação principal">
{menu}
        <button class="btn btn--ouro menu__cta" data-abrir-form>Agendar atendimento</button>
      </nav>
      <button class="menu-toggle" id="menuToggle" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu">
        <span></span><span></span>
      </button>
    </div>
  </header>

  <main id="conteudo">
{corpo}
  </main>

{ler('partes', 'rodape.html')}{ler('partes', 'modal.html')}
  <script src="{r}assets/js/main.js" defer></script>
</body>
</html>
"""
    return pagina.replace("{{R}}", r)


def salvar(caminho, conteudo):
    destino = os.path.join(RAIZ, caminho)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write(conteudo)
    print("  ok", caminho)


# ------------------------------------------------------------ componentes

def topo_pagina(titulo, subtitulo, img, trilha, r, extra=""):
    migalhas = [f'<a href="{r}index.html">Início</a>']
    for nome, href in trilha[:-1]:
        migalhas.append(f'<a href="{r}{href}">{nome}</a>')
    migalhas.append(f'<span aria-current="page">{trilha[-1][0]}</span>')
    return f"""
    <section class="pagina-topo">
      <div class="pagina-topo__foto" aria-hidden="true"><img src="{r}assets/img/{img}" alt="" width="1920" height="800"></div>
      <div class="hero__veu" aria-hidden="true"></div>
      <div class="wrap pagina-topo__conteudo">
        <nav class="migalhas" aria-label="Você está em">{''.join(migalhas)}</nav>
        <h1 class="pagina-topo__titulo">{titulo}</h1>
        <p class="pagina-topo__sub">{subtitulo}</p>
        {extra}
      </div>
    </section>"""


def faixa_cta(titulo, texto, botao="Falar com um advogado", area=""):
    attr = f' data-area="{esc(area)}"' if area else ""
    return f"""
    <section class="faixa-cta">
      <div class="wrap faixa-cta__inner">
        <div>
          <h2 class="faixa-cta__titulo">{titulo}</h2>
          <p>{texto}</p>
        </div>
        <button class="btn btn--ouro" data-abrir-form{attr}>{botao}</button>
      </div>
    </section>"""


def cartao_post(p, r, classe=""):
    return f"""
          <article class="post {classe}" data-categoria="{esc(p['categoria'])}" data-busca="{esc((p['titulo'] + ' ' + p['resumo'] + ' ' + p['categoria']).lower())}">
            <a href="{r}blog/{p['slug']}.html" class="post__link">
              <div class="post__img"><img src="{r}assets/img/{p['img']}" alt="" loading="lazy" width="1920" height="800"></div>
              <div class="post__corpo">
                <p class="post__meta"><span class="post__cat">{p['categoria']}</span><time datetime="{p['iso']}">{p['data']}</time></p>
                <h3>{p['titulo']}</h3>
                <p class="post__resumo">{p['resumo']}</p>
                <span class="post__leitura">{p['leitura']} min de leitura</span>
              </div>
            </a>
          </article>"""


ICONE_SETA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


# ----------------------------------------------------------------- páginas

def pagina_home():
    corpo = ler("paginas", "home.html")
    itens = []
    for a in AREAS:
        itens.append(f"""          <li><a class="indice__item" href="atuacao/{a['slug']}.html" data-img="assets/img/{a['img']}">
            <span class="indice__nome">{a['nome']}</span>
            <span class="indice__desc">{a['resumo']}</span>
            <span class="indice__abrir" aria-hidden="true">{ICONE_SETA}</span>
          </a></li>""")
    corpo = corpo.replace("{{AREAS_INDICE}}", "\n".join(itens))
    materias = []
    for p in POSTS[:3]:
        materias.append(f"""          <a class="materia" href="blog/{p['slug']}.html">
            <time datetime="{p['iso']}">{p['data']}</time>
            <h3>{p['titulo']}</h3>
            <span class="materia__tag">{p['categoria']}</span>
          </a>""")
    corpo = corpo.replace("{{MIDIA}}", "\n".join(materias))
    salvar("index.html", layout("", "Escritório de advocacia full service em Brasília/DF, com atuação nacional em Direito Tributário, Relações Governamentais, Compliance, Life Sciences, Societário e M&A, Propriedade Intelectual e mais.", corpo, "", "inicio", classe_body="pg-home"))


def pagina_escritorio():
    r = ""
    corpo = topo_pagina("O escritório", "Advocacia inovadora, com olhar multifacetado e compromisso ético com o país e com a profissão.", "consulta.webp", [("O escritório", "")], r)
    corpo += f"""
    <section class="secao">
      <div class="wrap duas-colunas">
        <h2 class="titulo">Nascemos para exercer a advocacia de um jeito novo</h2>
        <div>
          <p class="corpo">O Asafe Gonçalves Advogados surgiu da necessidade de praticar o Direito de forma inovadora, com um olhar multifacetado que, conectado ao presente, constrói o futuro.</p>
          <p class="corpo">Somos movidos pela ideia de contribuir para o desenvolvimento da sociedade por meio da advocacia. Nossa equipe reúne profissionais qualificados e experientes, que trabalham com metodologia própria no consultivo e no contencioso.</p>
          <p class="corpo">Atendemos clientes de diversos ramos e perfis, com assistência jurídica sólida e integral, e advogados especializados que atuam em conjunto em cada caso.</p>
        </div>
      </div>
    </section>

    <section class="citacao">
      <div class="wrap">
        <blockquote>
          <p>Temos um compromisso ético com nosso país, e de amor com a nossa profissão.</p>
          <footer>Dr. Asafe Silva Gonçalves</footer>
        </blockquote>
      </div>
    </section>

    <section class="secao">
      <div class="wrap">
        <h2 class="titulo">O que nos orienta</h2>
        <dl class="pilares pilares--4">
          <div><dt>Atendimento de excelência</dt><dd>Atendimento humanizado, pensado para que você se sinta ouvido e bem orientado.</dd></div>
          <div><dt>Escritório de confiança</dt><dd>Colocamos as ideias em prática com transparência e responsabilidade.</dd></div>
          <div><dt>Orientação completa</dt><dd>Agilidade no atendimento e eficiência na entrega, em todas as etapas.</dd></div>
          <div><dt>Full service</dt><dd>Uma equipe objetiva, criativa e focada em resultado para diversas áreas do Direito.</dd></div>
        </dl>
      </div>
    </section>

    <section class="secao secao--nevoa">
      <div class="wrap">
        <h2 class="titulo">Como atuamos</h2>
        <div class="modos">
          <article>
            <h3>Consultivo</h3>
            <p>Prevenimos riscos antes que virem problemas: pareceres, contratos, planejamento, programas de integridade e acompanhamento regulatório.</p>
          </article>
          <article>
            <h3>Contencioso</h3>
            <p>Defendemos seus interesses em processos administrativos e judiciais, com estratégia definida desde o primeiro dia e comunicação clara.</p>
          </article>
        </div>
        <div class="segmentos">
          <h3>Setores que atendemos</h3>
          <ul class="etiquetas">
            <li>Startups</li><li>Saúde</li><li>Mercado financeiro</li><li>Tecnologia e inovação</li><li>Terceiro setor</li><li>Organizações religiosas</li><li>Empresas familiares</li><li>Indústria e varejo</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="secao">
      <div class="wrap duas-colunas duas-colunas--centro">
        <div class="foto-retangulo"><img src="assets/img/advogado.webp" alt="Dr. Asafe Silva Gonçalves" loading="lazy" width="1920" height="1080"></div>
        <div>
          <h2 class="titulo">Liderança com experiência técnica e institucional</h2>
          <p class="corpo">O escritório é liderado pelo Dr. Asafe Silva Gonçalves, especialista em Direito Tributário e Relações Governamentais, membro da Comissão de Assuntos e Reforma Tributária da OAB/DF.</p>
          <a class="link-sub" href="dr-asafe.html">Conheça a trajetória do Dr. Asafe</a>
        </div>
      </div>
    </section>
"""
    corpo += faixa_cta("Vamos conversar sobre o seu caso?", "Conte o que você precisa. Encaminhamos sua solicitação ao advogado certo, com sigilo.")
    salvar("escritorio.html", layout("O escritório", "Conheça o Asafe Gonçalves Advogados: advocacia inovadora, full service, com atuação nacional a partir de Brasília/DF.", corpo, r, "escritorio", "consulta.webp"))


def pagina_atuacao():
    r = ""
    corpo = topo_pagina("Áreas de atuação", "Dez frentes do Direito, um mesmo cuidado com cada cliente.", "leitura.webp", [("Atuação", "")], r)
    cards = "\n".join(f"""          <a class="area-card" href="atuacao/{a['slug']}.html">
            <h2>{a['nome']}</h2>
            <p>{a['resumo']}</p>
            <span class="area-card__link">Conhecer a área {ICONE_SETA}</span>
          </a>""" for a in AREAS)
    corpo += f"""
    <section class="secao">
      <div class="wrap">
        <p class="intro-grande">Atuamos de forma integrada, no consultivo e no contencioso. Quando um caso envolve mais de uma área, especialistas trabalham juntos para entregar uma solução completa.</p>
        <div class="areas-grade">
{cards}
        </div>
      </div>
    </section>
"""
    corpo += faixa_cta("Não sabe qual área procurar?", "Responda quatro perguntas rápidas e nós indicamos o especialista certo para o seu caso.", "Iniciar atendimento")
    salvar("atuacao.html", layout("Áreas de atuação", "Tributário, Relações Governamentais, Compliance, Life Sciences, Societário e M&A, Propriedade Intelectual, Penal Empresarial, Direito Religioso, Imobiliário e Pro Bono.", corpo, r, "atuacao", "leitura.webp"))


def pagina_area(a):
    r = "../"
    nome_form = a["nome"]
    extra = f'<button class="btn btn--ouro pagina-topo__cta" data-abrir-form data-area="{esc(nome_form)}">Falar com um especialista</button>'
    corpo = topo_pagina(a["nome"], a["resumo"], a["img"], [("Atuação", "atuacao.html"), (a["nome"], "")], r, extra)
    servicos = "\n".join(f"""          <article>
            <h3>{t}</h3>
            <p>{d}</p>
          </article>""" for t, d in a["servicos"])
    publico = "".join(f"<li>{p}</li>" for p in a["publico"])
    relacionados = [p for p in POSTS if p["categoria"] == a["categoria"]][:3]
    bloco_posts = ""
    if relacionados:
        bloco_posts = f"""
    <section class="secao secao--nevoa">
      <div class="wrap">
        <div class="secao__topo">
          <h2 class="titulo">Artigos sobre o tema</h2>
          <a class="link-sub" href="{r}blog.html">Ver todos os artigos</a>
        </div>
        <div class="posts-grade">{''.join(cartao_post(p, r) for p in relacionados)}
        </div>
      </div>
    </section>"""
    outras = "".join(f'<li><a href="{o["slug"]}.html">{o["nome"]}</a></li>' for o in AREAS if o["slug"] != a["slug"])
    corpo += f"""
    <section class="secao">
      <div class="wrap duas-colunas">
        <p class="intro-grande">{a['intro']}</p>
        <div class="para-quem">
          <h2>Para quem</h2>
          <ul class="etiquetas">{publico}</ul>
        </div>
      </div>
    </section>

    <section class="secao secao--sem-topo">
      <div class="wrap">
        <h2 class="titulo">Como podemos ajudar</h2>
        <div class="servicos">
{servicos}
        </div>
      </div>
    </section>
{bloco_posts}
    <section class="secao">
      <div class="wrap outras-areas">
        <h2>Outras áreas de atuação</h2>
        <ul>{outras}</ul>
      </div>
    </section>
"""
    corpo += faixa_cta(f"Precisa de orientação em {a['nome']}?", "Conte um pouco sobre o seu caso. Ele chega ao especialista da área, com todo o contexto.", "Falar com um especialista", nome_form)
    salvar(f"atuacao/{a['slug']}.html", layout(a["nome"], f"{a['nome']}: {a['resumo']} Asafe Gonçalves Advogados, Brasília/DF.", corpo, r, "atuacao", a["img"]))


def pagina_dr_asafe():
    r = ""
    corpo = f"""
    <section class="perfil">
      <div class="perfil__foto" aria-hidden="true"><img src="assets/img/advogado.webp" alt="" width="1920" height="1080"></div>
      <div class="wrap perfil__conteudo">
        <nav class="migalhas migalhas--esq" aria-label="Você está em"><a href="index.html">Início</a><span aria-current="page">Dr. Asafe Gonçalves</span></nav>
        <h1 class="perfil__nome">Dr. Asafe Silva Gonçalves</h1>
        <p class="perfil__cargo">Advogado em Direito Tributário e Relações Governamentais</p>
        <p class="corpo corpo--claro">Acompanha políticas públicas nos três Poderes e assessora empresas e o terceiro setor em temas tributários e de compliance.</p>
        <button class="btn btn--ouro" data-abrir-form>Agendar uma conversa</button>
      </div>
    </section>

    <section class="secao">
      <div class="wrap duas-colunas">
        <h2 class="titulo">Trajetória</h2>
        <div>
          <p class="corpo">Com formação que une Direito e Contabilidade, o Dr. Asafe atua na interseção entre a técnica tributária e o diálogo institucional. Monitora políticas públicas nos três Poderes e estrutura programas de compliance para empresas e organizações do terceiro setor.</p>
          <p class="corpo">Sua atuação alcança startups, empresas de saúde, do mercado financeiro, de tecnologia e inovação, sempre com foco em segurança jurídica e resultado.</p>
        </div>
      </div>
    </section>

    <section class="secao secao--nevoa">
      <div class="wrap duas-colunas duas-colunas--topo">
        <div>
          <h2 class="titulo">Formação</h2>
          <ol class="linha-tempo">
            <li><strong>MBA em Gestão Fiscal e Tributária</strong><span>Live University</span></li>
            <li><strong>Certificação CPC-A em Compliance e Anticorrupção</strong><span>Legal, Ethics &amp; Compliance (LEC)</span></li>
            <li><strong>Especialista em Contabilidade e Planejamento Tributário</strong><span>Universidade de Brasília (UnB)</span></li>
            <li><strong>Especialista em Direito do Trabalho e Previdenciário</strong><span>PUC Minas</span></li>
            <li><strong>Especialista em Direito Tributário</strong><span>Instituto Brasileiro de Estudos Tributários (IBET)</span></li>
            <li><strong>Técnico em Contabilidade</strong><span>Instituto Monte Horebe (IMH)</span></li>
          </ol>
        </div>
        <div>
          <h2 class="titulo">Reconhecimentos</h2>
          <ul class="reconhecimentos">
            <li><strong>Membro da Comissão de Assuntos e Reforma Tributária</strong><span>OAB/DF</span></li>
            <li><strong>Diploma de mérito honroso pela atuação profissional</strong><span>OAB/DF</span></li>
            <li><strong>Título de Comendador</strong><span>Academia Latino-Americana de Ciências Humanas, 2016</span></li>
          </ul>
          <h3 class="subtitulo">Principais áreas</h3>
          <ul class="etiquetas etiquetas--links">
            <li><a href="atuacao/tributario.html">Tributário</a></li>
            <li><a href="atuacao/relacoes-governamentais.html">Relações Governamentais</a></li>
            <li><a href="atuacao/compliance.html">Compliance</a></li>
          </ul>
        </div>
      </div>
    </section>

    <section class="citacao">
      <div class="wrap">
        <blockquote>
          <p>Temos um compromisso ético com nosso país, e de amor com a nossa profissão.</p>
          <footer>Dr. Asafe Silva Gonçalves</footer>
        </blockquote>
      </div>
    </section>
"""
    corpo += faixa_cta("Converse com o Dr. Asafe e a equipe", "Agende um atendimento. A primeira consulta envolve análise técnica do seu caso.", "Agendar atendimento")
    salvar("dr-asafe.html", layout("Dr. Asafe Silva Gonçalves", "Conheça a trajetória do Dr. Asafe Silva Gonçalves, advogado em Direito Tributário e Relações Governamentais em Brasília/DF.", corpo, r, "dr-asafe", "advogado.webp", "pg-perfil"))


def pagina_blog():
    r = ""
    destaque = next(p for p in POSTS if p.get("destaque"))
    resto = [p for p in POSTS if p is not destaque]
    categorias = []
    for p in POSTS:
        if p["categoria"] not in categorias:
            categorias.append(p["categoria"])
    chips = '<button class="filtro ativo" data-filtro="todos" aria-pressed="true">Todos</button>' + "".join(
        f'<button class="filtro" data-filtro="{esc(c)}" aria-pressed="false">{c}</button>' for c in categorias)
    corpo = topo_pagina("Notícias e artigos", "Conteúdo jurídico em linguagem clara para ajudar você e sua empresa a decidir melhor.", "documentos.webp", [("Notícias", "")], r)
    corpo += f"""
    <section class="secao blog">
      <div class="wrap">
        <a class="destaque" href="blog/{destaque['slug']}.html">
          <div class="destaque__img"><img src="assets/img/{destaque['img']}" alt="" width="1920" height="800"></div>
          <div class="destaque__corpo">
            <p class="post__meta"><span class="post__cat">{destaque['categoria']}</span><time datetime="{destaque['iso']}">{destaque['data']}</time></p>
            <h2>{destaque['titulo']}</h2>
            <p>{destaque['resumo']}</p>
            <span class="destaque__ler">Ler artigo {ICONE_SETA}</span>
          </div>
        </a>

        <div class="blog__ferramentas">
          <div class="filtros" role="group" aria-label="Filtrar por tema">{chips}</div>
          <label class="busca">
            <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>
            <span class="sr">Buscar artigos</span>
            <input type="search" id="buscaBlog" placeholder="Buscar artigos" autocomplete="off">
          </label>
        </div>

        <p class="blog__contagem" id="blogContagem" aria-live="polite"></p>
        <div class="posts-grade" id="postsGrade">{''.join(cartao_post(p, r) for p in resto)}
        </div>
        <div class="blog__vazio" id="blogVazio" hidden>
          <p>Nenhum artigo encontrado para essa busca.</p>
          <button class="btn btn--linha-escura" id="limparFiltros">Limpar filtros</button>
        </div>
        <div class="blog__mais"><button class="btn btn--linha-escura" id="carregarMais" hidden>Carregar mais artigos</button></div>
      </div>
    </section>
"""
    corpo += faixa_cta("Tem uma dúvida sobre o seu caso?", "Os artigos orientam, mas cada situação é única. Fale com um advogado.")
    salvar("blog.html", layout("Notícias e artigos", "Artigos e notícias do Asafe Gonçalves Advogados sobre tributário, compliance, proteção de dados, societário e mais.", corpo, r, "blog", "documentos.webp", "pg-blog"))


def pagina_post(p, i):
    r = "../"
    area_form = CATEGORIA_AREA.get(p["categoria"], "Ainda não sei")
    relacionados = [x for x in POSTS if x is not p and x["categoria"] == p["categoria"]]
    relacionados += [x for x in POSTS if x is not p and x not in relacionados]
    relacionados = relacionados[:3]
    anterior = POSTS[i + 1] if i + 1 < len(POSTS) else None
    proximo = POSTS[i - 1] if i > 0 else None
    nav = '<nav class="artigo__navegacao" aria-label="Outros artigos">'
    nav += (f'<a class="anterior" href="{anterior["slug"]}.html"><span>Artigo anterior</span>{anterior["titulo"]}</a>' if anterior else "<span></span>")
    nav += (f'<a class="proximo" href="{proximo["slug"]}.html"><span>Próximo artigo</span>{proximo["titulo"]}</a>' if proximo else "<span></span>")
    nav += "</nav>"
    corpo = f"""
    <div class="leitura-progresso" aria-hidden="true"><span id="leituraBarra"></span></div>
    <article class="artigo">
      <header class="artigo__topo">
        <div class="wrap artigo__topo-inner">
          <nav class="migalhas" aria-label="Você está em"><a href="{r}index.html">Início</a><a href="{r}blog.html">Notícias</a><span aria-current="page">{p['categoria']}</span></nav>
          <a class="artigo__cat" href="{r}blog.html?tema={esc(p['categoria'])}">{p['categoria']}</a>
          <h1 class="artigo__titulo">{p['titulo']}</h1>
          <p class="artigo__sub">{p['resumo']}</p>
          <div class="artigo__meta">
            <img src="{r}assets/img/favicon.png" alt="" width="40" height="40">
            <span><strong>Equipe Asafe Gonçalves Advogados</strong><br><time datetime="{p['iso']}">{p['data']}</time>, {p['leitura']} min de leitura</span>
          </div>
        </div>
      </header>

      <div class="wrap artigo__capa"><img src="{r}assets/img/{p['img']}" alt="" width="1920" height="800"></div>

      <div class="wrap artigo__grade">
        <aside class="artigo__lateral">
          <div class="artigo__indice">
            <p class="artigo__lateral-titulo">Neste artigo</p>
            <ol id="indiceArtigo"></ol>
          </div>
          <div class="artigo__compartilhar">
            <p class="artigo__lateral-titulo">Compartilhar</p>
            <div>
              <a class="compartilhar" data-rede="whatsapp" href="#" target="_blank" rel="noopener" aria-label="Compartilhar no WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6z"/></svg></a>
              <a class="compartilhar" data-rede="linkedin" href="#" target="_blank" rel="noopener" aria-label="Compartilhar no LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 9.5V18M6.5 6v.01M10.5 18v-5a2.5 2.5 0 0 1 5 0v5M10.5 9.5V18"/></svg></a>
              <button class="compartilhar" data-rede="copiar" type="button" aria-label="Copiar link do artigo"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg></button>
            </div>
            <p class="copiado" id="copiado" role="status"></p>
          </div>
        </aside>

        <div class="artigo__conteudo" id="artigoConteudo">
{p['corpo']}
          <div class="artigo__aviso">Este conteúdo tem caráter informativo e não substitui a análise individual de um advogado.</div>

          <div class="artigo__cta">
            <div>
              <h2>Precisa de orientação sobre {p['categoria'].lower() if p['categoria'] != 'Atualidades' else 'este tema'}?</h2>
              <p>Conte o seu caso em poucos minutos. Ele chega ao advogado certo, com sigilo.</p>
            </div>
            <button class="btn btn--ouro" data-abrir-form data-area="{esc(area_form)}">Falar com um advogado</button>
          </div>

          {nav}
        </div>
      </div>
    </article>

    <section class="secao secao--nevoa">
      <div class="wrap">
        <div class="secao__topo">
          <h2 class="titulo">Leia também</h2>
          <a class="link-sub" href="{r}blog.html">Ver todos os artigos</a>
        </div>
        <div class="posts-grade">{''.join(cartao_post(x, r) for x in relacionados)}
        </div>
      </div>
    </section>
"""
    salvar(f"blog/{p['slug']}.html", layout(p["titulo"], p["resumo"], corpo, r, "blog", p["img"], "pg-artigo"))


def pagina_contato():
    r = ""
    corpo = topo_pagina("Contato", "Estamos em Brasília/DF e atendemos clientes em todo o Brasil.", "trabalho.webp", [("Contato", "")], r)
    corpo += """
    <section class="secao">
      <div class="wrap contato-pagina">
        <div>
          <h2 class="titulo">Fale com a nossa equipe</h2>
          <p class="corpo">O caminho mais rápido é o atendimento pelo WhatsApp: responda quatro perguntas e sua solicitação chega ao advogado certo, com todo o contexto.</p>
          <button class="btn btn--petroleo" data-abrir-form>Iniciar atendimento pelo WhatsApp</button>
          <ul class="canais">
            <li><span>Telefone</span><a href="tel:+556121931311">(61) 2193-1311</a></li>
            <li><span>WhatsApp</span><button type="button" data-abrir-form>(61) 99344-1878</button></li>
            <li><span>Endereço</span><a href="https://www.google.com/maps/search/?api=1&amp;query=SHS+Quadra+6+Conjunto+A+Bloco+A+Complexo+Brasil+21+Asa+Sul+Bras%C3%ADlia+DF" target="_blank" rel="noopener">SHS Quadra 6, Conjunto A, Bloco A, Salas 501 e 512<br>Complexo Brasil 21, Asa Sul, Brasília/DF<br>CEP 70316-102</a></li>
            <li><span>Redes</span><div><a href="https://www.instagram.com/asafegoncalvesadvogados" target="_blank" rel="noopener">Instagram</a> <a href="https://www.facebook.com/asafe.goncalves" target="_blank" rel="noopener">Facebook</a></div></li>
          </ul>
        </div>
        <div class="local">
          <img src="assets/img/leitura.webp" alt="" loading="lazy" width="1920" height="800">
          <div class="local__texto">
            <p class="local__nome">Complexo Brasil 21</p>
            <p>SHS Quadra 6, Conjunto A, Bloco A<br>Salas 501 e 512, Asa Sul, Brasília/DF</p>
            <a class="btn btn--linha" href="https://www.google.com/maps/search/?api=1&amp;query=Complexo+Brasil+21+SHS+Quadra+6+Asa+Sul+Bras%C3%ADlia+DF" target="_blank" rel="noopener">Abrir no Google Maps</a>
          </div>
        </div>
      </div>
    </section>

    <section class="secao secao--nevoa">
      <div class="wrap duas-colunas">
        <h2 class="titulo">Antes do primeiro atendimento</h2>
        <div class="faq__lista">
          <details><summary>A primeira consulta é gratuita?</summary><div><p>Não. A consulta inicial envolve análise técnica e orientação jurídica qualificada, por isso é remunerada. Em situações específicas, as condições podem ser diferentes, após avaliação prévia.</p></div></details>
          <details><summary>Meu caso será tratado com sigilo?</summary><div><p>Sim. O sigilo profissional é um dever do advogado previsto no Código de Ética da OAB.</p></div></details>
          <details><summary>Vocês atendem fora de Brasília?</summary><div><p>Sim, atuamos em todo o território nacional. Demandas fora do Brasil podem ser enviadas para avaliação.</p></div></details>
        </div>
      </div>
    </section>
"""
    salvar("contato.html", layout("Contato", "Fale com o Asafe Gonçalves Advogados: telefone (61) 2193-1311, WhatsApp e endereço no Complexo Brasil 21, Asa Sul, Brasília/DF.", corpo, r, "contato", "trabalho.webp"))


def pagina_canal():
    r = ""
    corpo = topo_pagina("Canal de relatos", "Um espaço seguro para relatar condutas que contrariem a ética, a lei ou nossas políticas.", "documentos-escuro.webp", [("Canal de relatos", "")], r)
    corpo += """
    <section class="secao">
      <div class="wrap duas-colunas">
        <h2 class="titulo">Ética, transparência e integridade</h2>
        <div>
          <p class="corpo">Mantemos um canal próprio para o relato de condutas irregulares envolvendo o escritório, seus profissionais ou parceiros. Todo relato é tratado com confidencialidade e analisado de forma independente.</p>
        </div>
      </div>
    </section>
    <section class="secao secao--sem-topo">
      <div class="wrap">
        <div class="servicos">
          <article><h3>Confidencialidade</h3><p>As informações são acessadas apenas pelas pessoas responsáveis pela apuração.</p></article>
          <article><h3>Anonimato opcional</h3><p>Você pode se identificar ou fazer o relato sem informar seu nome.</p></article>
          <article><h3>Não retaliação</h3><p>Não admitimos qualquer represália contra quem relata de boa-fé.</p></article>
        </div>
      </div>
    </section>
    <section class="secao secao--nevoa">
      <div class="wrap">
        <h2 class="titulo">Como funciona</h2>
        <ol class="etapas visivel">
          <li><span class="etapas__n">1</span><h3>Relato</h3><p>Descreva o fato com o máximo de detalhes possível.</p></li>
          <li><span class="etapas__n">2</span><h3>Análise</h3><p>A equipe responsável avalia o relato com independência.</p></li>
          <li><span class="etapas__n">3</span><h3>Apuração</h3><p>Os fatos são investigados e documentados.</p></li>
          <li><span class="etapas__n">4</span><h3>Medidas</h3><p>As providências cabíveis são adotadas.</p></li>
        </ol>
        <a class="btn btn--petroleo" href="https://conceptagencia.com.br/asafe/canal-de-denuncias/" target="_blank" rel="noopener">Fazer um relato</a>
      </div>
    </section>
"""
    salvar("canal-de-relatos.html", layout("Canal de relatos", "Canal de relatos do Asafe Gonçalves Advogados: confidencialidade, anonimato opcional e não retaliação.", corpo, r, "", "documentos-escuro.webp"))


def pagina_privacidade():
    r = ""
    corpo = topo_pagina("Política de privacidade", "Como tratamos os dados pessoais de quem acessa este site e entra em contato conosco.", "documentos.webp", [("Política de privacidade", "")], r)
    corpo += """
    <section class="secao">
      <div class="wrap texto-legal artigo__conteudo">
        <p class="lead">Esta política descreve como o Asafe Gonçalves Advogados trata dados pessoais, em conformidade com a Lei Geral de Proteção de Dados (Lei 13.709/2018).</p>
        <h2>Dados que coletamos</h2>
        <p>Ao usar o formulário de atendimento, você informa nome, telefone, cidade e um breve resumo do caso. Esses dados são usados exclusivamente para retornar o seu contato.</p>
        <h2>Finalidade e base legal</h2>
        <p>Tratamos os dados para atender à sua solicitação, com base no seu consentimento e nos procedimentos preliminares à contratação de serviços jurídicos.</p>
        <h2>Compartilhamento</h2>
        <p>Não vendemos nem compartilhamos seus dados com terceiros para fins comerciais. O contato pode ocorrer por aplicativos de mensagem escolhidos por você.</p>
        <h2>Seus direitos</h2>
        <p>Você pode solicitar acesso, correção ou exclusão dos seus dados a qualquer momento, pelos canais indicados na página de contato.</p>
        <h2>Sigilo profissional</h2>
        <p>As informações compartilhadas com o escritório também são protegidas pelo sigilo profissional previsto no Código de Ética da OAB.</p>
      </div>
    </section>
"""
    salvar("politica-de-privacidade.html", layout("Política de privacidade", "Política de privacidade do Asafe Gonçalves Advogados.", corpo, r, ""))


if __name__ == "__main__":
    print("Gerando páginas...")
    pagina_home()
    pagina_escritorio()
    pagina_atuacao()
    for area in AREAS:
        pagina_area(area)
    pagina_dr_asafe()
    pagina_blog()
    for i, post in enumerate(POSTS):
        pagina_post(post, i)
    pagina_contato()
    pagina_canal()
    pagina_privacidade()
    print("Pronto.")
