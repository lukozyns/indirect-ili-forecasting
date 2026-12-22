# Experiment logs

Each experiment should have one immutable record containing:

- run ID and engine version
- source filenames, hashes, and date ranges
- configuration and target definition
- train/validation/test boundaries
- candidate-screening and feature-selection decisions
- metrics recomputed from saved predictions
- warnings, failures, and missing artifacts
- interpretation and limitations

Do not overwrite old run records. Add a new dated file for each run. Raw data and account credentials do not belong in this directory.
