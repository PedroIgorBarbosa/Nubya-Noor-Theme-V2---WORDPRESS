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
	$post_id    = get_queried_object_id();
	$categories = array_diff( wp_get_post_categories( $post_id ), array( nubya_noor_generic_category_id() ) );
	return nubya_noor_related_args( $query, $post_id, array_values( $categories ) );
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

/**
 * Exclude the generic WordPress category, but retain a deliberately renamed one.
 *
 * @return int
 */
function nubya_noor_generic_category_id() {
	$id   = (int) get_option( 'default_category' );
	$term = get_term( $id, 'category' );
	return $term instanceof WP_Term && 'uncategorized' === $term->slug ? $id : 0;
}

/**
 * Render actual published topics in the theme's scoped category lists.
 *
 * @param string $content Rendered block.
 * @param array  $block Parsed block.
 * @return string
 */
function nubya_noor_topic_list( $content, $block ) {
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	$nav     = in_array( 'nn-nav-topics', $classes, true );
	if ( ! $nav && ! in_array( 'nn-category-list', $classes, true ) ) {
		return $content;
	}
	$terms = get_categories(
		array(
			'hide_empty' => true,
			'exclude'    => array( nubya_noor_generic_category_id() ),
			'orderby'    => 'name',
			'order'      => 'ASC',
			'number'     => $nav ? 8 : 16,
		)
	);
	$items = array();
	foreach ( $terms as $term ) {
		$url = get_term_link( $term );
		if ( ! is_wp_error( $url ) ) {
			$items[] = '<li><a href="' . esc_url( $url ) . '">' . esc_html( $term->name ) . '</a></li>';
		}
	}
	if ( ! $items ) {
		return '';
	}
	$class = $nav ? 'nn-nav-topics' : 'nn-category-list';
	return '<ul class="wp-block-categories-list wp-block-categories ' . esc_attr( $class ) . '">' . implode( '', $items ) . '</ul>';
}
add_filter( 'render_block_core/categories', 'nubya_noor_topic_list', 10, 2 );

/**
 * Do not show a heading for an empty discovery section.
 *
 * @param string $content Rendered group.
 * @param array  $block Parsed block.
 * @return string
 */
function nubya_noor_empty_topic_group( $content, $block ) {
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	if ( in_array( 'nn-home-categories', $classes, true ) && false === strpos( $content, 'nn-category-list' ) ) {
		return '';
	}
	return $content;
}
add_filter( 'render_block_core/group', 'nubya_noor_empty_topic_group', 10, 2 );

/**
 * Avoid promoting Uncategorized as an editorial topic on cards and article headers.
 *
 * @param string   $content Rendered terms.
 * @param array    $block Parsed block.
 * @param WP_Block $instance Block with current post context.
 * @return string
 */
function nubya_noor_editorial_terms( $content, $block, $instance ) {
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	if ( ! in_array( 'nn-editorial-taxonomy', $classes, true ) || 'category' !== ( $block['attrs']['term'] ?? '' ) ) {
		return $content;
	}
	$generic = nubya_noor_generic_category_id();
	$post_id = (int) ( $instance->context['postId'] ?? 0 );
	$terms   = get_the_terms( $post_id, 'category' );
	if ( ! $generic || ! is_array( $terms ) ) {
		return $content;
	}
	$links = array();
	foreach ( $terms as $term ) {
		if ( $generic === (int) $term->term_id ) {
			continue;
		}
		$url = get_term_link( $term );
		if ( ! is_wp_error( $url ) ) {
			$links[] = '<a href="' . esc_url( $url ) . '" rel="tag">' . esc_html( $term->name ) . '</a>';
		}
	}
	return $links ? '<div class="taxonomy-category wp-block-post-terms nn-meta nn-editorial-taxonomy">' . implode( ', ', $links ) . '</div>' : '';
}
add_filter( 'render_block_core/post-terms', 'nubya_noor_editorial_terms', 10, 3 );
