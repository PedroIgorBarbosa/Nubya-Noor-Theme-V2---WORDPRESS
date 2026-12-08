# Mídia e imagens

Preserve original autorizado e a qualidade editorial. Use Media Library, attachment ID, alt útil (alt vazio para decorativa), legenda/crédito quando aplicável, fonte/licença, dimensões e data quando importante. Evite hotlink não autorizado, imagens remotas instáveis e dados pessoais. WordPress fornece srcset e sizes via APIs de imagem; verifique HTML efetivo e o candidato baixado em DPRs distintos. Defina tamanhos por slot real, não todos os cortes possíveis. WebP/AVIF quando encoder, compatibilidade e qualidade permitirem; SVG somente sanitizado/autor confiável; PNG para casos que exigem precisão/transparência. Fotografias 320/640/960/1440px são ponto de partida, não limites universais. Não destruir texto pequeno de ilustrações médicas.

- LCP: imagem no HTML, sem lazy, prioridade adequada. Não aumentar qualidade artificialmente com upscaling.
- Offscreen: lazy nativo quando apropriado, dimensões, não esconder conteúdo essencial sem JS.
- Vídeo/GIF: avaliar substituição por MP4/WebM e poster, controles e transcrição/legendas quando aplicável; não autoplay com som; redução de movimento. Não baixar vídeo completo para thumbnail.
- Fontes: licença junto ao arquivo, WOFF2, subconjunto validado para idioma, fallback funcional; sem download indiscriminado.

Exemplo PHP: `wp_get_attachment_image( $id, 'large', false, array( 'sizes' => '(max-width: 768px) 100vw, 760px' ) );` Ajustar sizes ao slot efetivo, deixar core inferir atributos por padrão. Use `examples/recipes.php` como referência, não importar sem integração.

Teste: visual em mobile/desktop e conexão limitada, imagem ausente/corrompida, alt, aspecto, srcset e candidato real, bytes, prioridades e CLS. Regenerar thumbnails apenas em staging ou operação autorizada com backup; medir espaço e fila para grandes acervos.
