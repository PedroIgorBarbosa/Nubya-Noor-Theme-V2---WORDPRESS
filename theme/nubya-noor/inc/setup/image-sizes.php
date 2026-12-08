<?php
/**
 * Setup / image sizes.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Register only the image crops consumed by editorial layouts. */
function nubya_noor_image_sizes() {
	add_image_size( 'nn-editorial', 640, 480, true );
	add_image_size( 'nn-article', 1440, 0, false );
}
add_action( 'after_setup_theme', 'nubya_noor_image_sizes' );
