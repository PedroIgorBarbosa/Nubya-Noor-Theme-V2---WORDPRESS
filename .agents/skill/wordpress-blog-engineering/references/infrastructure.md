# Infraestrutura, cache e escalabilidade

Otimizar pela evidência: inventariar hosting, recursos, tráfego anônimo/autenticado, região, cache, PHP, MySQL/MariaDB, plugins, autoload, consultas lentas, picos e custos. Medir TTFB frio/quente, cache hit rate, tempo e quantidade de queries, CPU/memória, erros e latência de publicação. Não tratar contagem de queries isolada como prova de lentidão.

## Prioridades e decisões
1. Page cache para HTML público quando seguro; cache de assets versionados, compressão e OPcache quando disponíveis. Não cachear respostas privadas, previews, admin, ações POST, sessão/carrinho ou conteúdo personalizado sem chave e bypass corretos. Respeitar cookies/headers e variações de consentimento/localização. Teste dois usuários, logged-in/out e cache purge. Evitar múltiplos caches conflitantes e purgas globais a cada publicação.
2. CDN conforme distância e benefício, cache de mídia/assets; avaliar edge cache com as mesmas regras de privacidade/invalidação. Não mudar DNS/SSL/infra sem autorização.
3. Object cache persistente (Redis/Memcached) apenas quando benchmark indicar ganho; verificar hit/miss, memória, TTL, invalidação, isolamento, compatibilidade e falha do serviço. Transients podem expirar cedo; código deve recomputar, não tratá-los como persistência permanente.
4. Banco: bounded queries e paginação; evitar N+1 e meta_query complexas sem perfil; `WP_Query`, query principal, `wp_reset_postdata()` após loop customizado. `no_found_rows` apenas quando não precisa de total/paginação. Não desativar caches de metadados/termos se os usa. Autoload e slow queries: medir, identificar proprietário antes de alterar; não deletar dados desconhecidos. Rotina de backup restaurável, revisão e limpeza com autorização.
5. Busca externa/filas/infra distribuída só quando volume, relevância, latência ou operação justificarem custo. Cache frio/quente e fallback. Testes de carga apenas em ambiente autorizado, limites conservadores, nunca produção indiscriminadamente. Compare P95, throughput, taxa de erro, saturação e custo; não prometer capacidade sem teste.

**Positivo:** cache de página pública com invalidation por publicação. **Negativo:** cache indiscriminado de sessão, dados de usuário e nonce de formulário vencido. Verifique anonimato e fluxo real após cache HIT/MISS.
