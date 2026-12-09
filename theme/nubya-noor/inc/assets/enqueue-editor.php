<?php
/**
 * Assets / enqueue editor.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Keep the editing canvas aligned with front-end presentation. */
function nubya_noor_enqueue_editor() {
	$modules = array_unique(
		array_merge(
			nubya_noor_global_modules(),
			nubya_noor_template_modules( 'front' ),
			nubya_noor_template_modules( 'article' ),
			nubya_noor_template_modules( 'listing' ),
			array( 'editor/editor', 'editor/editor-overrides' )
		)
	);
	$paths   = array();
	foreach ( $modules as $module ) {
		$relative = 'assets/css/' . $module . '.css';
		if ( is_file( get_theme_file_path( $relative ) ) ) {
			$paths[] = $relative;
		}
	}
	add_editor_style( $paths );
}
add_action( 'after_setup_theme', 'nubya_noor_enqueue_editor', 20 );
