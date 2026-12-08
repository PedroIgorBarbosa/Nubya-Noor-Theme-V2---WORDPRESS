## UX-01 — Carrossel / galeria horizontal
**Função:** Navegar mídia relacionada ou espaço horizontal limitado.

**Condições mínimas:** Itens pertencem a sequência ou coleção coerente.

**Favorece:** (+3) Controles explícitos permitem navegar. (+2) Resolve limitação de espaço real.

**Desfavorece:** (−3) Oculta conteúdo crítico de descoberta. (−3) Rotação não solicitada prejudica controle.

**FAÇA:** Galeria de fotos do mesmo produto, operável por teclado.
**NÃO FAÇA:** Homepage com destaques essenciais em slides automáticos.
**Alternativa:** Grid, lista, lead único ou galeria estática.
**Verifique:** Testar controles, teclado, anúncio de estado e pausa se necessário.
**Base:** Baymard; W3C; heurística contextual

## UX-02 — Modal / drawer
**Função:** Resolver uma tarefa contextual sem perder página de origem.

**Condições mínimas:** A ação se beneficia de permanecer no contexto.

**Favorece:** (+3) Tarefa é breve e delimitada. (+2) Isolar a interação reduz erro.

**Desfavorece:** (−3) Interrompe tarefa sem necessidade. (−2) Fluxo longo exige espaço e navegação.

**FAÇA:** Confirmação de ação destrutiva com cancelar e foco restaurado.
**NÃO FAÇA:** Popup de newsletter imediatamente após abrir artigo.
**Alternativa:** Página, painel inline ou expansão.
**Verifique:** Testar Escape, foco inicial/restaurado, saída e scroll.
**Base:** Nielsen; W3C APG

## UX-03 — Acordeão / tabs
**Função:** Organizar conteúdo opcional ou grupos alternativos relacionados.

**Condições mínimas:** Conteúdo pode ser agrupado em seções nomeáveis.

**Favorece:** (+3) Usuário pode escolher detalhe sem perder contexto. (+2) Reduz esforço de navegação.

**Desfavorece:** (−3) Esconde informação indispensável à tarefa. (−2) Rótulos dificultam prever conteúdo.

**FAÇA:** FAQ com details/summary ou abas de configurações distintas.
**NÃO FAÇA:** Preço e contraindicações escondidos em abas sem indicação.
**Alternativa:** Seções visíveis, sumário e âncoras.
**Verifique:** Testar nomes, teclado, estados e links diretos quando úteis.
**Base:** Nielsen; W3C APG

## UX-04 — Sticky header / CTA
**Função:** Manter navegação ou ação frequente disponível.

**Condições mínimas:** Ação recorrente precisa estar disponível durante scroll.

**Favorece:** (+3) Página longa dificulta retornar ao controle. (+2) Barra ocupa pouca área e não cobre conteúdo.

**Desfavorece:** (−3) Barra reduz área de leitura em mobile. (−3) Cobre conteúdo, foco ou âncora.

**FAÇA:** Sumário compacto em guia longo, com scroll-margin.
**NÃO FAÇA:** Três barras fixas e CTA em tela mobile.
**Alternativa:** Header normal, link voltar ao topo ou ação contextual.
**Verifique:** Testar teclado, zoom, âncoras e viewport baixo.
**Base:** WCAG 2.4.11; Nielsen; heurística contextual

## UX-05 — Busca e filtros
**Função:** Reduzir esforço para localizar itens.

**Condições mínimas:** Há acervo/dados que podem ser pesquisados ou filtrados.

**Favorece:** (+3) Usuários procuram itens específicos. (+2) Volume justifica filtragem.

**Desfavorece:** (−3) Controles não alteram dados ou fingem integração. (−2) Filtros são excessivos para volume pequeno.

**FAÇA:** Busca WordPress real, filtros com estado, limpar e vazio útil.
**NÃO FAÇA:** Chips que apenas mudam cor e resultados sempre iguais.
**Alternativa:** Navegação direta, lista curta ou busca simples.
**Verifique:** Executar consulta, resultado, vazio, limpar e persistência quando exigida.
**Base:** Nielsen; Baymard; heurística contextual

## UX-06 — CTA destacado
**Função:** Guiar a próxima ação principal de uma tarefa.

**Condições mínimas:** A ação tem destino ou comportamento real.

**Favorece:** (+3) É a ação mais importante neste grupo. (+2) Rótulo descreve consequência concreta.

**Desfavorece:** (−3) Várias ações têm o mesmo peso indevido. (−2) A ação compete com leitura ou tarefa diferente.

**FAÇA:** Ver guia de compra, salvar alterações, assinar com consentimento.
**NÃO FAÇA:** Get started / Discover more em cada seção sem destino específico.
**Alternativa:** Link textual, ação secundária ou remover.
**Verifique:** Testar clique, teclado, destino, estados e clareza.
**Base:** Nielsen; Anthropic; heurística contextual

## UX-07 — Formulário / validação e feedback
**Função:** Permitir entrada e ação com recuperação de erros.

**Condições mínimas:** Há entrada que precisa ser coletada para tarefa real.

**Favorece:** (+3) Rótulos e restrições orientam entrada. (+2) Estado e recuperação são explícitos.

**Desfavorece:** (−3) Sucesso é exibido sem confirmação real. (−2) Coleta dados além do necessário.

**FAÇA:** Email com rótulo, erro claro, consentimento e retorno do servidor.
**NÃO FAÇA:** Newsletter decorativa que sempre diz sucesso.
**Alternativa:** Link a serviço real ou retirar até existir integração.
**Verifique:** Testar entrada inválida, rede, envio duplicado, sucesso e erro.
**Base:** Nielsen; W3C; heurística contextual

