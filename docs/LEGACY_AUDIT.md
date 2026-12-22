# Audit of the original repository scripts

The files `01_preprocessing.py` and `02_modeling.py` are preserved as historical prototypes. They are not the current V2.2 implementation.

## Preprocessing prototype

The original preprocessing script has several limitations:

- It creates dates using January 1 plus a week offset and describes week 1 as January 1. That is not a validated epidemiological-week mapping and can misplace observations around year boundaries.
- It drops national observations based on unweighted ILI even though the current analysis uses national weighted ILI.
- It converts monthly Google Trends data to daily and weekly values through forward fill and interpolation. This creates synthetic observations and falsely implies weekly search-signal resolution.
- It uses an inner join, which can silently shorten the analysis period.
- Its one-week shift does not resolve the more fundamental frequency and source-availability problems.

## Modeling prototype

The original modeling script:

- Fits a combined Random Forest model rather than a fair comparison of CDC-only, Trends-only, and combined models.
- Defines predictors from the national dataset and does not complete a separate Ohio evaluation.
- Reports MAPE even though near-zero targets can make percentage errors unstable.
- Calls the spread of individual tree predictions a 95% confidence interval. That quantity is not automatically a calibrated 95% prediction interval.
- Uses a fixed date split without a complete rolling-origin model-selection design.
- Has a path mismatch: preprocessing writes cleaned CSVs in the working directory while modeling reads them from `sample_data/`.

## Current disposition

Keep these files for provenance. Do not use them as the reproducible path for current research results. The reviewed V2.2 source and a tested entry point should be added as a separate implementation, with the old files eventually moved into an explicit `legacy/` directory in a dedicated code-organization commit.
