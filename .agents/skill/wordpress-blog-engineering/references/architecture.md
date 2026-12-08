# Arquitetura e edição

## Escolha contextual
- Block theme: padrão preferido para publicação editável no Site Editor, se a versão do WP e integrações forem compatíveis. Requer style.css com cabeçalho e templates/index.html; theme.json é recomendado. Use `theme.json` v3 a partir do WP 6.6; use o schema da versão alvo (não trunk em CI estável). Não adote atributos de blocos indisponíveis na versão alvo.
- Clássico: use se integrações/legado tornarem blocos inviáveis; evite misturar duas hierarquias por acidente. Híbrido é possível, mas precisa de contrato de templates e hooks. Headless só se requisitos concretos justificarem outro frontend, preview, autenticação, cache, SEO e manutenção extras.
- Page builder não é inerentemente lento; compare edição, HTML, CSS/JS, lock-in, custo e métricas. Não instalar só para reproduzir recursos nativos.

## Tema de blocos
`style.css`, `theme.json`, `templates/index.html`, `templates/front-page.html`, `home.html`, `single.html`, `page.html`, `archive.html`, `search.html`, `404.html` conforme necessidades; `parts/header.html`, `parts/footer.html`; `patterns/*.php`, `assets/fonts`, `assets/css`, `assets/js`, `functions.php` e `inc/` somente quando necessários. `front-page` é a página inicial, `home` é o índice de posts (podem coincidir dependendo de Settings > Reading). `category`, `tag`, `author` podem usar fallback archive ou templates específicos. Não duplique templates sem diferença real. Templates de blocos usam comentários de blocos válidos, não PHP inline. Testar parse/render e salvar no editor sem bloco inválido.

## Tema x plugin
| Tema | Core/plugin/serviço |
|---|---|
| Layout, tokens, templates, estilos, padrões | Conteúdo, CPT/taxonomias permanentes, metadados, SEO, redirects |
| Apresentação de produtos e espaços de anúncio | Identificação de afiliados, produtos persistentes, consentimento e analytics |
| Aparência da newsletter | Cadastro, tratamento, envio e armazenamento de consentimento |

Um único proprietário para canonical, Open Graph e schema, sitemap, cache e redirects. Inventarie conflitos, não desative um plugin necessário para economizar bytes. Preserve wp_head/wp_footer no tema clássico e hooks nativos em ambos. Use enqueues, handles, versões e dependências. Core block themes gerenciam hooks do documento; não recriar manualmente.

## Site Editor e versionamento
User-saved `wp_template`, `wp_template_part` e `wp_global_styles` podem prevalecer sobre arquivos. Antes de concluir que o CSS/template não funciona, inspecione overrides e tema ativo. Exporte alterações autorizadas do Site Editor, compare com Git e incorpore conscientemente aos arquivos. Não apagar overrides automaticamente; backup e reconciliação de diferenças. Locks apenas quando protegem elementos indispensáveis; permitir editar texto, mídia, padrões e navegação. Validar criação/edição de post, preview, troca de menu, estilos, edição de template e export/import em staging.

**Positivo:** Gutenberg + Query Loop + patterns e CSS de bloco. **Negativo:** HTML monolítico hardcoded, falsas categorias por ?s=, conteúdo e formulário persistente acoplados ao tema. Critério: editor real e front exibem conteúdo equivalente, sem invalid blocks e sem dados perdidos ao trocar tema.
