# Influenza-Like Illness Forecasting with ILINet and Google Trends

A reproducible engineering project investigating whether indirect search behavior adds useful information to one-week-ahead influenza-like illness (ILI) forecasts.

**Project:** Design and evaluation of a forecasting pipeline for the United States and Ohio  
**Methods:** Three statistical baselines and three Random Forest approaches  
**Primary evaluation metrics:** Mean absolute error (MAE) and root mean square error (RMSE)  
**Research period and reported evaluation:** Historical weekly surveillance and search data; chronological holdout beginning in 2023

---

## Research question

Can indirect Google Trends signals improve next-week ILI forecasts beyond information available from CDC ILINet surveillance?

The project compares two data sources:

- **CDC ILINet / FluView:** weekly outpatient surveillance measures of visits for influenza-like illness.
- **Google Trends:** historical search-interest data for five indirect, illness-related queries. These queries describe behaviors or attempts to manage symptoms rather than searches for influenza itself.

The search signals are treated as possible supplementary predictors—not as a replacement for clinical surveillance.

## Main result

The central result is not that Google Trends improved the forecasts. In the reported evaluation, the ILINet-only Random Forest performed better than the combined ILINet + Google Trends model in both geographies.

| Region | Model | MAE | RMSE |
|---|---|---:|---:|
| United States | Single-week baseline | 1.7008 | 1.9197 |
| United States | Seasonal baseline | 0.9049 | 1.0119 |
| United States | Overall-average baseline | 0.9832 | 1.4760 |
| United States | ILINet-only Random Forest | **0.1983** | **0.3617** |
| United States | Google Trends-only Random Forest | 0.4149 | 0.5933 |
| United States | Combined Random Forest | 0.4061 | 0.5843 |
| Ohio | Single-week baseline | 1.4374 | 2.0272 |
| Ohio | Seasonal baseline | 1.6822 | 2.0797 |
| Ohio | Overall-average baseline | 1.7151 | 2.5098 |
| Ohio | ILINet-only Random Forest | **0.7250** | **1.2356** |
| Ohio | Google Trends-only Random Forest | 1.7476 | 2.1620 |
| Ohio | Combined Random Forest | 1.7468 | 2.1604 |

*Values transcribed from the project's reported model-comparison results. Errors are in ILI percentage points. These are reported research results, not a claim that the current scripts reproduce the full table end to end.*

The combined model's MAE was about 105% higher than the ILINet-only model's MAE in the United States (0.4061 versus 0.1983). In Ohio, it was also higher (1.7468 versus 0.7250). In this experiment, the selected indirect search features did not add predictive value beyond ILINet.

This is an important negative result: adding more data does not automatically improve a forecasting system.

## Engineering design

The system was designed around a one-week-ahead prediction task. Its intended processing sequence is:

1. Load weekly CDC surveillance data and monthly Google Trends exports.
2. Clean fields, handle suppressed or nonnumeric values, and standardize dates.
3. align the two sources to a common weekly time index.
4. Shift predictor features relative to the prediction target to represent a forecast rather than a same-period estimate.
5. Train and evaluate models using a chronological train/test split.
6. Compare forecasts using MAE and RMSE, then inspect residuals, feature importance, and feature correlations.

The design choices and redesigns are documented in [the methodology notes](docs/methodology.md) and [the engineering record](docs/engineering-record.md).

## Forecasting approaches

The research design specifies six approaches for each geography:

1. **Single-week baseline:** use the latest available ILI observation as the next-week forecast.
2. **Seasonal baseline:** use historical ILI information for the corresponding time of year.
3. **Overall-average baseline:** predict using the average ILI level in the training data.
4. **ILINet-only Random Forest:** train on surveillance-derived predictors.
5. **Google Trends-only Random Forest:** train on the selected search-interest predictors.
6. **Combined Random Forest:** train on both surveillance and search predictors.

The reported evaluation uses a chronological holdout rather than a random split, which is important because future observations must not be used to predict the past.

## Data and privacy

The raw CDC and Google Trends CSV exports are not committed to this repository. They are needed to run the pipeline and must be obtained separately.

Expected input files:

| File | Contents |
|---|---|
| `sample_data/ILI_National.csv` | National CDC ILINet data |
| `sample_data/cdc_ili_ohio.csv` | Ohio CDC ILINet data |
| `sample_data/GT_National.csv` | National Google Trends export |
| `sample_data/GT_Ohio.csv` | Ohio Google Trends export |

The CDC exports are expected to include their metadata row, and the Google Trends exports are expected to use the standard downloaded CSV format. The preprocessing script currently skips the first row when reading each file.

Do not commit private, account-linked, or otherwise restricted data. The repository's `.gitignore` excludes local CSV files in `sample_data/`.

## Running the current pipeline

Use Python 3.10 or newer.

```bash
git clone https://github.com/lukozyns/indirect-ili-forecasting.git
cd indirect-ili-forecasting

python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
```

Place the four source CSV files listed above in `sample_data/`, then run:

```bash
python 01_preprocessing.py
python 02_modeling.py
```

The preprocessing script writes the cleaned, shifted datasets into `sample_data/`; the modeling script reads those generated files from the same directory.

### Current implementation status

The repository is being brought into alignment with the full research design. At this stage, the committed modeling script implements the U.S. combined Random Forest analysis and its diagnostic plots. It does **not yet** implement all six approaches for both the United States and Ohio, despite those comparisons appearing in the research paper. The table above therefore documents the reported experiment; it should not be interpreted as output generated by the current modeling script.

The current preprocessing code also interpolates monthly Google Trends observations to weekly frequency. Interpolation creates estimated intermediate values; it does not create new weekly measurements. More importantly, a one-row shift alone does not establish that every interpolated value would have been available at the forecast issue date. The timing and availability assumptions need further validation before the pipeline can be described as leakage-free.

## Repository map

```text
.
├── 01_preprocessing.py       # CDC / Google Trends cleaning and alignment
├── 02_modeling.py            # Current U.S. combined-model implementation
├── docs/
│   ├── engineering-record.md # Design decisions, redesigns, and open issues
│   ├── methodology.md        # Data, features, timing, and evaluation
│   └── results.md            # Reported results and interpretation
├── requirements.txt
├── .gitignore
└── sample_data/              # Local source and generated CSVs (not committed)
```

## Limitations

- Google Trends values are normalized search-interest measures, not direct counts of people or illnesses.
- Monthly-to-weekly interpolation estimates values between monthly observations and may obscure when information would actually have become available.
- Ohio's weighted ILI measure was suppressed in the source data; the research used unweighted ILI for the state-level target.
- The reported results show that the selected Google Trends features did not improve upon ILINet-only forecasts.
- Random Forest models can underpredict unusually high peaks because tree-based predictions are constrained by patterns represented in the training data.
- The tree-to-tree spread currently calculated in the modeling script is a measure of model disagreement; it has not been calibrated as a statistically validated 95% prediction interval.

This is a research prototype, not a clinically validated forecasting service. It should not be used to make staffing, treatment, or public-health decisions.

## Project documents

- [Methodology and data handling](docs/methodology.md)
- [Data dictionary](docs/data-dictionary.md)
- [Engineering record and unresolved issues](docs/engineering-record.md)
- [Reported results and interpretation](docs/results.md)

## Author

Luke Xie — engineering research project, Birchwood School of Hawken.
