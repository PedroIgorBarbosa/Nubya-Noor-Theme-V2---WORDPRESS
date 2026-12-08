# ADR-004: Selective assets

Load only reset, semantic aliases, typography, accessibility, motion and shared layout/global components on all public pages. Register native block styles with wp_enqueue_block_style; route styles only on corresponding templates. Editor gets matching presentation styles. Do not load planned modules, external icon/font libraries or JS when native controls suffice. Use file modification time with a stable version fallback; verify cache invalidation and actual network requests.
