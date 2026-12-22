# Validation checklist

Use this before accepting a run as research evidence.

## Input integrity

- [ ] All four expected files are present and identified.
- [ ] Source filenames, sizes, hashes, and retrieval dates are recorded.
- [ ] CDC header rows and required columns are detected correctly.
- [ ] Year/week values are valid, including week 53 and year boundaries.
- [ ] Duplicate epidemiological weeks are rejected or explicitly resolved.
- [ ] Missing and suppressed ILI values are distinguished.
- [ ] Trends dates are valid monthly timestamps.
- [ ] Trends values are numeric or explicitly classified as suppressed/invalid.
- [ ] The `<1` conversion is recorded and sensitivity-tested.

## Temporal integrity

- [ ] Monthly Trends data are not interpolated to weekly.
- [ ] CDC aggregation uses a documented calendar/epidemiological convention.
- [ ] Completeness counts and thresholds are exported.
- [ ] Missing months are visible rather than silently removed.
- [ ] Supervised target dates are exactly one calendar month after their forecast origins.
- [ ] Every feature is available at the stated forecast origin.
- [ ] No feature or screening statistic is computed using final test distribution or outcomes.
- [ ] Train, validation, and test periods are chronological and non-overlapping.
- [ ] Test observations are consistent across model comparisons.

## Model evaluation

- [ ] Persistence and seasonal-naive baselines are included.
- [ ] CDC-only, Trends-only, and combined models are compared fairly.
- [ ] Metrics are independently recomputed from exported predictions.
- [ ] Relative improvements are calculated against CDC-only on identical observations.
- [ ] Feature selection is evaluated across multiple temporal windows.
- [ ] Seasonal confounding and redundant search terms are examined.
- [ ] No-signal outcomes are represented explicitly.

## Reporting and reproducibility

- [ ] Each run has a unique ID and output directory.
- [ ] Source inventory and configuration are exported.
- [ ] Candidate-level selected/rejected reasons are exported.
- [ ] Predictions and metrics are saved in machine-readable form.
- [ ] Warnings and failures are captured.
- [ ] The exact code version and environment are recorded.
- [ ] A clean environment can reproduce the run from documented inputs.
- [ ] Conclusions distinguish verified findings from hypotheses.
