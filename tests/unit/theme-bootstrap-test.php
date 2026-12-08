<?php
use PHPUnit\Framework\TestCase;
require_once NUBYA_NOOR_TEST_ROOT . '/inc/bootstrap.php';

final class ThemeBootstrapTest extends TestCase {
	public function test_bootstrap_registers_real_hooks_once(): void {
		$hooks = $GLOBALS['nn_test_hooks'];
		$callbacks = array_column( $hooks, 1 );
		foreach ( array( 'nubya_noor_theme_setup', 'nubya_noor_enqueue_global', 'nubya_noor_enqueue_blocks', 'nubya_noor_enqueue_templates', 'nubya_noor_enqueue_editor' ) as $callback ) {
			self::assertSame( 1, count( array_keys( $callbacks, $callback, true ) ) );
		}
		self::assertNotContains( 'nubya_noor_register_scripts', $callbacks );
	}
}
