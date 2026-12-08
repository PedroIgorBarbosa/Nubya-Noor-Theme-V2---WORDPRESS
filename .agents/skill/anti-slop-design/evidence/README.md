# Evidências da criação do kit

Ambiente: Python 3.13.5, Chromium 144.0.7559.96 headless, Playwright 1.57.0. Fixtures HTML autocontidas e sem acesso a rede. A navegação direta via file:// foi bloqueada pela política do navegador; a execução final usa set_content com requisições bloqueadas. A suíte final foi repetida após essa adaptação e passou.

- `unit-tests.txt`: 50 testes unitários passaram, incluindo 74 subcasos sintéticos (dois por regra).
- `browser-tests.txt`: 11 testes de integração passaram, incluindo seis larguras, busca, filtros, estado vazio, limpeza, foco, details por teclado, link, stress de título e detecção de falhas da fixture negativa.
- `decision-cases-report.json`: 74/74 classificações esperadas.
- `contract-report.json`: contrato de planejamento hipotético validado estruturalmente, não relatório de release.
- `browser-good.json`: zero achados na triagem DOM das larguras 320, 375, 768, 1024, 1440 e 1920.
- `browser-bad.json`: achados intencionais, código 1 esperado (375/1440). Testes negativos verificam que os problemas são detectados, não que a página negativa seja aprovada.
- Capturas desktop/mobile das fixtures e galeria: revisão de composição; não teste das fontes definitivas nem do WordPress.

Limitações: o tema final ainda não existe; CMS, backend, testes completos de acessibilidade, navegadores além de Chromium, dispositivos reais, métricas de campo e instalação da skill em agentes não foram validados. A auditoria do kit não é certificação WCAG ou avaliação automática de qualidade estética.
