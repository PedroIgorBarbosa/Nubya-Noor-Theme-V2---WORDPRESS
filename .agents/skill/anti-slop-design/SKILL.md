---
name: anti-slop-design
description: Planeja, projeta, implementa e audita frontends finais (web, WordPress, e-commerce, apps, dashboards, páginas e componentes) com identidade visual, tipografia, composição, UI, UX, interação, acessibilidade e desempenho intencionais. Use quando criar, reformular, corrigir ou revisar design, especialmente para evitar AI slop, padrões genéricos e interfaces simuladas. Pondere o contexto antes de usar ou evitar cada elemento; valide com exemplos, testes e evidências.
metadata:
  version: "2.0.0"
---

# Anti-Slop Design v2

## Missão e princípios
Entregar a interface funcional e específica ao projeto, não reproduzir automaticamente uma estética. Originalidade não exige sacrificar convenções de usabilidade. Minimalismo, maximalismo, editorial, SaaS, Bento, serifa, roxo, sombra e movimento podem ser adequados. Não classificar autoria por aparência. Use a skill como procedimento, não como texto para mostrar na interface. Preserve requisitos explícitos, conteúdo real, idioma, integrações e decisões de marca. Não invente dados nem publique/ative/alterar produção fora do escopo autorizado.

## Carregamento progressivo
Leia este arquivo primeiro. Consulte apenas o módulo relevante à tarefa; decisões compartilhadas são reutilizáveis. Para qualquer componente de risco ou decisão estrutural, leia `references/decision-method.md` e a ficha relevante de `references/element-catalog.md` (ou a regra em `policies/element-rules.json`). Para auditoria final, leia `references/quality-gates.md` e `references/frontend-engineering.md`.

| Tarefa | Referência |
|---|---|
| Cor, tokens, identidade | `references/visual-identity.md` |
| Fontes, escala, leitura | `references/typography.md` |
| Grid, hierarquia e estrutura de páginas | `references/layout-composition.md` |
| UI, composição, condições de uso | `references/element-catalog.md` |
| UX, arquitetura da informação, motion | `references/ux-interaction.md` |
| HTML, CSS, JS, acessibilidade, performance, testes | `references/frontend-engineering.md` |
| Decisões e exceções ponderadas | `references/decision-method.md` |
| Testes e release | `references/quality-gates.md` |
| Base de pesquisa e limites | `references/research.md` |
| Nubya Noor (obrigatório no projeto) | `references/nubya-noor.md` |
| Exemplos comparativos e testes | `examples/README.md`, `tests/`, `README.md` |

## Workflow obrigatório

### 1. Contexto
Identificar público, problema, tarefa primária, conteúdo disponível, tipo de página, plataforma, arquitetura, integrações, requisitos e restrições. Inspecionar o que existe. Se falta detalhe não bloqueante, documentar premissa reversível. Não decidir cor/fonte aprovada novamente a cada rota.

### 2. Direção e contrato
Mapear conteúdo essencial, secundário e utilitário antes de estilizar. Selecionar grid pelo conteúdo (manuscrito, modular, colunas, hierárquico, split). Comparar 2–3 alternativas para decisões novas de alto impacto, com o mesmo conteúdo. Estabelecer identidade, hierarquia, tokens, navegação, estados, acessibilidade, responsividade e orçamento de desempenho. Usar `assets/design-contract.md` para humanos ou `assets/design-contract.json` para validação. Não inventar estatísticas, rankings, avaliações, credenciais ou conteúdo de produção. Justificar escolhas e remover elementos redundantes.

### 3. Ponderar elementos
Para escolhas importantes e padrões de risco, aplicar regras do catálogo. Um elemento precisa de finalidade real. Verificar requisitos globais; avaliar condição mínima, benefícios e riscos. Use `scripts/design_policy.py decide` ou a tabela manual equivalente. Fatos desconhecidos não são falsos nem aprovados. Resultado USE autoriza, não obriga. REPLACE exige alternativa; AVOID recomenda retirar; REVIEW exige esclarecer/validar; BLOCK exige corrigir/remover. Exceção estética apenas a AVOID, com todos os fatos conhecidos, restrições aprovadas, justificativa, autoridade, mitigação e teste. Nunca excepcionar acessibilidade, segurança, integridade ou função. Registrar evidência/premissa, alternativa e escopo; não burocratizar cada propriedade CSS. Se usar contrato JSON, executar `contract` antes de construir e após implementação.

### 4. Implementar
HTML semântico e CSS com tokens e layouts intrínsecos, reutilização proporcional, responsividade e interações reais. Preferir 1–2 famílias tipográficas com papéis claros, fontes por licença e contexto; verificar fallback. Três cores-base quando adequadas, extensões semânticas com papel claro; validar contraste real e não depender só de cor. Não escolher paletas, fontes ou componentes por default do gerador. Usar imagens contextualizadas com dimensões, direitos e alt. Usar links para navegação e botões para ações. Estados de erro, vazio, carregando, sucesso, foco e teclado quando aplicáveis. Animação justificada, com alternativa de movimento reduzido. Em WordPress, respeitar versão, arquitetura e editor, consultas, URLs, escaping, hooks, theme.json e integrações. Preservar segurança e consentimento.

### 5. Testar e criticar
Rodar testes unitários, de componentes, integração e E2E do projeto conforme escopo; se criar novas regras/editar a skill, rodar os testes do kit. Renderizar em desktop/mobile com conteúdo real ou fixture explicitamente marcada; executar os testes de hierarquia (squint, grayscale, genericidade, container, stress de conteúdo), teclado, acessibilidade e performance. Usar auditor DOM de triagem e contraste quando disponíveis. Não afirmar que uma ferramenta automatizada prova WCAG ou estética; avaliar estados e condições que ela não mede. Comparar decisões após renderização; corrigir e retestar. Os exemplos deliberadamente ruins não devem ir para produção.

### 6. Release e evidências
Preencher relatório de `assets/audit-report.json`: sete gates obrigatórios, oito dimensões com notas 0–5 justificadas e resultado de testes. Rodar `scripts/design_policy.py audit`. Meta interna ≥85/100, todas dimensões ≥4, todos gates obrigatórios PASS. Falha crítica, evidência ausente ou teste obrigatório não executado não vira aprovação. Testes do kit verificam o kit, não a aplicação. Para ambiente indisponível, indicar limitação e comandos; entregar o trabalho possível sem alegar aprovação. Não publicar sem autorização.

## Comandos rápidos (raiz da skill; Python 3.9+)

```sh
python -m unittest discover -s tests -p 'test_unit*.py' -v
python scripts/design_policy.py cases examples/decision-cases.json
python scripts/design_policy.py decide LY-01 examples/hero-tradeoff.json
python scripts/design_policy.py contract examples/contract-example.json
python scripts/check_contrast.py '#9B111E' '#FFFFFF'
# Integração em navegador local: requer Playwright e Chromium.
python -m unittest discover -s tests -p 'test_browser*.py' -v
python scripts/browser_audit.py examples/good.html --widths 320 375 768 1440
# Preencha uma cópia do template de auditoria antes de executar:
python scripts/design_policy.py audit assets/audit-report.json
```

O último comando deve falhar no template vazio. `decide` pode retornar 1 para uma recomendação válida de não usar/revisar. Veja `README.md` para códigos de saída e execução completa. Não contorne falhas alterando os testes para aceitar uma interface quebrada.

## Entrega
Entregar arquivos funcionais, decisões/justificativas principais, testes de fato executados, evidências, bloqueios, limites e próximos passos. Em pedido de pesquisa ou auditoria sem implementação, não alterar arquivos de aplicação sem autorização. Em pedido de implementação, não parar apenas no plano.
