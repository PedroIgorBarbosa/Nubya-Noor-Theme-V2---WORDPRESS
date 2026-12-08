# Architecture

Nubya Noor is a server-rendered WordPress block theme. The installable root is theme/nubya-noor. Templates compose, template parts share layout, patterns provide editable editorial sections, theme.json owns global presets. PHP connects Core hooks, CSS presents and JavaScript only enhances necessary interactions. All durable business behavior is external.

## Boundary
- WordPress: posts, taxonomies, users, menus, settings, media and template overrides.
- Integrations/plugins: SEO, affiliate contracts, newsletter processing, consent, advertising and analytics.
- Theme: semantic HTML and native blocks, registered styles, presentation and conditional adapters.

## Status
Development branch, not production release. Baseline commit 7d5c8bef1af93c999c2d38e0834b5edc00811f08. Production WordPress and PHP versions, plugins, overrides, URL export, cache and metrics are unverified. No deployment authorized.
