# Exemplos do perfil

`theme-profile-fixture` tem os arquivos mínimos para teste de contrato estático. Não é tema funcional/instalável de produção; os templates deliberadamente contêm apenas parágrafo. O auditor não mede renderização nem editor. `../assets/theme-json-base.json` é exemplo de tokens e estilos; ajustar schema e decidir fontes após validação. Use a Anti-Slop Design v2 para exemplos visuais e WordPress Blog Engineering para receitas técnicas.

Exemplo positivo: bloco Query Loop herdando contexto em archive, cards de posts reais e paginação. Negativo: cards hardcoded e categorias em links de pesquisa. Positivo: tabela comparativa semântica com foto e preço verificado; negativo: preço inventado/estrela fake. Positivo: home configurável no Site Editor; negativo: PHP monolítico com todos os textos hardcoded. Positivo: ads off sem espaço em branco; negativo: renderizar placeholders de anúncios inativos. Testar cada um na integração real.
