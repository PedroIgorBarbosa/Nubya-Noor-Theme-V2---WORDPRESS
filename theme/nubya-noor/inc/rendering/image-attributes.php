<?php
/**
 * Rendering / image attributes.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Set responsive candidate sizes for the theme's named image slots.
 *
 * @param array        $attributes Image attributes.
 * @param string|array $size Requested size.
 * @return array
 */
function nubya_noor_image_slot_attributes( $attributes, $size ) {
	if ( empty( $attributes['srcset'] ) ) {
		return $attributes;
	}
	if ( 'nn-article' === $size ) {
		$attributes['sizes'] = '(max-width: 792px) calc(100vw - 2rem), 760px';
	} elseif ( 'nn-editorial' === $size ) {
		$attributes['sizes'] = '(max-width: 560px) calc(100vw - 2rem), (max-width: 1000px) 45vw, 420px';
	}
	return $attributes;
}

/**
 * Adapt only named slots; preserve Core loading and priority attributes.
 *
 * @param array        $attributes Image attributes.
 * @param WP_Post      $attachment Attachment.
 * @param string|array $size Requested size.
 * @return array
 */
function nubya_noor_image_attributes( $attributes, $attachment, $size ) {
	return nubya_noor_image_slot_attributes( $attributes, $size );
}
add_filter( 'wp_get_attachment_image_attributes', 'nubya_noor_image_attributes', 10, 3 );
