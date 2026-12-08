# anti-slop-design 2.0.0

Skill de direção artística e engenharia frontend. Preserva a pesquisa anterior de identidade e tipografia e acrescenta layout, UI/UX, movimento, arquitetura de informação, implementação, testes e um motor de decisão contextual. O objetivo é substituir o uso automático de clichês por escolhas justificadas, não banir estilos nem detectar autoria por IA.

## Instalação
Extraia a pasta `anti-slop-design` (com SKILL.md na raiz) no diretório de skills aceito pelo seu agente, conforme documentação do ambiente. Não inclui dependência obrigatória para leitura. O kit não instala nem ativa temas. Em Codex, use o diretório de skills suportado pelo seu workspace/versão; confirme a descoberta antes de usar. O manifesto e os recursos usam organização de Agent Skills. Não houve teste de instalação em um agente externo.

## Uso
Peça: "Use anti-slop-design. Leia SKILL.md, o perfil de marca se aplicável, avalie padrões conforme o contexto, implemente a página e apresente evidências dos gates. Não aplique estilo por default; não invente funcionalidades nem dados."

Na raiz da skill, Python 3.9+ (stdlib para regras, contraste e unidades):

```sh
python -m unittest discover -s tests -p 'test_unit*.py' -v
python scripts/design_policy.py cases examples/decision-cases.json
python scripts/design_policy.py decide LY-01 examples/hero-tradeoff.json
python scripts/design_policy.py contract examples/contract-example.json
python scripts/check_contrast.py '#9B111E' '#FFFFFF'
```

O comando `decide` de exemplo retorna AVOID (exit 1): isso é uma recomendação válida, não falha do motor. `cases` e `contract` devem retornar 0. Use `assets/design-contract.json` como template; evidências de fatos são obrigatórias quando true/false, e unknown é null. O contrato precisa ser reavaliado após implementação. Um contrato válido não prova que todas as decisões foram inventariadas ou que as premissas são verdadeiras.

### Testes de navegador opcionais
```sh
python -m pip install playwright
python -m playwright install chromium
python -m unittest discover -s tests -p 'test_browser*.py' -v
python scripts/browser_audit.py examples/good.html --widths 320 375 768 1024 1440 1920 --screenshots ./captures --output ./browser-report.json
```

O navegador pode ser instalado via Playwright ou indicado por `CHROMIUM_PATH` (caminho absoluto do executável); se ausente, tenta Chromium do sistema. Para fixtures locais, o auditor carrega HTML autocontido via `set_content` e bloqueia solicitações de rede. Para aplicações com assets relativos, sirva em ambiente de testes e passe a URL HTTP(S) autorizada; não faça auditoria destrutiva em produção. O auditor verifica overflow, alt ausente, fragmentos quebrados, links placeholder, nomes aproximados, landmarks, H1 editorial, IDs duplicados, erros JS e requisições que falharam. Não é uma implementação completa do algoritmo de nomes acessíveis; revise achados, falsos positivos e falsos negativos. Não clica em controles automaticamente, não valida todos os destinos externos, não mede WCAG completa ou Core Web Vitals. Testes E2E do projeto são separados.

### Release
Preencha uma cópia de `assets/audit-report.json`, incluindo testes, evidências, limitações e notas justificadas. `python scripts/design_policy.py audit CAMINHO.json` verifica gates e rubrica. O template vazio falha intencionalmente. O mecanismo não valida a veracidade da evidência; revisar com inspeção, testes e resultados reais. Scripts não substituem decisão de direção artística.

Códigos: 0 = condição satisfeita (em decide, USE); 1 = decisão diferente de USE / gate falhou / achado de auditoria; 2 = entrada/ambiente inválido ou auditoria não concluída (os testes unittest usam códigos próprios). Um status REPLACE/AVOID pode ser uma decisão correta; jamais relaxar critérios para obter exit 0.

## Organização
- `SKILL.md`: fluxo obrigatório, roteamento e regras de entrega.
- `references/`: identidade, tipografia, pesquisa, perfil Nubya Noor, catálogo de 37 padrões, método de decisão, layout, UX, frontend, gates.
- `policies/element-rules.json`: fonte de verdade computável das regras; atualizar catálogo e casos junto com a política.
- `assets/`: contratos, modelo de relatório e contraste da marca.
- `examples/`: galeria, receitas, páginas positivas/negativas e fixtures de decisões.
- `scripts/`: motor, contraste, triagem DOM.
- `tests/`: unidade e integração em browser.
- `evidence/`: logs de execução nesta criação, capturas e relatórios. Não confundir com testes do tema final.

## Decisões de projeto e limites
37 padrões, pesos 1–3, limiar +2, pontuação de release >=85 e dimensão >=4 são regras internas autorais; não são um classificador científico de AI slop. Priorize princípios e objetivos reais. Evidência qualitativa pode justificar uma exceção estética, nunca um requisito obrigatório. O perfil Nubya Noor mantém Paper, Ink, Ruby Red; Source Serif 4 e Public Sans são candidatas, não fontes aprovadas. Não foram incluídos arquivos de fonte. Nenhum tema foi criado/ativado aqui. Valide CMS, backend, acessibilidade completa e desempenho em ambiente real.

## Organização no repositório

O catálogo Markdown e os JSON extensos foram separados em arquivos por família de regra. Os arquivos JSON originais são índices; o leitor Python recompõe a coleção na ordem original. O manifesto avulso v1 está preservado em `references/legacy-skill-v1.md`, sem criar uma segunda skill ativa com o mesmo nome.
