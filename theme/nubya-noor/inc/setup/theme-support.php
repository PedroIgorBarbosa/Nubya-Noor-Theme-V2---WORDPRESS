<?php
/**
 * Setup / theme support.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Register native theme support. */
function nubya_noor_theme_setup() {
	add_theme_support( 'wp-block-styles' );
	add_theme_support( 'editor-styles' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'html5', array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script' ) );
}
add_action( 'after_setup_theme', 'nubya_noor_theme_setup' );

/**
 * Add a scoped theme class for front-end enhancements.
 *
 * @param array $classes Existing body classes.
 * @return array
 */
function nubya_noor_body_class( $classes ) {
	$classes[] = 'nn-theme';
	return $classes;
}
add_filter( 'body_class', 'nubya_noor_body_class' );
