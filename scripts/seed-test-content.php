<?php
/**
 * Idempotent, local-only QA seed. Run through wp-env cli.
 */
if ( ! defined( 'WP_CLI' ) || ! WP_CLI || 'local' !== wp_get_environment_type() ) {
    throw new RuntimeException( 'Refusing to seed a non-local WordPress environment.' );
}
if ( ! in_array( wp_parse_url( home_url(), PHP_URL_HOST ), array( 'localhost', '127.0.0.1' ), true ) ) {
    WP_CLI::error( 'Only loopback fixtures are allowed.' );
}
$fixture = WP_CONTENT_DIR . '/nn-tests/fixtures/articles/content.json';
$data    = json_decode( file_get_contents( $fixture ), true, 512, JSON_THROW_ON_ERROR );
foreach ( $data['posts'] as $item ) {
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
        'post_type'     => 'post',
        'post_status'   => 'publish',
        'post_name'     => $item['slug'],
        'post_title'    => $item['title'],
        'post_content'  => $item['content'],
        'post_category' => array( (int) $term['term_id'] ),
        'meta_input'    => array( '_nn_qa_fixture' => 1 ),
    );
    if ( $existing ) {
        $post['ID'] = $existing->ID;
    }
    $id = wp_insert_post( $post, true );
    if ( is_wp_error( $id ) ) {
        WP_CLI::error( $id->get_error_message() );
    }
}
WP_CLI::success( 'Local QA fixtures are ready.' );
