# Motor contextual de otimização

As regras em `policies/techniques.json` distinguem condição mínima, riscos bloqueantes, benefícios e custos ponderados. Pesos são critérios internos, não resultados estatísticos. Para cada técnica informe fatos booleanos confirmados; omita fato desconhecido ou use null. Não transforme desconhecido em falso. Um blocker true retorna BLOCK; condição necessária false retorna AVOID; requisitos/blockers desconhecidos retornam REVIEW. Benefícios/custos conhecidos somam pesos. Os desconhecidos produzem intervalo mínimo/máximo; USE somente se todo intervalo atingir threshold, AVOID somente se todo intervalo ficar abaixo, senão REVIEW. Registre fatos e evidências no contrato. USE autoriza, não obriga. Exceções a orçamento são documentadas e reavaliadas, não bypass de falhas críticas. Escolha alternativa que resolva a tarefa com menor custo e risco. `decide` avalia fatos declarados pelo agente, não mede o site.

## Exemplo
Imagem LCP encontrada em trace; dimensões e acesso válidos; candidata única; prioridade atual inadequada; sem lazy. USE prioridade direcionada. Se não sabe qual elemento é LCP, REVIEW. Se técnica inclui lazy no candidato, BLOCK. Teste medir LCP e waterfall antes/depois, não só verificar atributo.

Compare ao menos uma alternativa para decisões de alto impacto (page builder, headless, cache CDN, mudança de URL, dados estruturados, serviço de busca, ads). Reutilize decisão aprovada em contexto equivalente, reabra se premissas mudarem. Não burocratize cada CSS.
