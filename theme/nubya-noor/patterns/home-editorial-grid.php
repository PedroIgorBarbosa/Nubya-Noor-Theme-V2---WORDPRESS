<?php
/**
 * Title: Homepage editorial grid
 * Slug: nubya-noor/home-editorial-grid
 * Categories: nubya-editorial
 * Inserter: yes
 *
 * @package NubyaNoor
 */

?>
<!-- wp:query {"queryId":11,"query":{"perPage":7,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"ignore","inherit":false},"className":"nn-editorial-grid"} -->
<div class="wp-block-query nn-editorial-grid">
<!-- wp:post-template -->
<!-- wp:group {"className":"nn-post-card","layout":{"type":"default"}} -->
<div class="wp-block-group nn-post-card">
<!-- wp:post-featured-image {"sizeSlug":"large","isLink":false,"className":"nn-card-image"} /-->
<!-- wp:group {"className":"nn-post-card-copy","layout":{"type":"default"}} -->
<div class="wp-block-group nn-post-card-copy">
<!-- wp:post-terms {"term":"category","className":"nn-meta nn-editorial-taxonomy"} /-->
<!-- wp:post-title {"level":2,"isLink":true} /-->
<!-- wp:post-excerpt {"excerptLength":22,"moreText":"","showMoreOnNewLine":false} /-->
<!-- wp:post-date {"format":"M j, Y","className":"nn-meta"} /-->
</div>
<!-- /wp:group -->
</div>
<!-- /wp:group -->
<!-- /wp:post-template -->
<!-- wp:query-pagination {"layout":{"type":"flex","justifyContent":"center"}} -->
<!-- wp:query-pagination-previous {"label":"Previous"} /-->
<!-- wp:query-pagination-numbers /-->
<!-- wp:query-pagination-next {"label":"Next"} /-->
<!-- /wp:query-pagination -->
<!-- wp:query-no-results -->
<!-- wp:group {"className":"nn-empty","layout":{"type":"default"}} -->
<div class="wp-block-group nn-empty">
<!-- wp:paragraph -->
<p>No articles published yet.</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
<!-- /wp:query-no-results -->
</div>
<!-- /wp:query -->
