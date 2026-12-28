# Worked example: Hirokawa et al. 2023, Yamanashi Green Zone certification

Hirokawa et al., "Investigating the epidemiological and economic effects of
a third-party certification policy for restaurants with COVID-19 prevention
measures", *Scientific Reports* 13:7655 (2023).
DOI: 10.1038/s41598-023-34498-w

This is the calibration case for the design intent of `denominator`: the
paper scored the only **8c = 3/3** in the 20-paper calibration — its
published numerics are clean — and it still fails, because the headline
effect is not identified. Numerical forensics and design audit answer
different questions.

## Headline claim

> Yamanashi Prefecture's third-party certification of restaurants with
> COVID-19 prevention measures reduced new infections in the prefecture by
> about 45.3% (848 cases) between July 2020 and April 2021, relative to a
> no-certification counterfactual, while raising restaurant sales by 12.8%
> and customer numbers by 30.3%.

Population: Yamanashi Prefecture (infections) and point-of-sale member
restaurants (sales, customers). Intervention: the certification policy
package. Comparator: a modelled counterfactual built from control
prefectures. Outcome: weekly new cases; sales and customer counts.
Period: July 2020 – April 2021.

## Item scores (rubric v0.2)

| # | Item | Score | Evidence anchor |
|---|---|---:|---|
| 1 | Claim–estimand consistency | 3 | The estimand is a policy package (subsidies, exemption from shortened-hours requests, consumer preference); the headline presents it as the effect of certification alone (Abstract, Conclusion). |
| 2 | Definitions | 6 | Certification criteria and case definitions are traceable, but "number of certified restaurants = degree of measures implemented" is an unvalidated proxy. |
| 3 | Numerator / denominator / period / unit | 5 | Infections are prefecture-wide counts; sales and customers come from POS member restaurants. The populations do not match. The period is stated. |
| 4 | Counterfactual identification | **1** | Replacing cumulative certified restaurants with elapsed weeks reproduces a 45.83% reduction. The 45.3% figure is not identified as a certification effect; a cumulative variable is near-collinear with the time trend. |
| 5 | Confounding / time trend / selection | 2 | Epidemic phase, concurrent measures (e.g. Go To Eat), and inter-prefecture movement are weakly separated. Fixed effects and SIR structure are claimed, but the substitution test contradicts them. |
| 6 | Measurement / classification / missingness | 4 | Testing regimes differ by prefecture; infection routes are largely unknown (stated as a limitation). Individual restaurant use is never linked to infection. |
| 7 | Statistical handling / robustness | 4 | The counterfactual holds epidemic state variables at observed values with no feedback. Internal inconsistencies are charged to 8a, not here. |
| 8 | Recalculation / reproducibility / integrity | **7** | See sub-items below. |
| 8a | Aggregate recalculation (of 4) | 2 | Headline numbers reproduce from published figure data (fitted 1,022.86 vs counterfactual 1,871.38 cases over 41 weeks; difference −848.52, −45.342%, reported as 848 and 45.3% by truncation), but there are internal inconsistencies: the text attributes the estimate to a different supplement column than the figure caption and code, an asymmetric back-transformation adds exactly +1.000 case per pre-certification week, and several labels/units are wrong by a factor of ten. |
| 8b | Individual data / code access (of 3) | 2 | Data and code are public on GitHub, but the restaurant list, POS denominator, and mobility data are withheld under licence restrictions. |
| 8c | Integrity forensics (of 3) | **3** | Broad check of published aggregates, supplement tables, figure data, and code: no unexplained anomaly. The one parallel-shift pattern (+1.000 case) has a mechanical cause in the code (asymmetric inverse transformation); rounding is consistently truncation with no favourable bias; coefficient/SE/star/p-value triples are consistent under t with 5 df; no duplicated, shifted, or constant-ratio series across prefectures; no reused figure panels. The inconsistencies found are transcription and labelling errors, charged to 8a. |
| 9 | Real-world / external validity | 3 | A 45% reduction in prefecture-wide infections from restaurant certification alone is in tension with the mechanism and with the authors' own stated limitations. |
| 10 | Policy-citation restraint | 2 | "45.3% reduction" circulates without its conditions, and the conclusion moves directly to a policy recommendation. |
| | **Total** | **37 / 100** | Band 35–49: do not cite the headline claim. |

## Strongest criticism

The identification test collapses the headline number. Cumulative
certifications grow monotonically with time, so the treatment variable is
nearly a clock: substituting elapsed weeks for cumulative certifications
yields a 45.83% reduction, indistinguishable from the reported 45.3%. The
estimate therefore cannot be attributed to certification rather than to
the passage of time and everything that changed with it.

## Strongest defence

The study is unusually checkable: difference-in-differences plus SIR
structure, fixed effects, stated reasons for control-prefecture selection,
and public data and code. That openness is precisely what made the
substitution test possible. The numerics themselves are clean — 8c is a
full 3/3 — so this is not a case of fabricated or copied numbers.

## Verdict and gate

**37/100 — do not cite the headline claim. Gate: item 4 = 1 (≤ 2), so the
causal headline number is not citable regardless of the total.**

This is the point of the example: **a perfect 8c score does not rescue an
unidentified effect.** Clean arithmetic and a causal claim are different
things, and a forensics tool alone would have passed this paper.

## Citable / non-citable

May be cited:

- "During the certification rollout period, Yamanashi Prefecture had
  relatively low infections and relatively high restaurant sales and
  customer numbers compared with control prefectures" — a prefecture-level
  correlation, stated as such.
- The paper as an example of open data and code enabling post-publication
  checking.

May not be cited:

- "Certification reduced infections by 45.3%" (or 848 cases) as a causal
  effect, in policy documents, guidelines, or media.
- The 12.8% sales and 30.3% customer figures as causal effects of
  certification, for the same identification reason.
- Any extrapolation of these magnitudes to other prefectures, periods, or
  certification schemes.

Remaining question: how the authors and editors respond to the substitution
test and the internal inconsistencies. At audit time, no reply or
correction had been confirmed.
