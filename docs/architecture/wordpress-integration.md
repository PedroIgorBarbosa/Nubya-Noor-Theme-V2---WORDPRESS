# WordPress integration inventory

Target fixture: WordPress 6.6.2 / PHP 8.3, wp-env on loopback. Compatibility is not yet verified. The existing production site's versions, plugin list, reading settings, existing template overrides, affiliate tracking, SEO owner, subscriptions and consent provider remain unknown. Obtain read-only inventory and backup before authorized migration.

Core owns content, permalinks and media. A single SEO owner emits canonical/schema/meta; do not generate duplicates. Newsletter and ads require real providers; omit public controls/slots without them. Existing affiliate URLs must not be rewritten arbitrarily. Keep posts, author/date, metadata and URLs unchanged during theme switch.
