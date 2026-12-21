# Data dictionary

This dictionary describes the fields referenced by the current preprocessing script. Exact source headers should be checked against the downloaded CDC and Google Trends exports before running.

## CDC fields

| Source field | Internal field | Meaning |
|---|---|---|
| `YEAR` | `YEAR` | CDC reporting year |
| `WEEK` | `WEEK` | CDC reporting week |
| `% WEIGHTED ILI` | `ILI_WEIGHTED` | Weighted percentage of outpatient visits classified as ILI |
| `%UNWEIGHTED ILI` | `ILI_UNWEIGHTED` | Unweighted percentage of outpatient visits classified as ILI |

The preprocessing script constructs a date index from year and week. This date conversion convention must be checked against the CDC's published week definition, especially around year boundaries.

The Ohio weighted field may be suppressed in the downloaded data. The research paper states that Ohio's target was therefore changed to unweighted ILI.

## Google Trends fields

The monthly Google Trends export is expected to contain a `Month` column and one column for each selected search query. The script strips geographic suffixes after a colon and coerces search values to numeric values.

The selected search concepts are:

- coughing at night;
- home remedies for sore throat;
- sleeping with a stuffy nose;
- bringing down a fever naturally;
- getting warm with chills.

Google Trends values are normalized search-interest indices, not raw search counts and not counts of sick people. Values should not be interpreted as population prevalence.

## Derived fields

| Field | Origin | Use |
|---|---|---|
| `DATE` | CDC year/week or Trends month | Time index used to align observations |
| `ILI_WEIGHTED` | CDC | Weighted surveillance measure |
| `ILI_UNWEIGHTED` | CDC | Unweighted surveillance measure |
| Search query columns | Google Trends | Candidate behavioral predictors |

The preprocessing script currently interpolates monthly search values to a weekly index and shifts predictor columns by one row. See [methodology](methodology.md) for the timing limitations and forecast-time availability questions.

## Target-column caution

The current modeling script uses `ILI_UNWEIGHTED` as its target for the U.S. model. The paper's narrative and diagnostic figures indicate that the intended national target may instead be `ILI_WEIGHTED`, while Ohio uses `ILI_UNWEIGHTED`. This discrepancy must be resolved before the reported national and Ohio model results can be reproduced from the committed scripts.
