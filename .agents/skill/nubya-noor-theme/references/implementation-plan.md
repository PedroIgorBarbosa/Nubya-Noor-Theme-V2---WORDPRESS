# Plano de execução (tema novo)

Não começar pela home isolada. Cada fase é uma fatia com contratos, código, revisão visual, testes e evidências; paralelizar somente interfaces estáveis e arquivos independentes. Planejamento não substitui implementação quando solicitada.

| Fase | Resultado | Dependência / gates |
|---|---|---|
| F00 | Inventário e baseline, compatibilidade WP/PHP/plugins, backup e staging | autorização e acesso; nenhum deploy |
| F01 | Contrato de design e engenharia; tokens, fonte candidata aprovada para desenvolvimento, theme.json, ambiente/test harness | F00; decisões arquiteturais e brand |
| F02 | Header/footer/nav/search e editor; padrões globais | F01; navegação, teclado, edição |
| F03 | Single/page, componentes editoriais/comerciais e mídia | F01; leitura, conteúdo extremo, affiliate policy |
| F04 | Archive/home/search/404 e taxonomia | F02/F03; status/paginação/estados vazios |
| F05 | Front-page e descoberta editorial | F02–04; grid e dados reais, ausência de duplicidade |
| F06 | SEO/plugin, afiliados, newsletter/ads opcionais, cache | F00–05; integração e performance |
| F07 | Auditoria completa, correção, testes de regressão | F06; gates das 3 skills |
| F08 | Pacote do tema e runbook de edição/migração, staging e rollout autorizado | F07; backup, rollback, preserve URLs |

## Handoff para agentes
Cada tarefa deve conter objetivo, caminhos permitidos, arquivos e contratos que não pode alterar, entrada/fixture, critérios verificáveis, comandos de teste e artefatos esperados. Não duplicar tokens em vários módulos. Agente não deve modificar testes para acomodar regressão. Se falta integração, devolver bloqueio e alternativa sem fingir sucesso. Registrar arquivos modificados, testes executados e resultado, evidência visual e riscos. Coordenação mantém dependências/branch e integra somente depois de validação.

## Estrutura alvo (não criada por esta skill)
```
nubya-noor/
  style.css
  theme.json
  functions.php           # só se necessário
  templates/              # index, front-page, home, single, page, archive, search, 404
  parts/                  # header, footer; outras apenas se justificadas
  patterns/               # editoriais, comerciais e globais
  assets/fonts/           # WOFF2 licenciadas e licença
  assets/css/             # blocos específicos
  assets/js/              # interações justificadas
  inc/                    # lógica mínima de apresentação
  tests/                  # suíte do projeto (excluir do ZIP instalável se apropriado)
  README.md               # instalação/edição/rollback
```
Templates category/tag/author dedicados quando conteúdo exigir; caso contrário archive cobre, com testes explícitos. Usar screenshot.png real do tema para pacote final quando solicitado. Skills não vão no ZIP do tema para painel WordPress.
