# Engineering record

This document records the design choices and redesigns described in the research paper, along with implementation issues visible in the current repository.

## Design objective

Build a low-cost, reproducible pipeline that produces one-week-ahead ILI forecasts for the United States and Ohio and compares simple baselines with machine-learning models.

The paper's engineering constraints include operation on standard hardware with less than 8 GB RAM, processing weekly updates in under five minutes, and providing interpretable feature rankings.

## Design decisions and redesigns

### 1. Indirect rather than direct search terms

Direct searches such as "flu symptoms" and "fever" were considered. The project instead selected indirect, microbehavioral searches because direct search behavior can be affected by news coverage and public attention. The five selected terms are listed in [the methodology](methodology.md).

### 2. Random Forest rather than an LSTM

An LSTM was considered, but the available tabular time-series data was limited. A Random Forest regressor was selected as a less data-intensive model that also provides feature-importance diagnostics.

### 3. One-week forecast horizon

Longer horizons were considered. The project selected a one-week horizon to align with the weekly planning context described in the engineering paper.

### 4. Ohio target metric

The CDC suppressed Ohio's weighted ILI metric in the source data. The project therefore used unweighted ILI for Ohio rather than removing the state-level evaluation.

### 5. Temporal shift

Initial experiments used concurrent search data and produced suspiciously low errors. The paper describes shifting predictors by one week to reduce same-period leakage. This is a design change, but the monthly-to-weekly interpolation still requires a forecast-time availability audit. See [methodology](methodology.md).

## Current implementation audit

The following items are based on the committed Python scripts, not assumptions about unpublished code.

| Area | Current state | Follow-up |
|---|---|---|
| Input validation | Preprocessing checks for four expected CSV files | Improve messages and validate columns |
| CDC processing | Reads national and Ohio files; keeps weighted and unweighted ILI | Verify source schema and date convention |
| Google Trends processing | Reads monthly exports and coerces values to numeric | Document treatment of suppressed values |
| Frequency alignment | Interpolates monthly values to weekly | Test for future-information leakage |
| Predictor shift | Shifts predictors by one row | Define exact forecast issue/target dates |
| Output location | Preprocessing writes cleaned files in repository root | Align output path with modeling inputs |
| Modeling | Current script fits U.S. combined Random Forest | Implement all six approaches for both geographies |
| Target selection | Modeling script currently sets unweighted ILI as target for both regions | Reconcile with paper's national weighted target |
| Evaluation | Current script reports metrics for one model | Generate common-period comparison table |
| Diagnostics | Feature importance, actual-vs-predicted, residuals, correlation | Label diagnostics with model/region/date range |
| Uncertainty | Tree-to-tree spread is shown as an approximate interval | Do not label as calibrated 95% interval without validation |

## Prioritized engineering backlog

### P0 — Correctness and reproducibility
- [ ] Resolve the preprocessing/modeling output-path mismatch.
- [ ] Reconcile national and Ohio target columns with the paper.
- [ ] Define a forecast-time data-availability rule for Google Trends.
- [ ] Ensure all models use identical chronological test dates.
- [ ] Implement the full six-model comparison for both geographies.
- [ ] Add checks for empty datasets, missing columns, and invalid dates.

### P1 — Maintainability
- [ ] Move reusable data loading and evaluation functions into modules.
- [ ] Add a configuration file for paths, split date, target columns, and model parameters.
- [ ] Add automated tests for date alignment, shifts, and metrics.
- [ ] Save results in a machine-readable CSV with region/model labels.

### P2 — Communication
- [ ] Add generated figures with captions and reproducible source commands.
- [ ] Add a data dictionary.
- [ ] Record software versions and data provenance.
- [ ] Add a concise changelog of substantive engineering decisions.

## Engineering principle

The repository should distinguish between what the research paper reports, what the current code implements, and what remains to be validated. A polished repository is useful only if its documentation is technically honest.
