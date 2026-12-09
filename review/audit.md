# Candidate audit

| Defect | Spec violation | Regression test | Correction |
|---|---|---|---|
| Strict overlap comparison | Shared endpoints must merge | test_touching | Use <= |
| End replaced by nested end | Coverage is lost | test_nested | Preserve maximum end |
| Missing validation | Reversed interval must raise | test_reversed | Validate bounds |
| Last event wins | Older events can replace newer ones | test_out_of_order | Compare timestamps |
| Tie overwrites | First occurrence must win | test_tie | Strict timestamp comparison |
| Insertion ordering | Output must be sorted by ID | test_sorted | Sort keys |

The seeded coverage test checks preservation of integer coverage and non-overlap across 100 generated cases. It supplements, rather than replaces, targeted assertions. The same suite runs against both implementations; assertions are not weakened to accommodate the candidate.

## Environment triage

The image uses a non-root UID and has no third-party runtime dependencies. For build failures inspect base-image retrieval and COPY paths; for runtime failures inspect exit status, working directory, import paths and permissions. A nonzero candidate test exit alone is not evidence of a valid benchmark: verify exact failing assertions and absence of harness errors.

## Limits

Synthetic examples, not production incident evidence. Inputs outside the stated contracts are not evaluated. Random testing is bounded and is not a correctness proof. Docker and hosted CI require independent execution before claiming they passed.
