<?php
use PHPUnit\Framework\TestCase;
require_once NUBYA_NOOR_TEST_ROOT . '/inc/rendering/editorial-queries.php';

final class EditorialQueryTest extends TestCase {
	public function test_related_excludes_current_and_preserves_other_exclusions(): void {
		$query = nubya_noor_related_args( array( 'post__not_in' => array( 8 ) ), 7, array( 4, '5' ) );
		self::assertSame( array( 8, 7 ), $query['post__not_in'] );
		self::assertSame( array( 4, 5 ), $query['category__in'] );
		self::assertSame( 3, $query['posts_per_page'] );
		self::assertSame( 'publish', $query['post_status'] );
	}
	public function test_no_categories_never_returns_every_post(): void {
		self::assertSame( array( 0 ), nubya_noor_related_args( array(), 7, array() )['post__in'] );
	}
	public function test_empty_region_is_omitted(): void {
		self::assertSame( '', nubya_noor_hide_empty_related( '<div></div>', array( 'attrs' => array( 'className' => 'nn-related-query' ) ) ) );
		self::assertSame( '<div></div>', nubya_noor_hide_empty_related( '<div></div>', array() ) );
	}
}
