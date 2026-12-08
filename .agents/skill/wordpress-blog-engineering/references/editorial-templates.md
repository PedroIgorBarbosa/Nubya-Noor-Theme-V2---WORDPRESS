# Sistema editorial e templates

Estruture a página pela tarefa, não por um hero obrigatório. Home: descoberta e acesso; artigo: resposta/entendimento; categoria: navegação e comparação; busca: recuperar informação; autor: autoria real; 404: recuperar navegação com status correto.

| Tipo | Elementos úteis | Evitar |
|---|---|---|
| Home | identidade, menu real, destaque selecionado, recentes, categorias com acervo, rodapé | banners repetidos, destaque falso, carrossel automático |
| Artigo | título, autoria/data reais, imagem quando útil, conteúdo, fontes, relacionados | intro longa genérica, sidebar esmagando texto, fake review |
| Guia comercial | resposta inicial, disclosure, shortlist/tabela, critérios, limitações | 10 botões acima da resposta, ranking inventado |
| Comparativo | atributos comparáveis, unidades, fontes, diferença de uso | estrelas sem avaliações reais |
| Review | método e evidência, prós/contras, público e limites | alegar teste próprio inexistente |
| Tutorial | sequência e instruções claras, mídia relevante | módulos artificiais de decoração |
| Arquivo | título/descrição, loop herdando consulta, paginação rastreável | listar todos os posts sem limite |
| Busca | consulta visível, resultados, vazio útil | filtros falsos ou zero sem recuperação |

Use Query Loop herdando main query para arquivos e busca; para recentes/home use consulta limitada por objetivo. Evite duplicar destaque na sequência; se core não suportar exclusão no contexto, escolha composição alternativa ou filtro de query especificamente escopado e testado. Não usar `offset` arbitrário em paginação. Use links de termos reais, não URLs de pesquisa como taxonomia. Não criar páginas vazias para categorias futuras. Categorias, tags e hubs têm responsabilidades distintas; não gerar taxonomia por keyword indiscriminadamente.

## Leitura
Medida inicial de 65–75ch, 17–20 px e line-height 1,6–1,75 são hipóteses de projeto, ajustar com fontes e leitura real. Não impor contagem fixa de palavras por linha. Headings semânticos, sumário quando navegação em conteúdo longo beneficia, tabelas com caption, th/scope e overflow localizado. Conteúdo acessível sem JS, sem depender de hover, sem ocultar informação crítica no mobile. Reserve media aspect-ratio quando apropriado e preserve legibilidade científica. Não inserir marketing falso, autor/estrelas sem evidência.

Testar 0, 1, N posts, título longo, imagem ausente/vertical, tabela larga, links afiliados, conteúdo legado de blocos HTML e shortcodes reais, comentário ativado/desativado, páginas profundas e textos ampliados. Compare saída do editor e front.
