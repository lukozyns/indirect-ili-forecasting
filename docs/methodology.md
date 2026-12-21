# Methodology

## Research question

The project tests whether five indirect Google Trends queries improve one-week-ahead forecasts of influenza-like illness (ILI) beyond CDC ILINet surveillance data.

## Data sources

- **CDC ILINet / FluView:** weekly outpatient surveillance data. The project uses national and Ohio data.
- **Google Trends:** monthly historical search-interest exports for five indirect queries:
  - "how to stop coughing at night"
  - "home remedies for sore throat"
  - "how to sleep with a stuffy nose"
  - "how to bring down a fever naturally"
  - "how to get warm with chills"

The search terms were selected to represent illness-related behaviors rather than direct searches for influenza. The research paper describes refining terms to avoid missing or suppressed Ohio observations.

## Forecasting target and geography

The research paper describes national and Ohio forecasting. It reports that the CDC suppressed Ohio's weighted ILI metric, so the Ohio target was changed to unweighted ILI. The national target is described as weighted ILI in the paper's diagnostic discussion.

**Implementation discrepancy to resolve:** the current `02_modeling.py` sets `target = 'ILI_UNWEIGHTED'` for both regions, while `01_preprocessing.py` retains both weighted and unweighted columns. The current script also trains only the U.S. combined model. Do not assume that the current code exactly reproduces the paper's national target or all reported comparisons until this is reconciled.

## Model comparison specified by the research design

Each geography is intended to be evaluated using the same six approaches:

1. Single-week baseline.
2. Seasonal baseline.
3. Overall-average baseline.
4. ILINet-only Random Forest.
5. Google Trends-only Random Forest.
6. Combined ILINet + Google Trends Random Forest.

The three Random Forest models are intended to isolate the contribution of each data source. In particular, comparing ILINet-only with Combined tests whether search features add value beyond surveillance data.

## Temporal alignment

The preprocessing script currently:
1. Reads CDC weekly data.
2. Reads monthly Google Trends data.
3. Converts monthly search data to daily values, applies forward fill and linear interpolation, then aggregates to Monday-starting weekly values.
4. Joins the datasets on their date index.
5. Shifts predictor columns by one row.

The intended forecasting interpretation is that predictors available before the target week are used to predict the target week's ILI value.

### Important timing limitation

A one-row shift is not, by itself, proof that a feature was available at the time a forecast would have been issued. Google Trends inputs are monthly, and interpolation uses values on both sides of a month-to-month interval. If a future monthly observation contributes to an interpolated weekly feature, that feature may contain information that was not yet available at the forecast date.

A rigorous real-time simulation must define:
- the forecast issue date;
- the latest CDC week actually published by that date;
- the latest Google Trends period available by that date;
- how monthly Google Trends values are carried forward or otherwise transformed without using future observations;
- the target week being forecast.

Until this is tested, describe the shift as the project's attempted leakage-prevention step, not as conclusive proof that all temporal leakage has been eliminated.

## Evaluation

The research paper describes a chronological split at 2023-01-01 and reports MAE and RMSE for the held-out period. The same test weeks should be used for all six approaches within a geography.

- **MAE:** average absolute prediction error, in ILI percentage points.
- **RMSE:** square root of average squared prediction error, also in ILI percentage points. It penalizes larger errors more heavily.

Lower values indicate better performance. Randomly shuffling time-series observations would not provide a valid substitute for chronological evaluation.

## Reproducibility checklist

Before treating a run as a reproduction of the paper, record:
- exact source-file versions and retrieval dates;
- target column for each geography;
- date range and number of observations;
- feature columns for each model;
- forecast issue date and target date convention;
- train/test boundary;
- model parameters and random seed;
- missing-value and interpolation rules;
- MAE and RMSE for every model;
- software versions.

