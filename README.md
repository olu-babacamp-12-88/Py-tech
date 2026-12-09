# AI Coding Benchmark Review

An AI-assisted, synthetic portfolio demonstration of specification-first Python code review. Not an official SWE-bench submission or client project.

## Reproduce

Requires Python 3.10+; no third-party dependencies.

```sh
python -m unittest discover -s tests -v
python verify_candidate.py
docker build -t benchmark-review .
docker run --rm benchmark-review
```

The first command checks the corrected implementation. The second verifies that the intentionally defective candidate fails exactly the expected assertions. CI runs both and the Docker smoke test.

## Specifications

- `merge_intervals`: input is a sequence of pairs of integers; return sorted, merged closed intervals, merging overlap and shared endpoints (not merely adjacent integers). Reject reversed intervals with ValueError. Do not mutate input.
- `deduplicate_events`: input is a sequence of (string ID, integer timestamp, payload) tuples. Keep the greatest timestamp per ID, retaining the first occurrence on ties. Return tuples sorted lexicographically by ID.

See `review/audit.md` for defect analysis, test rationale and limitations.
