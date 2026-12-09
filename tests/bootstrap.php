<?php
/**
 * Pure PHP unit tests use a minimal action/filter recorder.
 * Do not treat this as WordPress integration.
 */
define( 'ABSPATH', __DIR__ . '/' );
define( 'NUBYA_NOOR_TEST_ROOT', dirname( __DIR__ ) . '/theme/nubya-noor' );
$GLOBALS['nn_test_hooks'] = array();
function add_action( $hook, $callback, $priority = 10, $accepted_args = 1 ) {
	$GLOBALS['nn_test_hooks'][] = array( $hook, $callback, $priority, $accepted_args );
}
function add_filter( $hook, $callback, $priority = 10, $accepted_args = 1 ) {
	add_action( $hook, $callback, $priority, $accepted_args );
}
