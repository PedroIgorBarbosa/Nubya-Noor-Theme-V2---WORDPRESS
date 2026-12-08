# Engenharia frontend e validação

## Implementação
- HTML semântico: landmarks, níveis de título coerentes, listas e tabelas apropriadas, links/botões nativos. Um H1 descritivo por página é política editorial, não requisito universal de conformidade WCAG.
- CSS por tokens primitivos/semânticos/componente. Evitar valores arbitrários repetidos, seletores conflitantes, hacks de especificidade e posicionamento absoluto para layout geral. CSS Grid/Flexbox, dimensões intrínsecas, minmax e gap. Permitir exceções locais justificadas.
- Responsividade pelo conteúdo, não apenas breakpoints de dispositivo. Testar 320/375/768/1024/1440/1920 CSS px quando aplicável, zoom real, texto ampliado, conteúdo longo, imagens ausentes e fontes bloqueadas. Tabela larga pode rolar em região própria com contexto acessível.
- Imagens: srcset/sizes quando suportados, dimensões/aspect-ratio reservados, alt adequado (vazio quando decorativo), lazy loading para fora da dobra, não atrasar imagem LCP. Testar recorte e direitos.
- JavaScript: evitar dependências desnecessárias; componentes reais e estados completos. Preferir comportamento nativo quando suficiente. Integrar com backend e tratar erros. Não confundir screenshot com implementação.
- WordPress: respeitar arquitetura e versão, theme.json como fonte de presets, templates reutilizáveis, Query Loop ou consultas reais, URLs e escaping apropriados, hooks e integrações. Testar no editor e frontend. Não misturar tema clássico e de blocos sem necessidade.

## Acessibilidade
WCAG 2.2 AA como alvo de projeto: texto normal 4.5:1; grande 3:1 conforme definição; 3:1 para informação visual não textual quando aplicável. Não usar cor como único sinal. Alvos 24×24 CSS px ou exceções WCAG 2.5.8, preferir 44×44 em controles importantes quando viável. Teclado, foco visível e não totalmente encoberto, nome/role/value, reflow a 320 CSS px com exceções legítimas, zoom 200%, espaçamento de texto, alternativas de mídia. Respeitar movimento reduzido; WCAG tem critérios específicos de pausas/flashes/animação, não confundir preferência com certificação AA. Contraste efetivo sobre imagens/gradientes requer análise de pixels e estados, não só hex.

## Desempenho
Metas Core Web Vitals de campo p75: LCP ≤2,5s, INP ≤200ms, CLS ≤0,1. Testes de laboratório são diagnósticos; não afirmar INP de campo por clique isolado ou substituir por TBT. Registrar dispositivo, rede, cache, método, URL, resultados. Testar fontes bloqueadas, imagens lentas e estados longos. Orçamento inicial de recursos deve ser calibrado com contexto (não impor número universal de KB). Reduzir CSS/JS não utilizado; evitar remover dependência necessária sem teste. Medir antes/depois com condições equivalentes.

## Níveis de testes
| Nível | Alvo | Exemplo |
|---|---|---|
| Unitário | Função pura/regra/token | Contraste, classificação, score, contrato, regras de exceção |
| Componente | Render e estado isolado | Chip selecionado, input inválido, botão disabled |
| Integração | Componentes e dados | Busca atualiza lista, vazio/limpar, formulário com backend de teste |
| E2E | Tarefa real | Abrir artigo, filtrar, comparar, enviar formulário em staging |
| Visual | Screenshot e revisão | Grid, peso, recorte, fontes, comparação antes/depois |
| Acessibilidade | Automatizado + manual | Semântica, axe se disponível, teclado, zoom, leitores de tela |
| Performance | Lab + campo | LCP/CLS lab, INP e p75 com dados reais |

As ferramentas incluídas não substituem testes do projeto. O auditor DOM é diagnóstico parcial; não verifica toda a WCAG, todos os links externos, intenções estéticas ou backend. Não afirmar conformidade ou desempenho em campo sem evidência. Executar gates e registrar NÃO EXECUTADO onde faltar ambiente.
