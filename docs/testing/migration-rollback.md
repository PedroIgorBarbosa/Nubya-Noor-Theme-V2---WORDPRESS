# Migration and rollback

Status: REVIEW. Do not execute on production without explicit approval.

## Preparation
1. Inventory the live WordPress version, PHP, current theme, plugins, templates, menus, widgets, article metadata, URLs, affiliate and newsletter providers, caches and indexing configuration.
2. Create database and file backups and test their restoration in isolated staging.
3. Clone the production database and media into access-controlled, non-indexable staging. Do not expose private data in QA artifacts.
4. Compare representative post URLs, taxonomy pages, media, metadata, disclosures, redirects and structured data before and after theme activation.
5. Approve typography, Site Editor editing/save/reload, visual review, all required gates and integration behavior before packaging.

## Controlled activation
Record previous theme and configuration. Apply only the reviewed package in staging first. Verify existing content, search, archives, categories, affiliates and accessibility. Production activation is a separate explicit decision. Avoid changing existing posts and permalinks.

## Rollback
If critical regressions occur, reactivate the previous theme, restore configuration and clear caches. Restore a tested backup only when necessary and with explicit approval, preserving any later legitimate content changes. Verify the same URL and content samples after rollback.

## Evidence
Record environment, commit, package checksum, backups/restoration evidence, pre/post comparison, screenshots, reviewer and decision. No live migration or rollback rehearsal has yet been verified.

## Preview without overwriting the current theme

The current active theme uses slug nubya-noor. The development preview ZIP
must contain only nubya-noor-v2-preview/ and identify itself as a preview.
Install on a separate local or staging WordPress, never over the existing
production directory. Template overrides and Global Styles stored for the old
stylesheet are not automatically migrated. Preserve the existing navigation
post and explicitly select or create the intended menu in Site Editor.
Compare the legacy article's inline images, contents anchors, tables and
affiliate links before approving migration. Do not delete old theme or posts.
