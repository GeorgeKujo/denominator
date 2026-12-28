# Worked example: RECOVERY Collaborative Group 2021, dexamethasone

RECOVERY Collaborative Group, "Dexamethasone in Hospitalized Patients with
Covid-19", *New England Journal of Medicine* 384:693–704 (2021).
DOI: 10.1056/NEJMoa2021436. Registration: ClinicalTrials.gov NCT04381936,
ISRCTN 50189673.

This is the high-end calibration anchor: the only paper in the 20-paper
calibration to reach the 80-point band. It shows what that band means —
not "flawless", but "citable as policy evidence with conditions stated".

## Headline claim

> Among patients hospitalised with Covid-19 in the United Kingdom, adding
> dexamethasone 6 mg/day for up to 10 days to usual care reduced 28-day
> all-cause mortality compared with usual care alone (482/2,104, 22.9%,
> vs 1,110/4,321, 25.7%; age-adjusted rate ratio 0.83, 95% CI 0.75–0.93),
> with the benefit concentrated in patients receiving respiratory support
> at randomisation.

Population: hospitalised patients in 176 UK NHS organisations, enrolled
19 March – 8 June 2020. Intervention: usual care plus dexamethasone.
Comparator: usual care alone. Outcome: death from any cause within
28 days of randomisation. Follow-up completeness 99.9%.

## Item scores (rubric v0.2)

| # | Item | Score | Evidence anchor |
|---|---|---:|---|
| 1 | Claim–estimand consistency | 9 | The conclusion is stated exactly as estimated: mortality reduced in hospitalised patients receiving respiratory support, not reduced in those without it (Abstract, Discussion opening). |
| 2 | Definitions | 8 | Mortality and respiratory-support categories are clear. But the population includes clinically suspected cases (89% test-positive), oxygen flow levels were not recorded, and usual care varied by site and period. |
| 3 | Numerator / denominator / period / unit | 9 | Denominators (2,104 / 4,321), death counts, enrolment period, and 99.9% follow-up completeness are all stated (Methods, Results). |
| 4 | Counterfactual identification | 9 | Randomisation with allocation concealment. Deductions: open label, and 8% of the usual-care group received glucocorticoids (which dilutes the effect, i.e. biases toward the null). |
| 5 | Confounding / time trend / selection | 8 | Randomisation separates the effect from epidemic phase. Patients whose physicians judged dexamethasone clearly indicated or contraindicated were excluded from this comparison, with little detail on reasons. The 1.1-year age difference was adjusted for. |
| 6 | Measurement / classification / missingness | 8 | All-cause mortality is objective and missingness is near zero. But adverse events were not systematically collected (four related serious reactions reported), and physiology, laboratory, and viral-load data were not gathered. |
| 7 | Statistical handling / robustness | 8 | Intention-to-treat, prespecified subgroups, and sensitivity analyses (test-positive only, unadjusted for age) point the same way. Age adjustment was added after the imbalance was seen, and there was no multiplicity adjustment. |
| 8 | Recalculation / reproducibility / integrity | **6** (range 5–7) | See sub-items below. |
| 8a | Aggregate recalculation (of 4) | 3 | Crude figures recalculate (22.9% / 25.7% = 0.89) and text, tables, and figures are internally consistent, but the headline age-adjusted rate ratio 0.83 cannot be reproduced from aggregates alone. |
| 8b | Individual data / code access (of 3) | 1 (U, range 0–2) | Protocol and statistical analysis plan are public; actual access to participant data and code was not confirmed in this audit, so this sub-item stays U. Non-sharing alone never triggers a gate. |
| 8c | Integrity forensics (of 3) | 2 | All 26 percentages in the main tables recalculate exactly; subgroup deaths and denominators sum to the totals (89+298+95=482; 145+682+283=1,110); CI–p consistency holds (rate ratio 0.83, CI 0.75–0.93, back-calculated p≈0.0007 vs reported P<0.001); no copied, shifted, or constant-ratio columns. Recurring identical counts (e.g. 298, 89 in unrelated outcomes) are explained by design. Scored 2 rather than 3 because supplement tables and pixel-level figure comparison were not checked — "no anomaly" covers the checked scope only. |
| 9 | Real-world / external validity | 8 | About 10% of UK hospitalised patients were enrolled, and usual-care mortality matched contemporary national figures. The gradient — benefit beyond 7 days from symptom onset and in respiratory-support groups — is mechanistically coherent. Still conditional on early-2020 standard care, variants, and an unvaccinated population. |
| 10 | Policy-citation restraint | 9 | The possibility of harm without respiratory support is stated in the conclusion itself, and implementation conditions (cheap, widely available) are given. |
| | **Total** | **82 / 100** (range 81–83) | Band 80–100: citable, with conditions stated. The range reflects the unconfirmed 8b sub-item only. |

## Strongest criticism

It is an open-label pragmatic trial with physician-judgement exclusions and
non-systematic adverse-event collection, so this paper alone cannot settle
who should *not* receive dexamethasone, nor the full profile of non-fatal
harms.

## Strongest defence

An objective outcome (all-cause mortality), concealed allocation,
intention-to-treat analysis, and 99.9% follow-up, with a biologically
coherent gradient: benefit concentrated in patients on respiratory support
and absent — with possible harm — in those without it.

## Verdict and gate

**82/100 (81–83) — citable as policy evidence, with conditions stated.
No gate triggered** (item 4 = 9; 8a = 3; 8c = 2).

The ceiling here is instructive: even this trial loses points on the
roughness of a pragmatic design (suspected cases included, no oxygen-flow
recording, thin harm collection) and on unconfirmed data access. The
80-point band is reachable, but it means "usable with conditions", not
"without defect".

## Citable / non-citable

May be cited, with the conditions attached:

- "In UK hospitalised patients in the first half of 2020, dexamethasone
  6 mg/day for up to 10 days reduced 28-day mortality in patients who were
  receiving invasive mechanical ventilation (29.3% vs 41.4%, rate ratio
  0.64) or oxygen without ventilation (23.3% vs 26.2%, rate ratio 0.82)
  at randomisation."
- The subgroup structure itself: benefit in respiratory-support groups,
  no demonstrated benefit without support.

May not be cited:

- Any benefit for outpatients, mild cases, or patients not requiring
  oxygen. In the no-respiratory-support group mortality was 17.8% vs
  14.0% (rate ratio 1.19, 95% CI 0.92–1.55): **possible harm cannot be
  excluded**, and citing the overall 0.83 for that group inverts the
  paper's own conclusion.
- Claims about optimal dose or duration; only one regimen was tested.
- Long-term safety claims; non-fatal harms were not systematically
  collected and follow-up was 28 days.
- The effect size transported unchanged to later variants, vaccinated
  populations, or different standards of care without re-examination.
