# Performance orientada a medição

## Métricas
Core Web Vitals bons: LCP <=2500 ms, INP <=200 ms, CLS <=0,1 no percentil 75 de visitas de campo, segmentadas por tipo de dispositivo. TTFB e FCP são diagnósticos, não CWV. Lighthouse é laboratório; TBT é proxy de bloqueio, não INP. CrUX/PageSpeed campo e RUM consentido são fontes distintas; baixa amostra = desconhecido, não zero. Medir URL/template, device, rede, CPU, browser, cache, versão, data e estado de ads. Repetir pelo menos três corridas comparáveis, guardar mediana e pior resultado; o gate da skill usa orçamento da mediana declarada, sem fingir medir campo.

## Orçamento
`policies/budgets.json` define limites iniciais ajustáveis em bytes decimais. HTML, CSS e JS do tema, fontes iniciais, imagem LCP, transferência total inicial e requisições são métricas distintas. Total inclui core, plugins e terceiros que carregam naquele perfil. Capture HAR com cache frio, sem rolar/interagir, até 5s após load (documente janela e timeouts); some tamanhos codificados efetivamente transferidos, se disponíveis. Use DevTools/Lighthouse/Playwright CDP quando HAR não fornecer dados confiáveis. Não use tamanho em disco como substituto do transferido. Se recurso não existe, zero pode ser legítimo; se não medido, null. Não comparar bytes comprimidos com descomprimidos. Orçamento de laboratório é escolha de engenharia, calibrar após baseline. Exceção exige justificativa, medida antes/depois, compensação e teste; não relaxar WCAG/funcionalidade.

## LCP
Identificar elemento LCP por página e viewport, não assumir que sempre é uma imagem. Se imagem crítica: `<img>`/`picture` descoberta no HTML, sem lazy, dimensões, srcset/sizes coerentes; use fetchpriority high só no candidato e quando necessário. Não pre-carregar todas as imagens. Se fundo CSS essencial, medir descoberta e preload responsivo apenas se benefício; preferir imagem HTML semântica. Diagnosticar TTFB, atraso de descoberta, download e atraso de render. Não esconder conteúdo esperando animação/fonte/JS. Não desabilitar otimizações nativas globalmente.

## INP
Reduzir long tasks, JS de terceiros, reflows, listeners excessivos e hidratação. Use links, forms, details, HTML/CSS nativos quando suficientes. Filtros complexos e componentes interativos justificam JS escopado, testes e fallback. Debounce quando apropriado, nunca atrasar feedback essencial. Teste navegação mobile, pesquisa, filtros, menu, formulário e cliques; medir INP em campo.

## CLS
Dimensões de imagens, vídeo e iframe; proporções previsíveis; fallback de fonte; não inserir banners acima de conteúdo já visível; reservar ads por breakpoint antes da requisição. Não colapsar slots com conteúdo adjacente visível de forma abrupta. Testar carregamento lento, erro de mídia, troca de fonte, ads preenchido/vazio, consentimento.

## CSS, JS, fontes
Theme.json e estilos de blocos primeiro; `wp_enqueue_block_style` com handle e path corretos, medir se on-demand na versão alvo (não assumir). CSS crítico pequeno, evitar duplicação e CSS de página em todas as rotas; não combinar tudo automaticamente em HTTP/2. Enqueue scripts apenas no contexto; estratégias defer/async dependem da ordem e versão, testar dependências. Não remover CSS core/JS de navegação sem auditoria. Fonte WOFF2 local licenciada, subconjuntos/variantes necessários, fallback coerente; preload apenas fonte realmente crítica, crossorigin quando necessário. Testar swap e CLS; não carregar biblioteca de ícones para dois ícones. Não prometer nota 100.

**Positivo:** corrigir atraso LCP medido, lazy em mídia secundária. **Negativo:** plugin de otimização ativando lazy em todas as imagens e removendo scripts indiscriminadamente. Compare antes/depois com mesma configuração e conteúdo.
