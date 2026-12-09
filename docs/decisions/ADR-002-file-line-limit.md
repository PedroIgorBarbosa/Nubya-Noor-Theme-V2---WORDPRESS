# ADR-002: File size

Maximum 300 lines per tracked authored text file, comments and blank lines included. Prefer 50–150 lines where cohesive. Binary media are exempt via config. Never minify or artificially wrap to bypass the rule. Generated dependency lockfiles often exceed 300 lines; no exception has been authorized. Generate them normally in development and document the policy decision required before tracking them. Until pinned transitive dependencies are approved and committed, reproducibility is not a release claim.
