<?php
/**
 * Bootstrap.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
// Load only modules with real, scoped behavior.
$nubya_noor_modules = array(
	'setup/theme-support.php',
	'setup/image-sizes.php',
	'setup/translations.php',
	'setup/pattern-categories.php',
	'assets/asset-version.php',
	'assets/register-styles.php',
	'assets/enqueue-global.php',
	'assets/enqueue-blocks.php',
	'assets/enqueue-templates.php',
	'assets/enqueue-editor.php',
	'editor/block-styles.php',
	'rendering/editorial-queries.php',
	'rendering/featured-articles.php',
	'rendering/image-attributes.php',
	'integrations/affiliate-presentation.php',
);
foreach ( $nubya_noor_modules as $nubya_noor_module ) {
	require_once __DIR__ . '/' . $nubya_noor_module;
}
unset( $nubya_noor_modules, $nubya_noor_module );
