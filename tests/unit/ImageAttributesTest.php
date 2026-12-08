<?php
use PHPUnit\Framework\TestCase;
require_once NUBYA_NOOR_TEST_ROOT . '/inc/rendering/image-attributes.php';

final class ImageAttributesTest extends TestCase {
	public function test_image_slot_changes_only_sizes(): void {
		$attributes = array( 'srcset' => 'image.jpg 760w', 'loading' => 'lazy', 'width' => 760, 'height' => 400 );
		$result = nubya_noor_image_slot_attributes( $attributes, 'nn-article' );
		self::assertStringContainsString( '760px', $result['sizes'] );
		unset( $result['sizes'] );
		self::assertSame( $attributes, $result );
	}
	public function test_missing_srcset_and_other_size_are_untouched(): void {
		$attributes = array( 'src' => 'image.jpg' );
		self::assertSame( $attributes, nubya_noor_image_slot_attributes( $attributes, 'nn-article' ) );
		self::assertSame( $attributes, nubya_noor_image_slot_attributes( $attributes, 'thumbnail' ) );
	}
}
