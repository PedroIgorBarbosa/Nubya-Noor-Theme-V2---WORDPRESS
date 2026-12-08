# Nubya-Noor-Theme-V2---WORDPRESS

Native WordPress block theme for an editorial publication. Implementation in progress; not ready for production.

## Architecture
- Theme: `theme/nubya-noor/`; WordPress 6.6+ proposed (theme.json v3).
- Identity: Paper `#FFFFFF`, Ink `#181615`, Ruby Red `#9B111E`. Fonts pending visual approval.
- Native templates, parts, patterns, modular CSS/PHP/JS. Core and plugins own durable business behavior.
- Every authored text file is limited to 300 lines. Do not minify to evade this policy.
- Native templates and editorial patterns are implemented. Conditional modules remain inactive without verified use cases. The source PNG is a placeholder and is omitted from the staging preview.
- Release packaging remains blocked. A separately named staging-only preview can be built for review; do not activate on production.

## Validation

```sh
python scripts/validate.py
```

The architecture workflow checks line limits, required theme paths and approved token values. WordPress integration, browser, accessibility, SEO and lab performance workflows execute against isolated synthetic fixtures. Consult actual Actions results; implemented tests are not passing evidence until executed. See `AGENTS.md`, `config/quality-gates.json` and `docs/`.

## Project skills

The skills live in the explicitly requested `.agents/skill/` directory (see [index](.agents/skill/README.md)).
- Read `.agents/skill/nubya-noor-theme/SKILL.md` first for theme-specific requirements.
- Read `.agents/skill/anti-slop-design/SKILL.md` for UI, UX, composition, identity and contextual design decisions.
- Read `.agents/skill/wordpress-blog-engineering/SKILL.md` for WordPress engineering, SEO, performance and release gates.
- Load only the relevant supporting modules. The standalone earlier anti-slop manifest is preserved as `anti-slop-design/references/legacy-skill-v1.md`; do not activate it as a duplicate skill.
- The imported policies and case collections exceeding 300 lines are indexed by family; the included loaders preserve their data and commands. Test evidence covers fixtures, not the production theme.
- This is the requested singular directory path; use explicit skill paths when automatic discovery expects a different location.


## Local development (provisional)

Use Node 22, Docker, PHP 8.3, Composer and Python 3.12. Run npm install, composer install, npm run wp:start, then npx wp-env run cli wp theme activate nubya-noor and npm run wp:seed in the isolated fixture. Run python scripts/validate.py before commits and composer test, npx playwright install --with-deps chromium firefox webkit, npm run test:frontend. Do not activate production. Dependency locks, production inventory, final font selection and manual editorial/visual review remain release blockers. Packaging is fail-closed by policy.

## Development preview

Run `python scripts/package-preview.py` or download the artifact from **Build staging preview**. The ZIP uses `nubya-noor-v2-preview/` so it does not overwrite the currently active `nubya-noor` theme. Use only on local/staging. Browser and lab performance suites now run manually at the owner's request; previous failures are not treated as passing evidence. Architecture, PHP, unit and isolated integration workflows remain automatic. Production packaging is still blocked.

## Directory tree

Sibling filenames separated by commas represent distinct files.

```text
Nubya-Noor-Theme-V2---WORDPRESS/
├── .gitignore, .wp-env.json, AGENTS.md, CHANGELOG.md, README.md
├── composer.json, package.json, phpcs.xml.dist, phpunit.xml.dist, playwright.config.ts
├── pytest.ini, requirements-dev.txt
├── .agents/
│   └── skill/
│       ├── README.md
│       ├── anti-slop-design/
│       │   ├── README.md, SKILL.md
│       │   ├── assets/
│       │   │   └── audit-report.json, design-contract.json, design-contract.md, nubya-contrast.txt
│       │   ├── evidence/
│       │   │   ├── README.md, bad-desktop.png, bad-mobile.png, browser-bad.json, browser-good.json
│       │   │   ├── browser-tests.txt, contract-report.json, decision-cases-report.json, gallery-1440.png, gallery-375.png
│       │   │   ├── good-desktop.png, good-mobile.png, unit-tests.txt
│       │   │   └── decision-cases-report/
│       │   │       ├── co.json, ly.json, mo.json, ty.json, ui.json
│       │   │       └── ux.json
│       │   ├── examples/
│       │   │   ├── README.md, bad.html, contract-example.json, decision-cases.json, gallery.html
│       │   │   ├── good.html, hero-tradeoff.json, patterns.md
│       │   │   └── decision-cases/
│       │   │       ├── co.json, ly.json, mo.json, ty.json, ui-01.json
│       │   │       └── ui-02.json, ux.json
│       │   ├── policies/
│       │   │   ├── element-rules.json
│       │   │   └── element-rules/
│       │   │       ├── co.json, ly-01.json, ly-02.json, mo.json, ty.json
│       │   │       └── ui-01.json, ui-02.json, ui-03.json, ux-01.json, ux-02.json
│       │   ├── references/
│       │   │   ├── decision-method.md, element-catalog.md, frontend-engineering.md, layout-composition.md, legacy-skill-v1.md
│       │   │   ├── nubya-noor.md, quality-gates.md, research.md, typography.md, ux-interaction.md
│       │   │   ├── visual-identity.md
│       │   │   └── element-catalog/
│       │   │       ├── co.md, ly.md, mo.md, ty.md, ui.md
│       │   │       └── ux.md
│       │   ├── scripts/
│       │   │   └── browser_audit.py, check_contrast.py, design_policy.py
│       │   └── tests/
│       │       └── test_browser_fixtures.py, test_unit_policy.py
│       ├── nubya-noor-theme/
│       │   ├── README.md, SKILL.md
│       │   ├── assets/
│       │   │   └── adr-template.md, migration-checklist.md, nubya-release-report.json, task-contract.md, theme-json-base.json
│       │   ├── evidence/
│       │   │   └── README.md, release-empty.json, theme-static.json, unit-tests.txt
│       │   ├── examples/
│       │   │   ├── README.md
│       │   │   └── theme-profile-fixture/
│       │   │       ├── style.css, theme.json
│       │   │       ├── parts/
│       │   │       │   └── footer.html, header.html
│       │   │       └── templates/
│       │   │           ├── 404.html, archive.html, front-page.html, home.html, index.html
│       │   │           └── page.html, search.html, single.html
│       │   ├── policies/
│       │   │   └── budget-desktop-ads-off.json, budget-mobile-ads-off.json, profile.json
│       │   ├── references/
│       │   │   ├── acceptance-and-migration.md, brand-and-tokens.md, editor-workflow.md, editorial-and-revenue.md, implementation-plan.md
│       │   │   └── research.md, theme-spec.md
│       │   ├── scripts/
│       │   │   └── nubya_audit.py
│       │   └── tests/
│       │       └── test_nubya.py
│       └── wordpress-blog-engineering/
│           ├── README.md, SKILL.md
│           ├── assets/
│           │   └── release-report.json, technical-contract.md
│           ├── evidence/
│           │   ├── README.md, budget-bad.json, budget-good.json, decision-cases.json, html-bad.json
│           │   └── html-good.json, php-lint.txt, release-empty.json, theme-static.json, unit-tests.txt
│           ├── examples/
│           │   ├── bad.html, decision-cases.json, good.html, lcp-facts.json, measurement-bad.json
│           │   ├── measurement-good.json, recipes.md, recipes.php
│           │   ├── decision-cases/
│           │   │   ├── arch.json, cache.json, db.json, mon.json, ops.json
│           │   │   └── perf.json, seo.json
│           │   └── theme-fixture/
│           │       ├── style.css, theme.json
│           │       └── templates/
│           │           └── index.html
│           ├── policies/
│           │   ├── budgets.json, release-gates.json, techniques.json
│           │   └── techniques/
│           │       ├── arch.json, cache.json, db.json, mon.json, ops.json
│           │       └── perf.json, seo.json
│           ├── references/
│           │   ├── architecture.md, decision-method.md, editorial-templates.md, infrastructure.md, media.md
│           │   ├── monetization.md, performance.md, research.md, security-release.md, seo.md
│           │   └── technique-catalog.md, testing.md
│           ├── scripts/
│           │   └── wp_audit.py, wp_policy.py
│           └── tests/
│               └── test_audit.py, test_policy.py
├── .github/
│   └── workflows/
│       ├── architecture.yml, frontend-tests.yml, integration-tests.yml, package-theme.yml, performance.yml, preview-theme.yml
│       └── php-quality.yml, unit-tests.yml
├── config/
│   ├── architecture.json, line-limit.json, performance-budget.json, quality-gates.json, supported-browsers.json
│   └── supported-versions.json
├── docs/
│   ├── architecture/
│   │   └── dependency-rules.md, directory-conventions.md, overview.md, wordpress-integration.md
│   ├── decisions/
│   │   └── ADR-001-block-theme.md, ADR-002-file-line-limit.md, ADR-003-design-tokens.md, ADR-004-asset-loading.md, ADR-005-test-harness.md
│   ├── design-system/
│   │   ├── colors.md, components.md, grid.md, responsive.md, spacing.md
│   │   └── typography.md, visual-identity.md
│   ├── editorial/
│   │   └── affiliate-components.md, article-types.md, comparison-tables.md, content-blocks.md, publishing-guide.md
│   ├── performance/
│   │   └── asset-loading.md, caching-strategy.md, image-optimization.md, resource-budget.md
│   └── testing/
│       └── acceptance-criteria.md, quality-gates.md, test-strategy.md, migration-rollback.md, release-evidence.json
├── scripts/
│   ├── build-theme.py, check-asset-references.py, check-design-tokens.py, check-line-limit.py, check-patterns.py
│   ├── check-performance-budget.py, check-theme-json.py, check-theme-structure.py, package-theme.py, seed-test-content.php, package-preview.py
│   └── validate.py
├── tests/
│   ├── bootstrap.php
│   ├── accessibility/
│   │   ├── contrast.spec.ts, focus.spec.ts, keyboard.spec.ts, reduced-motion.spec.ts, reflow.spec.ts
│   │   └── semantic-html.spec.ts
│   ├── architecture/
│   │   ├── asset-reference-test.py, dependency-boundary-test.py, directory-structure-test.py, file-size-test.py, pattern-registration-test.py
│   │   └── template-reference-test.py, theme-json-test.py, release-gate-test.py
│   ├── e2e/
│   │   ├── affiliate-links.spec.ts, article.spec.ts, category.spec.ts, comparison-table.spec.ts, homepage.spec.ts
│   │   └── navigation.spec.ts, newsletter.spec.ts, search.spec.ts, site-editor.spec.ts
│   ├── fixtures/
│   │   ├── articles/
│   │   │   └── .gitkeep, content.json
│   │   ├── images/
│   │   │   └── .gitkeep, README.md
│   │   ├── products/
│   │   │   └── .gitkeep, products.json
│   │   └── wordpress/
│   │       └── .gitkeep, README.md
│   ├── integration/
│   │   ├── affiliate-test.php, editor-test.php, pagination-test.php, plugin-compatibility-test.php, query-loop-test.php
│   │   └── search-test.php, template-resolution-test.php
│   ├── performance/
│   │   └── font-loading.spec.ts, image-loading.spec.ts, layout-stability.spec.ts, lighthouse.config.js, resource-budget.spec.ts
│   ├── responsive/
│   │   └── content-stress.spec.ts, desktop.spec.ts, mobile.spec.ts, tablet.spec.ts
│   ├── seo/
│   │   ├── canonical.spec.ts, crawlability.spec.ts, indexability.spec.ts, metadata.spec.ts, pagination.spec.ts
│   │   └── structured-data.spec.ts
│   ├── unit/
│   │   ├── AssetLoadingTest.php, AssetVersionTest.php, design-tokens-test.py, EditorialQueryTest.php, ImageAttributesTest.php
│   │   └── ThemeBootstrapTest.php
│   └── visual/
│       ├── article.spec.ts, components.spec.ts, homepage.spec.ts
│       └── screenshots/
│           └── .gitkeep
└── theme/
    └── nubya-noor/
        ├── README.txt, functions.php, screenshot.png, style.css, theme.json
        ├── assets/
        │   ├── css/
        │   │   ├── article/
        │   │   │   ├── author.css, body.css, comments.css, header.css, headings.css
        │   │   │   ├── lists.css, metadata.css, quotations.css, references.css, related-posts.css
        │   │   │   └── table-of-contents.css
        │   │   ├── blocks/
        │   │   │   ├── core-button.css, core-details.css, core-embed.css, core-gallery.css, core-image.css
        │   │   │   ├── core-navigation.css, core-post-featured-image.css, core-post-template.css, core-post-title.css, core-query.css
        │   │   │   └── core-quote.css, core-search.css, core-table.css
        │   │   ├── components/
        │   │   │   ├── ad-slot.css, breadcrumbs.css, buttons.css, comparison-table.css, disclosure.css
        │   │   │   ├── empty-state.css, forms.css, links.css, newsletter.css, pagination.css
        │   │   │   ├── post-card-horizontal.css, post-card.css, product-card.css, product-shortlist.css, pros-cons.css
        │   │   │   └── specifications.css
        │   │   ├── editor/
        │   │   │   └── editor-overrides.css, editor.css
        │   │   ├── foundation/
        │   │   │   └── accessibility.css, motion.css, reset.css, semantic-tokens.css, typography.css
        │   │   ├── global/
        │   │   │   └── footer.css, header.css, masthead.css, navigation.css, search.css
        │   │   ├── layout/
        │   │   │   ├── container.css, editorial-grid.css, grid.css, manuscript.css, sidebar.css
        │   │   │   └── split.css, stack.css
        │   │   ├── media/
        │   │   │   └── figures.css, galleries.css, illustrations.css, images.css, video.css
        │   │   └── pages/
        │   │       ├── archive.css, author.css, buying-guide.css, category.css, comparison.css
        │   │       ├── error-404.css, home.css, review.css, search.css, topic-hub.css
        │   │       └── tutorial.css
        │   ├── fonts/
        │   │   └── .gitkeep
        │   ├── icons/
        │   │   └── .gitkeep
        │   ├── images/
        │   │   └── .gitkeep
        │   └── js/
        │       ├── article/
        │       │   └── reading-progress.js, table-of-contents.js
        │       ├── components/
        │       │   └── comparison-table.js, gallery.js
        │       ├── navigation/
        │       │   └── mobile-menu.js
        │       └── utilities/
        │           └── dom.js, focus.js
        ├── inc/
        │   ├── bootstrap.php
        │   ├── assets/
        │   │   ├── asset-version.php, enqueue-blocks.php, enqueue-editor.php, enqueue-global.php, enqueue-templates.php
        │   │   └── register-scripts.php, register-styles.php
        │   ├── editor/
        │   │   └── block-styles.php, editor-settings.php
        │   ├── integrations/
        │   │   └── advertising-presentation.php, affiliate-presentation.php, newsletter-presentation.php, seo-presentation.php
        │   ├── rendering/
        │   │   └── editorial-queries.php, featured-articles.php, image-attributes.php
        │   └── setup/
        │       └── image-sizes.php, pattern-categories.php, theme-support.php, translations.php
        ├── languages/
        │   └── .gitkeep
        ├── parts/
        │   ├── archive-header.html, article-author.html, article-footer.html, article-header.html, article-meta.html
        │   ├── article-navigation.html, comments.html, footer-navigation.html, footer.html, header.html
        │   └── masthead.html, navigation.html, sidebar.html
        ├── patterns/
        │   ├── affiliate-disclosure.php, archive-empty.php, archive-grid.php, archive-list.php, archive-pagination.php
        │   ├── article-conclusion.php, article-faq.php, article-introduction.php, article-key-takeaways.php, article-methodology.php
        │   ├── article-references.php, article-related-posts.php, article-summary.php, article-table-of-contents.php, editorial-grid.php
        │   ├── editorial-highlight.php, editorial-lead.php, editorial-list.php, editorial-split.php, error-404.php
        │   ├── home-buying-guides.md, home-category-section.php, home-editorial-grid.php, home-featured.php, home-latest-articles.php
        │   ├── home-newsletter.md, home-secondary-stories.md, hub-article-list.php, hub-introduction.php, hub-topic-grid.php
        │   ├── institutional-about.php, institutional-contact.php, institutional-editorial-policy.php, layout-buying-guide.php, layout-comparison.php
        │   ├── layout-informational.php, layout-product-review.php, layout-scientific.php, layout-tutorial.php, media-image-caption.php
        │   ├── media-image-comparison.php, media-image-gallery.md, media-medical-illustration.php, media-video.md, post-card-compact.php
        │   ├── post-card-horizontal.php, post-card.php, product-card-horizontal.php, product-card.php, product-comparison-table.php
        │   ├── product-pros-cons.php, product-recommendation.php, product-shortlist.php, product-specifications.php, search-empty.php
        │   └── search-results.php
        └── templates/
            ├── 404.html, archive.html, article-buying-guide.html, article-comparison.html, article-review.html
            ├── article-tutorial.html, author.html, category.html, date.html, front-page.html
            ├── home.html, index.html, page.html, search.html, single.html
            └── tag.html, topic-hub.html
```
