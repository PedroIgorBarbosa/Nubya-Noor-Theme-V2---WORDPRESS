<?php
/**
 * Assets / enqueue templates.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Select route-specific style modules.
 *
 * @param string $route Route group.
 * @return array
 */
function nubya_noor_template_modules( $route ) {
	switch ( $route ) {
		case 'front':
			return array(
				'layout/grid',
				'components/post-card',
				'components/post-card-horizontal',
				'components/pagination',
				'components/empty-state',
				'layout/editorial-grid',
				'layout/split',
				'pages/home',
			);
		case 'listing':
			return array(
				'layout/grid',
				'components/post-card',
				'components/post-card-horizontal',
				'components/pagination',
				'components/empty-state',
				'pages/archive',
				'pages/category',
				'pages/author',
				'pages/search',
			);
		case 'article':
		case 'page':
			return array(
				'layout/manuscript',
				'layout/split',
				'components/post-card',
				'article/header',
				'article/body',
				'article/metadata',
				'article/author',
				'article/headings',
				'article/lists',
				'article/quotations',
				'article/references',
				'article/table-of-contents',
				'article/related-posts',
				'article/comments',
				'components/product-card',
				'components/product-shortlist',
				'components/comparison-table',
				'components/specifications',
				'components/pros-cons',
				'components/disclosure',
				'media/images',
				'media/figures',
				'media/galleries',
				'media/illustrations',
				'media/video',
				'pages/buying-guide',
				'pages/review',
				'pages/comparison',
				'pages/tutorial',
				'pages/topic-hub',
			);
		case 'error':
			return array( 'components/empty-state', 'pages/error-404' );
		default:
			return array();
	}
}

/** Load the current route's styles. */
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
