# Indirect ILI Forecasting

An engineering research project testing whether indirect Google Trends search behavior can improve forecasts of influenza-like illness (ILI) beyond information already available from CDC ILINet surveillance.

**Current experiment status:** the December 22, 2026 V2.2 monthly experiment completed, but Google Trends did not improve the national holdout result and no Ohio search signals were selected. This is a useful negative result, not evidence that the system has achieved its original improvement goal.

## Research question

Do indirect online search signals provide measurable, reproducible forecasting value beyond CDC ILI history, and can an automated pipeline identify when those signals are useful versus noisy?

The project focuses on the engineering challenge of signal discovery, evaluation, and reliability—not simply fitting a high-performing model.

## Current status

| Area | Status |
|---|---|
| CDC and Google Trends ingestion | Implemented in the V2.2 Colab run |
| Monthly frequency alignment | Implemented; weekly-to-monthly CDC aggregation |
| Chronological holdout evaluation | Implemented |
| CDC-only / Trends-only / combined comparisons | Implemented |
| Automated candidate selection | Initial version implemented; selection stability still needs audit |
| Live related-query discovery | Optional suggestion stage; not yet a complete measured-signal discovery loop |
| Reliability monitoring and fallback | Planned |
| Independent audit of V2.2 output archive | Pending |
| Reproducible repository entry point for V2.2 | Pending source-code review and commit |

The repository's original `01_preprocessing.py` and `02_modeling.py` are retained as **legacy prototypes**. They are not the recommended implementation: they interpolate monthly Google Trends values into weekly observations and contain other alignment and evaluation limitations. See [the legacy audit](docs/LEGACY_AUDIT.md).

## Latest recorded experiment

Run ID: `20261222T060256815603Z`  
Engine label: `2.2.0`  
Evaluation frequency: monthly  
Test window: final chronological 20% of eligible observations  
Source series: national CDC + national Trends; Ohio CDC + Ohio Trends

| Geography | Model | MAE | RMSE | Test observations |
|---|---|---:|---:|---:|
| National | Previous-month persistence | 0.7690 | 1.1158 | 53 |
| National | Seasonal naive | 0.7437 | 1.1273 | 53 |
| National | CDC-only Ridge | **0.5795** | **0.9264** | 53 |
| National | Trends-only Ridge | 1.1149 | 1.7229 | 53 |
| National | Combined Ridge | 0.5946 | 0.9409 | 53 |
| Ohio | Previous-month persistence | 1.2104 | 1.9499 | 36 |
| Ohio | Seasonal naive | 1.0948 | 2.0556 | 36 |
| Ohio | CDC-only Ridge | **0.9761** | **1.7418** | 36 |
| Ohio | Trends-only / combined | Not fit | Not fit | No Ohio signals selected |

On the national holdout, adding the selected Trends signals to CDC features increased MAE by about **2.6%** and RMSE by about **1.6%** relative to CDC-only. Trends-only was substantially worse. No Ohio search features passed selection. The result therefore does **not** support a claim that Google Trends improved this run.

These are the values reported by the Colab run console. The result archive still needs independent file-level verification; see [the run log](logs/2026-12-22-v2.2-run.md).

## Method in brief

1. Load CDC ILINet and Google Trends exports for national and Ohio geographies.
2. Validate source structure, dates, duplicates, missingness, and frequency.
3. Aggregate CDC weekly observations to calendar months using an explicit completeness rule.
4. Keep Google Trends at its observed monthly frequency; do not invent weekly observations by interpolation.
5. Construct next-calendar-month targets using information available at the forecast origin.
6. Compare persistence, seasonal-naive, CDC-only, Trends-only, and combined models.
7. Screen and select search candidates using development data and chronological validation; reserve the final test period for evaluation.
8. Record selected and rejected candidates, metrics, source inventory, and run-specific artifacts.

Full details and assumptions are in [METHODS.md](docs/METHODS.md).

## Repository map

```
.
├── 01_preprocessing.py          # Legacy prototype; not current pipeline
├── 02_modeling.py               # Legacy prototype; not current pipeline
├── data/
│   └── README.md                # Required source files and data-handling rules
├── docs/
│   ├── ENGINEERING_LOG.md       # Design decisions and known issues
│   ├── LEGACY_AUDIT.md          # Why the original scripts are deprecated
│   ├── METHODS.md               # Current V2.2 method and assumptions
│   ├── PROJECT_OVERVIEW.md      # Research goals and system architecture
│   ├── ROADMAP.md                # Prioritized next steps
│   └── VALIDATION_CHECKLIST.md  # Reproducibility and scientific checks
├── logs/
│   ├── README.md
│   └── 2026-12-22-v2.2-run.md
├── requirements.txt
└── .gitignore
```

## Data

Raw CDC and Google Trends CSVs are not committed. They must be supplied locally in a `sample_data/` directory using the filenames listed in [data/README.md](data/README.md). Do not commit private account exports, credentials, or raw data unless licensing, privacy, and repository policy have been checked.

## Running the current engine

The V2.2 source used for the recorded Colab run has not yet been added to this repository. The original scripts are legacy and should not be used to reproduce the V2.2 results. The next code release should include the reviewed engine source, a pinned environment, and a single documented entry point before claiming that a clean clone can reproduce the run.

## Research integrity

- Negative results are retained.
- No metric is described as an improvement unless it beats the relevant baseline on the same held-out observations.
- National and Ohio results are evaluated separately.
- A completed script run is not the same as a validated forecasting system.
- Model-selection and test data must remain separate.
- Search-volume indices are relative measures, not direct counts of people or illnesses.

See [the roadmap](docs/ROADMAP.md) for remaining engineering work.
