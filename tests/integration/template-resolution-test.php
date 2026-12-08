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
nn_qa_assert( wp_is_block_theme(), 'Expected native block theme.' );
foreach ( array( 'front-page', 'single', 'page', 'archive', 'category', 'tag', 'date', 'author', 'search', '404', 'home', 'index' ) as $slug ) {
	$template = get_block_template( get_stylesheet() . '//' . $slug, 'wp_template' );
	nn_qa_assert( $template && has_blocks( $template->content ), 'Missing template: ' . $slug );
}
$registry = WP_Block_Patterns_Registry::get_instance();
nn_qa_assert( $registry->is_registered( 'nubya-noor/home-editorial-grid' ), 'Editorial grid not registered.' );
WP_CLI::success( 'template-resolution integration assertions passed.' );
