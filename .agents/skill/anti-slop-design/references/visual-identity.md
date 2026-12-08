# Identidade visual e composição

## Base conceitual

Harmonia cromática, preferência estética e destaque figura/fundo são critérios distintos (Schloss e Palmer). A cor contribui para personalidade de marca (Labrecque e Milne), mas seus efeitos dependem do contexto. Preferências por complexidade e variedade cromática diferem entre públicos (Reinecke e Gajos). Logo, não existe paleta universalmente superior nem uma proporção científica de uso de três cores.

## Arquitetura de tokens

1. Primitivos: cores fundamentais, escala neutra e variações tonais justificadas.
2. Semânticos: `surface`, `text`, `text-muted`, `border`, `brand`, `link`, `action`, `on-action`, `focus`, `success`, `warning`, `error`.
3. Componentes: mapeiam funções semânticas; não redefinem cor arbitrariamente.
4. Extensões editoriais: famílias de categoria opcionais, separadas da marca; cores de fotografia não precisam repetir a paleta.

Neutros mais claros e escuros podem ser derivados das cores-base. Estados semânticos podem exigir matizes próprios; não reduza acessibilidade para cumprir artificialmente a meta de três cores. Não publicar escalas extensas sem necessidade real. Para cada extensão, verificar objetivo, intensidade perceptiva, uso junto das imagens, contraste, estados e tema. Usar OKLCH para facilitar comparações tonais, não como substituto da fórmula WCAG.

## Padrões de risco cromático

| Padrão | Exemplos ilustrativos, não lista universal | Tratamento |
|---|---|---|
| Roxo/índigo de landing page | #6366F1, #8B5CF6; gradiente roxo sobre branco | Evitar como default, especialmente com cards SaaS |
| Creme + terracota | #F4F1EA, #D97757; serifada de alto contraste | Evitar a combinação não justificada |
| Tech ácido | #0A0A0A com verde-limão ou vermelhão | Exigir justificativa de setor e direção |
| Azul SaaS | #0F172A, #3B82F6, #F1F5F9 | Risco contextual de aparência de biblioteca padrão |
| Neon escuro | Roxo/ciano/rosa com glows | Evitar brilho decorativo |
| Pastéis em arco-íris | Fundo diferente em cada card sem significado | Usar apenas cores funcionais |
| Wellness terroso | Creme, sálvia, verde-floresta, cobre | Risco de uniformizar marcas de beleza |

Os três primeiros padrões têm apoio direto em orientação da Anthropic; os demais são sinais de auditoria contextuais derivados da pesquisa e observação de templates, sem estimativa robusta de prevalência. Não classificar a autoria de uma interface por hexadecimal. Uma combinação pode ser correta se exigida pelo briefing.

## Heurísticas operacionais

- Figura/fundo: texto legível sobre superfícies e fotografias; não aplicar overlays desnecessários.
- Similaridade: mesma função com tratamento visual consistente, funções distintas sem falsa equivalência.
- Proximidade: aproximar elementos relacionados; evitar container para cada unidade de conteúdo.
- Continuidade e alinhamento: estabelecer eixos de leitura, preservar ordem lógica em mobile.
- Hierarquia: contraste de tamanho, peso, posição e espaço antes de adicionar cor.
- Reconhecimento: nomes de navegação e affordances familiares ao público.
- Economia: remover repetição e ornamentação que compete com o conteúdo. Não esconder conteúdo indispensável.

## Processo de composição

1. Mapear informação primária, secundária e utilitária.
2. Criar wireframe em escala de cinza com conteúdo real; verificar foco e ordem de leitura.
3. Aplicar identidade cromática e fontes; testar uma imagem dominante e imagens multicoloridas.
4. Verificar consistência em desktop/mobile, páginas curtas e densas.
5. Revisar se cada tratamento tem função e se a página não reproduz mecanicamente outro projeto.

## Avaliação de alternativas de paleta

Modelo interno, não pontuação cientificamente validada: compatibilidade com outras cores (25%), diferenciação (20%), acessibilidade (20%), versatilidade (15%), adequação editorial (10%), expansão (10%). Avaliar os mesmos layouts com cada opção. Contraste obrigatório não pode ser compensado por média alta.
