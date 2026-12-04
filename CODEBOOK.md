# Codebook

## Records and target definitions

| Dataset | Unit and count | Key | Adverse outcome |
|---|---|---|---|
| A, UCI 697 | 4,424 students; 3,630 in binary modelling | Source row; no released student identifier | `Target=Dropout` is 1; Graduate is 0. The 794 Enrolled students remain in the audit but are excluded from modelling. |
| B, OULAD | 32,593 student–module–presentation records; 28,785 distinct students | `id_student`, `code_module`, `code_presentation` | `final_result` of Withdrawn or Fail is 1; Pass or Distinction is 0. |
| C, UCI 320 | 1,044 student–subject records: 395 mathematics and 649 Portuguese | Subject and source row; a learner may appear in both subjects | Final grade `G3 < 10` is 1; grades are on the 0–20 scale. |

## Prediction windows and variables

| Window | A | B |
|---|---|---|
| Entry | Admissions and prior attainment, demographics, fees and macroeconomic context (see `ENTRY_A` in `src/common.py`) | Demographics, prior attempts, studied credits, registration day, module and presentation |
| Early | Entry plus semester-one approved units and grade | Entry plus click and assessment summaries through day 29 |
| End of term one | Entry plus all six semester-one units/grade fields | Entry plus click and assessment summaries through day 89 |

B click summaries start on day 0. Assessment summaries use submissions no later than the corresponding cutoff. Variable names end in `_29` or `_89`. A's second-semester columns remain in the source and derived table for inspection, but the model feature lists exclude them.

| B field (horizon suffix omitted) | Type and meaning |
|---|---|
| `clicks` | Count: total `sum_click` in the observation window |
| `sites` | Count: number of VLE sites with a recorded interaction |
| `active_days` | Count: distinct dates with a recorded interaction |
| `assess_mean` | Numeric: score weighted by assessment weight, divided by the accumulated assigned weights |
| `weight_share` | Share, 0–1: accumulated assigned assessment weight divided by 100 and capped at 1 |
| `n_assess` | Count: distinct assessment identifiers with a recorded submission |
| `date_registration` | Numeric: registration day relative to module start; negative values precede start |
| `adverse` | Binary target, 1 for an adverse outcome and 0 otherwise |

Missing B activity summaries are zero-filled after joining to the student–module–presentation records. Missing B registration dates are filled with the cohort median during feature construction. Model-level imputation, scaling and encoding then run within each training fold. Dataset C uses `G1` (first-period grade) standardised within subject for its consistency check; it does not join the A/B transfer data.

## Comparisons and metrics

- Main model evaluation uses stratified five-fold cross-validation with two seeds in A, and stratified five-fold cross-validation grouped by `id_student` with two seeds in B. The four families are a class-prior baseline, logistic regression, random forest and histogram gradient boosting. Model settings are in `src/wp4_models.py`.
- The A/B transfer experiment aligns age band, gender and early assessment score. Assessment scores are standardised within each cohort. Its within-B comparison uses row-level stratification and may be optimistic for repeated students; it is separate from the main grouped evaluation.
- **ROC AUC** measures discrimination. **Average precision** summarises the precision–recall curve. **Brier score** is mean squared probability error, where lower is better.
- At a fixed alert budget, **precision** is the fraction of flagged records that are adverse, and **recall** is the fraction of observed adverse records flagged. Subgroup recall at 10% ranks and flags records within each subgroup separately.
- The transfer prevalence adjustment changes only the intercept and uses target outcome labels retrospectively. It illustrates recalibration when prevalence is known, rather than expected deployment performance.
