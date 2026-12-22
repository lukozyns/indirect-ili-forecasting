# Project overview

## Purpose

This project investigates whether indirect Google Trends search behavior can add useful information to influenza-like illness (ILI) forecasting beyond CDC ILINet surveillance.

The central engineering problem is not finding search phrases that sound medically relevant. It is building a repeatable process that can discover candidate behaviors, measure their data quality, test predictive value without temporal leakage, and decline to use them when they do not help.

## Research question

Do indirect online search signals improve forecasts of ILI activity over a CDC-history-only model, under a chronological evaluation design?

## System boundaries

The current work is an offline monthly forecasting experiment. It is not a clinical decision-support system, a public-health alerting service, or a validated operational forecast. Google Trends indices do not reveal the number of people who are ill, and the model does not establish causation.

## System architecture

1. **Source ingestion** — CDC ILINet and Google Trends CSV exports, with source metadata and file hashes.
2. **Validation** — schema, date, duplicate, missingness, frequency, and range checks.
3. **Temporal alignment** — aggregate CDC weekly observations to monthly values under a documented completeness rule; preserve the native monthly Trends frequency.
4. **Candidate registry** — store each query, category, geography, source, and discovery provenance.
5. **Quality screening** — coverage, nonzero rate, variability, and usable history.
6. **Predictive evaluation** — compare simple baselines, CDC-only, Trends-only, and combined models with chronological validation.
7. **Selection and reporting** — retain candidate-level reasons, model metrics, predictions, and run metadata.
8. **Reliability layer (planned)** — monitor signal freshness and quality and fall back to CDC-only when search inputs are unavailable or unhelpful.

## Evaluation principles

- National and Ohio are separate analyses.
- The target is the next calendar month's ILI value in the current V2.2 experiment.
- All model comparisons for a geography use the same test observations.
- Candidate screening and selection must not use final test outcomes.
- More complex models are not preferred unless they demonstrate robust out-of-sample value.
- A model that uses no search terms is a valid system outcome.

## Current conclusion

The recorded December 22, 2026 V2.2 run favored CDC-only Ridge over the combined and Trends-only models nationally. No Ohio Trends signals were selected. The immediate objective is to audit the exported artifacts, understand the candidate-selection behavior, and improve evaluation reliability—not to force a positive Google Trends result.
