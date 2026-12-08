# Decisão contextual: como ponderar em vez de proibir

## Ordem de precedência
1. Integridade, segurança, funcionalidade e acessibilidade aplicáveis são restrições, nunca moeda de troca estética.
2. Briefing, identidade aprovada, requisitos do produto e convenções úteis ao público.
3. Função do elemento no contexto e alternativa de menor complexidade que preserve o valor.
4. Composição, expressividade e acabamento. A estética pode ser ousada; não precisa ser minimalista.

Não confunda preferência de marca com requisito WCAG. Se o briefing exigir um padrão estético de risco, respeite-o e valide suas consequências. Se houver conflito com requisito obrigatório, proponha adaptação; não ignore o requisito. Se não houver contexto suficiente, marque hipótese ou revisão pendente. Não invente fatos para preencher a matriz.

## Método por decisão relevante
1. Nomeie o elemento, seu escopo (instância, componente ou padrão), o problema, a tarefa e a fonte do conteúdo.
2. Identifique a regra em `../policies/element-rules.json` ou `element-catalog.md`. Se não houver regra, faça comparação qualitativa com os mesmos critérios, sem inventar ID.
3. Registre fatos true/false/null. True/false exige observação ou premissa identificada. Null significa desconhecido, não falso. Os cinco fatos globais são avaliações do uso proposto; se não aplicável, registre o motivo explicitamente. No planejamento, marque premissas e teste a hipótese depois; no release, reavalie com evidência real.
4. Condição mínima falsa: REPLACE. Falha global: BLOCK (tem prioridade inclusive sobre REPLACE). Condição mínima ou global desconhecida: REVIEW, salvo substituição já indicada. Um bloqueio conhecido deve ser corrigido/removido antes de liberar.
5. Some benefícios e subtraia riscos presentes, com pesos 1 (modesto), 2 (material), 3 (forte). Ausência confirmada contribui 0. Fato desconhecido produz intervalo de scores, não zero definitivo. Se intervalo inteiro >= 2: USE; se máximo < 2: AVOID; se atravessa limiar: REVIEW. Os pesos e limiar são convenções internas para explicitar raciocínio, não uma medição empírica.
6. Compare pelo menos uma alternativa e escolha a intervenção. USE significa que o elemento pode ser usado, não que deve ser acrescentado. REPLACE significa que não atende sua condição mínima. AVOID significa custo/ruído não compensado. REVIEW significa que falta informação/validação. BLOCK significa que requisito obrigatório está em conflito.
7. Uma exceção estética só pode alterar AVOID quando fatos conhecidos, condições mínimas e globais aprovados, houver justificativa contextual, autoridade (ex. decisão do usuário ou direção artística delegada), mitigação e teste explícito. Não há exceção para BLOCK, REVIEW ou REPLACE. Reutilize decisões se o contexto não mudou; não aplique mecanicamente o resultado de outra página.
8. Após implementação, reavalie com screenshot, interação e evidência; corrija discrepâncias. O motor não inspeciona UI sozinho.

## Exemplo: hero centralizado

Página de lançamento: mensagem única, copy curta e contexto de apresentação (+3 e +2), sem conteúdo adiado e sem itens concorrentes: +5 → USE. Home editorial com várias matérias e sem mensagem única: REPLACE. Se mensagem única mas hero adia tarefa (+3/+2, −3): +2, ainda pode ser usado; se também compete com conteúdos (−3), score −1 → AVOID. Reduza altura, mude composição ou remova hero.

## Exemplo: cards

Catálogo: itens comparáveis, escaneabilidade e estrutura repetível (+5), sem perda de prioridade: USE. Matéria principal e notícias secundárias com pesos diferentes: condição mínima falsa → REPLACE por grid hierárquico. Não banir cards de todo o produto.

## Escopo e eficiência
Não registrar decisões para cada propriedade CSS. Registre escolhas de alto impacto, padrões de risco e exceções, e referencie um contrato existente para repetições. Não invocar a CLI para centenas de instâncias idênticas; aplique por componente/variante. Para decisões de marca de alto impacto, compare 2–3 alternativas com o mesmo conteúdo. Para mudanças simples, faça o menor ajuste que satisfaça o objetivo. Não obrigue o usuário a aprovar cada decisão reversível.

## Saídas e confiança
- CLI `decide` explica status, fatos desconhecidos, razões ponderadas, alternativa e teste. Código 0 apenas para USE, 1 para demais recomendações, 2 para entrada inválida.
- CLI `contract` valida a coerência estrutural de decisões declaradas e registra erros; não prova que evidências sejam verdadeiras ou inventário completo.
- CLI `audit` avalia release com notas e gates fornecidos por revisão; não atribui notas automaticamente.
- Não atribua aprovação se ferramenta/ambiente indisponível. Entregue o trabalho possível e identifique o que falta.
