<?php
/** WordPress integration gate, run through isolated wp-env WP-CLI. */
if ( ! defined( 'WP_CLI' ) || ! WP_CLI || 'local' !== wp_get_environment_type() ) {
	throw new RuntimeException( 'Local WordPress CLI required.' );
}
function nn_qa_assert( $condition, $message ) {
	if ( ! $condition ) {
		WP_CLI::error( $message );
	}
}
$plain = '<a href="https://example.test/a" target="_blank" rel="nofollow">Test</a>';
$marked = nubya_noor_affiliate_button( $plain, array( 'attrs' => array( 'className' => 'is-style-nn-affiliate' ) ) );
$tag = new WP_HTML_Tag_Processor( $marked );
$tag->next_tag( 'A' );
$rel = explode( ' ', $tag->get_attribute( 'rel' ) );
foreach ( array( 'nofollow', 'sponsored', 'noopener' ) as $token ) {
	nn_qa_assert( in_array( $token, $rel, true ), 'Missing rel token: ' . $token );
}
nn_qa_assert( $plain === nubya_noor_affiliate_button( $plain, array() ), 'Unmarked link modified.' );
$table = nubya_noor_accessible_table( '<figure><table><tr><th scope="row">A</th><th>B</th></tr></table></figure>', array( 'attrs' => array( 'className' => 'nn-comparison-table' ) ) );
nn_qa_assert( str_contains( $table, 'tabindex="0"' ) && str_contains( $table, 'scope="row"' ) && str_contains( $table, 'scope="col"' ), 'Table accessibility enhancement failed.' );
WP_CLI::success( 'affiliate integration assertions passed.' );
