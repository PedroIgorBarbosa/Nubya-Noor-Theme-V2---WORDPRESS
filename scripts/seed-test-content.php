<?php
/**
 * Idempotent, loopback-only synthetic QA content. Never run in production.
 */
if ( ! defined( 'WP_CLI' ) || ! WP_CLI || 'local' !== wp_get_environment_type() ) {
	throw new RuntimeException( 'Refusing to seed a non-local WordPress environment.' );
}
if ( ! in_array( wp_parse_url( home_url(), PHP_URL_HOST ), array( 'localhost', '127.0.0.1' ), true ) ) {
	WP_CLI::error( 'Only loopback fixtures are allowed.' );
}
update_option( 'blogname', 'Nubya Noor QA' );
update_option( 'blog_public', 0 );
update_option( 'show_on_front', 'posts' );
update_option( 'posts_per_page', 5 );
update_option( 'permalink_structure', '/%postname%/' );
flush_rewrite_rules();
$fixture = WP_CONTENT_DIR . '/nn-tests/fixtures/articles/content.json';
$data = json_decode( file_get_contents( $fixture ), true, 512, JSON_THROW_ON_ERROR );
for ( $i = 1; $i <= 12; $i++ ) {
	$data['posts'][] = array(
		'slug' => sprintf( 'nn-qa-story-%02d', $i ),
		'title' => sprintf( 'QA fixture: beauty guide %02d', $i ),
		'category' => 'nn-fixture-beauty',
		'content' => '<!-- wp:paragraph --><p>Synthetic pagination fixture.</p><!-- /wp:paragraph -->',
	);
}
require_once ABSPATH . 'wp-admin/includes/file.php';
require_once ABSPATH . 'wp-admin/includes/media.php';
require_once ABSPATH . 'wp-admin/includes/image.php';
foreach ( $data['posts'] as $index => $item ) {
	$existing = get_page_by_path( $item['slug'], OBJECT, 'post' );
	if ( $existing && ! get_post_meta( $existing->ID, '_nn_qa_fixture', true ) ) {
		WP_CLI::error( 'Fixture slug conflicts with non-fixture content.' );
	}
	$term = term_exists( $item['category'], 'category' );
	if ( ! $term ) {
		$term = wp_insert_term( $item['category'], 'category', array( 'slug' => $item['category'] ) );
	}
	if ( is_wp_error( $term ) ) {
		WP_CLI::error( $term->get_error_message() );
	}
	$post = array(
		'post_type' => 'post',
		'post_status' => 'publish',
		'post_name' => $item['slug'],
		'post_title' => $item['title'],
		'post_content' => $item['content'],
		'post_date' => gmdate( 'Y-m-d H:i:s', strtotime( '2025-01-31 12:00:00 UTC' ) - 86400 * $index ),
		'post_category' => array( (int) ( is_array( $term ) ? $term['term_id'] : $term ) ),
		'meta_input' => array( '_nn_qa_fixture' => 1 ),
	);
	if ( $existing ) {
		$post['ID'] = $existing->ID;
	}
	$id = wp_insert_post( wp_slash( $post ), true );
	if ( is_wp_error( $id ) ) {
		WP_CLI::error( $id->get_error_message() );
	}
	if ( in_array( $item['slug'], array( 'nn-fixture-guide', 'nn-fixture-comparison' ), true ) && ! has_post_thumbnail( $id ) ) {
		if ( ! function_exists( 'imagecreatetruecolor' ) ) {
			WP_CLI::error( 'GD required for responsive media fixtures.' );
		}
		$image = imagecreatetruecolor( 1440, 960 );
		imagefill( $image, 0, 0, imagecolorallocate( $image, 238, 229, 221 ) );
		imagefilledrectangle( $image, 500, 220, 940, 740, imagecolorallocate( $image, 155, 17, 30 ) );
		$tmp = wp_tempnam( 'nn-qa.jpg' );
		imagejpeg( $image, $tmp, 85 );
		imagedestroy( $image );
		$media = media_handle_sideload( array( 'name' => 'nn-qa.jpg', 'tmp_name' => $tmp ), $id );
		if ( is_wp_error( $media ) ) {
			@unlink( $tmp );
			WP_CLI::error( $media->get_error_message() );
		}
		update_post_meta( $media, '_wp_attachment_image_alt', 'Synthetic geometric QA image' );
		set_post_thumbnail( $id, $media );
	}
}
$page = get_page_by_path( 'nn-qa-about', OBJECT, 'page' );
if ( $page && ! get_post_meta( $page->ID, '_nn_qa_fixture', true ) ) {
	WP_CLI::error( 'Fixture page slug conflict.' );
}
if ( ! $page ) {
	$id = wp_insert_post( array(
		'post_type' => 'page', 'post_status' => 'publish', 'post_name' => 'nn-qa-about',
		'post_title' => 'QA about', 'post_content' => '<p>Local fixture page.</p>',
		'meta_input' => array( '_nn_qa_fixture' => 1 ),
	), true );
	if ( is_wp_error( $id ) ) {
		WP_CLI::error( $id->get_error_message() );
	}
}
WP_CLI::success( 'Local QA fixtures are ready.' );
