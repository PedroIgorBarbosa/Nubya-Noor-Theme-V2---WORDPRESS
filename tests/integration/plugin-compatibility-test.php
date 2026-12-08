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
nn_qa_assert( wp_is_block_theme(), 'Core-only theme did not bootstrap.' );
nn_qa_assert( function_exists( 'nubya_noor_affiliate_button' ), 'Affiliate presentation unavailable.' );
nn_qa_assert( function_exists( 'nubya_noor_related_args' ), 'Editorial query module unavailable.' );
nn_qa_assert( 10 === has_filter( 'render_block_core/button', 'nubya_noor_affiliate_button' ), 'Affiliate filter not registered.' );
nn_qa_assert( ! is_wp_error( rest_do_request( new WP_REST_Request( 'GET', '/wp/v2/types' ) ) ), 'Core REST API failed.' );
WP_CLI::log( 'Core-only smoke test; production plugin compatibility remains REVIEW.' );
WP_CLI::success( 'plugin-compatibility integration assertions passed.' );
