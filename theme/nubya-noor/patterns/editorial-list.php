<?php
/**
 * Title: Recent articles list
 * Slug: nubya-noor/editorial-list
 * Categories: nubya-editorial
 * Inserter: yes
 *
 * @package NubyaNoor
 */

?>
<!-- wp:query {"queryId":22,"query":{"perPage":6,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"ignore","inherit":false},"className":"nn-editorial-list"} -->
<div class="wp-block-query nn-editorial-list">
<!-- wp:post-template -->
<!-- wp:pattern {"slug":"nubya-noor/post-card-horizontal"} /-->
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
