<?php
/** WordPress integration gate, run through isolated wp-env WP-CLI. */
if ( ! defined( 'WP_CLI' ) || ! WP_CLI || 'local' !== wp_get_environment_type() ) {
	throw new RuntimeException( 'Local WordPress CLI required.' );
}
function nn_qa_assert( $condition, $message ) {
	if ( ! $condition ) {
		WP_CLI::error( $message );
	}
}
$args = array( 'post_type' => 'post', 'post_status' => 'publish', 'posts_per_page' => 5, 'fields' => 'ids', 'ignore_sticky_posts' => true );
$first = new WP_Query( array_merge( $args, array( 'paged' => 1 ) ) );
$second = new WP_Query( array_merge( $args, array( 'paged' => 2 ) ) );
nn_qa_assert( 5 === $first->post_count && 5 === $second->post_count, 'Expected two full fixture pages.' );
nn_qa_assert( $first->max_num_pages >= 3, 'Expected pagination.' );
nn_qa_assert( ! array_intersect( $first->posts, $second->posts ), 'Repeated posts across pages.' );
WP_CLI::success( 'pagination integration assertions passed.' );
