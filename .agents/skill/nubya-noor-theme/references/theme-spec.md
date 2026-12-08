# Especificação funcional do novo tema

## Arquitetura recomendada
Block theme WordPress, server-rendered, Gutenberg/Site Editor. Validar compatibilidade real antes de congelar. PHP somente quando hooks/consultas/recursos não puderem ser expressos com blocos. Não duplicar backend do negócio, não reutilizar layout antigo. Entregar tema instalável separado das skills, com style.css, theme.json, templates, parts, patterns, assets e funções necessárias. Usar text domain consistente e tradução de strings em PHP quando aplicável; conteúdo público inglês. Sem dependências externas por padrão.

## Rotas e critérios
| ID | Rota/template | Critérios essenciais |
|---|---|---|
| NN-01 | Header/footer | Identidade aprovada, links reais, navegação por teclado, menu mobile e busca, páginas legais existentes |
| NN-02 | front-page | 1 destaque real quando existir, recentes, descoberta por categorias reais, sem duplicação relevante, fallback 0/1 posts, sem falso trending |
| NN-03 | home | Índice de posts, paginação, respeitar settings Reading |
| NN-04 | single | H1 único, conteúdo preservado, autoria/data reais, mídia, headings, links, componentes comerciais, leitura mobile |
| NN-05 | page | conteúdo institucional editável, título e layout coerentes |
| NN-06 | archive | consulta herdada, título/descrição real, paginação, category/tag/author via fallback ou templates dedicados |
| NN-07 | search | consulta real, resultados, paginação e estado vazio; política de indexação explícita |
| NN-08 | 404 | status HTTP 404, busca/navegação útil, sem soft 404 |
| NN-09 | Hubs | conteúdo introdutório útil, subtemas reais, links e sem duplicação de taxonomia desnecessária |
| NN-10 | Editor | editar header/footer/templates/patterns, salvar/recarregar, exportar alterações, sem invalid blocks |

## Patterns e componentes
- Article cards/list item/featured; título/link/metadata real, fallback sem imagem, sem CTA duplicado.
- Editorial grid/recent posts; Query Loop e paginação; não esconder dados via JS. Tamanho condicionado à função e acervo.
- Article content: parágrafo, headings, figure, caption, blockquote, list, tabela, embed e sumário quando útil. Compatibilidade com blocos e HTML legado, sem CSS global que destrua layouts de artigo.
- Product card, shortlist, comparison table, disclosure: imagem/atributos e fonte reais, CTA claro, preço quando verificável, patrocinado marcado. Tabela mantém th/scope/caption e rolagem localizada com indicação quando necessário. Nada de nota/avaliação fake. Dados persistentes fora do tema.
- Related articles: taxonomia/editorial relevance e limite; esconder se não houver conteúdo, evitar repetição e atualizações N+1.
- Newsletter: somente com handler verificado, consentimento e privacidade; feedback real, não simular envio.
- Ads: desativados por padrão; componente reservado somente quando ativado e consentido. Testar vazio/preenchido sem deslocamento indevido. Não usar tags reais em fixtures.

## Aceitação visual
Não inventar categorias futuras na home enquanto vazias. Preservar publicações existentes. Uma primeira dobra com identidade + acesso rápido ao conteúdo, sem ocupar a tela inteira com slogan; avaliar mobile primeiro. Evitar layouts de jornal artificiais: grids seguem prioridade real e conteúdo existente. Avaliar com anti-slop-design, inclusive versões com título longo, imagem ausente e fontes bloqueadas.
