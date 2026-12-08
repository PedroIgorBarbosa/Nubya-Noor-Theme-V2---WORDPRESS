# Sistema tipográfico

## Evidência e limites

A Anthropic descreve convergência dos modelos para fontes populares de interface, inclusive quando solicitados a usar alternativas supostamente distintivas. Isso sustenta revisar defaults; não demonstra que essas famílias sejam ruins ou que identifiquem autoria. A própria orientação oficial passou a destacar tratamentos tipográficos repetitivos, não apenas nomes de fontes.

| Grupo | Famílias | Política |
|---|---|---|
| Defaults explicitamente citados pela Anthropic | Inter, Roboto, Arial, Open Sans, Lato, fontes do sistema, Space Grotesk | Não selecionar automaticamente como identidade; permitir fallback e razões funcionais |
| Risco contextual de template | Plus Jakarta Sans, DM Sans, Outfit, Manrope, Poppins, Montserrat | Avaliar com exemplos reais; sem alegação de prevalência científica |
| Monoespaçadas | JetBrains Mono, Fira Code, IBM Plex Mono | Reservar para código/dados que realmente se beneficiem de mono |
| Serifadas editoriais populares | EB Garamond, Playfair Display, Crimson Pro, Instrument Serif | Não banir; avaliar se repetem uma fórmula de luxo artificial |

## Seleção

Escolher a família conforme público, extensão dos textos, caracteres (incluindo diacríticos), números, licenciamento, pesos, tamanho óptico quando disponível e desempenho. Não trocar fontes a cada página do mesmo produto. Para comparar famílias, manter layout e conteúdo constantes. Renderizar amostras reais antes de aprovar. Se não houver fonte instalada ou disponível, identificar a prévia como fallback.

Candidatas para explorar, sujeitas a validação: Source Serif 4 (editorial), Public Sans (interface), Libre Franklin (interface), Literata (leitura), Libre Caslon Text (leitura editorial), IBM Plex Sans (contexto técnico). Não transformar estas opções em uma nova lista de defaults obrigatórios.

## Tratamentos a evitar como padrão

- Palavra avulsa destacada em itálico, outra fonte ou cor sem significado.
- Eyebrow decorativo acima de todo título, com letras muito espaçadas.
- Metadados unidos por vários separadores e pequenas etiquetas mono em todas as seções.
- Todos os títulos em maiúsculas; alternância arbitrária de pesos; corpo com texto excessivamente leve.
- Estilo de título ou corpo com contraste insuficiente; textos reduzidos para caber em cards.

## Escala de partida para publicação editorial

Valores de partida ajustáveis ao projeto, não norma universal. Preferir `rem`, limites de `clamp()` e escala semântica; validar zoom.

| Papel | Tamanho sugerido | Entrelinha |
|---|---|---|
| Manchete | 32–56 px | 1.1–1.2 |
| H2 | 26–36 px | 1.2–1.3 |
| H3 | 20–26 px | 1.25–1.35 |
| Texto de artigo | 17–20 px | 1.5–1.75 |
| Interface e descrição | 15–17 px | 1.4–1.6 |
| Metadado secundário | 13–14 px | 1.4–1.5 |

Meta inicial de 55–75 caracteres por linha em artigos desktop, calibrada pela fonte e língua; não restringir largura fixa em mobile. Evitar justificação que produza lacunas irregulares. Navegação e formulários devem permanecer legíveis e não truncar informações necessárias. Números tabulares quando úteis à comparação.

## Implementação e testes

- Preferir uma família editorial e uma funcional quando necessário. Aplicar nomes por papel, ex. `--font-heading`, `--font-body`, `--font-ui`.
- Carregar variantes realmente usadas e definir `font-display` adequado; priorizar apenas recursos críticos e medir efeitos no LCP/CLS.
- Testar bloqueio/falha da fonte web, caracteres acentuados, parágrafo longo, preço, tabelas e títulos de múltiplas linhas.
- Testar ampliação de 200% e reflow sem perda de conteúdo ou funcionalidade nos termos da WCAG aplicáveis.
- Não incluir arquivos proprietários de fontes sem licença.
