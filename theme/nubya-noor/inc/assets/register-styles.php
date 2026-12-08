<?php
/**
 * Assets / register styles.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/**
 * Return the handle used by the registered module.
 *
 * @param string $module Module path.
 * @return string
 */
function nubya_noor_style_handle( $module ) {
	return 'nubya-noor-' . str_replace( '/', '-', $module );
}

/**
 * Register a style only when it is implemented and readable.
 *
 * @param string $module Module path.
 * @param array  $dependencies Style dependencies.
 * @return bool
 */
function nubya_noor_register_style( $module, $dependencies = array() ) {
	$relative = 'assets/css/' . $module . '.css';
	$path     = get_theme_file_path( $relative );
	if ( ! is_file( $path ) ) {
		return false;
	}
	wp_register_style(
		nubya_noor_style_handle( $module ),
		get_theme_file_uri( $relative ),
		$dependencies,
		nubya_noor_asset_version( $path, wp_get_theme()->get( 'Version' ) )
	);
	wp_style_add_data( nubya_noor_style_handle( $module ), 'path', $path );
	return true;
}

/**
 * Register and enqueue the specified implemented module.
 *
 * @param string $module Module path.
 * @param array  $dependencies Style dependencies.
 */
function nubya_noor_enqueue_style( $module, $dependencies = array() ) {
	if ( nubya_noor_register_style( $module, $dependencies ) ) {
		wp_enqueue_style( nubya_noor_style_handle( $module ) );
	}
}
