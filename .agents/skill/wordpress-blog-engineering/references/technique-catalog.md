# Catálogo de decisões de engenharia

Use os fatos do motor de decisão, não a popularidade da técnica. Pesos internos; não são resultados científicos. Cada ficha inclui aplicação, contraexemplo e teste.

## ARCH-BLOCK — Tema de blocos

- **Fazer:** Site Editor com padrões reutilizáveis.
- **Não fazer:** Forçar blocos sem verificar plugin legado.
- Condições necessárias: `wp_compatible, integrations_compatible`.
- Bloqueios (true): `content_loss`.
- Pesos: `editor_priority` (+3), `core_blocks_fit` (+2), `legacy_constraints` (-3); limiar 2.
- Alternativa: Tema clássico/híbrido compatível.
- Validação: Salvar/editar/exportar templates no WP real.

## ARCH-HEADLESS — Headless

- **Fazer:** Distribuição multicanal comprovada.
- **Não fazer:** Headless apenas por moda.
- Condições necessárias: `preview_plan, seo_plan, maintainer_available`.
- Bloqueios (true): `content_loss`.
- Pesos: `measured_frontend_need` (+4), `multiple_channels` (+2), `budget_pressure` (-3), `editor_friction` (-2); limiar 2.
- Alternativa: Tema nativo SSR.
- Validação: Preview, SEO, cache e operação ponta a ponta.

## PERF-LCP — Priorizar imagem LCP

- **Fazer:** Uma imagem crítica sem lazy.
- **Não fazer:** Lazy em toda imagem ou high em todas.
- Condições necessárias: `lcp_image_identified, discoverable_html`.
- Bloqueios (true): `lazy_on_lcp, broken_image`.
- Pesos: `priority_delay_measured` (+3), `single_candidate` (+2), `competes_with_critical_assets` (-3); limiar 2.
- Alternativa: Corrigir descoberta/TTFB/render antes de preload.
- Validação: Trace por viewport, comparar LCP e waterfall.

## PERF-LAZY — Lazy loading de mídia

- **Fazer:** Lazy em fotos abaixo da dobra.
- **Não fazer:** Lazy no hero.
- Condições necessárias: `offscreen, space_reserved`.
- Bloqueios (true): `is_lcp, essential_hidden`.
- Pesos: `bandwidth_saving` (+3), `large_media` (+2), `scroll_delay` (-3); limiar 2.
- Alternativa: Carregamento normal / otimizar dimensões.
- Validação: Scroll, imagem visível, CLS.

## PERF-ASSET — CSS/JS por bloco ou template

- **Fazer:** CSS de tabela só no uso.
- **Não fazer:** Deregister core globalmente.
- Condições necessárias: `dependency_map, version_compatible`.
- Bloqueios (true): `breaks_control`.
- Pesos: `unused_bytes_measured` (+3), `conditional_use` (+2), `duplicates_css` (-2); limiar 2.
- Alternativa: Enqueue global pequeno e medido.
- Validação: HTML render, editor, waterfall.

## PERF-FONT — Preload de fonte

- **Fazer:** Preload único crítico.
- **Não fazer:** Preload 12 variantes.
- Condições necessárias: `font_licensed, above_fold_used`.
- Bloqueios (true): `wrong_url_or_cors`.
- Pesos: `font_delay_measured` (+3), `small_woff2` (+2), `competes_with_lcp` (-3); limiar 2.
- Alternativa: Fallback métrico e carregamento normal.
- Validação: Waterfall, CLS, fonte bloqueada.

## PERF-CDN — CDN

- **Fazer:** CDN mídia em público remoto.
- **Não fazer:** Cache edge de sessão.
- Condições necessárias: `invalidation_plan, cost_known`.
- Bloqueios (true): `private_cache_leak`.
- Pesos: `distance_latency` (+3), `origin_load` (+2), `operational_complexity` (-2); limiar 2.
- Alternativa: Cache local e ativos otimizados.
- Validação: TTFB/regiões, cache HIT/MISS.

## CACHE-PAGE — Page cache

- **Fazer:** HTML público com purge.
- **Não fazer:** Cache respostas autenticadas.
- Condições necessárias: `public_anonymous, bypass_configured, invalidation_plan`.
- Bloqueios (true): `private_cache_leak`.
- Pesos: `repeated_requests` (+3), `php_db_load` (+2), `dynamic_variants` (-2); limiar 2.
- Alternativa: Cache seletivo/assets.
- Validação: Dois usuários, publicação, HIT/MISS.

## CACHE-OBJECT — Redis/object cache

- **Fazer:** Cache persistente com benchmark.
- **Não fazer:** Instalar Redis sem medida.
- Condições necessárias: `hosting_support, invalidation_plan`.
- Bloqueios (true): `shared_private_keys`.
- Pesos: `db_bottleneck_measured` (+4), `repeat_queries` (+2), `memory_pressure` (-3), `budget_pressure` (-2); limiar 2.
- Alternativa: Otimizar consultas e page cache primeiro.
- Validação: Hit rate, tempo de queries, memória, falha.

## DB-QUERY — WP_Query limitado

- **Fazer:** Loop herdado de arquivo.
- **Não fazer:** posts_per_page=-1 no acervo.
- Condições necessárias: `query_scope_known, reset_postdata_if_needed`.
- Bloqueios (true): `breaks_pagination, unbounded_query`.
- Pesos: `bounded_results` (+3), `uses_native_api` (+2), `heavy_meta_query` (-2); limiar 2.
- Alternativa: Query principal/Query Loop.
- Validação: 0,1,N posts, paginação, query count.

## SEO-OWNER — Proprietário único de SEO

- **Fazer:** Plugin único de canonical.
- **Não fazer:** Tema + plugin com JSON-LD duplicado.
- Condições necessárias: `owner_identified, url_inventory`.
- Bloqueios (true): `duplicate_canonical, blocks_required_indexing`.
- Pesos: `plugin_integrates` (+3), `metadata_preserved` (+2), `migration_complexity` (-2); limiar 2.
- Alternativa: Preservar sistema atual e remover duplicidade.
- Validação: HTML/status/sitemap antes/depois.

## SEO-PAGINATION — Paginação rastreável

- **Fazer:** Links page/2.
- **Não fazer:** Infinite scroll único sem URL.
- Condições necessárias: `real_urls, distinct_content`.
- Bloqueios (true): `all_canonical_to_page1`.
- Pesos: `large_archive` (+3), `navigation_needed` (+2), `too_many_thin_pages` (-2); limiar 2.
- Alternativa: Arquivo consolidado ou paginação nativa.
- Validação: Rota p2/p3, links, canonical/status.

## SEO-SCHEMA — Article schema

- **Fazer:** BlogPosting com autor real.
- **Não fazer:** Fake ratings.
- Condições necessárias: `truthful_metadata, owner_identified`.
- Bloqueios (true): `invented_ratings, duplicate_markup`.
- Pesos: `article_content` (+3), `matches_visible` (+2), `unsupported_type` (-3); limiar 2.
- Alternativa: Markup simples/omitir schema inadequado.
- Validação: JSON-LD e Rich Results.

## MON-AFFILIATE — Link afiliado

- **Fazer:** Produto com rel sponsored.
- **Não fazer:** Preço e desconto fabricados.
- Condições necessárias: `real_destination, disclosure, network_terms_checked`.
- Bloqueios (true): `misleading_price, unqualified_paid_link`.
- Pesos: `commercial_intent` (+3), `useful_comparison` (+2), `distracts_reading` (-2); limiar 2.
- Alternativa: Link editorial/omitir preço.
- Validação: Links, sponsored, disclosure, data e fonte.

## MON-ADS — Slots de anúncio

- **Fazer:** Slot reservado abaixo da leitura inicial.
- **Não fazer:** Ads em overlay antes do texto.
- Condições necessárias: `integration_active, consent_configured, space_reserved`.
- Bloqueios (true): `covers_content, unauthorized_ads`.
- Pesos: `monetization_needed` (+3), `placement_validated` (+2), `cwv_regression` (-4), `interrupts_task` (-3); limiar 2.
- Alternativa: Adiar anúncio/posição abaixo da dobra.
- Validação: Fill/no-fill, consent, CLS, UX.

## MON-NEWSLETTER — Newsletter

- **Fazer:** Form com backend e consentimento.
- **Não fazer:** Form sempre retorna sucesso.
- Condições necessárias: `handler_verified, privacy_configured`.
- Bloqueios (true): `fake_success, pii_leak`.
- Pesos: `retention_goal` (+3), `valid_consent` (+2), `interrupts_reading` (-2); limiar 2.
- Alternativa: Omitir até integração real.
- Validação: Sucesso/erro reais, opt-out, cache.

## OPS-MIGRATION — Migração de tema

- **Fazer:** Migração reversível.
- **Não fazer:** Ativar direto em produção.
- Condições necessárias: `backup_verified, staging_validated, rollback_plan, authorization`.
- Bloqueios (true): `url_loss, content_loss`.
- Pesos: `editor_gain` (+3), `regression_tests_pass` (+3), `unresolved_overrides` (-4); limiar 2.
- Alternativa: Corrigir staging, adiar troca.
- Validação: Restore ensaiado, URL/metadata diff.

## OPS-SEARCH — Busca especializada

- **Fazer:** Motor externo por demanda medida.
- **Não fazer:** Elasticsearch sem tráfego/dados.
- Condições necessárias: `corpus_known, index_sync_plan`.
- Bloqueios (true): `private_data_indexed`.
- Pesos: `relevance_problem_measured` (+4), `latency_problem_measured` (+3), `budget_pressure` (-3), `ops_complexity` (-2); limiar 2.
- Alternativa: Busca nativa e taxonomia melhorada.
- Validação: Relevância, latência, sincronização.
