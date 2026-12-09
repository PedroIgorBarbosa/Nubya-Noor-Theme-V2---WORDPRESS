# Quality gates

Use config/quality-gates.json. Every critical gate requires evidence and PASS; FAIL, REVIEW or NOT_RUN block release. Design rubric >=85/100, project rubric >=90/100, dimensions >=4/5. Static checks are not runtime checks. Aesthetic review never overrides security/accessibility/function failures. Field CWV p75 is unavailable until monitored in production; laboratory metrics are not INP field evidence. Packaging requires verified evidence, approved fonts, editor behavior, integration/migration and rollback. No deployment implied by CI success.

The tracked release-evidence.json is an unapproved template only. Supply independently reviewed evidence for the exact source commit as an external artifact, rather than committing a self-referential hash. The package workflow needs that artifact and explicit releaseAllowed policy approval. Never treat the template as a passing report.

## Development exception — requested 2026-12-08

Browser and lab performance suites failed in the previous run. The owner
explicitly requested that development continue without those failing tests.
Frontend and Performance workflows now run on workflow_dispatch, not on each
push or pull request. Their tests and historical results remain intact. This
exception is not a passing result, not a waiver of security/accessibility, and
does not authorize production deployment. Static architecture, PHP quality,
unit tests and isolated Core integration continue automatically.

A separately named preview ZIP may be produced for isolated review while
releaseAllowed remains false. Preview packaging does not satisfy release gates
or alter production. It must not be labelled or distributed as the production
release. The previous automated results were 57 browser failures / 27 passes
and one lab image-loading failure / three passes; no successful full-browser
or field-performance claim is made.
