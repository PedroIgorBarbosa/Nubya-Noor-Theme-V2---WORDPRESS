<?php
/**
 * Native block theme support.
 */
if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

function nubya_noor_theme_setup() {
    add_theme_support( 'wp-block-styles' );
}
add_action( 'after_setup_theme', 'nubya_noor_theme_setup' );
