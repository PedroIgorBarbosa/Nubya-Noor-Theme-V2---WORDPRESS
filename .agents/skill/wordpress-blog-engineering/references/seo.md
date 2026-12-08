# SEO técnico e integridade editorial

Não confundir indexabilidade técnica com garantia de ranking. Atribua um único proprietário para title, canonical, robots, Open Graph, sitemap e JSON-LD. Preserve permalinks, redirects, metadados, autores e datas na troca de tema. Não reescrever slugs em massa. Não bloquear CSS/JS necessários para renderização. Staging protegido de indexação; não carregar noindex/robots de staging para produção. Robots.txt não é mecanismo confiável de remoção de URL já indexada; noindex exige que o crawler possa ler o sinal.

| Rota | Política inicial |
|---|---|
| Home, artigo publicado, hub/categoria útil | 200, canonical correto, indexável se conteúdo útil |
| Paginação de arquivo | links a páginas reais, canonical próprio em páginas distintas, status adequado |
| Busca interna | normalmente noindex, não inventar regra universal; validar plugin/necessidade |
| Tags, autor, arquivos pouco úteis | decidir caso a caso por conteúdo e duplicação |
| 404 | status HTTP 404 real, navegação útil, não redirect de tudo para home |
| URL antiga movida | redirect 301/308 para equivalente pertinente, evitar cadeia |
| Privado/preview/draft | controle de acesso, não confiar só em robots |

Links rastreáveis `<a href>`; âncoras informativas; evitar infinite scroll exclusivo sem URLs. Sitemap com URLs canônicas elegíveis, não publicar rascunhos/noindex; validar resposta do endpoint existente. Dados estruturados Article/BlogPosting quando aplicáveis, autor, data, imagem e headline coerentes com conteúdo visível. BreadcrumbList somente se representa navegação real. Product/Review/ratings apenas se apropriados e verificáveis; não gerar estrelas fictícias nem markup duplicado. Teste sintaxe JSON, Rich Results Test quando suportado, validar dados e elegibilidade humana. Um H1 principal por template é convenção editorial interna, não condição universal de ranking.

Afiliados: `rel="sponsored"` (ou sponsored nofollow); Google também aceita nofollow para qualificação, mas preferir sponsored. Não marcar links editoriais internos como sponsored. Divulgar relações comerciais ao leitor conforme jurisdição e termos de rede; não ocultar. Link direto para destino válido e rastreável; distinguir link editorial de link remunerado no modelo de dados.

Escala: hubs, subcategorias e links internos úteis, evitar conteúdo órfão. Atualizar de forma baseada em evidência, não alterar datas só para aparentar novidade. Produção em escala só quando cria valor original, revisão factual e fonte; política do Google contra scaled content abuse vale independentemente do método de criação. Não automatizar scraping de resultados sem permissão. Revisão humana/editorial e declaração transparente de metodologia, não simular testes próprios. Auditar Google Search Console com autorização; validar cobertura/canonical/robots/status e amostra de URLs antigas e novas antes/depois do deploy.
