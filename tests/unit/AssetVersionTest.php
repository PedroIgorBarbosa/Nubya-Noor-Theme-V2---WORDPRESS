<?php
use PHPUnit\Framework\TestCase;
require_once NUBYA_NOOR_TEST_ROOT . '/inc/assets/asset-version.php';

final class AssetVersionTest extends TestCase {
	public function test_missing_file_has_stable_fallback(): void {
		self::assertSame( '0.2.0', nubya_noor_asset_version( __DIR__ . '/missing.css', '0.2.0' ) );
	}
	public function test_existing_file_uses_mtime(): void {
		$path = tempnam( sys_get_temp_dir(), 'nn-' );
		try {
			touch( $path, 1700000000 );
			clearstatcache( true, $path );
			self::assertSame( '1700000000', nubya_noor_asset_version( $path, 'fallback' ) );
			touch( $path, 1700000200 );
			clearstatcache( true, $path );
			self::assertSame( '1700000200', nubya_noor_asset_version( $path, 'fallback' ) );
		} finally {
			unlink( $path );
		}
	}
}
