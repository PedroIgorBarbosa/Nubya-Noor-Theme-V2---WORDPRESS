# Gates específicos e migração Nubya Noor

## Critérios obrigatórios
- Identidade aprovada e decisão tipográfica registrada; não congelar fonte candidata sem validação do responsável.
- Todos templates e partes necessários, conteúdo e URLs preservados, blog editável no Site Editor, sem invalid blocks; política de indexação por rota.
- Componentes comerciais utilizáveis com conteúdo real, divulgação, rel sponsored; nenhuma alegação fictícia. Newsletter/ads apenas quando integrados; perfil ads off sem scripts ou slots vazios.
- Gates anti-slop (≥85, todas dimensões ≥4, requisitos obrigatórios PASS) e WordPress (integração WP real, segurança, acessibilidade, performance lab, SEO HTTP, backup/rollback etc.) aprovados. Campo desconhecido pode ficar pendente no staging; falha em campo requer revisão e não declarar meta atingida.
- Rubrica própria: desempenho/estabilidade 20, SEO/indexabilidade 20, experiência editorial 15, UI/identidade 15, editabilidade 10, acessibilidade 10, segurança 5, manutenção 5. Cada nota inteira 0–5, evidência concreta, mínimo 4/5 em cada e total ≥90. Peso interno proposto, não métrica científica.

## Performance targets
Campo p75: LCP <= 1800 ms, INP <= 150 ms, CLS <=0,05 como metas internas mais rigorosas; limites bons oficiais <=2500, <=200, <=0,1. Não confundir campo com laboratório. Perfis `policies/budget-mobile-ads-off.json` e `budget-desktop-ads-off.json` definem orçamento inicial (ajustar após medição). Para ads on medir novamente e criar limite por perfil. TBT lab proxy, não INP. Performance de tema não garante servidor ou plugins. Não declarar perfil ads on aprovado sem integração real.

## Migração
1. Backup verificável e plano de rollback incluindo uploads, DB, configs, versões e conteúdo criado depois do backup. Exportar URL/metadata/redirects/categorias/menus/estilos e inventário de integrações.
2. Clone restrito em staging, dados sensíveis minimizados. Não enviar e-mails nem publicar/servir ads reais; manter tema anterior intacto. Renderizar amostra representativa de artigos existentes, inclusive HTML customizado e afiliados.
3. Comparar status HTTP, title/canonical/robots/schema/links, taxonomia e conteúdo antes/depois. Corrigir redirects somente quando URL realmente mudar e autorizado. Preservar links/anchors de artigos legados.
4. Operador valida edição pelo painel e export; teste backup/restore e cache. Executar auditorias, guardar relatórios e screenshots. Não sobrescrever tema ativo, remover overrides do editor nem resetar DB automaticamente.
5. Rollout só com autorização, janela e rollback definidos. Monitorar erros, 404, indexação, CWV, navegação e monetização após ativação; evidência de campo só quando amostra suficiente. Reverter regressão crítica conforme acordo. Sem acesso, fornecer arquivos e runbook, marcar integração/migração como não executada.

`scripts/nubya_audit.py release` lê os relatórios das três skills; PASS significa checklist de staging preenchido e aprovado, nunca autorização para produção. O auditor não valida autenticidade de prints, URLs ou logs declarados. Os arquivos de `assets/` são templates vazios, não resultados reais.
