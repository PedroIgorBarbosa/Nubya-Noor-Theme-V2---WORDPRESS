<?php
/**
 * assets / enqueue templates.
 *
 * @package NubyaNoor
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/**
 * Return the currently implemented route-dependent style modules.
 *
 * @param string $route Route group.
 * @return string[]
 */
function nubya_noor_template_modules( $route ) {
	$listing = array( 'layout/grid', 'components/post-card', 'components/post-card-horizontal', 'components/pagination', 'components/empty-state' );
	switch ( $route ) {
		case 'front':
			return array_merge( $listing, array( 'layout/editorial-grid', 'layout/split' ) );
		case 'listing':
			return $listing;
		case 'article':
		case 'page':
			return array( 'layout/manuscript', 'layout/split' );
		case 'error':
			return array( 'components/empty-state' );
		default:
			return array();
	}
}

/** Load modules only for the actual request. */
function nubya_noor_enqueue_templates() {
	$route = 'listing';
	if ( is_front_page() ) {
		$route = 'front';
	} elseif ( is_single() ) {
		$route = 'article';
	} elseif ( is_page() ) {
		$route = 'page';
	} elseif ( is_404() ) {
		$route = 'error';
	}
	foreach ( nubya_noor_template_modules( $route ) as $module ) {
		nubya_noor_enqueue_style( $module, array( 'nubya-noor-components-forms' ) );
	}
}
add_action( 'wp_enqueue_scripts', 'nubya_noor_enqueue_templates', 20 );
