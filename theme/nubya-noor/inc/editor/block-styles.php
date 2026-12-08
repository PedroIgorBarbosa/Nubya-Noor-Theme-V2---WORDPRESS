<?php
/**
 * editor / block styles.
 *
 * @package NubyaNoor
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Provide optional editor-controlled variations, rather than forcing card styling. */
function nubya_noor_block_styles() {
	register_block_style(
		'core/group',
		array( 'name' => 'nn-separated', 'label' => __( 'Editorial separation', 'nubya-noor' ), 'inline_style' => '.wp-block-group.is-style-nn-separated{border-block-start:1px solid var(--nn-border);padding-block-start:var(--wp--preset--spacing--50)}' )
	);
}
add_action( 'init', 'nubya_noor_block_styles' );
