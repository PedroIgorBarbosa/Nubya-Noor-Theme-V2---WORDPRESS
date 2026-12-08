<?php
/**
 * Accessible commercial presentation for explicitly marked native blocks.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Qualify a button only when the editor explicitly marks it as affiliate.
 *
 * @param string $content Rendered button.
 * @param array  $block Parsed block.
 * @return string
 */
function nubya_noor_affiliate_button( $content, $block ) {
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	if ( ! in_array( 'is-style-nn-affiliate', $classes, true ) && ! in_array( 'nn-affiliate-link', $classes, true ) ) {
		return $content;
	}
	$processor = new WP_HTML_Tag_Processor( $content );
	if ( ! $processor->next_tag( 'A' ) ) {
		return '';
	}
	$href = trim( (string) $processor->get_attribute( 'href' ) );
	if ( ! preg_match( '#^https?://#i', $href ) || ! wp_parse_url( $href, PHP_URL_HOST ) ) {
		return '';
	}
	if ( $href ) {
		$tokens   = preg_split( '/\s+/', trim( (string) $processor->get_attribute( 'rel' ) ), -1, PREG_SPLIT_NO_EMPTY );
		$tokens[] = 'sponsored';
		if ( '_blank' === $processor->get_attribute( 'target' ) ) {
			$tokens[] = 'noopener';
		}
		$processor->set_attribute( 'rel', implode( ' ', array_unique( $tokens ) ) );
	}
	return $processor->get_updated_html();
}
add_filter( 'render_block_core/button', 'nubya_noor_affiliate_button', 10, 2 );

/**
 * Make designated comparison figures keyboard-scrollable.
 *
 * @param string $content Rendered table.
 * @param array  $block Parsed block.
 * @return string
 */
function nubya_noor_accessible_table( $content, $block ) {
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	if ( ! array_intersect( $classes, array( 'nn-comparison-table', 'nn-spec-table' ) ) ) {
		return $content;
	}
	$processor = new WP_HTML_Tag_Processor( $content );
	if ( $processor->next_tag( 'FIGURE' ) ) {
		$processor->set_attribute( 'tabindex', '0' );
		$processor->set_attribute( 'role', 'region' );
		$processor->set_attribute( 'aria-label', __( 'Product comparison table', 'nubya-noor' ) );
	}
	while ( $processor->next_tag( 'TH' ) ) {
		if ( null === $processor->get_attribute( 'scope' ) ) {
			$processor->set_attribute( 'scope', 'col' );
		}
	}
	return $processor->get_updated_html();
}
add_filter( 'render_block_core/table', 'nubya_noor_accessible_table', 10, 2 );

/**
 * Do not render empty product action groups from incomplete editor patterns.
 *
 * @param string $content Rendered Buttons block.
 * @param array  $block Parsed block.
 * @return string
 */
function nubya_noor_product_actions( $content, $block ) {
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	if ( in_array( 'nn-product-action', $classes, true ) && false === strpos( $content, '<a ' ) ) {
		return '';
	}
	return $content;
}
add_filter( 'render_block_core/buttons', 'nubya_noor_product_actions', 10, 2 );
