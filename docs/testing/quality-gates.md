# Quality gates

Use config/quality-gates.json. Every critical gate requires evidence and PASS; FAIL, REVIEW or NOT_RUN block release. Design rubric >=85/100, project rubric >=90/100, dimensions >=4/5. Static checks are not runtime checks. Aesthetic review never overrides security/accessibility/function failures. Field CWV p75 is unavailable until monitored in production; laboratory metrics are not INP field evidence. Packaging requires verified evidence, approved fonts, editor behavior, integration/migration and rollback. No deployment implied by CI success.

The tracked release-evidence.json is an unapproved template only. Supply independently reviewed evidence for the exact source commit as an external artifact, rather than committing a self-referential hash. The package workflow needs that artifact and explicit releaseAllowed policy approval. Never treat the template as a passing report.
