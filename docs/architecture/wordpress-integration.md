# WordPress integration inventory

Target fixture: WordPress 6.6.2 / PHP 8.3, wp-env on loopback. Compatibility is not yet verified. The existing production site's versions, plugin list, reading settings, existing template overrides, affiliate tracking, SEO owner, subscriptions and consent provider remain unknown. Obtain read-only inventory and backup before authorized migration.

Core owns content, permalinks and media. A single SEO owner emits canonical/schema/meta; do not generate duplicates. Newsletter and ads require real providers; omit public controls/slots without them. Existing affiliate URLs must not be rewritten arbitrarily. Keep posts, author/date, metadata and URLs unchanged during theme switch.

## Read-only inventory for the editorial continuation

The active website uses the existing stylesheet slug nubya-noor. Do not install
a ZIP with that same directory over it. A separate preview slug preserves the
existing theme files and avoids reusing its template overrides accidentally.

The public inventory returned one published long-form post without a featured
image and with a Media Library image embedded in its opening HTML. The post
uses custom scoped classes for figures, a contents navigation, galleries and
scrollable tables. The new theme must preserve the original HTML, links,
attachment IDs, and URLs. Listing cards may derive an image from an existing
attachment referenced near the start of that post; do not update its metadata.

The published category was the generic default category, not an actual editorial
taxonomy. Do not fabricate topics or show an empty discovery heading. The
default navigation uses a native Home link and real nonempty topic links; the
existing menu remains available in the Site Editor for deliberate selection.
The current site has a cache plugin and an email-marketing integration installed.
Their configurations and working subscription handler are not confirmed.
Do not write provider settings or insert an assumed shortcode.

Public content is English while the installation's language setting is
Portuguese (Brazil). Review public language settings separately during migration;
the theme must not change the site's database language or editor preferences.
Production version, PHP runtime, cache measurements and full plugin compatibility
still require staging evidence. No production changes made.
