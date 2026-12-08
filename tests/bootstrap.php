<?php
/**
 * Isolated PHP test bootstrap; no WordPress/database required for pure helpers.
 * Integration scripts instead run through WP-CLI in the local wp-env.
 */
define( 'ABSPATH', __DIR__ . '/' );
define( 'NUBYA_NOOR_TEST_ROOT', dirname( __DIR__ ) . '/theme/nubya-noor' );
