# AGENTS.md — Nubya Noor Theme V2

## Mandatory rules
- Maximum 300 lines per authored text file, counting comments and blank lines. Prefer cohesive modules of 50–150 lines. Refactor by responsibility; never minify to bypass the limit.
- Use native WordPress block themes, Site Editor and Gutenberg. Templates compose; parts share layout; patterns present.
- Use theme.json as the source of global design presets. Paper #FFFFFF, Ink #181615, Ruby Red #9B111E; typography is not yet approved.
- Apply anti-slop-design and WordPress blog engineering principles. Select elements contextually; no fabricated content, inert controls or unverified claims.
- PHP integrates with WordPress; CSS presents; JavaScript is limited to necessary behavior. Keep durable business logic, data, SEO management, subscriptions and analytics outside the theme.
- Register assets selectively. Respect accessibility, responsive design, SEO, security and performance budgets.
- Preserve existing posts, metadata, URLs and integrations. Do not activate or deploy the theme without authorization.
- Work in bounded modules. Reuse approved components. Implement tests and verify actual behavior; do not count placeholders or skipped tests as passing.
- This commit establishes a scaffold. Do not register planned patterns or load planned modules until they are implemented and tested.
- Run `python scripts/validate.py` before committing. All full release gates must pass before packaging or deployment.
- Update the directory tree in AGENTS.md and README.md when paths change. Keep both files within 300 lines.
- Binary media and font files are exempt from line counting; Git .gitkeep files retain otherwise empty directories.

## Directory tree

Sibling filenames separated by commas represent distinct files.

```text
Nubya-Noor-Theme-V2---WORDPRESS/
├── AGENTS.md, README.md, CHANGELOG.md, .gitignore
├── theme/
│   └── nubya-noor/
│       ├── style.css, theme.json, functions.php, screenshot.png, README.txt
│       ├── templates/
│       │   ├── index.html, front-page.html, home.html, single.html, page.html, archive.html, category.html
│       │   ├── tag.html, author.html, date.html, search.html, 404.html, article-buying-guide.html
│       │   └── article-review.html, article-comparison.html, article-tutorial.html, topic-hub.html
│       ├── parts/
│       │   ├── header.html, masthead.html, navigation.html, footer.html, footer-navigation.html
│       │   ├── article-header.html, article-meta.html, article-author.html, article-footer.html
│       │   └── article-navigation.html, archive-header.html, comments.html, sidebar.html
│       ├── patterns/
│       │   ├── home-featured.php, home-secondary-stories.php, home-latest-articles.php, home-buying-guides.php
│       │   ├── home-category-section.php, home-editorial-grid.php, home-newsletter.php, editorial-lead.php
│       │   ├── editorial-grid.php, editorial-list.php, editorial-split.php, editorial-highlight.php, post-card.php
│       │   ├── post-card-horizontal.php, post-card-compact.php, article-introduction.php, article-summary.php
│       │   ├── article-table-of-contents.php, article-key-takeaways.php, article-methodology.php
│       │   ├── article-references.php, article-faq.php, article-conclusion.php, article-related-posts.php
│       │   ├── media-image-caption.php, media-image-comparison.php, media-image-gallery.php
│       │   ├── media-medical-illustration.php, media-video.php, product-card.php, product-card-horizontal.php
│       │   ├── product-shortlist.php, product-comparison-table.php, product-specifications.php
│       │   ├── product-pros-cons.php, product-recommendation.php, affiliate-disclosure.php, archive-grid.php
│       │   ├── archive-list.php, archive-pagination.php, archive-empty.php, search-results.php, search-empty.php
│       │   ├── hub-introduction.php, hub-topic-grid.php, hub-article-list.php, layout-buying-guide.php
│       │   ├── layout-product-review.php, layout-comparison.php, layout-informational.php, layout-tutorial.php
│       │   ├── layout-scientific.php, institutional-about.php, institutional-contact.php
│       │   └── institutional-editorial-policy.php, error-404.php
│       ├── assets/
│       │   ├── css/
│       │   │   ├── foundation/
│       │   │   │   └── reset.css, semantic-tokens.css, typography.css, accessibility.css, motion.css
│       │   │   ├── layout/
│       │   │   │   └── container.css, grid.css, manuscript.css, editorial-grid.css, split.css, stack.css, sidebar.css
│       │   │   ├── global/
│       │   │   │   └── header.css, masthead.css, navigation.css, footer.css, search.css
│       │   │   ├── components/
│       │   │   │   ├── buttons.css, links.css, forms.css, post-card.css, post-card-horizontal.css, product-card.css
│       │   │   │   ├── product-shortlist.css, comparison-table.css, specifications.css, pros-cons.css, breadcrumbs.css
│       │   │   │   └── pagination.css, newsletter.css, disclosure.css, empty-state.css, ad-slot.css
│       │   │   ├── article/
│       │   │   │   ├── header.css, body.css, metadata.css, author.css, headings.css, lists.css, quotations.css
│       │   │   │   └── references.css, table-of-contents.css, related-posts.css, comments.css
│       │   │   ├── media/
│       │   │   │   └── images.css, figures.css, galleries.css, illustrations.css, video.css
│       │   │   ├── blocks/
│       │   │   │   ├── core-navigation.css, core-query.css, core-post-template.css, core-post-title.css
│       │   │   │   ├── core-post-featured-image.css, core-image.css, core-gallery.css, core-table.css, core-quote.css
│       │   │   │   └── core-details.css, core-button.css, core-search.css, core-embed.css
│       │   │   ├── pages/
│       │   │   │   ├── home.css, archive.css, category.css, author.css, search.css, buying-guide.css, review.css
│       │   │   │   └── comparison.css, tutorial.css, topic-hub.css, error-404.css
│       │   │   └── editor/
│       │   │       └── editor.css, editor-overrides.css
│       │   ├── js/
│       │   │   ├── navigation/
│       │   │   │   └── mobile-menu.js
│       │   │   ├── article/
│       │   │   │   └── table-of-contents.js, reading-progress.js
│       │   │   ├── components/
│       │   │   │   └── comparison-table.js, gallery.js
│       │   │   └── utilities/
│       │   │       └── dom.js, focus.js
│       │   ├── fonts/
│       │   │   └── .gitkeep
│       │   ├── icons/
│       │   │   └── .gitkeep
│       │   └── images/
│       │       └── .gitkeep
│       ├── inc/
│       │   ├── bootstrap.php
│       │   ├── setup/
│       │   │   └── theme-support.php, image-sizes.php, translations.php, pattern-categories.php
│       │   ├── assets/
│       │   │   ├── register-styles.php, register-scripts.php, enqueue-global.php, enqueue-blocks.php
│       │   │   └── enqueue-templates.php, enqueue-editor.php, asset-version.php
│       │   ├── editor/
│       │   │   └── block-styles.php, editor-settings.php
│       │   ├── rendering/
│       │   │   └── editorial-queries.php, featured-articles.php, image-attributes.php
│       │   └── integrations/
│       │       ├── seo-presentation.php, affiliate-presentation.php, newsletter-presentation.php
│       │       └── advertising-presentation.php
│       └── languages/
│           └── .gitkeep
├── config/
│   ├── architecture.json, quality-gates.json, performance-budget.json, line-limit.json
│   └── supported-browsers.json, supported-versions.json
├── tests/
│   ├── unit/
│   │   ├── theme-bootstrap-test.php, asset-version-test.php, asset-loading-test.php, image-attributes-test.php
│   │   └── editorial-query-test.php, design-tokens-test.py
│   ├── architecture/
│   │   ├── file-size-test.py, directory-structure-test.py, template-reference-test.py
│   │   ├── pattern-registration-test.py, theme-json-test.py, dependency-boundary-test.py
│   │   └── asset-reference-test.py
│   ├── integration/
│   │   ├── template-resolution-test.php, query-loop-test.php, pagination-test.php, search-test.php
│   │   └── editor-test.php, affiliate-test.php, plugin-compatibility-test.php
│   ├── e2e/
│   │   ├── homepage.spec.ts, article.spec.ts, category.spec.ts, search.spec.ts, navigation.spec.ts
│   │   └── comparison-table.spec.ts, affiliate-links.spec.ts, newsletter.spec.ts, site-editor.spec.ts
│   ├── accessibility/
│   │   ├── contrast.spec.ts, keyboard.spec.ts, focus.spec.ts, semantic-html.spec.ts, reflow.spec.ts
│   │   └── reduced-motion.spec.ts
│   ├── responsive/
│   │   └── mobile.spec.ts, tablet.spec.ts, desktop.spec.ts, content-stress.spec.ts
│   ├── seo/
│   │   ├── metadata.spec.ts, canonical.spec.ts, structured-data.spec.ts, crawlability.spec.ts
│   │   └── pagination.spec.ts, indexability.spec.ts
│   ├── performance/
│   │   ├── resource-budget.spec.ts, image-loading.spec.ts, font-loading.spec.ts, layout-stability.spec.ts
│   │   └── lighthouse.config.js
│   ├── visual/
│   │   ├── homepage.spec.ts, article.spec.ts, components.spec.ts
│   │   └── screenshots/
│   │       └── .gitkeep
│   └── fixtures/
│       ├── articles/
│       │   └── .gitkeep
│       ├── products/
│       │   └── .gitkeep
│       ├── images/
│       │   └── .gitkeep
│       └── wordpress/
│           └── .gitkeep
├── scripts/
│   ├── validate.py, check-line-limit.py, check-theme-structure.py, check-theme-json.py, check-patterns.py
│   ├── check-asset-references.py, check-design-tokens.py, check-performance-budget.py
│   └── seed-test-content.php, build-theme.py, package-theme.py
├── docs/
│   ├── architecture/
│   │   └── overview.md, dependency-rules.md, directory-conventions.md, wordpress-integration.md
│   ├── design-system/
│   │   └── visual-identity.md, typography.md, colors.md, spacing.md, grid.md, components.md, responsive.md
│   ├── editorial/
│   │   ├── article-types.md, content-blocks.md, comparison-tables.md, affiliate-components.md
│   │   └── publishing-guide.md
│   ├── performance/
│   │   └── resource-budget.md, asset-loading.md, image-optimization.md, caching-strategy.md
│   ├── testing/
│   │   └── test-strategy.md, acceptance-criteria.md, quality-gates.md
│   └── decisions/
│       ├── ADR-001-block-theme.md, ADR-002-file-line-limit.md, ADR-003-design-tokens.md
│       └── ADR-004-asset-loading.md
└── .github/
    └── workflows/
        ├── architecture.yml, php-quality.yml, unit-tests.yml, integration-tests.yml, frontend-tests.yml
        └── performance.yml, package-theme.yml
```
