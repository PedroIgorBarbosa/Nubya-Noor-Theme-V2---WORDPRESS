---
name: nubya-noor-theme
description: Desenvolve e valida o novo tema WordPress da Nubya Noor, uma publicação editorial multissetorial com afiliados. Use em tarefas de arquitetura, design system Paper/Ink/Ruby Red, templates Gutenberg, experiência de leitura, SEO, monetização, edição visual, migração e release. Coordena as skills anti-slop-design e wordpress-blog-engineering.
metadata:
  version: "1.0.0"
---

# Nubya Noor Theme

## Missão
Criar do zero um tema WordPress final, nativo, editável, rápido, escalável e editorial. A interface pública usa inglês salvo nova orientação. Preservar o acervo, URLs, metadata e integrações reais. Esta skill descreve como construir o tema, não é o próprio tema e não autoriza alteração do site ativo.

## Dependências e ordem
Leia esta skill, `references/brand-and-tokens.md`, e os SKILL.md de `anti-slop-design` e `wordpress-blog-engineering` (pastas irmãs no mesmo diretório de skills, ou localizar instalação equivalente). A primeira controla qualidade de design e decisão sobre elementos; a segunda controla engenharia WordPress. Para a tarefa, carregue apenas módulos necessários. Em conflito, requisitos explícitos do usuário e segurança prevalecem; o perfil Nubya Noor especializa orçamentos e identidade, não afrouxa gates técnicos. Se dependência faltar, informar e não declarar release aprovado. Nunca editar skills compartilhadas apenas para aprovar um tema.

| Tarefa | Documento |
|---|---|
| Cores, tipos, tokens, direção | `references/brand-and-tokens.md` |
| Escopo, rotas, padrões e critérios | `references/theme-spec.md` |
| Editar no painel, governar arquivo x banco | `references/editor-workflow.md` |
| Conteúdo comercial, pipeline e mídia | `references/editorial-and-revenue.md` |
| Backlog, sequência e handoffs | `references/implementation-plan.md` |
| Migração, gates e testes | `references/acceptance-and-migration.md` |
| Pesquisa e origem das decisões | `references/research.md` |

## Procedimento
1. **Discovery:** identificar ambiente e versão, tema ativo, plugins, URLs existentes, taxonomias, conteúdo e mecanismos de SEO, afiliados, newsletter, analytics e ads. Trabalhar em local/staging autorizado. Não presumir que tem credenciais nem que o antigo formulário funciona. Registrar incertezas. Não pesquisar arquivo antigo se a missão é criar do zero; analisar apenas contratos de conteúdo/integração necessários à compatibilidade.
2. **Fundação:** aplicar Paper #FFFFFF, Ink #181615, Ruby Red #9B111E aprovados. Fixar tokens, grid, escala e tipografia no theme.json. Source Serif 4 e Public Sans são candidatas, não aprovação final; testar em amostras representativas e pedir validação somente quando decisão irreversível ou release exigir. Usar fallback temporário documentado. Testar licença e WOFF2. Escolher block theme nativo se compatível (v3 a partir de WP 6.6). Fixar schema real. Tema não persiste dados permanentes.
3. **Desenvolver por fatias verticais:** header/nav/search/footer; artigo e componentes editoriais; arquivos e busca; home e descoberta; integrações; desempenho; migração. Cada fatia contém contratos, código, testes, screenshots e decisão registrada. Não criar interfaces falsas para preencher visualmente a home. Use conteúdo real ou fixture explicitamente marcada.
4. **Testar:** aplicar gates das duas skills. Criar testes antes ou junto da implementação. Renderizar 320/375/768/1024/1440/1920 px, testar teclado, conteúdo variável e salvar/editar no Site Editor. Testar SEO HTTP, metadata, cache, integração afiliada, perfis de monetização, segurança e orçamento. Medir CWV em laboratório e campo separadamente. Executar testes reais no WP alvo antes de aprovar.
5. **Release:** preencher três relatórios: anti-slop audit, WordPress release, Nubya rubric. `scripts/nubya_audit.py release` exige aprovação dos dois primeiros e ≥90/100 na rubrica do projeto, cada dimensão ≥4/5 e todos gates de projeto aprovados. Ads desativados não podem criar chamadas ou espaços vazios. Validar conteúdo e rollback. Autorização de ativação é independente da nota; sem ela entregue ZIP do tema quando solicitado, não ative.

## Comandos (a partir da raiz desta skill)
```sh
python -m unittest discover -s tests -v
python scripts/nubya_audit.py theme examples/theme-profile-fixture --wp-version 6.6
# Ao ter tema real, passe a pasta dele, não a fixture:
# python scripts/nubya_audit.py theme /path/to/nubya-noor --wp-version 6.6
# python scripts/nubya_audit.py release path/to/nubya.json --wp-report path/to/wp-release.json --design-report path/to/design-audit.json
```
O comando de tema checa contrato cromático e arquivos básicos; não prova editor, frontend ou acessibilidade. Os relatórios em `assets/` são templates pendentes. Consulte README e referências. Preserve a versão antiga da Anti-Slop Design no pacote; não sobrescreva arquivos de projeto sem revisar.
