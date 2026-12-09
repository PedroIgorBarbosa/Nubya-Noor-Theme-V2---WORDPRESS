<?php
/**
 * Title: Standalone latest articles
 * Slug: nubya-noor/home-latest-articles
 * Categories: nubya-editorial
 * Inserter: yes
 *
 * @package NubyaNoor
 */

?>
<!-- wp:query {"queryId":13,"query":{"perPage":6,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"ignore","inherit":false},"className":"nn-grid"} -->
<div class="wp-block-query nn-grid">
<!-- wp:post-template -->
<!-- wp:pattern {"slug":"nubya-noor/post-card"} /-->
<!-- /wp:post-template -->
<!-- wp:query-no-results -->
<!-- wp:group {"className":"nn-empty","layout":{"type":"default"}} -->
<div class="wp-block-group nn-empty">
<!-- wp:paragraph -->
<p>No articles found.</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
<!-- /wp:query-no-results -->
</div>
<!-- /wp:query -->
