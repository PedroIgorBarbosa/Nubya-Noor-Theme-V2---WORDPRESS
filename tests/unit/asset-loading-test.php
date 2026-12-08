<?php
use PHPUnit\Framework\TestCase;
require_once NUBYA_NOOR_TEST_ROOT . '/inc/assets/enqueue-global.php';
require_once NUBYA_NOOR_TEST_ROOT . '/inc/assets/enqueue-templates.php';

final class AssetLoadingTest extends TestCase {
	public function test_shared_modules_exclude_article_and_home_modules(): void {
		$modules = nubya_noor_global_modules();
		self::assertContains( 'foundation/semantic-tokens', $modules );
		self::assertNotContains( 'layout/editorial-grid', $modules );
		self::assertSame( array_unique( $modules ), $modules );
	}
	public function test_route_selects_appropriate_styles(): void {
		self::assertContains( 'layout/editorial-grid', nubya_noor_template_modules( 'front' ) );
		self::assertNotContains( 'layout/editorial-grid', nubya_noor_template_modules( 'article' ) );
		self::assertSame( array(), nubya_noor_template_modules( 'unknown' ) );
	}
}
