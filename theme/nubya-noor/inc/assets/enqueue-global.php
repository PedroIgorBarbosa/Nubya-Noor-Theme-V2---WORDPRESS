<?php
/**
 * Assets / enqueue global.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Shared front-end assets in dependency order. */
function nubya_noor_global_modules() {
	return array(
		'foundation/reset',
		'foundation/semantic-tokens',
		'foundation/typography',
		'foundation/accessibility',
		'foundation/motion',
		'layout/container',
		'layout/stack',
		'global/header',
		'global/masthead',
		'global/navigation',
		'global/footer',
		'global/search',
		'components/buttons',
		'components/links',
		'components/forms',
	);
}

/** Only the shared layer is loaded on every public route. */
function nubya_noor_enqueue_global() {
	wp_enqueue_style( 'nubya-noor-theme', get_stylesheet_uri(), array(), wp_get_theme()->get( 'Version' ) );
	$dependency = 'nubya-noor-theme';
	foreach ( nubya_noor_global_modules() as $module ) {
		nubya_noor_enqueue_style( $module, array( $dependency ) );
		$dependency = nubya_noor_style_handle( $module );
	}
}
add_action( 'wp_enqueue_scripts', 'nubya_noor_enqueue_global', 10 );
