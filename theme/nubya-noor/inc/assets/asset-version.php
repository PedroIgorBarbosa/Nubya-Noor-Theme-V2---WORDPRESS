<?php
/**
 * Assets / asset version.
 *
 * @package NubyaNoor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/**
 * Return the modification time or stable theme version for a missing asset.
 *
 * @param string $path Absolute path.
 * @param string $fallback Theme version.
 * @return string
 */
function nubya_noor_asset_version( $path, $fallback ) {
	if ( ! is_file( $path ) || ! is_readable( $path ) ) {
		return (string) $fallback;
	}
	$modified = filemtime( $path );
	return false === $modified ? (string) $fallback : (string) $modified;
}
