<?php
/**
 * Setup / pattern categories.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Organize editor-insertable patterns. */
function nubya_noor_pattern_categories() {
	$categories = array(
		'nubya-editorial' => __( 'Nubya Noor: editorial', 'nubya-noor' ),
		'nubya-commerce'  => __( 'Nubya Noor: buying guides', 'nubya-noor' ),
		'nubya-media'     => __( 'Nubya Noor: media', 'nubya-noor' ),
	);
	foreach ( $categories as $slug => $label ) {
		register_block_pattern_category( $slug, array( 'label' => $label ) );
	}
}
add_action( 'init', 'nubya_noor_pattern_categories' );
