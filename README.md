# Asafe Gonçalves Advogados — proposta de redesign

Proposta de novo site institucional para o escritório Asafe Gonçalves Advogados (Brasília/DF), desenvolvida pela Concept Agência.

## Conceito

**Sobriedade e credibilidade.** Petróleo profundo com acentos dourados discretos, muito respiro e tipografia sem serifa, leve e formal. Os topos das páginas são mínimos: foto em tela cheia com véu escuro e conteúdo centralizado.

- **Paleta:** petróleo profundo `#072B35`, petróleo `#0F4452`, névoa mineral `#E7EDEB`, papel `#F7F9F8`, ouro de luz `#D2A768`.
- **Tipografia:** uma única família, Manrope. Títulos em peso 300, textos em 400 e rótulos em 500.

## Páginas

| Página | Arquivo |
| --- | --- |
| Início | `index.html` |
| O escritório | `escritorio.html` |
| Áreas de atuação | `atuacao.html` |
| Página de cada área (10) | `atuacao/<area>.html` |
| Dr. Asafe Gonçalves | `dr-asafe.html` |
| Notícias e artigos | `blog.html` |
| Artigo (9) | `blog/<artigo>.html` |
| Contato | `contato.html` |
| Canal de relatos | `canal-de-relatos.html` |
| Política de privacidade | `politica-de-privacidade.html` |

**Blog:** artigo em destaque, filtro por tema, busca sem acento e "Carregar mais".
**Artigo:** índice lateral que acompanha a leitura, barra de progresso, compartilhar (WhatsApp, LinkedIn, copiar link), resumo, chamada para o atendimento já com a área do tema marcada e navegação entre artigos.

## Formulário de qualificação (WhatsApp)

Popup em 4 etapas (para quem, assunto, momento e contato), com validação, máscara de telefone e consentimento LGPD. Ao enviar, abre o WhatsApp do escritório com a mensagem já resumida e um número de protocolo. A tela de confirmação traz o check animado e os botões **Abrir WhatsApp novamente** e **Refazer formulário**. Botões nas páginas de área e nos artigos abrem o formulário com o assunto já marcado.

Número configurado em `assets/js/main.js` (`WHATSAPP`).

## Como editar

As páginas são geradas a partir de um layout único (topo, rodapé e formulário compartilhados):

- `_src/dados.py`: textos das áreas de atuação e dos artigos do blog
- `_src/partes/`: rodapé e formulário
- `_src/paginas/home.html`: conteúdo da página inicial
- `_src/build.py`: layout e demais páginas

Depois de editar, gere as páginas novamente:

```bash
python _src/build.py
```

## Rodar localmente

```bash
python -m http.server 8000
```
