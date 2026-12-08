# Exemplos de aprendizagem

- `gallery.html`: nove pares visuais esquemáticos; abra no navegador. Compare onde o padrão é apropriado e onde é redundante. Não são componentes interativos.
- `good.html`: pequena página editorial funcional, com dados demonstrativos marcados, ilustração SVG, busca e filtros locais, vazio, limpeza, âncoras, detalhes nativos e responsividade. Usa Georgia e Arial como fallbacks locais para isolar composição; não é uma aprovação das fontes da Nubya Noor.
- `bad.html`: fixture negativa deliberada; hero genérico, cards com ruído, links inertes, campo sem label, falta de alt, overflow e busca sem efeito. Nunca usar em produção. O teste negativo passa quando reconhece as falhas esperadas; a página ruim não está aprovada.
- `patterns.md`: dez receitas de implementação, com exemplos de fazer/não fazer, alternativas e testes.
- `decision-cases.json`: 74 casos sintéticos, dois para cada regra. Não são observações reais nem amostra estatística; verificam comportamento do motor.
- `hero-tradeoff.json`: caso com benefícios e riscos concorrentes (resultado AVOID, score −1).
- `contract-example.json`: contrato estruturalmente válido para um arquivo editorial hipotético. Premissas explicitadas; não é relatório de release.

Os HTMLs são autocontidos, sem CDN, dados pessoais, imagens/fontes externas ou backend. A galeria tem dois links relativos para as fixtures; abra os arquivos juntos. Para comparar visualmente os HTMLs de páginas, veja as capturas em `evidence/` na raiz da skill. As fontes da marca permanecem candidatas pendentes de validação.
