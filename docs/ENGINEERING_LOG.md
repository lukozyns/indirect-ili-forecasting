# Engineering decision log

This log records material design choices and why they were made. New decisions should be appended with a date, implementation version, evidence, and follow-up tests.

## 2026-12-22 — Preserve native monthly Trends frequency

**Decision:** Keep Google Trends at monthly frequency for the current experiment; aggregate CDC weekly observations to monthly rather than interpolating Trends to weekly.

**Reason:** The supplied Trends exports are monthly. Interpolation creates values that were never observed and can produce misleadingly precise weekly relationships.

**Follow-up:** Define a real-time forecast origin and publication-lag policy before describing any result as operational.

## 2026-12-22 — Evaluate national and Ohio separately

**Decision:** Maintain separate geography-level analyses and use the available target definition for each.

**Reason:** National weighted ILI and Ohio unweighted ILI are not interchangeable. Ohio also has a shorter history and sparser search signals.

**Follow-up:** Document target columns and missing/suppressed values in the data dictionary and reports.

## 2026-12-22 — Retain a no-signal outcome

**Decision:** Do not force a search term into the model when none passes selection.

**Reason:** The system is intended to discover whether search behavior helps, not to guarantee that it does.

**Evidence:** In the V2.2 run, no Ohio search terms were selected.

## 2026-12-22 — Keep negative results visible

**Decision:** Report CDC-only as the best model when it outperforms the combined model.

**Reason:** The engineering claim must be supported by held-out results, not by the original hypothesis.

**Evidence:** National CDC-only MAE 0.5795 versus combined MAE 0.5946; Ohio had no selected Trends features.

## Open engineering questions

- Are feature-selection folds sufficiently independent for repeated greedy selection?
- Are all supervised timestamps contiguous after missing-month filtering?
- Does the monthly forecast origin respect CDC and Trends publication delays?
- Are missing and suppressed CDC weeks distinguished in the outputs?
- How stable are selected terms across time windows?
- What reliability conditions should disable search inputs?
