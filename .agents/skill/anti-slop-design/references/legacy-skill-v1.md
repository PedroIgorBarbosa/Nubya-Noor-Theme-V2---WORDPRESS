---
name: anti-slop-design
description: Projeta, implementa e audita interfaces web e temas WordPress com identidade visual intencional, tipografia legível, cores expansíveis, composição orientada ao conteúdo, acessibilidade e desempenho. Use ao criar ou reformular páginas, homepages, artigos, design systems, componentes e templates, especialmente quando houver pedido para evitar AI slop ou aparência genérica.
---

# Anti-Slop Design

## Missão

Entregar interfaces finais, funcionais e visualmente específicas à marca. Não confundir diferenciação com ornamentação, nem minimalismo com ausência de informação. A interface deve parecer consequência de decisões de direção artística e engenharia, não de uma biblioteca de componentes aplicada automaticamente.

Use esta skill como procedimento de trabalho, não como texto para reproduzir na página. As regras são heurísticas de projeto, não um detector de autoria por IA. Não prometer que uma fonte ou cor garante originalidade.

## Carregamento seletivo

- Para cor, tokens e composição, consultar `references/visual-identity.md`.
- Para selecionar ou aplicar fontes, consultar `references/typography.md`.
- Para Nubya Noor, ler obrigatoriamente `references/nubya-noor.md` antes de alterar a marca ou criar qualquer template.
- Para revisão e testes, consultar `references/quality-gates.md`.
- Para fundamentação e limites da evidência, consultar `references/research.md`.
- Para registrar decisões, usar `assets/design-contract.md` como modelo, sem preencher com alegações inventadas.
- Para contraste de pares opacos sRGB, usar `scripts/check_contrast.py` quando Python 3 estiver disponível.

## 1. Contexto e precedência

1. Identificar produto, público, conteúdo real, objetivo da página, tarefa principal, restrições e plataforma.
2. Inspecionar arquivos, tokens, templates, componentes, dados e integrações já existentes quando disponíveis. Em tema novo, identificar a versão suportada do CMS e as capacidades necessárias.
3. Preservar as decisões explícitas do usuário e as funções existentes. Não trocar a marca, o idioma editorial, o conteúdo ou a arquitetura de integração sem necessidade.
4. Se houver lacuna não bloqueante, escolher a opção reversível mais simples e registrar a premissa. Se uma decisão de marca já estiver aprovada, não voltar a discuti-la a cada página.
5. Definir uma direção artística específica ao projeto e pelo menos um princípio concreto que a diferencie dos padrões de interfaces genéricas. Não selecionar automaticamente um estilo editorial, brutalista, escuro ou premium para todos os projetos.

## 2. Design antes do código

Registrar um contrato de design breve: objetivo, conteúdo prioritário, estrutura, cores por função, fontes por função, grid, restrições, estados, critérios de aceitação e premissas. Usar os dados disponíveis, sem inventar conteúdo de produção.

Para decisões novas de alto impacto, explorar 2–3 alternativas e comparar o mesmo conteúdo sob as mesmas condições; não repetir uma estética apenas porque já foi usada em outro projeto. Para decisões aprovadas, aplicar o sistema existente diretamente.

Selecionar referências pertinentes ao setor e ao conteúdo. Extrair princípios, não clonar layouts, marcas ou fotografias. A referência deve justificar decisões reproduzíveis, não servir como decoração para o planejamento.

## 3. Arquitetura cromática

- Começar, quando compatível com o briefing, com três cores fundamentais: superfície, contraste e assinatura da marca.
- Definir tokens por função; cores de marca, estados semânticos, escalas neutras e categorias são camadas diferentes.
- Não espalhar hexadecimais pelos componentes. Manter uma fonte de verdade e mapear os tokens locais quando necessário.
- Preservar neutralidade suficiente para fotografias, embalagens e categorias variadas. Cores adicionais precisam de função real, contraste e compatibilidade visual.
- Preferir superfícies neutras e uma assinatura predominante em projetos editoriais multissetoriais. Não impor porcentagens rígidas de uso de cor.
- Usar OKLCH quando útil para projetar escalas; verificar gamut, valores de fallback e contraste final em sRGB quando aplicável.
- Não usar cor como único indicador de significado, estado, link no corpo do texto ou erro.
- Não introduzir gradientes, brilhos, paletas de bibliotecas ou combinações clichês por conveniência. Justificar exceções pelo conteúdo e pela marca.

## 4. Tipografia intencional

- Adotar uma ou duas famílias com papéis claros. Uma terceira precisa de necessidade funcional específica.
- Avaliar fontes em conteúdo real: título longo, título curto, parágrafo, navegação, preço, tabela, formulário e leitura mobile.
- Não escolher fontes somente por popularidade, novidade ou por constarem em uma lista anti-slop.
- Evitar defaults não justificados, inclusive Inter, Roboto, Open Sans, Lato, Arial como fonte autoral e Space Grotesk. Fontes do sistema continuam válidas como fallback ou quando houver motivo funcional explícito.
- Tratar Plus Jakarta Sans, DM Sans, Outfit, Manrope, Poppins e Montserrat como opções que exigem justificativa, não como evidência de autoria por IA.
- Evitar uma palavra aleatória em itálico ou cor diferente, etiquetas decorativas em maiúsculas, tracking excessivo e fontes mono para metadados sem função técnica.
- Criar escala semântica com hierarquia visível; respeitar legibilidade, comprimento de linha, espaçamento e zoom.
- Verificar licenças, caracteres e pesos necessários. Carregar apenas arquivos usados; preferir WOFF2 hospedado localmente quando viável, com fallback apropriado e estratégia de carregamento.

## 5. Composição e redução de ruído

- Organizar a página a partir da tarefa principal. O conteúdo prioritário recebe a maior ênfase; o restante tem hierarquia subordinada.
- Usar grid coerente, alinhamento, espaço negativo, escala tipográfica e imagens relevantes como recursos principais.
- Atribuir função informacional, interativa ou de identidade a cada componente. Remover ou fundir os que apenas repetem a mesma informação.
- Não transformar todo conteúdo em cards. Agrupar por proximidade e alinhamento; usar bordas quando delimitam grupos, não para decorar cada item.
- Evitar hero genérico com frase abstrata, eyebrow, duas CTAs e uma grade de três benefícios. Em uma publicação, preferir matéria, acervo ou tarefa real.
- Não usar carrosséis, cards inclinados, 3D, glassmorphism, parallax, sombras luminosas, órbitas, ícones decorativos, badges inventadas ou setas repetidas sem justificativa.
- A estética de jornal também pode ser genérica. Não substituir todos os clichês por colunas densas e filetes sem considerar a necessidade.
- Não sacrificar convenções de usabilidade para parecer diferente. Navegação, busca, formulário e links devem ser reconhecíveis e operáveis.
- Uma ação principal por grupo funcional; ações secundárias recebem menor peso visual. Não criar botões onde links bastam.

## 6. Conteúdo, imagens e integridade

- Usar conteúdo, categorias, imagens, datas, links e metadados reais sempre que disponíveis. Separar exemplos de conteúdo de produção.
- Não inventar rankings, avaliações, estatísticas, certificações, revisões clínicas, testes de produto, popularidade ou especialistas.
- Preferir imagens que informem o conteúdo; não duplicar a mesma fotografia em seções concorrentes sem propósito. Não usar imagem decorativa como substituto de texto necessário.
- Garantir proporções reservadas, alternativas textuais adequadas e recorte responsivo.
- Preservar transparência comercial e avisos de afiliados quando aplicáveis. Evitar textos promocionais vazios, exageros e promessas não demonstradas.

## 7. Implementação

- Implementar a experiência completa pedida, com HTML semântico e CSS sustentável. Reutilizar componentes quando houver padrão real.
- Construir responsivamente, incluindo navegação, conteúdo longo, tabelas, listas, imagens, formulários e rodapé.
- Garantir estados relevantes de interação: normal, hover quando disponível, focus-visible, active, disabled, loading, sucesso e erro quando se aplicarem.
- Nunca introduzir controle decorativo que não funcione. Priorizar mecanismos nativos quando suficientes; animar somente com motivo e respeitar `prefers-reduced-motion`.
- Evitar dependências, scripts, fontes e bibliotecas de ícones desnecessárias. Não remover dependência necessária sem validar o impacto.
- Para WordPress: centralizar presets em `theme.json` e estilos reutilizáveis; escolher uma arquitetura de tema coerente com a instalação. Usar URLs geradas pelo CMS, consultas reais, escaping, hooks, partes reutilizáveis e integrações existentes quando necessário. Não hardcode artigos ou categorias fictícios em produção.
- Não publicar, instalar ou ativar tema, alterar dados reais ou sobrescrever arquivos fora do escopo sem autorização.

## 8. Revisão obrigatória antes da entrega

Executar os gates em `references/quality-gates.md`. Realizar revisão de hierarquia primeiro e, depois, revisão de detalhes. Quando houver navegador, renderizar e inspecionar visualmente mobile e desktop usando dados reais ou fixtures identificadas. Não confundir HTML válido com uma boa experiência.

Corrigir falhas dentro do escopo e retestar. Não atribuir aprovação a testes não executados. Se a ferramenta, ambiente, fontes ou backend estiverem indisponíveis, declarar a limitação e entregar instruções de validação.

## 9. Saída esperada

Entregar os arquivos funcionais solicitados e um resumo curto com direção artística, decisões aplicadas, alterações, testes executados, resultados, pendências e premissas. Se o pedido for somente auditoria ou planejamento, não implementar nem alterar arquivos sem solicitação.
