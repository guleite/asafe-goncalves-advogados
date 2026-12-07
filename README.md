# Asafe Gonçalves Advogados — proposta de redesign

Proposta de novo site institucional para o escritório Asafe Gonçalves Advogados (Brasília/DF), desenvolvida pela Concept Agência.

## Conceito

**Sobriedade e credibilidade.** Petróleo profundo com acentos dourados discretos, muito respiro e tipografia clássica. O hero é mínimo: foto em tela cheia com véu escuro e conteúdo centralizado.

- **Paleta:** petróleo profundo `#072B35`, petróleo `#0F4452`, névoa mineral `#E7EDEB`, papel `#F7F9F8`, ouro de luz `#D2A768`.
- **Tipografia:** Libre Caslon (serifa clássica de documentos jurídicos) para títulos, Schibsted Grotesk para textos e interface.

## Estrutura

1. Hero full width, centralizado, sobre foto do escritório
2. Manifesto que se ilumina palavra por palavra com a rolagem
3. O escritório e seus quatro pilares
4. Índice interativo das 10 áreas de atuação (prévia de imagem que segue o cursor; o clique abre o atendimento já com a área marcada)
5. Dr. Asafe Silva Gonçalves: formação e reconhecimentos
6. Diferenciais
7. Processo de atendimento em 4 passos
8. Saiu na mídia
9. Perguntas frequentes
10. Contato e rodapé

## Formulário de qualificação (WhatsApp)

Popup em 4 etapas (para quem, assunto, momento e contato), com validação, máscara de telefone e consentimento LGPD. Ao enviar, abre o WhatsApp do escritório com a mensagem já resumida e um número de protocolo; a tela de confirmação traz o check animado e os botões **Abrir WhatsApp novamente** e **Refazer formulário**.

Número configurado em `assets/js/main.js` (`WHATSAPP`).

## Rodar localmente

Site estático, sem build. Basta abrir o `index.html` ou servir a pasta:

```bash
python -m http.server 8000
```
