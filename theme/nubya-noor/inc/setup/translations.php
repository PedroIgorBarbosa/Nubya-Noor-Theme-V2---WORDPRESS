<?php
/**
 * Setup / translations.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Load translations from the theme, if provided. */
function nubya_noor_translations() {
	load_theme_textdomain( 'nubya-noor', get_template_directory() . '/languages' );
}
add_action( 'after_setup_theme', 'nubya_noor_translations' );
