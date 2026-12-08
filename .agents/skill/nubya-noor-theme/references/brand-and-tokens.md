# Identidade Nubya Noor

## Aprovado pelo usuário
| Base | Slug | Hex | Papel |
|---|---|---|---|
| Paper | paper | #FFFFFF | Fundo, texto sobre Ruby |
| Ink | ink | #181615 | Texto, contraste estrutural |
| Ruby Red | ruby-red | #9B111E | Assinatura, links, ações principais |

Não trocar Ruby por Crimson (#B82535), Oxblood ou Terracotta sem aprovação. Branco dominante, preto estrutural, Ruby pontual conforme função; porcentagens de área são orientação estética, não gate automático. Use presets de cor em theme.json e tokens semânticos para componentes. Cores derivadas cinza/estados/categorias são permitidas se aprovadas, nomeadas e verificadas; não acrescentar nova assinatura. `policies/profile.json` registra paleta base e extensões aprovadas (inicialmente nenhuma). Texto Ruby sobre Ink não possui contraste suficiente para texto comum; preferir Paper sobre Ink. Links no texto sublinhados ou distinguíveis além da cor. Estados de erro/sucesso incluem texto/ícone, não só matiz.

## Tipografia (candidatas, não aprovadas)
- Source Serif 4: títulos, marca tipográfica quando adequado; testar corpo de artigos longos.
- Public Sans: interface, tabelas, controles e comparativos; testar corpo.
- Comparar com 1–2 alternativas abertas de origem editorial usando exatamente o mesmo conteúdo. Não proibir fontes por nome; evitar reprodução automática de padrões identificados na pesquisa. Não depender de mono, italics de enfeite ou tracking de etiquetas. Hospedar localmente WOFF2 com licença, variantes limitadas e fallback. Não redistribuir fonte sem verificar direitos.

## Composição
1320px wide e 760px content são referências aprovadas na configuração anterior; 65–75ch para parágrafo como alvo inicial sujeito a teste. Grid hierárquico na home, modular quando itens equivalentes, leitura manuscrito em artigos. Sem hero promocional gigante, gradientes/3D/sombras decorativas por padrão, carrossel sem função ou fake stats. Não exigir ausência de todo card, borda ou movimento: consultar motor de decisão anti-slop. Fotografias e ilustrações verdadeiras, proporções coerentes, conteúdo com prioridade. Definir tokens de espaçamento e breakpoints via necessidades reais; sem hex hardcoded repetido em CSS quando houver token.

## Contrato WordPress
`assets/theme-json-base.json` é exemplo de configuração cromática para WP 6.6; adaptar `$schema` ao WordPress instalado. Não é aprovação de fonte nem tema completo. Manter estilos de fundo/texto/link/botão vinculados a preset. Não introduzir defaults de paleta/gradientes do core sem decisão. Customização de cores do usuário deve preservar opções necessárias e evitar paletas descontroladas; ajustar editor conforme fluxo. O script valida base e extensões aprovadas no arquivo; overrides do Site Editor precisam de teste real.
