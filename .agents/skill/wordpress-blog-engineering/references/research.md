# Referências técnicas

Consultadas na pesquisa da conversa e reconfirmadas em parte em 2026-12-08. Use a documentação da versão instalada antes de implementar; não trate recomendações como benchmark universal. Os limites internos, pesos e prioridades deste kit são propostas de engenharia.

- WordPress Theme Handbook: [Core concepts](https://developer.wordpress.org/themes/core-concepts/), [Templates](https://developer.wordpress.org/themes/templates/templates/), [Global settings/styles](https://developer.wordpress.org/themes/global-settings-and-styles/). Arquitetura, editor e arquivos.
- WordPress [theme.json guide](https://developer.wordpress.org/block-editor/how-to-guides/themes/global-settings-and-styles/), [v3 living reference](https://developer.wordpress.org/block-editor/reference-guides/theme-json-reference/theme-json-living/). v3 desde 6.6; fixar schema da versão alvo.
- WordPress [template editor](https://wordpress.org/documentation/article/template-editor/), [style hierarchy](https://developer.wordpress.org/themes/core-concepts/global-settings-and-styles/). Overrides salvos no banco têm precedência.
- WordPress [optimization](https://developer.wordpress.org/advanced-administration/performance/optimization/), [cache](https://developer.wordpress.org/advanced-administration/performance/cache/). Page/object/browser cache, CDN, infra e autoload; adaptar recomendações antigas ao protocolo atual.
- WordPress [wp_enqueue_block_style](https://developer.wordpress.org/reference/functions/wp_enqueue_block_style/), [wp_get_attachment_image](https://developer.wordpress.org/reference/functions/wp_get_attachment_image/). Enqueue e mídia responsiva.
- WordPress [Theme testing](https://developer.wordpress.org/themes/advanced-topics/theme-testing/). Fixtures e testes manuais.
- WordPress [security](https://developer.wordpress.org/apis/security/), [escaping](https://developer.wordpress.org/apis/security/escaping/). Controles contextuais.
- Google/web.dev [Core Web Vitals](https://web.dev/articles/vitals), [Optimize LCP](https://web.dev/articles/optimize-lcp/), [fonts](https://web.dev/articles/font-best-practices). Campo vs lab, prioridade e layout shift.
- Google Search Central [spam policies](https://developers.google.com/search/docs/essentials/spam-policies), [links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), [Article](https://developers.google.com/search/docs/appearance/structured-data/article). Rastreabilidade, conteúdo, marcação e afiliados.
- Google Publisher Tag [minimize layout shift](https://developers.google.com/publisher-tag/guides/minimize-layout-shift). Reserva de espaço de publicidade; aplicar também em outros sistemas quando adequado.
- W3C [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [ARIA APG](https://www.w3.org/WAI/ARIA/apg/). Critérios normativos e padrões de interação.
- Nielsen Norman Group [10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/). Usabilidade e interação; usar em conjunto com anti-slop-design.

Nenhum desses materiais garante receita, ranking ou pontuação de desempenho por escolher uma arquitetura específica. Use evidência em ambiente real.
