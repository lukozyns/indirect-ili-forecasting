# Development roadmap

Priorities are ordered by importance to research validity and reproducibility, not by visual polish.

## P0 — Verify the current experiment

- [ ] Independently audit every file in the V2.2 results archive.
- [ ] Reconcile console metrics with exported metric tables and test predictions.
- [ ] Identify exact selected and rejected national search terms and their reasons.
- [ ] Check for missing or non-contiguous months in each supervised series.
- [ ] Verify that the final test observations are identical across models.
- [ ] Confirm that the source inventory hashes match the four supplied CSV files.
- [ ] Record the exact V2.2 source file and commit it after review.

## P1 — Strengthen evaluation

- [ ] Add multiple rolling-origin test windows.
- [ ] Add nested or otherwise selection-aware validation to reduce feature-selection overfit.
- [ ] Measure feature-selection frequency and coefficient stability across windows.
- [ ] Add seasonal controls and compare against month-of-year baselines.
- [ ] Test sensitivity to the `<1` Google Trends parsing rule.
- [ ] Test multiple CDC completeness thresholds.
- [ ] Report errors by month/season and forecast horizon.
- [ ] Define source publication delays and a defensible forecast origin.

## P2 — Complete candidate discovery

- [ ] Maintain a versioned candidate registry with category, query, geography, and provenance.
- [ ] Retrieve related queries in a resumable, rate-limited process.
- [ ] Store retrieval status and raw response metadata.
- [ ] Measure each candidate's coverage and variability before modeling.
- [ ] Deduplicate semantically similar candidates.
- [ ] Separate query suggestions from successfully measured time series.
- [ ] Keep a fixed, predeclared candidate set for confirmatory evaluation.

## P3 — Reliability and operational safeguards

- [ ] Detect stale, missing, suppressed, and malformed inputs.
- [ ] Add retry/backoff, caching, checkpoints, and resumable downloads.
- [ ] Define a search-signal quality gate.
- [ ] Fall back to CDC-only when search data fail validation or do not add value.
- [ ] Monitor changes in coverage, distributions, and feature contribution.
- [ ] Add clear failure reports instead of silently dropping inputs.

## P4 — Packaging and presentation

- [ ] Add a clean-clone setup guide and one documented run command.
- [ ] Pin tested dependency versions.
- [ ] Add automated unit tests for date conversion, parsing, aggregation, and leakage boundaries.
- [ ] Add a small synthetic fixture for CI; never include raw surveillance exports.
- [ ] Export a run manifest, metrics, predictions, candidate decisions, and plots together.
- [ ] Add a versioned changelog and reproducibility statement.

## Explicit non-goals for now

- Do not claim next-week forecasting from monthly search data.
- Do not optimize for a positive result.
- Do not add complex models before the evaluation design is stable.
- Do not publish raw data or credentials in the repository.
