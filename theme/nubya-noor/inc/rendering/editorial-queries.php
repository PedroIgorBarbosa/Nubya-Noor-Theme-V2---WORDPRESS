<?php
/**
 * Rendering / editorial queries.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Scope related query arguments to real categories.
 *
 * @param array $query Existing query arguments.
 * @param int   $post_id Current post.
 * @param array $categories Category IDs.
 * @return array
 */
function nubya_noor_related_args( $query, $post_id, $categories ) {
	$ids                          = array_values( array_filter( array_map( 'intval', $categories ) ) );
	$query['post_type']           = 'post';
	$query['post_status']         = 'publish';
	$query['posts_per_page']      = 3;
	$query['ignore_sticky_posts'] = true;
	$query['no_found_rows']       = true;
	$query['post__not_in']        = array_values( array_unique( array_merge( $query['post__not_in'] ?? array(), array( (int) $post_id ) ) ) );
	$query['category__in']        = $ids;
	if ( empty( $ids ) ) {
		$query['post__in'] = array( 0 );
	}
	return $query;
}

/**
 * Restrict only the explicitly marked related posts loop.
 *
 * @param array    $query Query arguments.
 * @param WP_Block $block Post template block.
 * @return array
 */
function nubya_noor_related_query( $query, $block ) {
	$classes = explode( ' ', $block->parsed_block['attrs']['className'] ?? '' );
	if ( ! in_array( 'nn-related-items', $classes, true ) || ! is_singular( 'post' ) ) {
		return $query;
	}
	$post_id = get_queried_object_id();
	return nubya_noor_related_args( $query, $post_id, wp_get_post_categories( $post_id ) );
}
add_filter( 'query_loop_block_query_vars', 'nubya_noor_related_query', 10, 2 );

/**
 * Suppress the empty related region without changing other queries.
 *
 * @param string $content Rendered block.
 * @param array  $block Parsed block.
 * @return string
 */
function nubya_noor_hide_empty_related( $content, $block ) {
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	if ( in_array( 'nn-related-query', $classes, true ) && false === strpos( $content, 'wp-block-post-template' ) ) {
		return '';
	}
	return $content;
}
add_filter( 'render_block_core/query', 'nubya_noor_hide_empty_related', 10, 2 );
