<?php
/**
 * Assets / enqueue blocks.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Core block styles load on demand and in the editor. */
function nubya_noor_enqueue_blocks() {
	$blocks = array(
		'navigation',
		'query',
		'post-template',
		'post-title',
		'post-featured-image',
		'image',
		'gallery',
		'table',
		'quote',
		'details',
		'button',
		'search',
		'embed',
	);
	foreach ( $blocks as $block ) {
		$relative = 'assets/css/blocks/core-' . $block . '.css';
		$path     = get_theme_file_path( $relative );
		if ( is_file( $path ) ) {
			wp_enqueue_block_style(
				'core/' . $block,
				array(
					'handle' => 'nubya-noor-core-' . $block,
					'src'    => get_theme_file_uri( $relative ),
					'path'   => $path,
					'ver'    => nubya_noor_asset_version( $path, wp_get_theme()->get( 'Version' ) ),
				)
			);
		}
	}
}
add_action( 'init', 'nubya_noor_enqueue_blocks' );
