# Composição, grid e arquitetura visual

## Antes de escolher o layout
Identificar o conteúdo primário, secundário, utilitário; definir o percurso principal de leitura/ação. O grid deriva da tarefa, não de um estilo. Aplicar agrupamento, proximidade, continuidade, similaridade, figura/fundo, contraste, equilíbrio, escala e alinhamento. Faça wireframe sem cor, confirme conteúdo real e teste visualmente com conteúdo extremo. Uma interface familiar pode ser distintiva em tratamento sem mudar convenções úteis.

| Contexto | Direção de partida | Evite automaticamente |
|---|---|---|
| Home editorial | Lead + conteúdo auxiliar + lista/grade com prioridades reais | Hero abstrato 100vh, cinco banners, falsa popularidade |
| Arquivo/categoria | Grid modular de itens equivalentes ou lista | Spans aleatórios, filtros que não filtram |
| Artigo | Uma coluna de leitura, sumário quando útil, figuras e tabelas | Texto estreito demais, sidebar que cobre conteúdo |
| Comparativo | Resumo da decisão + tabela de atributos + análise | Cards que dificultam comparação, preços sem unidade |
| Landing de oferta | Mensagem e ação claras, prova verdadeira | Três cards vazios, estatísticas e depoimentos fabricados |
| Dashboard | Visão de decisões, dados reais, ações e estados | KPIs ornamentais, gráficos decorativos, cards redundantes |
| Formulário/checkout | Sequência lógica, rótulos, validação, feedback | Distração, etapas artificiais e CTA concorrente |
| Portfólio/experiência | Trabalhos e linguagem visual específica, navegação previsível | Parallax/3D que impede acesso a projetos |

## Escolha do grid
Manuscrito para leitura prolongada; colunas para alinhamento flexível; modular para itens comparáveis; hierárquico quando prioridade é real; split para relação entre conteúdo e demonstração; assimétrico quando melhora ritmo e mantém ordem. Bento é um caso de grid hierárquico/modular, não um estilo obrigatório nem proibido. Usar dimensões intrínsecas, `minmax(0, 1fr)`, `min-inline-size:0`, breakpoints definidos pelo conteúdo. Não usar CSS order para criar discrepância entre ordem visual e teclado. Evitar `overflow:hidden` global para esconder defeitos.

## Ritmo e densidade
Não repetir todas as seções com a mesma altura, alinhamento e configuração. Ajustar espaço pelo vínculo semântico: menos dentro de grupos, mais entre grupos. Escalas iniciais como 4/8/12/16/24/32/48/64px são convenções, ajustar ao projeto; preferir tokens. Não exigir espaços excessivos em interfaces densas. Distinguir grupos por proximidade antes de introduzir caixas, bordas e fundo. Garanta que a primeira dobra mostre o conteúdo ou o próximo passo relevante, sem fixar uma altura universal.

## Leitura e teste visual
F-pattern é comportamento observado, não wireframe obrigatório. Facilitar layer-cake com títulos informativos. Grayscale: hierarquia sem depender da cor. Squint: atenção dominante é a pretendida? Container: retirar borda sem perda de informação? Genericity: trocar setor/marca revela ausência de especificidade? Não forçar originalidade a custo da usabilidade. Ver `element-catalog.md` para decisões e `quality-gates.md` para revisão.
