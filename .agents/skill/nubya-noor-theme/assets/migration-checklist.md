# Checklist de migração (não executado)

- [ ] Acesso e autorização para staging; produção não autorizada por esta lista.
- [ ] Backup restaurável e versionamento; plano de delta após snapshot.
- [ ] Inventário de URLs, status, metadata, redirects, posts, taxonomias, mídias, plugins, integrações, templates/estilos do banco.
- [ ] Staging restrito; integrações de envio/ads isoladas.
- [ ] Teste de import/ativação em staging, edição pelo painel, conteúdo e SEO comparados.
- [ ] Testes de cache, privacidade, segurança, acessibilidade e performance.
- [ ] Relatórios anti-slop, wordpress-blog-engineering e nubya-noor-theme aprovados em staging.
- [ ] Rollback ensaiado e responsável; janela autorizada explicitamente.
- [ ] Após rollout autorizado: verificar indexabilidade, links, 404, cache, integrações, logs, métricas de campo e receita.
