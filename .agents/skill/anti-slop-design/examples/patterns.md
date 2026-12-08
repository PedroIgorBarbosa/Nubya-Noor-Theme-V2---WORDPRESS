# Receitas de implementação e contraexemplos

Exemplos reduzidos, não componentes completos. Use tokens do projeto. Para todo código produzido, aplique `../references/frontend-engineering.md` e teste no contexto real. `bad.html` contém erros deliberados para treinamento; nunca copiar para produção.

## 1. Grade comparável versus hierarquia (LY-02 / LY-03)

Não faça uma grade uniforme quando uma matéria é primária e as demais são secundárias:

```css
/* Inadequado quando os itens têm prioridades diferentes */
.feed { display: grid; grid-template-columns: repeat(3, 1fr); }
.feed > * { height: 320px; overflow: hidden; }
```

Faça: ordem semântica primária primeiro, grade intrínseca e variação justificada.

```css
.feed { display: grid; grid-template-columns: minmax(0, 2fr) minmax(0, 1fr); gap: var(--space-section); }
.feed > * { min-inline-size: 0; overflow-wrap: anywhere; }
@media (max-width: 48rem) { .feed { grid-template-columns: 1fr; } }
```

**Inverta a escolha:** para arquivo de produtos de importância equivalente, uma grade uniforme é desejável, por exemplo `repeat(auto-fit, minmax(min(100%, 16rem), 1fr))`. Teste 0, 1, muitos itens, títulos longos, imagens ausentes e ordem de teclado.

## 2. CTA, links e navegação (UX-06)

Não faça `<div onclick="...">Read more</div>` ou `<a href="#">Get started</a>` para simular navegação. Faça `<a href="/guides/winter-skin/">Read the winter skin guide</a>` quando a rota existir; use `<button type="button">Clear filters</button>` para uma ação com handler real. O destino de exemplo deve ser substituído pela rota do projeto. Verifique teclado, destino e resultado. Se um ícone for necessário, nomeie o controle e oculte ícone puramente decorativo da árvore acessível.

## 3. Chips e filtros (UI-03 / UX-05)

Não faça `<span class="active">All</span>` como controle interativo. Faça botões de seleção com nomes e estado, ou radios/checkboxes para seleção adequada. Atualize resultados, contagem e aria-pressed conforme a seleção. Veja `good.html` para o fluxo completo: busca local, seleção, vazio e limpeza. Não use a busca local como se fosse integração de servidor.

```html
<div role="group" aria-label="Filter by topic">
  <button type="button" aria-pressed="true" data-filter="all">All</button>
  <button type="button" aria-pressed="false" data-filter="skincare">Skincare</button>
</div>
<p role="status" aria-live="polite" id="result-count"></p>
```

**Inverta:** em lista de três links sem necessidade de filtrar, não acrescente chips. Teste filtros combinados, rótulos longos, estado vazio, limpeza e feedback.

## 4. Numeração e badges (UI-04 / UI-06)

Não faça `01 — Premium` e `02 — Exclusive` quando não há ordem ou atributos comprovados. Faça uma lista ordenada para passos: `<ol><li>Choose a category</li><li>Compare pack sizes</li></ol>`. Badge de estado é válido se verdadeiro: `Out of stock`, `Sponsored` ou `Selected`, com informação textual. Verifique a fonte do estado e se reordenar muda significado.

## 5. Tipografia (TY-01 a TY-04)

Não faça título com uma palavra destacada aleatoriamente, etiquetas mono em todos os blocos e 3 famílias por hábito. Faça tokens `--font-heading`, `--font-body`, `--font-ui` (podem apontar para a mesma família). Use `<em>` quando há ênfase semântica e `<code>` para código. Em um editor, mono pode ser central; em tabela de preços, `font-variant-numeric: tabular-nums` pode resolver sem terceira fonte. Compare fontes com conteúdo idêntico, licença, pesos, leitura e fallback.

```css
h1 { font-family: var(--font-heading); font-size: clamp(2rem, 4vw, 3.5rem); line-height: 1.15; }
.article { max-inline-size: 70ch; font-family: var(--font-body); line-height: 1.65; }
.price { font-variant-numeric: tabular-nums; }
```

## 6. Tabelas (UI-13)

Não faça grid de cards independentes quando se precisa comparar preço por volume e atributos lado a lado. Faça tabela de dados com cabeçalhos de coluna/linha e unidade. A região de rolagem deve ser localizada, operável e nomeada quando necessária.

```html
<div role="region" aria-label="Product comparison" tabindex="0" class="table-scroll">
  <table>
    <caption>Illustrative comparison, not actual product data</caption>
    <thead><tr><th scope="col">Item</th><th scope="col">Volume (ml)</th></tr></thead>
    <tbody><tr><th scope="row">Sample A</th><td>50</td></tr></tbody>
  </table>
</div>
```

```css
.table-scroll { max-inline-size: 100%; overflow-x: auto; }
table { border-collapse: collapse; width: 100%; }
th, td { padding: var(--space-cell); text-align: start; border-block-end: 1px solid var(--border); }
```

Teste 320 px, zoom e teclado; não forçar um `tabindex` em toda região quando não houver overflow e nenhuma necessidade funcional. Em produção, verificar atributos e fonte de dados.

## 7. Acordeão e modal (UX-02 / UX-03)

Não esconder preço, critérios fundamentais ou instruções necessárias em abas sem razão. Faça disclosure para informações complementares:

```html
<details><summary>How the comparison was prepared</summary><p>Methodology and limitations.</p></details>
```

Para modal real, prefira `<dialog>` quando compatível, `showModal()`, ação explícita de fechar/cancelar, foco inicial e restaurado. Teste Escape e teclado. Para tarefa longa, prefira página própria. Não mostrar modal promocional automaticamente sem necessidade.

## 8. Movimento (MO-01 / MO-02)

Não animar entrada de todo parágrafo ou bloquear scroll. Faça transição curta em mudança real, se ajuda a perceber estado, e respeite preferência de movimento reduzido.

```css
.filter-button { transition: background-color 150ms ease, color 150ms ease; }
@media (prefers-reduced-motion: reduce) { .filter-button { transition: none; } }
```

Em demonstração anatômica, movimento controlável pode ser essencial à compreensão; ofereça sequência estática ou pausa. Teste redução de movimento e desempenho; não universalize a duração.

## 9. Contraste e tokens (CO-01 / CO-02)

Não use Ruby Red sobre Ink para texto normal na Nubya Noor: contraste insuficiente. Faça Ruby sobre Paper ou Paper sobre Ruby, com sublinhado para link contextual. Se outra categoria precisar de cor, use função explícita e mantenha nome textual. Teste com `check_contrast.py` e, em transparência, verifique o fundo composto real. Não trocar cor aprovada só porque aparece em catálogo de risco.

## 10. Formulários e dados (UX-07 / UI-14)

Não chame `alert('Success')` em qualquer submit nem exiba números fictícios como métricas reais. Faça label associada, validação nativa e de servidor, status acessível e erro recuperável. Para testes use dados/servidor simulados explicitamente. Sucesso em produção depende de confirmação. Teste resposta lenta, inválida, erro de rede, envio duplicado e recuperação, sem coletar dados desnecessários. Gráfico deve responder a uma pergunta, indicar unidade/período/fonte e possuir alternativa textual quando necessária.
