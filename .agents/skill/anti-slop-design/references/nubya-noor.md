# Perfil de marca: Nubya Noor

## Escopo e decisões

Publicação digital com conteúdo editorial e comercial, inicialmente forte em beleza e skincare, com arquitetura preparada para outras categorias. O tema deve apoiar descoberta, leitura, comparação, links de afiliados e expansão do acervo.

Decisão confirmada pelo usuário: Ruby Red como assinatura, com branco e preto. Os três valores abaixo preservam a definição consolidada nesta conversa. Não substituir Ruby por Crimson automaticamente.

| Token | Hex | Papel |
|---|---|---|
| Paper / `paper` | #FFFFFF | Fundo principal, texto sobre Ruby quando necessário |
| Ink / `ink` | #181615 | Texto, marca e elementos estruturais |
| Ruby Red / `ruby-red` | #9B111E | Identidade, ação prioritária, links e detalhes funcionais |

Contrastes calculados com a fórmula WCAG estão em `../assets/nubya-contrast.txt`. Não usar Ruby como texto normal sobre Ink. Para links no corpo, usar sublinhado ou outra distinção não cromática. Separar cor de erro da assinatura por texto, ícone e semântica. Derivar cinzas e estados somente quando necessários. Não adotar Creme/Terracotta/Emerald da paleta antiga. Cores de categoria são opcionais e não substituem a assinatura da marca.

## Tipografia: proposta pendente de validação visual

- Source Serif 4 para manchetes e títulos; avaliar uso em corpo de artigo e marca tipográfica.
- Public Sans para interface, navegação, tabelas, preços e formulários; avaliar também corpo em comparativos.
- As duas famílias são recomendações da pesquisa anterior, não escolhas explicitamente aprovadas pelo usuário. Validar antes de congelar o novo tema. Manter as fontes existentes somente se solicitado ou exigido por integração.
- Remover JetBrains Mono de etiquetas decorativas. Não acrescentar terceira família apenas para produzir contraste estilístico.

## Direção artística

Editorial contemporânea com estrutura clara. Não imitar uma landing page de cosméticos nem um jornal denso por obrigação. Fotografia, títulos, curadoria e conteúdo devem construir riqueza visual. Preservar o idioma inglês nas páginas públicas salvo instrução diferente.

Larguras de referência herdadas: conteúdo 760 px e wide 1320 px. Ajustar medida tipográfica real e responsividade. Usar margens e ritmo consistentes. Evitar sombra, gradiente, raio grande, glassmorphism, cards inclinados e decorações sem função por padrão. Permitir exceção deliberada se o usuário pedir.

## Home: proposta de estrutura

1. Cabeçalho com identidade, categorias reais e busca funcional.
2. Destaque editorial de uma matéria real, com fotografia e título; artigos auxiliares apenas se reforçarem a descoberta.
3. Artigos recentes em composição que respeite importância e disponibilidade de imagens.
4. Guias de compra ou conteúdo por categoria conforme o acervo real; ocultar grupos vazios sem prejudicar navegação.
5. Newsletter somente se houver integração válida e consentimento apropriado.
6. Rodapé com navegação útil, política editorial, divulgação de afiliados, privacidade e contato, quando as páginas existirem.

Não criar 8 banners competindo entre si. Não repetir a mesma matéria em todas as seções. Não mostrar 'Trending', 'Most popular' ou 'Expert reviewed' sem fonte real. Não anunciar números de guias, especialistas ou testes sem comprovação.

## Tema WordPress novo

Preferir um tema de blocos nativo, caso a versão e as integrações existentes permitam. Verificar suporte a `theme.json` v3 (WordPress 6.6+); escolher a arquitetura antes de gerar arquivos. Se usar tema clássico, manter a arquitetura clássica coerente e utilizar os presets de `theme.json` quando compatíveis.

Para tema de blocos, incluir `style.css`, `theme.json`, `templates/index.html`, templates relevantes (front-page, home, single, page, archive, search, 404), partes header/footer, patterns necessários, e funções/recursos só quando justificados. Validar com WordPress real. Para conteúdo dinâmico, preferir Query Loop ou consultas apropriadas, em vez de links de busca fingindo ser páginas de categoria.

Não recriar as dependências do template antigo (stitch.css, efeitos decorativos, fontes externas e carrosséis) sem necessidade. Preservar funcionalidade de integrações reais, mas não copiar formulário de newsletter sem verificar o handler, consentimento, nonce e processamento. Não ativar tema sem autorização; fornecer instalação reversível e validação em ambiente de testes.

## Critérios específicos

- Três cores fundamentais mantidas; novas extensões explicitamente justificadas.
- Home com hierarquia de leitura clara e links reais, incluindo estado sem artigos.
- Templates para artigos, tabelas comparativas, arquivos e busca consistentes com a home.
- Conteúdo legível em 375 px e desktop 1440 px, sem overflow da página.
- Meta de desempenho: LCP <= 2,5 s, INP <= 200 ms e CLS <= 0,1 no percentil 75 de dados de campo quando disponíveis; testes de laboratório não comprovam desempenho real.
