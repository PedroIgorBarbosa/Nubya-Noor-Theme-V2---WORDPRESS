<?php
/** Examples only: integrate/test in WordPress before use. */
if ( ! defined( 'ABSPATH' ) ) { exit; }
// Use the actual slot width when setting sizes; WordPress controls loading heuristics.
function wbe_example_image( int $attachment_id ): string {
    return wp_get_attachment_image( $attachment_id, 'large', false, array( 'sizes' => '(max-width: 768px) 100vw, 760px' ) );
}
// A limited secondary query without pagination. Use the main query for archives.
function wbe_example_recent(): WP_Query {
    return new WP_Query( array( 'post_type' => 'post', 'post_status' => 'publish', 'posts_per_page' => 6, 'no_found_rows' => true, 'ignore_sticky_posts' => true ) );
}
// Escape values at the output boundary. URLs must be validated against business rules upstream.
function wbe_example_affiliate( string $url, string $label ): void {
    $safe = esc_url( $url, array( 'https', 'http' ) );
    if ( '' === $safe ) { return; }
    printf( '<a href="%s" rel="sponsored">%s</a>', $safe, esc_html( $label ) );
}
// Example only. After consuming a secondary loop, call wp_reset_postdata().
