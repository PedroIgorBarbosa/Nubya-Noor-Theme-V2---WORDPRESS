# ADR-005: Isolated test harness

wp-env with a loopback WordPress 6.6.2 fixture and PHP 8.3 is the compatibility baseline, not a production recommendation. Use Node 22, Docker, PHP 8.3, Composer and Python 3.12. npm install and composer install are development-only until generated lockfile policy is resolved. WP-CLI integration scripts execute with real Core. PHPUnit runs pure helper tests. Playwright runs Chromium, Firefox and WebKit; axe and manual checks complement it. Local Docker/WordPress cannot be verified from this session. CI must report failures, not substitute fixture tests for production compatibility.

References: https://developer.wordpress.org/block-editor/reference-guides/packages/packages-env/ and https://developer.wordpress.org/themes/global-settings-and-styles/custom-templates/.
