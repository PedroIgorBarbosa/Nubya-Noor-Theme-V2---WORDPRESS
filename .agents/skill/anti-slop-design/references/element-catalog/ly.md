## LY-01 — Hero centralizado
**Função:** Apresentar uma mensagem ou tarefa única.

**Condições mínimas:** Há uma mensagem/tarefa dominante.

**Favorece:** (+3) Texto cabe em poucas linhas. (+2) A página apresenta um assunto, não um acervo.

**Desfavorece:** (−3) Há várias entradas de conteúdo igualmente relevantes. (−3) O hero adia acesso ao conteúdo principal.

**FAÇA:** Página de lançamento com uma manchete clara e ação específica.
**NÃO FAÇA:** Home editorial com frase abstrata, dois botões e tela inteira antes dos artigos.
**Alternativa:** Lead editorial, layout dividido ou busca em destaque.
**Verifique:** Na primeira dobra, identificar a tarefa e chegar ao conteúdo; testar títulos longos.
**Base:** Anthropic; Tuch; NN/g; heurística contextual

## LY-02 — Grid modular / cards equivalentes
**Função:** Comparar ou navegar itens de importância semelhante.

**Condições mínimas:** Itens têm papel e estrutura comparáveis.

**Favorece:** (+3) Grade acelera leitura ou comparação. (+2) Itens compartilham dados e estados.

**Desfavorece:** (−3) A grade esconde prioridades. (−2) Bordas, fundo e sombra duplicam agrupamento.

**FAÇA:** Catálogo com imagem, título, preço e ação consistente.
**NÃO FAÇA:** Home inteira convertida em doze cards com mesmo peso.
**Alternativa:** Lista, grade hierárquica ou grupos abertos.
**Verifique:** Comparar ordem e leitura, testar 0/1/muitos itens e conteúdo variável.
**Base:** Anthropic; NN/g; heurística contextual

## LY-03 — Grid hierárquico / assimétrico
**Função:** Expressar diferenças reais de prioridade.

**Condições mínimas:** Existe uma diferença editorial/funcional real entre itens.

**Favorece:** (+3) Área maior corresponde ao conteúdo mais importante. (+2) A variação melhora o percurso de leitura.

**Desfavorece:** (−3) Tamanhos diferentes não codificam prioridade. (−3) Ordem visual diverge da ordem lógica em mobile.

**FAÇA:** Reportagem principal maior e duas complementares menores.
**NÃO FAÇA:** Destaques aleatórios alternando tamanhos apenas para parecer criativo.
**Alternativa:** Grid regular com título de seção ou lista ordenada.
**Verifique:** Verificar leitura em escala de cinza, DOM e rearranjo mobile.
**Base:** NN/g visual hierarchy; heurística contextual

## LY-04 — Bento grid
**Função:** Agrupar módulos de dimensões intrínsecas diferentes.

**Condições mínimas:** Módulos têm conteúdo ou função que pede tamanhos diferentes.

**Favorece:** (+3) A composição facilita visão geral. (+2) Dimensões codificam prioridade ou função.

**Desfavorece:** (−3) Diferenças de tamanho são ornamentais. (−3) Blocos impõem cortes de conteúdo.

**FAÇA:** Painel com gráfico amplo, estado compacto e lista proporcional.
**NÃO FAÇA:** Cinco cards promocionais com spans sorteados e textos comprimidos.
**Alternativa:** Grid modular, lista ou dashboard por tarefas.
**Verifique:** Testar conteúdo longo, resize, ordem de teclado e visualização.
**Base:** NN/g; heurística contextual; associação à IA não estabelecida

## LY-05 — Layout de jornal / múltiplas colunas
**Função:** Apresentar acervo editorial denso com organização clara.

**Condições mínimas:** Acervo real exige apresentar vários conteúdos.

**Favorece:** (+3) Colunas refletem seções ou prioridades reais. (+2) Leitores conseguem escolher trajetórias.

**Desfavorece:** (−3) Colunas prejudicam comprimento de linha. (−2) Filetes decoram em vez de organizar.

**FAÇA:** Portal de notícias com lead e seções distintas.
**NÃO FAÇA:** Site de serviço com aparência de jornal só para fugir de SaaS.
**Alternativa:** Lead e lista ou grid de colunas mais amplo.
**Verifique:** Testar legibilidade, navegação de leitura e mobile.
**Base:** Anthropic; NN/g; heurística contextual

## LY-06 — Split layout
**Função:** Relacionar informação e evidência visual.

**Condições mínimas:** As duas áreas são complementares.

**Favorece:** (+3) A imagem/demonstração explica o texto. (+2) Tarefa principal continua visível.

**Desfavorece:** (−3) Imagem genérica não contribui. (−2) A repetição de splits cria ritmo mecânico.

**FAÇA:** Guia com imagem de técnica e explicação correspondente.
**NÃO FAÇA:** Seis seções alternadas de imagem stock e texto vago.
**Alternativa:** Uma coluna, figura com legenda ou conteúdo lado a lado pontual.
**Verifique:** Testar alinhamento, ordem mobile e significado da imagem.
**Base:** NN/g; heurística contextual

## LY-07 — Hero de tela inteira / grandes vazios
**Função:** Criar momento imersivo quando a experiência é o conteúdo.

**Condições mínimas:** A imersão é um objetivo explícito.

**Favorece:** (+3) A imagem/momento sustenta narrativa. (+2) Próxima ação está evidente.

**Desfavorece:** (−3) Acesso à tarefa principal atrasa. (−3) Espaço mascara falta de conteúdo.

**FAÇA:** Exposição digital com obra em destaque e acesso claro ao catálogo.
**NÃO FAÇA:** Blog com slogan de 10 palavras ocupando 100vh.
**Alternativa:** Hero de altura intrínseca e conteúdo visível.
**Verifique:** Testar viewport baixo, zoom, primeira dobra e scroll.
**Base:** Tuch; NN/g; heurística contextual

