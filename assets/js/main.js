/* Asafe Gonçalves Advogados — interações */
(() => {
  const WHATSAPP = "5561993441878";
  const reduzMovimento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---------- Header: estado sólido, esconder ao rolar, progresso ---------- */
  const topo = $("#topo");
  const zap = $(".zap");
  let ultimoY = 0;
  const aoRolar = () => {
    const y = window.scrollY;
    const max = document.documentElement.scrollHeight - innerHeight;
    topo.classList.toggle("solido", y > 40);
    topo.classList.toggle("escondido", y > 600 && y > ultimoY && !$("#menu").classList.contains("aberto"));
    topo.style.setProperty("--progresso", max > 0 ? (y / max).toFixed(4) : 0);
    zap.classList.toggle("on", y > innerHeight * .55);
    ultimoY = y;
  };
  addEventListener("scroll", aoRolar, { passive: true });
  aoRolar();

  // Dica do botão flutuante aparece uma vez
  let dicaMostrada = false;
  addEventListener("scroll", () => {
    if (dicaMostrada || !zap.classList.contains("on")) return;
    dicaMostrada = true;
    zap.classList.add("dica");
    setTimeout(() => zap.classList.remove("dica"), 3800);
  }, { passive: true });

  /* ---------- Menu mobile ---------- */
  const menu = $("#menu");
  const toggle = $("#menuToggle");
  const fecharMenu = () => {
    menu.classList.remove("aberto");
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-label", "Abrir menu");
  };
  toggle.addEventListener("click", () => {
    const aberto = menu.classList.toggle("aberto");
    toggle.setAttribute("aria-expanded", String(aberto));
    toggle.setAttribute("aria-label", aberto ? "Fechar menu" : "Abrir menu");
  });
  $$("a, button", menu).forEach(el => el.addEventListener("click", fecharMenu));

  /* ---------- Revelações pontuais ---------- */
  const obsRevelar = new IntersectionObserver(entradas => {
    entradas.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("visivel"); obsRevelar.unobserve(e.target); }
    });
  }, { threshold: .25 });
  $$("[data-revelar], #etapas").forEach(el => obsRevelar.observe(el));

  /* ---------- Manifesto: palavra por palavra com a rolagem ---------- */
  const frase = $("[data-palavras]");
  if (frase) {
    frase.innerHTML = frase.textContent.trim().split(/\s+/)
      .map(p => `<span class="p">${p}</span>`).join(" ");
    const palavras = $$(".p", frase);
    const acender = () => {
      const r = frase.getBoundingClientRect();
      const inicio = innerHeight * .85, fim = innerHeight * .35;
      const t = Math.min(1, Math.max(0, (inicio - r.top) / (inicio - fim + r.height * .5)));
      const n = Math.round(t * palavras.length);
      palavras.forEach((p, i) => p.classList.toggle("on", i < n));
    };
    if (!reduzMovimento) { addEventListener("scroll", acender, { passive: true }); acender(); }
  }

  /* ---------- Parallax suave na foto do advogado ---------- */
  const fotoAdv = $(".advogado__foto img");
  const secAdv = $(".advogado");
  if (fotoAdv && !reduzMovimento) {
    const parallax = () => {
      if (innerWidth <= 920) { fotoAdv.style.setProperty("--par", "0px"); return; }
      const r = secAdv.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      const t = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
      fotoAdv.style.setProperty("--par", `${(-t * 60 - 40).toFixed(1)}px`);
    };
    addEventListener("scroll", parallax, { passive: true });
    parallax();
  }

  /* ---------- Áreas: prévia que segue o cursor ---------- */
  const previa = $("#previa");
  const previaImg = previa ? $("img", previa) : null;
  const indice = $("#indice");
  if (previa && indice && matchMedia("(hover: hover) and (min-width: 921px)").matches) {
    let alvoX = 0, alvoY = 0, x = 0, y = 0, rot = 0, ativo = false, raf;
    const animar = () => {
      const dx = alvoX - x;
      x += dx * .14; y += (alvoY - y) * .14;
      rot += (Math.max(-3, Math.min(3, dx * .04)) - rot) * .12;
      previa.style.setProperty("--x", `${x - 150}px`);
      previa.style.setProperty("--y", `${y - 250}px`);
      previa.style.setProperty("--r", `${rot.toFixed(2)}deg`);
      if (ativo || Math.abs(dx) > .5) raf = requestAnimationFrame(animar);
    };
    indice.addEventListener("mousemove", e => {
      alvoX = e.clientX + 160; alvoY = e.clientY;
      if (!ativo) { ativo = true; cancelAnimationFrame(raf); raf = requestAnimationFrame(animar); }
    });
    indice.addEventListener("mouseenter", e => { x = alvoX = e.clientX + 160; y = alvoY = e.clientY; previa.classList.add("on"); });
    indice.addEventListener("mouseleave", () => { ativo = false; previa.classList.remove("on"); });
    $$(".indice__item", indice).forEach(item => {
      item.addEventListener("mouseenter", () => {
        const src = item.dataset.img;
        if (previaImg.getAttribute("src") !== src) {
          previaImg.style.opacity = 0;
          setTimeout(() => { previaImg.src = src; previaImg.style.opacity = 1; }, 140);
        }
      });
    });
    // pré-carrega as imagens
    $$(".indice__item", indice).forEach(i => { const im = new Image(); im.src = i.dataset.img; });
  }

  /* ---------- FAQ com animação de altura ---------- */
  $$(".faq__lista details").forEach(d => {
    const sum = $("summary", d);
    sum.addEventListener("click", ev => {
      ev.preventDefault();
      if (d.open) {
        d.classList.remove("aberto");
        setTimeout(() => { d.open = false; }, reduzMovimento ? 0 : 450);
      } else {
        $$(".faq__lista details[open]").forEach(o => { o.classList.remove("aberto"); setTimeout(() => o.open = false, 450); });
        d.open = true;
        requestAnimationFrame(() => requestAnimationFrame(() => d.classList.add("aberto")));
      }
    });
  });

  /* =========================================================
     FORMULÁRIO DE QUALIFICAÇÃO
     ========================================================= */
  const modal = $("#modal");
  const form = $("#formAtendimento");
  const etapas = $$(".etapa", form);
  const trilha = $$("#trilha li");
  const btnAvancar = $("#btnAvancar");
  const btnVoltar = $("#btnVoltar");
  const navegacao = $("#navegacao");
  const sucesso = $("#sucesso");
  const progresso = $(".progresso");
  const progressoValor = $("#progressoValor");
  const progressoTexto = $("#progressoTexto");
  const TOTAL = etapas.length;
  let etapaAtual = 1;
  let ultimoFoco = null;
  let linkZap = "";

  const abrirModal = () => {
    ultimoFoco = document.activeElement;
    const pv = document.getElementById("previa"); if (pv) pv.classList.remove("on");
    modal.hidden = false;
    document.body.classList.add("travado");
    requestAnimationFrame(() => requestAnimationFrame(() => modal.classList.add("aberto")));
    setTimeout(() => {
      const foco = sucesso.hidden ? $(".etapa.ativa input", form) : $("#btnZapNovamente");
      (foco || $(".modal__fechar")).focus({ preventScroll: true });
    }, 350);
  };
  const fecharModal = () => {
    modal.classList.remove("aberto");
    document.body.classList.remove("travado");
    setTimeout(() => { modal.hidden = true; }, reduzMovimento ? 0 : 500);
    if (ultimoFoco) ultimoFoco.focus({ preventScroll: true });
  };
  document.addEventListener("abrir-atendimento", abrirModal);
  // Botões com data-area abrem o atendimento com o assunto já marcado
  const marcarArea = area => {
    const radio = $$('#formAtendimento input[name="area"]').find(r => r.value === area);
    if (radio) radio.checked = true;
  };
  $$("[data-abrir-form]").forEach(b => b.addEventListener("click", e => {
    e.preventDefault();
    if (b.dataset.area) marcarArea(b.dataset.area);
    abrirModal();
  }));
  $$("[data-fechar-form]").forEach(b => b.addEventListener("click", fecharModal));

  document.addEventListener("keydown", e => {
    if (modal.hidden) return;
    if (e.key === "Escape") fecharModal();
    if (e.key === "Tab") {
      const focaveis = $$('button:not([hidden]), a[href], input, textarea', $(".modal__caixa"))
        .filter(el => el.offsetParent !== null && !el.closest("[hidden]"));
      const primeiro = focaveis[0], ultimo = focaveis[focaveis.length - 1];
      if (e.shiftKey && document.activeElement === primeiro) { e.preventDefault(); ultimo.focus(); }
      else if (!e.shiftKey && document.activeElement === ultimo) { e.preventDefault(); primeiro.focus(); }
    }
  });

  const mostrarEtapa = (n, voltando = false) => {
    etapaAtual = n;
    etapas.forEach(et => {
      const ativa = Number(et.dataset.etapa) === n;
      et.classList.toggle("ativa", ativa);
      et.classList.toggle("volta", ativa && voltando);
    });
    trilha.forEach((li, i) => {
      li.classList.toggle("ativo", i + 1 === n);
      li.classList.toggle("feito", i + 1 < n);
    });
    progressoValor.style.setProperty("--p", n / TOTAL);
    progressoTexto.textContent = `${n} de ${TOTAL}`;
    btnVoltar.hidden = n === 1;
    btnAvancar.textContent = n === TOTAL ? "Enviar e abrir WhatsApp" : "Continuar";
    limparErros();
  };

  const limparErros = () => {
    $$(".erro", form).forEach(e => (e.textContent = ""));
    $$(".campo", form).forEach(c => c.classList.remove("invalido"));
  };
  const erro = (campo, msg) => {
    const el = $(`[data-erro="${campo}"]`, form);
    if (el) el.textContent = msg;
  };

  const valor = nome => {
    const el = form.elements[nome];
    if (!el) return "";
    if (el instanceof RadioNodeList) return el.value;
    return el.type === "checkbox" ? el.checked : el.value.trim();
  };

  const validar = n => {
    limparErros();
    if (n === 1 && !valor("perfil")) { erro("perfil", "Escolha para quem é o atendimento para continuar."); return false; }
    if (n === 2 && !valor("area")) { erro("area", "Escolha um assunto. Se não tiver certeza, marque “Ainda não sei”."); return false; }
    if (n === 3 && !valor("momento")) { erro("momento", "Escolha a opção que melhor descreve o momento do seu caso."); return false; }
    if (n === 4) {
      let ok = true;
      const nome = valor("nome");
      const tel = valor("whatsapp").replace(/\D/g, "");
      if (nome.split(/\s+/).filter(Boolean).length < 2) {
        erro("nome", "Informe nome e sobrenome."); $("#fNome").parentElement.classList.add("invalido"); ok = false;
      }
      if (tel.length < 10 || tel.length > 11) {
        erro("whatsapp", "Informe um número com DDD, por exemplo (61) 99999-9999."); $("#fZap").parentElement.classList.add("invalido"); ok = false;
      }
      if (!valor("consentimento")) { erro("consentimento", "Marque a autorização de contato para enviarmos sua solicitação."); ok = false; }
      if (!ok) { const inv = $(".campo.invalido input", form); if (inv) inv.focus(); }
      return ok;
    }
    return true;
  };

  // Avanço automático ao escolher nas etapas 1 a 3
  $$('input[type="radio"]', form).forEach(r => r.addEventListener("change", () => {
    const n = Number(r.closest(".etapa").dataset.etapa);
    if (n < TOTAL) setTimeout(() => { if (etapaAtual === n && validar(n)) { mostrarEtapa(n + 1); focarEtapa(); } }, 380);
  }));
  const focarEtapa = () => {
    const alvo = $(".etapa.ativa input:checked", form) || $(".etapa.ativa input", form);
    if (alvo) alvo.focus({ preventScroll: true });
  };

  btnAvancar.addEventListener("click", () => {
    if (!validar(etapaAtual)) return;
    if (etapaAtual < TOTAL) { mostrarEtapa(etapaAtual + 1); focarEtapa(); }
    else enviar();
  });
  btnVoltar.addEventListener("click", () => { if (etapaAtual > 1) { mostrarEtapa(etapaAtual - 1, true); focarEtapa(); } });
  form.addEventListener("submit", e => { e.preventDefault(); btnAvancar.click(); });
  form.addEventListener("keydown", e => {
    if (e.key === "Enter" && e.target.tagName === "INPUT" && e.target.type !== "checkbox") { e.preventDefault(); btnAvancar.click(); }
  });

  // Limpa o erro do campo assim que a pessoa corrige
  $$(".campo input, .campo textarea", form).forEach(el => el.addEventListener("input", () => {
    el.parentElement.classList.remove("invalido");
    const e = $(`[data-erro="${el.name}"]`, form);
    if (e) e.textContent = "";
  }));
  $("#fConsent").addEventListener("change", () => { $('[data-erro="consentimento"]', form).textContent = ""; });

  // Máscara de telefone
  const zapInput = $("#fZap");
  zapInput.addEventListener("input", () => {
    let d = zapInput.value.replace(/\D/g, "").slice(0, 11);
    if (d.length > 10) d = d.replace(/(\d{2})(\d{5})(\d{0,4})/, "($1) $2-$3");
    else if (d.length > 6) d = d.replace(/(\d{2})(\d{4})(\d{0,4})/, "($1) $2-$3");
    else if (d.length > 2) d = d.replace(/(\d{2})(\d{0,5})/, "($1) $2");
    else if (d.length) d = d.replace(/(\d{0,2})/, "($1");
    zapInput.value = d;
  });

  const enviar = () => {
    const dados = {
      nome: valor("nome"),
      whatsapp: valor("whatsapp"),
      cidade: valor("cidade"),
      perfil: valor("perfil"),
      area: valor("area"),
      momento: valor("momento"),
      resumo: valor("resumo"),
    };
    const protocolo = "AG-" + Date.now().toString(36).slice(-5).toUpperCase();
    const linhas = [
      "Olá! Vim pelo site do Asafe Gonçalves Advogados e gostaria de atendimento.",
      "",
      `*Nome:* ${dados.nome}`,
      `*WhatsApp:* ${dados.whatsapp}`,
      dados.cidade ? `*Cidade:* ${dados.cidade}` : null,
      `*Atendimento para:* ${dados.perfil}`,
      `*Assunto:* ${dados.area}`,
      `*Momento:* ${dados.momento}`,
      dados.resumo ? `*Resumo:* ${dados.resumo}` : null,
      "",
      `Protocolo: ${protocolo}`,
    ].filter(l => l !== null);
    linkZap = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(linhas.join("\n"))}`;
    $("#btnZapNovamente").href = linkZap;

    // Resumo
    const primeiroNome = dados.nome.split(/\s+/)[0];
    $("#sucessoTitulo").textContent = `Tudo certo, ${primeiroNome}!`;
    const itens = [["Protocolo", protocolo], ["Para", dados.perfil], ["Assunto", dados.area], ["Momento", dados.momento]];
    $("#sucessoResumo").innerHTML = itens.map(([k, v]) => `<dt>${k}</dt><dd>${escapar(v)}</dd>`).join("");

    // Abre o WhatsApp (gesto do usuário, não é bloqueado)
    window.open(linkZap, "_blank", "noopener");

    etapas.forEach(e => e.classList.remove("ativa"));
    navegacao.hidden = true;
    progresso.style.visibility = "hidden";
    trilha.forEach(li => { li.classList.remove("ativo"); li.classList.add("feito"); });
    sucesso.hidden = false;
    $("#modalTitulo").textContent = "Solicitação encaminhada";
    // reinicia animação do check
    sucesso.querySelectorAll("circle, path, .sucesso__brilho").forEach(el => {
      el.style.animation = "none"; void el.getBoundingClientRect(); el.style.animation = "";
    });
    sucesso.focus({ preventScroll: true });
  };

  const escapar = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  $("#btnRefazer").addEventListener("click", () => {
    form.reset();
    sucesso.hidden = true;
    navegacao.hidden = false;
    $("#modalTitulo").textContent = "Vamos entender o seu caso";
    progresso.style.visibility = "";
    mostrarEtapa(1, true);
    focarEtapa();
  });

  mostrarEtapa(1);

  /* ---------- Ano ---------- */
  const ano = $("#ano");
  if (ano) ano.textContent = new Date().getFullYear();

  const semAcento = t => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

  /* =========================================================
     BLOG: filtro por tema, busca e "carregar mais"
     ========================================================= */
  const grade = $("#postsGrade");
  if (grade && $("#buscaBlog")) {
    const posts = $$(".post", grade);
    const filtros = $$(".filtro");
    const busca = $("#buscaBlog");
    const contagem = $("#blogContagem");
    const vazio = $("#blogVazio");
    const mais = $("#carregarMais");
    const POR_PAGINA = 6;
    let tema = "todos", limite = POR_PAGINA;

    const aplicar = () => {
      const termo = semAcento(busca.value.trim());
      const visiveis = posts.filter(p =>
        (tema === "todos" || p.dataset.categoria === tema) &&
        (!termo || semAcento(p.dataset.busca).includes(termo)));
      posts.forEach(p => { p.hidden = true; });
      visiveis.slice(0, limite).forEach((p, i) => {
        p.hidden = false;
        p.style.animationDelay = `${Math.min(i, 5) * 60}ms`;
      });
      mais.hidden = visiveis.length <= limite;
      vazio.hidden = visiveis.length > 0;
      const filtrando = tema !== "todos" || termo;
      contagem.textContent = filtrando
        ? `${visiveis.length} ${visiveis.length === 1 ? "artigo encontrado" : "artigos encontrados"}`
        : "";
    };

    filtros.forEach(f => f.addEventListener("click", () => {
      tema = f.dataset.filtro; limite = POR_PAGINA;
      filtros.forEach(o => { o.classList.toggle("ativo", o === f); o.setAttribute("aria-pressed", String(o === f)); });
      aplicar();
    }));
    busca.addEventListener("input", () => { limite = POR_PAGINA; aplicar(); });
    mais.addEventListener("click", () => { limite += POR_PAGINA; aplicar(); });
    $("#limparFiltros").addEventListener("click", () => { busca.value = ""; filtros[0].click(); });

    // Tema vindo do link da categoria no artigo (?tema=...)
    const inicial = new URLSearchParams(location.search).get("tema");
    const alvo = inicial && filtros.find(f => f.dataset.filtro === inicial);
    if (alvo) alvo.click(); else aplicar();
  }

  /* =========================================================
     ARTIGO: índice, progresso de leitura e compartilhar
     ========================================================= */
  const conteudo = $("#artigoConteudo");
  if (conteudo) {
    const lista = $("#indiceArtigo");
    const titulos = $$(":scope > h2", conteudo);
    const slug = t => semAcento(t).replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
    titulos.forEach(h => {
      h.id = h.id || slug(h.textContent);
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.href = "#" + h.id;
      a.textContent = h.textContent;
      li.appendChild(a);
      lista.appendChild(li);
    });
    if (!titulos.length) $(".artigo__indice").hidden = true;
    const itens = $$("a", lista);
    const marcar = () => {
      let atual = titulos[0];
      titulos.forEach(h => { if (h.getBoundingClientRect().top < innerHeight * .3) atual = h; });
      itens.forEach(a => a.classList.toggle("ativo", !!atual && a.getAttribute("href") === "#" + atual.id));
    };

    // Progresso de leitura
    const barra = $("#leituraBarra");
    const progressoLeitura = () => {
      const r = conteudo.getBoundingClientRect();
      const t = Math.min(1, Math.max(0, (innerHeight * .4 - r.top) / r.height));
      barra.style.transform = `scaleX(${t.toFixed(4)})`;
      marcar();
    };
    addEventListener("scroll", progressoLeitura, { passive: true });
    addEventListener("resize", progressoLeitura);
    progressoLeitura();

    // Compartilhar
    const url = location.href.split("#")[0];
    const tituloPagina = $(".artigo__titulo").textContent.trim();
    $$(".compartilhar").forEach(b => {
      const rede = b.dataset.rede;
      if (rede === "whatsapp") b.href = `https://wa.me/?text=${encodeURIComponent(tituloPagina + " " + url)}`;
      if (rede === "linkedin") b.href = `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(url)}`;
      if (rede === "copiar") b.addEventListener("click", async () => {
        const aviso = $("#copiado");
        try { await navigator.clipboard.writeText(url); aviso.textContent = "Link copiado"; }
        catch (err) { aviso.textContent = "Não foi possível copiar o link"; }
        setTimeout(() => { aviso.textContent = ""; }, 2600);
      });
    });
  }
})();
