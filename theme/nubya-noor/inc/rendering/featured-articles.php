<?php
/**
 * Present existing article images in listing cards without modifying posts.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Find the first local image referenced in existing article markup.
 *
 * @param string $content Stored post content.
 * @return int Attachment ID, or zero.
 */
function nubya_noor_inline_image_id( $content ) {
	$processor = new WP_HTML_Tag_Processor( substr( $content, 0, 65536 ) );
	while ( $processor->next_tag( 'IMG' ) ) {
		$classes = (string) $processor->get_attribute( 'class' );
		if ( preg_match( '/(?:^|\s)wp-image-(\d+)(?:\s|$)/', $classes, $matches ) ) {
			$id = (int) $matches[1];
			if ( wp_attachment_is_image( $id ) ) {
				return $id;
			}
		}
	}
	return 0;
}

/**
 * Use an inline Media Library image only for an explicitly marked article card.
 *
 * @param string   $content Rendered image block.
 * @param array    $block Parsed block.
 * @param WP_Block $instance Block instance with current post context.
 * @return string
 */
function nubya_noor_card_image( $content, $block, $instance ) {
	$classes = preg_split( '/\s+/', $block['attrs']['className'] ?? '', -1, PREG_SPLIT_NO_EMPTY );
	if ( ! in_array( 'nn-card-image', $classes, true ) || '' !== trim( $content ) ) {
		return $content;
	}
	$post_id = (int) ( $instance->context['postId'] ?? 0 );
	if ( ! $post_id || 'publish' !== get_post_status( $post_id ) || post_password_required( $post_id ) ) {
		return $content;
	}
	$id = nubya_noor_inline_image_id( (string) get_post_field( 'post_content', $post_id, 'raw' ) );
	if ( ! $id ) {
		return $content;
	}
	$size = $block['attrs']['sizeSlug'] ?? 'nn-editorial';
	if ( ! in_array( $size, array( 'large', 'medium', 'nn-editorial' ), true ) ) {
		$size = 'nn-editorial';
	}
	$image = wp_get_attachment_image( $id, $size );
	if ( ! $image ) {
		return $content;
	}
	return '<figure class="wp-block-post-featured-image nn-card-image">' . $image . '</figure>';
}
add_filter( 'render_block_core/post-featured-image', 'nubya_noor_card_image', 10, 3 );
