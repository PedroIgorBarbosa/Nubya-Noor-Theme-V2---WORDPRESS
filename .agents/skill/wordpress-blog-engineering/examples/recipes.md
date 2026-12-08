# Receitas: fazer / não fazer

## 1. Template de bloco
Fazer: `<!-- wp:template-part {"slug":"header","tagName":"header"} /-->` com part existente e blocos válidos. Em archives, Query Loop com `inherit:true`, Post Template e Query Pagination. Testar com a versão real no editor.
Não fazer: inserir PHP dentro de templates/*.html ou hardcode de cards. Não usar links `?s=` para fingir categorias.

## 2. Mídia
Fazer: API de attachments, dimensions, sizes coerente; sem lazy no LCP medido. Não fazer: `<img loading="lazy" fetchpriority="high">` no candidato LCP. `good.html` e `bad.html` são exemplos de triagem, não páginas completas de produção. As imagens são referências fictícias.

## 3. Estilos
Fazer: registrar estilo específico `wp_enqueue_block_style('core/table', array('handle'=>'site-table', 'src'=>get_theme_file_uri('assets/css/table.css'), 'path'=>get_theme_file_path('assets/css/table.css')))` no hook apropriado, após criar arquivo e verificar versão; medir se o carregamento é condicional. Não fazer: CSS gigante em todas as páginas ou dequeue cego.

## 4. SEO e dinheiro
Fazer: plugin SEO proprietário, links afiliados com sponsored e disclosure, dados verdadeiros. Não fazer: markup de review fake ou canonical duplicado. Os hosts/valores dos exemplos são sintéticos.

## 5. Performance
Fazer: medir com protocolo controlado, separar fonte de campo e lab. Não fazer: declarar LCP de 1s por tamanho de ZIP. `measurement-*.json` são fixtures do avaliador, não métricas reais.

## 6. Cache
Fazer: bypass de logged-in, preview, admin, POST e variantes privadas; invalidation testada. Não fazer: copiar configuração genérica de edge cache sem inventário. Nunca testar isolamento com dados reais de clientes em fixtures.

## 7. Integração
Fazer: teste WP real, PHP lint, PHPCS, PHPUnit, Playwright. Não fazer: tratar mocks e inspeção estática como garantia de render, integração ou WCAG.
