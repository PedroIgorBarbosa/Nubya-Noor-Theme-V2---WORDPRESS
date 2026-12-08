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
$post = get_page_by_path( 'nn-fixture-guide', OBJECT, 'post' );
nn_qa_assert( $post, 'Missing fixture post.' );
$categories = wp_get_post_categories( $post->ID );
$query = new WP_Query( nubya_noor_related_args( array(), $post->ID, $categories ) );
nn_qa_assert( $query->post_count > 0 && $query->post_count <= 3, 'Related query limit failed.' );
foreach ( $query->posts as $related ) {
	nn_qa_assert( $related->ID !== $post->ID, 'Related query includes current article.' );
	nn_qa_assert( (bool) array_intersect( $categories, wp_get_post_categories( $related->ID ) ), 'Unrelated category.' );
}
$empty = new WP_Query( nubya_noor_related_args( array(), $post->ID, array() ) );
nn_qa_assert( 0 === $empty->post_count, 'No-category query must be empty.' );
WP_CLI::success( 'query-loop integration assertions passed.' );
