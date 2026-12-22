# Methods and current assumptions

This document describes the V2.2 monthly experiment as reported by the Colab run. It is a record of the implementation, not a claim that every methodological choice has been independently validated.

## Sources and frequency

- CDC ILINet source files: national and Ohio weekly surveillance exports.
- Google Trends source files: national and Ohio monthly search-interest exports.
- National target uses weighted ILI where available.
- Ohio target uses unweighted ILI because weighted values were suppressed or unavailable in the supplied series.
- National and Ohio values are not directly comparable in level or measurement definition.

The Trends exports are monthly. V2.2 preserves that frequency. It does not convert monthly Trends values into artificial weekly values.

## CDC aggregation

CDC observations are mapped from epidemiological year/week to an epidemiological week-ending date, then grouped by calendar month. The V2.2 run uses a completeness screen requiring at least three valid weekly observations and at least 60% of expected Saturday week-ending observations in the month.

This rule is a pragmatic quality threshold, not a universally established CDC standard. Future validation should report the number of observed, valid, missing, and suppressed weeks for each month and test alternative thresholds.

## Google Trends parsing

The current parser maps a displayed `<1` value to 0.5. This preserves a small positive value rather than treating it as missing or zero. It is an assumption that must be sensitivity-tested against alternatives such as zero and missing-value treatment. Google Trends values are normalized search-interest indices; they are not counts and should not be interpreted as population prevalence.

## Forecast target and predictors

The V2.2 experiment is monthly. At month t, it uses current and lagged CDC information to predict ILI for month t+1. The feature set includes current CDC ILI, one-month lag, a twelve-month lag, and a seasonal-naive reference. The persistence baseline uses current-month ILI as the next-month prediction.

The exact temporal availability of the CDC monthly aggregate and Trends monthly export must be considered before interpreting this as a real-time forecast. A retrospective monthly index may not be fully available at the end of the same month. A future operational design must define a forecast origin, publication delay, and data cutoff for every source.

## Train, validation, and test

- The final chronological 20% of eligible supervised observations is held out as test data, subject to a minimum test-size rule.
- Candidate screening is based on an earlier portion of development data.
- Expanding-window validation is used for candidate selection.
- The final test set is not intended to drive candidate selection.
- Repeated greedy search across a small validation set can still overfit validation performance; nested or repeated rolling-origin evaluation is a planned improvement.

## Models and comparisons

The reported V2.2 models are Ridge regressions for CDC-only, Trends-only, and combined feature sets, alongside previous-month persistence and seasonal-naive baselines.

Trends-only and combined comparisons use the selected search-signal set. If no search signals are selected, those models are not fit and should be recorded as not applicable rather than assigned fabricated scores.

## Metrics

- **MAE:** average absolute forecast error, in the target's ILI units.
- **RMSE:** square-root mean squared error, which penalizes larger errors more strongly.

The project reports MAE and RMSE. MAPE is not a primary metric because ILI values can be zero or near zero.

## Important limitations

1. The latest results have not yet been independently checked against every prediction and report file in the ZIP archive.
2. Monthly data support a monthly experiment, not a next-week forecast.
3. Search candidate discovery is not yet a complete autonomous loop that retrieves, measures, and evaluates a broad candidate set.
4. The selected feature set may be unstable under different validation windows.
5. Search interest may reflect seasonality, news, media attention, or general health behavior rather than ILI specifically.
6. The current project does not yet have a production reliability monitor or demonstrated automatic fallback.
7. The data sources have different measurement definitions and geographic coverage.

## Planned sensitivity analyses

- Re-run `<1` handling as 0, 0.5, and missing.
- Vary CDC monthly completeness thresholds.
- Compare calendar-month aggregation with epidemiological-month or epidemiological-week forecasting designs where appropriate.
- Test seasonal-only and CDC-only models against Trends additions.
- Evaluate selected-term stability across multiple rolling origins.
- Test whether search features add value after controlling for month-of-year seasonality.
