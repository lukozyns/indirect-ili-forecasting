# Input data

The current experiment expects four source CSV exports in a local `sample_data/` directory:

| Filename | Geography | Source | Frequency |
|---|---|---|---|
| `ILI_National.csv` | United States | CDC ILINet | Weekly |
| `cdc_ili_ohio.csv` | Ohio | CDC ILINet | Weekly |
| `GT_National.csv` | United States | Google Trends | Monthly |
| `GT_Ohio.csv` | Ohio | Google Trends | Monthly |

The CDC exports may include a metadata row before the column header. Google Trends exports may include a category metadata row and location suffixes in column names.

## Handling rules

- Keep original source files unchanged.
- Record source retrieval date, date range, and SHA-256 hash.
- Do not commit raw data exports to the public repository.
- Do not publish credentials, account identifiers, or private email exports.
- Preserve the distinction between missing, suppressed, and observed values.
- Google Trends indices are normalized relative search-interest measures, not counts of searches or ill people.
- The current parser maps `<1` to 0.5; this is an explicit assumption requiring sensitivity analysis.
- National weighted ILI and Ohio unweighted ILI are different target definitions and must be evaluated separately.

## Local layout

```
sample_data/
├── ILI_National.csv
├── cdc_ili_ohio.csv
├── GT_National.csv
└── GT_Ohio.csv
```

This directory is intentionally not populated in the repository.
