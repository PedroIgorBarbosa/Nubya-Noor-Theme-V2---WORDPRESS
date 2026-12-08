# Validação e evidências

## Camadas de teste
| Camada | O que valida | Ferramenta |
|---|---|---|
| Estática | PHP lint, WPCS, schema theme.json fixado, block markup | PHP, PHPCS, jsonschema, WP parse_blocks |
| Unitária | funções puras: classificação, normalização, regras de apresentação; mocks não provam WP real | PHPUnit / unittest / JS test runner conforme stack |
| Integração | hooks, consultas, templates, render, nonce/capability, persistência plugin | WordPress PHPUnit suite em DB descartável |
| Conteúdo | posts longos, mídia, tabelas, galerias, comentários | Theme Unit Test Data (fixtures/manuais, não PHPUnit) |
| E2E | menu, busca, paginação, editor, formulário real/sandbox | Playwright Chromium/Firefox/WebKit |
| A11y | contraste, landmarks, nomes, teclado, reflow, zoom, foco | axe-core + revisão manual, WCAG 2.2 AA |
| Performance | LCP/CLS/TBT lab, waterfall, orçamento de bytes, cold/warm; INP em campo | Lighthouse CI, DevTools, HAR, CrUX/RUM |
| SEO | HTTP status, headers, canonical, robots, sitemap, links, schema | crawler e HTML real, Rich Results Test |
| Operação | cache privacy/invalidation, backup/restore, regressão de URLs | staging, logs, testes autorizados |

Nunca usar a existência de um teste como prova de execução. Os scripts desta skill verificam decisões e triagem estática, não substituem integração. `wp_audit.py theme` checa estrutura/JSON/compatibilidade básica, não valida schema completo nem blocos; usar schema fixado e WP real. `html` verifica HTML bruto com parâmetros explícitos; não mede layout, contraste, links remotos, resposta real, header robots ou semântica profunda. Fornecer status real e canonical esperado do inventário; sem status, gate fica REVIEW. `budget` avalia valores medidos declarados; não coleta métricas. `release` valida relatório, não autentica evidência; reviewer verifica artefatos. Fixtures negativas devem falhar pelos motivos corretos.

## Matriz mínima
- 320/375/768/1024/1440/1920 CSS px; zoom 200%; reflow 320 conforme WCAG, tabelas com scroll localizado; teclado e reduced motion. Teste mobile com DPR e rede limitada. Verificar títulos longos, 0/1/muitos posts, ausência de imagem e fontes indisponíveis, categorias vazias, busca vazia, paginação, 404 e páginas legais reais.
- Compatibilidade editor: salvar, recarregar, editar título/estilo/menu, exportar template, nenhum invalid block, front consistente; overrides no banco explicitamente tratados.
- SEO: URLs antigas e novas, canonical único/correto, status/redirect, robots HTTP e HTML, paginação, sitemap e conteúdo essencial renderizado; não aplicar indexable a busca quando contrato diz noindex.
- Integrações: newsletter, afiliados, SEO, consentimento, analytics, ads conforme inventário. Simular falhas e no-fill com fornecedor sandbox. Cache HIT/MISS, publicação/update, visitantes anônimos e usuários autenticados, privacidade e invalidação.
- Performance: guardar reports e HAR, repetir no mínimo 3 corridas comparáveis por template/profile, documentar mediana/pior caso e ambientes; lab não equivale a p75 campo. Campo ausente => pendente explícito; não bloquear staging só por falta de amostra, mas não alegar meta real atingida.

## Gates de release
`policies/release-gates.json` define obrigatórios. `assets/release-report.json` é template NOT_RUN. PASS exige evidência e verificação pelo responsável; FAIL ou NOT_RUN obrigatório bloqueia aprovação. N/A permitido somente gate opcional com motivo verificável (ads/newsletter quando ausentes; nunca A11y/SEO/segurança). Staging approval não ativa produção. Métricas de campo são relatório separado: `field_status` UNKNOWN/PASS/FAIL; FAIL não permite declarar metas de campo atingidas, exige plano de correção e decisão explícita antes de rollout. Não autoaprovar produção. Para perfil Nubya Noor, também executar rubrica anti-slop e release específico de 90/100.
