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
$settings = wp_get_global_settings();
nn_qa_assert( ! empty( $settings['color']['palette']['theme'] ), 'Missing native color presets.' );
$palette = array_column( $settings['color']['palette']['theme'], 'color', 'slug' );
foreach ( array( 'paper' => '#ffffff', 'ink' => '#181615', 'ruby-red' => '#9b111e' ) as $slug => $color ) {
	nn_qa_assert( strtolower( $palette[$slug] ?? '' ) === $color, 'Global Styles preset missing: ' . $slug );
}
nn_qa_assert( current_theme_supports( 'block-templates' ) || wp_is_block_theme(), 'Editor template support missing.' );
WP_CLI::success( 'editor integration assertions passed.' );
