<?php
/**
 * editor / editor settings.
 *
 * @package NubyaNoor
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
/** Preserve native editor capabilities; do not lock the owner's templates. */
function nubya_noor_editor_settings( $settings ) {
	return $settings;
}
// No hook: native settings remain untouched unless compatibility requires a change.
