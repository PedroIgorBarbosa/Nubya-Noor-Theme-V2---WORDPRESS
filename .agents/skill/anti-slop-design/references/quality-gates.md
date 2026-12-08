# Gates de qualidade e evidências

A auditoria visual não é detector de IA. A aprovação exige uma boa solução para o briefing, além de conformidade técnica.

## Gate A — bloqueios de entrega

- [ ] Identidade aprovada preservada; nenhuma alteração arbitrária em tokens e fontes.
- [ ] Conteúdo verdadeiro ou fixtures explicitamente identificadas; nenhuma credencial, popularidade ou avaliação inventada.
- [ ] Navegação, links, formulários e controles essenciais funcionam; sem botões inertes.
- [ ] Nenhum erro crítico de build, renderização, console ou integração conhecido no escopo testado.
- [ ] Contraste WCAG AA: 4,5:1 para texto normal; 3:1 para texto grande (pelas definições WCAG); 3:1 para componentes/estados e gráficos quando o critério 1.4.11 se aplica. Considerar overlays, hover, foco e o fundo efetivo.
- [ ] Informação não depende só de cor; foco visível, teclado, nomes acessíveis, landmarks e ordem de leitura lógica.
- [ ] Reflow a 320 CSS px conforme WCAG 1.4.10, com exceções legítimas como tabelas bidimensionais; zoom de 200% e espaçamento de texto conforme critérios aplicáveis.
- [ ] Sem vazamento de dados, alteração de produção não autorizada ou quebra de segurança introduzida pela implementação.

## Gate B — revisão visual (heurística interna)

Pontuar 0–5 cada dimensão: 0 ausente, 1 grave, 2 fraca, 3 aceitável, 4 boa, 5 excelente. Exigir observação concreta por nota. A escala é própria, inspirada em pesquisa de estética e heurísticas, não é a aplicação psicométrica do VisAWI.

| Dimensão | Questão de revisão |
|---|---|
| Clareza e simplicidade | A tarefa principal aparece imediatamente? A página evita redundâncias? |
| Diversidade controlada | Existe variação intencional sem perder coerência? |
| Cor e identidade | Cores possuem função e suportam conteúdo variado? |
| Tipografia | Hierarquia, leitura, densidade e ritmo foram verificados? |
| Composição | Grid, alinhamento, proporções e espaços favorecem a leitura? |
| Acabamento | Imagens, estados e detalhes se mantêm consistentes? |
| Especificidade | O resultado pertence ao projeto ou poderia servir a qualquer marca com troca de logo? |

Meta interna sugerida: todas as dimensões >= 4. Se não houver ferramenta de renderização, marcar revisão visual como não executada, não atribuir nota fictícia. Corrigir falhas relevantes antes de entregar. Gates técnicos não podem ser compensados por nota estética.

## Gate C — cenários de teste

| Cenário | Evidência esperada |
|---|---|
| 320/375/768/1024/1440 px | Capturas ou inspeção real; ordem responsiva e ausência de overflow indevido |
| Navegação por teclado | Tab, Shift+Tab, Enter, Escape quando aplicável; foco e ordem |
| Conteúdo variável | 0, 1 e muitos posts; título longo; sem imagem; imagem de proporção atípica; lista extensa |
| Leitura e comércio | Artigo longo, tabela de comparação, preço, link de afiliado e aviso pertinente |
| Formulários | Validação, sucesso, erro, estados de envio; backend real ou fixture identificada |
| Fontes e mídia | Fonte indisponível, imagens lentas, espaço reservado, fallback |
| Acessibilidade | Auditoria automatizada se disponível + revisão manual; nenhuma alegação de conformidade total só por ferramenta |
| Desempenho | Métricas de laboratório com ambiente especificado; campo p75 quando disponível |
| WordPress | Sintaxe, schema compatível, templates, editor, consultas, categorias, busca, URLs, estados vazios e integração |

## Gate D — métricas

- LCP: meta <= 2,5 s; INP <= 200 ms; CLS <= 0,1 no p75 de campo. Distinguir teste sintético de experiência real.
- Rastrear navegação para artigos, uso de busca, cliques em guias e links de afiliados, leitura e retorno, quando houver analytics e consentimento adequados.
- Comparar alternativas com conteúdo e tráfego comparáveis; não atribuir causalidade à cor ou fonte sem teste adequado.

## Modelo de saída de auditoria

Para cada cenário: PASSOU / FALHOU / NÃO EXECUTADO, evidência, impacto, correção. Separar problemas reais de hipóteses. Reportar bloqueios, ambiente ausente, integrações não verificadas e escolhas que não foram explicitamente aprovadas.

## Extensão v2: release verificável

Aplicar primeiro os bloqueios Gate A. Depois, usar a rubrica global `scripts/design_policy.py audit`: composição (20), usabilidade (20), identidade (15), acabamento (10), acessibilidade (10), responsividade (10), desempenho (10), manutenibilidade (5). Notas 0–5 com evidência concreta. Meta interna: ≥85/100 e cada dimensão ≥4/5. Esta rubrica substitui a meta isolada de Gate B como decisão final; a revisão das sete questões de Gate B permanece checklist qualitativo. Não calcular notas fictícias; se não avaliadas, release permanece pendente. `assets/audit-report.json` é template não executado, não resultado. Para exceções de requisito que realmente não se aplica, registrar razão verificável, sem marcar teste não executado como PASS.

Rodar testes unitários e de integração do kit, depois os testes específicos da aplicação. Ver `references/frontend-engineering.md`. `scripts/browser_audit.py` é triagem DOM e viewport; contrastes complexos, foco efetivo, semântica profunda, estado funcional e desempenho exigem testes adicionais. Testes do kit não provam que a aplicação alvo passou. Revisar visualmente screenshots; comparar primeira dobra, página completa, conteúdo variável e fallback. Não promover fixtures a conteúdo real. Registrar PASS/FALHOU/NÃO EXECUTADO com ambiente e evidência por cenário.
