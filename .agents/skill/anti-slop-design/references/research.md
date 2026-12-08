# Fundamentação e rastreabilidade

Pesquisa consolidada e referências reconferidas em 2026-12-08. As regras desta skill sintetizam pesquisa acadêmica, normas técnicas, orientação de fabricantes e decisões específicas do projeto. Não tratar recomendações estéticas como consenso científico.

## Evidência acadêmica

1. Schloss, K. B.; Palmer, S. E. (2011). *Aesthetic response to color combinations: preference, harmony, and similarity*. Attention, Perception, & Psychophysics 73, 551–571. https://doi.org/10.3758/s13414-010-0027-0 — distingue harmonia, preferência pela combinação e preferência pela figura sobre fundo. Não determina a melhor cor de uma marca.
2. Labrecque, L. I.; Milne, G. R. (2012). *Exciting red and competent blue: the importance of color in marketing*. Journal of the Academy of Marketing Science 40, 711–727. https://doi.org/10.1007/s11747-010-0245-y — examina como características cromáticas influenciam percepções de marca. Não prova efeitos universais do vermelho.
3. Reinecke, K.; Gajos, K. Z. (2014). *Quantifying Visual Preferences Around the World*. CHI. https://eecs.harvard.edu/~kgajos/papers/2014/reinecke14visual.shtml — mostra variação de preferências estéticas entre grupos; fundamenta validação contextual.
4. Goree, S.; Doosti, B.; Crandall, D.; Su, N. M. (2021). *Investigating the Homogenization of Web Design: A Mixed-Methods Approach*. CHI. https://doi.org/10.1145/3411764.3445156 — identifica aumento da similaridade visual de websites anteriores à popularização da IA generativa. Homogeneização não prova uso de IA.
5. Moshagen, M.; Thielsch, M. T. (2010). *Facets of visual aesthetics*. International Journal of Human-Computer Studies 68(10), 689–709. https://doi.org/10.1016/j.ijhcs.2010.05.006 — instrumento de estética percebida com dimensões de simplicidade, diversidade, composição cromática e qualidade de execução. A rubrica da skill é própria, não o questionário VisAWI validado.
6. Shin, D. et al. (2026). *Interrogating Design Homogenization in Web Vibe Coding*. Microsoft Research / arXiv. https://www.microsoft.com/en-us/research/publication/interrogating-design-homogenization-in-web-vibe-coding/ — preprint sobre riscos de convergência estética e intervenções deliberadas no fluxo de geração. Não fornece lista universal de fontes ou hexadecimais proibidos.

## Orientações práticas e padrões técnicos

7. Anthropic. *Improving frontend design through Skills*. https://claude.com/resources/articles/improving-frontend-design-through-skills — relata escolhas tipográficas repetitivas e recomenda instruções intencionais para escapar de padrões genéricos.
8. Anthropic. *Frontend Design Skill*, repositório oficial. https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md — documenta clichês cromáticos, tratamentos tipográficos, layouts e ornamentos recorrentes. É orientação de engenharia/design, não estudo independente de frequência. Consultado em 2026-12-08; conteúdo pode mudar.
9. Nielsen, J. *10 Usability Heuristics for User Interface Design*. https://www.nngroup.com/articles/ten-usability-heuristics/ — consistência, reconhecimento, prevenção de erros, minimização de informação irrelevante e demais heurísticas.
10. W3C. *WCAG 2.2*. https://www.w3.org/TR/WCAG22/ — referência normativa de acessibilidade, incluindo contraste, cor, teclado, foco e reflow.
11. W3C. *CSS Color Module Level 4*. https://www.w3.org/TR/css-color-4/ — especificação das notações Oklab/OKLCH; uniformidade perceptiva relativa não elimina validação de contraste.
12. Adobe. *Source Serif 4*. https://adobe-fonts.github.io/source-serif/ — documentação da família aberta, tamanhos ópticos e pesos. Candidata tipográfica, não garantia de originalidade.
13. U.S. Web Design System. *Public Sans*. https://public-sans.digital.gov/ — referência da família funcional proposta; verificar arquivos, licença e distribuição antes de incorporar.
14. WordPress. *Global Settings and Styles (theme.json)*. https://developer.wordpress.org/themes/global-settings-and-styles/ — configuração central do sistema visual.
15. WordPress. *Theme.json Version 3 Reference*. https://developer.wordpress.org/block-editor/reference-guides/theme-json-reference/theme-json-living/ — referência de schema; v3 compatível com WordPress 6.6 ou superior. Verificar a versão alvo em vez de depender apenas do schema trunk.
16. Google. *Web Vitals*. https://web.dev/articles/vitals — referência das métricas LCP, INP e CLS. Metas de campo avaliadas no p75; laboratório serve para diagnóstico.
17. OpenAI. *Skills*. https://developers.openai.com/api/docs/guides/tools-skills — estrutura de skills com manifesto, instruções e recursos opcionais.

## Decisões e limites

- A paleta Paper/Ink/Ruby Red é decisão de projeto confirmada nesta conversa, não descoberta acadêmica. A tipografia Source Serif 4/Public Sans ainda precisa de aprovação visual.
- Os exemplos secundários de paletas e fontes de risco são heurísticas contextuais. Não há base suficiente para rankings universais de frequência por hexadecimal ou família.
- Não reproduzimos os números de levantamentos informais anteriores, nem as teses cujos detalhes não foram reconfirmados. As fontes acima bastam para o procedimento e permitem aprofundamento futuro.
- O limite de 1–2 famílias, a matriz ponderada, as faixas de tamanho, a estrutura proposta da home e o limiar da rubrica são critérios de trabalho, não normas científicas.
- Atualizar padrões de risco quando houver evidência nova; não converter alternativas atuais em defaults eternos.

## Complemento v2: composição, UX e implementação

18. Tuch, A. N. et al. (2012). *The role of visual complexity and prototypicality regarding first impression of websites: Working towards understanding aesthetic judgments*. International Journal of Human-Computer Studies. https://doi.org/10.1016/j.ijhcs.2012.06.003 — complexidade e prototipicidade influenciam primeiras impressões; não implicam que minimalismo sempre seja ideal.
19. Nielsen Norman Group. *5 Principles of Visual Design in UX*. https://www.nngroup.com/articles/principles-visual-design/ — escala, hierarquia, equilíbrio, contraste e Gestalt.
20. Nielsen Norman Group. *Visual Hierarchy in UX*. https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ — hierarquia e revisão da atenção visual.
21. Nielsen Norman Group. *F-Shaped Pattern of Reading on the Web: Misunderstood, But Still Relevant*. https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/ — comportamento observado, não layout obrigatório.
22. Nielsen Norman Group. *The Layer-Cake Pattern of Scanning Content on the Web*. https://www.nngroup.com/articles/layer-cake-pattern-scanning/ — títulos informativos favorecem escaneabilidade.
23. Baymard Institute. *Homepage Carousel UX* (pesquisas de usabilidade em e-commerce). https://baymard.com/blog/homepage-carousel — considerar apresentação estática e evitar rotação problemática. Generalização para outros setores exige validação contextual.
24. W3C. *ARIA Authoring Practices Guide*. https://www.w3.org/WAI/ARIA/apg/ — padrões de interação acessíveis; HTML nativo quando adequado.
25. W3C. *What's New in WCAG 2.2*. https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ — critérios de tamanho de alvo, foco e outras mudanças.

A matriz de 37 padrões, os pesos, os exemplos, os gates de release e o motor de regras são uma síntese operacional autoral. Não atribuir pesos à literatura. As referências 18–25 consolidam a pesquisa de layout anterior; a versão v2 reconferiu a orientação da Anthropic, a publicação da Microsoft e a página de novidades WCAG 2.2. Não interpretar todo anti-padrão como evidência empírica de autoria por IA. Levantamentos informais são apenas sinais exploratórios, não prevalência em sites.
