---
name: wordpress-blog-engineering
description: Projeta, implementa, otimiza, migra e audita blogs e publicações WordPress; use para temas de blocos ou clássicos, Gutenberg, performance, Core Web Vitals, SEO técnico, mídia, acessibilidade, segurança, cache, monetização, testes e manutenção. Escolha técnicas conforme contexto medido e preserve conteúdo, editor e integrações.
metadata:
  version: "1.0.0"
---

# WordPress Blog Engineering

## Missão
Entregar WordPress rápido, rastreável, acessível, editável e sustentável. Priorize resultados reais de leitores e da operação editorial, não uma nota Lighthouse isolada. Não publique, ative temas, instale plugins ou altere dados/infraestrutura de produção sem autorização explícita. Não invente métricas, testes, integrações ou conteúdo.

## Carregamento progressivo
Leia somente as referências necessárias, além do fluxo e dos gates quando executar implementação. Use `anti-slop-design` para decisões visuais e `nubya-noor-theme` quando o projeto for Nubya Noor, se instaladas. Esta skill é autônoma para outros blogs.

| Tarefa | Leia |
|---|---|
| Escolher arquitetura, tema e editor | `references/architecture.md` |
| Home, artigo, arquivos e conteúdo variável | `references/editorial-templates.md` |
| LCP, INP, CLS, recursos, CSS/JS/fontes | `references/performance.md` |
| Imagens, vídeos e ilustrações | `references/media.md` |
| SEO, taxonomia, indexação, links | `references/seo.md` |
| Monetização, anúncios, afiliados, consentimento | `references/monetization.md` |
| Cache, consultas, servidor, escala | `references/infrastructure.md` |
| Segurança, deploy e rollback | `references/security-release.md` |
| Decisões e cenários positivos/negativos | `references/decision-method.md`, `references/technique-catalog.md`, `policies/techniques.json` |
| Testes, evidências, release | `references/testing.md`, `assets/release-report.json` |
| Fontes técnicas | `references/research.md` |

## Workflow obrigatório
1. **Inventário antes de mudar.** Levante versão do WP/PHP, tipo de tema, plugins e suas responsabilidades, URLs, taxonomias, conteúdo, imagens, overrides de templates/estilos no banco, integrações e configuração de leitura. Identifique se o ambiente é local/staging/produção. Capture baseline com URLs e ambiente. Faça backup/exportação verificável antes de migração autorizada.
2. **Contrato técnico.** Defina objetivos, jornadas, templates, responsáveis por metadados/SEO/newsletter/ads, requisitos, perfis de teste, orçamentos e compatibilidade. Use `assets/technical-contract.md`. Escolha tema de blocos se o editor nativo for importante e a instalação suportar; não force arquitetura incompatível. Fixe schema pela versão instalada.
3. **Ponderação contextual.** Para otimizações relevantes consulte `policies/techniques.json`; fatos desconhecidos requerem verificação. `USE` autoriza, não obriga; `AVOID` sugere alternativa; `REVIEW` exige medição; `BLOCK` exige correção. Não adicionar Redis, bundlers, preload, CDN, cache de HTML ou plugin SEO por moda. Não contornar gates de segurança, integridade, acessibilidade ou função.
4. **Implementação incremental.** Use APIs/core e markup nativo antes de reconstruir funcionalidades. Separe apresentação do tema e dados permanentes de plugins/core. Use theme.json, partes, padrões, templates e CSS/JS específicos. Preserve URLs, links, metadados, autores, datas, conteúdo e integrações. Priorize caminhos sem JS para leitura/navegação. Faça testes antes/depois de cada alteração relevante.
5. **Auditoria.** Execute lint/schema, testes unitários da lógica, integração com WP real, E2E, inspeção visual e acessibilidade. Capture HTML e status HTTP efetivos, Lighthouse e HAR com configuração conhecida. Teste mobile, desktop, cache frio/quente e perfis com/sem ads quando aplicável. Verifique dados extremos, editor, rastreamento e rollback. Scripts do kit são triagem, não certificação.
6. **Release.** Preencha relatório com evidências reais. Falhas e testes obrigatórios não executados bloqueiam aprovação. Distinguir aprovação técnica em staging de métricas de campo pendentes. Não ativar/publicar sem autorização. Monitorar mudanças após implantação autorizada e registrar regressões. Nunca prometer desempenho antes de medir.

## Comandos (na raiz desta skill, Python 3.9+)
```sh
python -m unittest discover -s tests -v
python scripts/wp_policy.py cases examples/decision-cases.json
python scripts/wp_policy.py decide PERF-LCP examples/lcp-facts.json
python scripts/wp_audit.py theme examples/theme-fixture --wp-version 6.6
python scripts/wp_audit.py html examples/good.html --canonical https://example.test/guide/ --indexable --status 200 --lcp-id hero
python scripts/wp_audit.py budget examples/measurement-good.json --limits policies/budgets.json
python scripts/wp_audit.py release assets/release-report.json
```
O último comando deve falhar no relatório vazio. `examples/` contém fixtures, não templates aprovados para produção. Consulte README para formatos, códigos e limitações. Para tarefas de pesquisa não modifique a aplicação; para implementação autorizada entregue código e evidências, não somente plano.
