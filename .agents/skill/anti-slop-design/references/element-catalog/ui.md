## UI-01 — Card com superfície/borda
**Função:** Isolar unidade acionável ou informação que precisa de delimitação.

**Condições mínimas:** Limite visual representa unidade real.

**Favorece:** (+3) Item tem ações/estado próprios. (+2) Borda facilita localizar o grupo.

**Desfavorece:** (−3) Containers empilhados não adicionam informação. (−2) Bordas competem com conteúdo.

**FAÇA:** Card de reserva com detalhes e ação independente.
**NÃO FAÇA:** Parágrafo em card dentro de card dentro de seção.
**Alternativa:** Agrupar por proximidade, whitespace ou lista.
**Verifique:** Remover borda e comparar; testar navegação/ações.
**Base:** Gestalt; Anthropic; heurística contextual

## UI-02 — Borda arredondada
**Função:** Expressar materialidade, controles ou agrupamentos.

**Condições mínimas:** Raio tem função ou relação clara com linguagem da marca.

**Favorece:** (+2) Forma ajuda a reconhecer controle. (+3) Geometria faz parte da identidade aprovada.

**Desfavorece:** (−2) Mesmo raio em todos os elementos sem escala. (−3) Recorte prejudica conteúdo ou foco.

**FAÇA:** Controles com raio moderado e fotos retangulares numa revista.
**NÃO FAÇA:** Todos os cards, imagens, tabelas e inputs com 24px de raio.
**Alternativa:** Raio por papel; geometria reta quando adequada.
**Verifique:** Auditar tokens de raio, recorte e foco.
**Base:** Anthropic; heurística contextual

## UI-03 — Pill / chip
**Função:** Representar seleção, filtro, tag curta ou estado compacto.

**Condições mínimas:** Elemento é filtro, tag curta, estado ou escolha segmentada.

**Favorece:** (+3) Estado selecionado é reconhecível. (+2) Rótulos são curtos e estáveis.

**Desfavorece:** (−2) Ações e textos viram cápsulas indistintamente. (−3) Quebra de linha ou truncamento prejudica leitura.

**FAÇA:** Filtros selecionáveis com aria-pressed e nome claro.
**NÃO FAÇA:** Todo link, preço e parágrafo embalado em cápsulas.
**Alternativa:** Link sublinhado, botão retangular, texto ou checkbox.
**Verifique:** Testar estado por teclado, sem cor e rótulos longos.
**Base:** Anthropic; Nielsen; heurística contextual

## UI-04 — Badge / etiqueta
**Função:** Comunicar estado, classe, restrição ou atributo verificável.

**Condições mínimas:** Etiqueta expressa informação necessária e verdadeira.

**Favorece:** (+3) Estado precisa ser percebido rapidamente. (+2) Etiqueta pertence a taxonomia estável.

**Desfavorece:** (−2) Repete título, descrição ou outra etiqueta. (−3) Muitas etiquetas competem entre si.

**FAÇA:** Fora de estoque, patrocínio identificado ou categoria útil.
**NÃO FAÇA:** PREMIUM, HOT e TOP PICK sem evidência em todos os cards.
**Alternativa:** Texto comum, metadado discreto ou remover.
**Verifique:** Verificar origem da informação, contraste e redundância.
**Base:** Anthropic; Nielsen; heurística contextual

## UI-05 — Eyebrow / supertítulo
**Função:** Situar conteúdo em uma seção ou taxonomia necessária.

**Condições mínimas:** Rótulo agrega informação não presente no título.

**Favorece:** (+3) Ajuda a distinguir assuntos ou locais. (+2) Faz parte de classificação editorial real.

**Desfavorece:** (−2) É repetido acima de praticamente todo título. (−3) É genérico ou repete a manchete.

**FAÇA:** Nome da editoria acima de uma matéria de categoria ambígua.
**NÃO FAÇA:** THE EXPERIENCE acima de cada seção institucional.
**Alternativa:** Título direto ou breadcrumb quando necessário.
**Verifique:** Ler sem etiqueta; se nada mudar, remover.
**Base:** Anthropic; heurística contextual

## UI-06 — Numeração de itens
**Função:** Representar sequência, ranking ou posição de referência.

**Condições mínimas:** Ordem tem significado real e verificável.

**Favorece:** (+3) Usuário precisa seguir etapas. (+2) Posição facilita discussão ou comparação.

**Desfavorece:** (−3) Números inventam sequência. (−3) Ordem parece recomendar sem critérios.

**FAÇA:** Passos de aplicação e ranking com metodologia.
**NÃO FAÇA:** 01/02/03 em benefícios independentes.
**Alternativa:** Lista sem ordenação ou subtítulos.
**Verifique:** Reordenar mentalmente; verificar se significado muda.
**Base:** Anthropic; HTML semântico; heurística contextual

## UI-07 — Divisórias, filetes e contornos
**Função:** Distinguir grupos semânticos e alinhar dados.

**Condições mínimas:** Existe fronteira informacional ou funcional.

**Favorece:** (+3) Separação facilita escanear conteúdo denso. (+2) Filete apoia leitura da tabela/lista.

**Desfavorece:** (−2) Filetes repetem espaços já suficientes. (−3) Linhas formam ruído ou falsa hierarquia.

**FAÇA:** Linhas horizontais entre produtos de uma tabela comparativa.
**NÃO FAÇA:** Filete antes/depois de todo título e parágrafo.
**Alternativa:** Proximidade, espaço ou tipografia.
**Verifique:** Comparar densidade e legibilidade sem as linhas.
**Base:** Gestalt; NN/g; Anthropic

## UI-08 — Ícones, emojis e fundos de ícone
**Função:** Facilitar reconhecimento de ação ou informação.

**Condições mínimas:** Símbolo comunica função conhecida ou contexto específico.

**Favorece:** (+3) Acelera reconhecimento da ação. (+2) Economiza espaço com nome acessível.

**Desfavorece:** (−2) Ícone decorativo repete texto sem benefício. (−3) Mistura estilos e símbolos ambíguos.

**FAÇA:** Lupa com nome acessível na busca; ícone de alerta com texto.
**NÃO FAÇA:** Cada benefício com emoji em quadrado pastel e ícone adicional.
**Alternativa:** Rótulo textual ou sistema consistente de ícones.
**Verifique:** Verificar nome acessível, compreensão sem ícone, contraste.
**Base:** Nielsen; Anthropic; W3C

## UI-09 — Seta em links e botões
**Função:** Comunicar direção, navegação externa ou expansão.

**Condições mínimas:** Direção ou tipo de destino agrega informação.

**Favorece:** (+3) Diferencia ação de avanço ou destino externo. (+2) Ajuda na descoberta do controle.

**Desfavorece:** (−2) Todas as ações repetem seta sem significado. (−3) Seta contradiz a ação real.

**FAÇA:** Próximo passo ou acordeão com chevron coerente.
**NÃO FAÇA:** Seta para a direita em todos os links, inclusive excluir.
**Alternativa:** Link com sublinhado ou botão com verbo explícito.
**Verifique:** Verificar ação real e direção RTL quando aplicável.
**Base:** Anthropic; Nielsen; heurística contextual

## UI-10 — Sombras / elevação
**Função:** Comunicar empilhamento, foco de camada ou superfície móvel.

**Condições mínimas:** Existe relação de elevação ou materialidade justificada.

**Favorece:** (+3) Sombra distingue menu/modal da superfície. (+2) Profundidade facilita orientação.

**Desfavorece:** (−3) Sombra uniforme em todos os blocos. (−2) Brilho compete com a leitura.

**FAÇA:** Sombra discreta em menu sobreposto.
**NÃO FAÇA:** Todo parágrafo em caixa com shadow-xl e glow.
**Alternativa:** Borda, espaço, backdrop simples.
**Verifique:** Testar contraste e hierarquia com e sem sombra.
**Base:** Anthropic; heurística contextual

## UI-11 — Glassmorphism / transparência
**Função:** Manter contexto do fundo em camada sobreposta.

**Condições mínimas:** Ver o fundo durante a interação é relevante.

**Favorece:** (+3) Camada translúcida preserva contexto útil. (+2) Fundo tem variação controlável.

**Desfavorece:** (−3) Fundo variável ameaça legibilidade. (−2) Efeito aumenta custo de renderização.

**FAÇA:** Menu leve sobre fundo controlado e fallback opaco validado.
**NÃO FAÇA:** Cards translúcidos sobre fotografias aleatórias.
**Alternativa:** Superfície opaca e elevação discreta.
**Verifique:** Medir contraste composto nos piores fundos e desempenho.
**Base:** W3C; heurística contextual

## UI-12 — Gradiente, glow ou neon
**Função:** Representar transição de dados, material ou identidade específica.

**Condições mínimas:** Efeito comunica fenômeno, material ou direção artística explícita.

**Favorece:** (+3) Gradiente codifica informação ou fenômeno real. (+2) Tratamento é distintivo no contexto da marca.

**Desfavorece:** (−3) Adicionado apenas para enfeitar. (−3) Contraste varia sem controle.

**FAÇA:** Mapa térmico com legenda ou capa artística deliberada.
**NÃO FAÇA:** Gradiente roxo em hero, botões e texto por default.
**Alternativa:** Cor sólida, imagem informativa ou escala semântica.
**Verifique:** Testar contraste em toda extensão e legenda de dados.
**Base:** Anthropic; W3C; heurística contextual

## UI-13 — Tabela de comparação
**Função:** Permitir comparação precisa de atributos alinhados.

**Condições mínimas:** Informações têm relação linha/coluna real.

**Favorece:** (+3) Usuário compara múltiplos atributos. (+2) Dados possuem unidade e cabeçalho comuns.

**Desfavorece:** (−2) Excesso de colunas não ajuda a decisão. (−3) A tabela perde contexto em tela estreita.

**FAÇA:** Produtos com imagem, preço, volume e indicação comparáveis.
**NÃO FAÇA:** Tabela usada para posicionar toda a página.
**Alternativa:** Lista de atributos, resumo ou tabela com scroll localizado.
**Verifique:** Verificar th/scope, unidades, zoom e overflow localizado.
**Base:** W3C; Nielsen; heurística contextual

## UI-14 — Gráfico / KPI
**Função:** Apoiar decisão com dados reais e contexto.

**Condições mínimas:** Há pergunta ou decisão específica sustentada por dados.

**Favorece:** (+3) Tendência, proporção ou relação importa. (+2) Unidade, período e fonte são explícitos.

**Desfavorece:** (−3) Gráfico não sustenta decisão. (−3) Escala ou agregação induz erro.

**FAÇA:** Dashboard de estoque com tendência e período selecionável.
**NÃO FAÇA:** Home com números 180+ guias e gráfico decorativo sem fonte.
**Alternativa:** Número contextualizado, tabela ou texto.
**Verifique:** Conferir dados, legenda, unidade, alternativa textual.
**Base:** Nielsen; W3C; heurística contextual

## UI-15 — Imagem / ilustração decorativa
**Função:** Comunicar assunto, contexto, prova ou emoção de marca.

**Condições mínimas:** Imagem possui papel informativo ou direção artística específica.

**Favorece:** (+3) Representa o assunto real. (+2) Contribui para narrativa visual própria.

**Desfavorece:** (−3) Imagem intercambiável entre setores. (−2) Foto repetida sem razão em seções concorrentes.

**FAÇA:** Fotografia editorial de produto/contexto relevante, com licença.
**NÃO FAÇA:** Esferas abstratas flutuantes sem relação com a página.
**Alternativa:** Conteúdo sem imagem, foto contextual ou diagrama.
**Verifique:** Checar direitos, alt, recorte, proporção e peso.
**Base:** Anthropic; W3C; heurística contextual

