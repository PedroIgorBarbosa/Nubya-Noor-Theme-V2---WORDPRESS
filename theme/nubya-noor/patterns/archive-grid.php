<?php
/**
 * Title: Archive grid
 * Slug: nubya-noor/archive-grid
 * Categories: nubya-editorial
 * Inserter: no
 *
 * @package NubyaNoor
 */

?>
<!-- wp:query {"queryId":1,"query":{"perPage":10,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"ignore","inherit":true},"className":"nn-grid"} -->
<div class="wp-block-query nn-grid">
<!-- wp:post-template -->
<!-- wp:pattern {"slug":"nubya-noor/post-card"} /-->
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
<p>No articles in this collection yet.</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
<!-- /wp:query-no-results -->
</div>
<!-- /wp:query -->
