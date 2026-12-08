# Segurança, migração e operação

- Use APIs WordPress, sanitização/validação de entrada e escaping contextual tardio (`esc_html`, `esc_attr`, `esc_url`, `wp_kses_post` quando apropriado). Não escapar HTML de bloco inteiro como texto; não exibir HTML arbitrário de usuário. SQL preparado ou API de consulta. Não confiar em nonce como autenticação/autorização: verificar capability/ownership e contexto. CSRF, XSS, IDOR, uploads e URLs externas exigem controles apropriados.
- REST endpoints com permission_callback e autorização server-side; webhooks com assinatura/replay protection conforme serviço. Segredos fora do tema/Git, logs sem tokens ou PII. Não desabilitar atualizações, plugins de segurança, headers ou debug indiscriminadamente.
- Inventariar dependências e licenças, `composer audit`/`npm audit` se usados, tratar advisories pelo risco. PHP lint e PHPCS/WPCS com configuração do projeto; false positives documentados, não suprimir tudo.

## Migração de tema
1. Exportar e verificar backup de banco, uploads, tema e configuração; garantir processo de restore. Capturar URLs, redirects, status, metadata, canonicals, robots, sitemap, menus, widgets, blocos legados, shortcodes, forms, analytics, Search Console e desempenho baseline. Não copiar segredos/PII para fixtures.
2. Clone local/staging com credenciais isoladas e acesso restrito; desativar envios reais, cobrança e anúncios; noindex não substitui autenticação. Implantar novo tema somente em staging autorizado; preservar o anterior.
3. Validar conteúdo intacto, links, blocos, editor, integrações, estilos e template overrides. Capturar diferenças. Validar release; rollback ensaiado com restauração, não apenas ZIP do tema. Backup e rollback devem considerar conteúdo publicado após snapshot.
4. Com autorização explícita, agendar troca, preservar URLs, configurar cache/purge, monitorar erros/404/indexação/receita/desempenho. Se regressão crítica, rollback conforme plano aprovado. Não apagar tema antigo ou opções automaticamente.

WP-CLI de inventário somente em ambiente autorizado: `wp core version`, `wp theme list`, `wp plugin list`, `wp option get show_on_front`, `wp option get page_on_front`, `wp option get page_for_posts`, `wp option get permalink_structure`. Inspecione resultados e não exporte credenciais. Não execute `wp theme activate`, `wp db import`, `wp search-replace`, `wp cache flush` em produção sem permissão. Use dry-run para substituições e verifique serialização. A skill não concede acesso.
