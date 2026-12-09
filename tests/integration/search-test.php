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
$query = new WP_Query( array( 'post_type' => 'post', 's' => 'moisturizer', 'fields' => 'ids' ) );
$fixture = get_page_by_path( 'nn-fixture-guide', OBJECT, 'post' );
nn_qa_assert( $fixture && in_array( $fixture->ID, $query->posts, true ), 'Search lost matching article.' );
$empty = new WP_Query( array( 's' => 'nn-no-result-963791', 'post_type' => 'post' ) );
nn_qa_assert( 0 === $empty->post_count, 'Expected empty result.' );
WP_CLI::success( 'search integration assertions passed.' );
