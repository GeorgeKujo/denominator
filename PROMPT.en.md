# denominator: single-file prompt pack (English)

Paste this whole file into an AI chat, then name the paper (DOI, title, or PDF). Agent instructions, scoring protocol, rubric v0.2 (English; Japanese original authoritative), and claim-inflation audit. For AIs that cannot fetch GitHub.

---

# Instructions for AI agents using denominator

You are auditing whether a headline claim may be cited as evidence for a
policy decision. You are not detecting fraud.

## Workflow

1. Read `rubric/rubric-v0.2.en.md` (Japanese original is authoritative),
   `protocol/scoring-protocol.md`, and
   `protocol/claim-inflation-audit.md` before scoring anything.
2. Start an audit packet:
   `python3 checks/denominator.py new --doi <DOI>` (or `--title`, `--pdf`).
   Work inside the created directory: `paper/`, `supplement/`, `data/`,
   `chain/` (press release, media, guideline), `report/`.
3. Fix the headline claim in one sentence (population, intervention,
   comparator, outcome, period). Separate the paper's claim from the
   expanded claim in press releases, media, and policy.
4. Confirm definitions, denominators, comparators, and limitations from
   primary sources. Mark what you could not access as U (unchecked);
   never treat U as a defect, and never write "no anomaly" beyond the
   scope you actually checked.
5. Write the strongest defence and the strongest criticism before scoring.
6. Score the ten items with evidence anchors. Charge each flaw once, to
   its primary item. Run item-8c numeric checks with
   `checks/denominator_checks.py`; a flag is a signal to inspect, and
   legitimate explanations (rounding, shared controls, derived values,
   transcription error) must be considered first.
7. Audit the chain separately: verbatim claim at each hop, six
   transformations, first inflating hop named. Never merge an
   institution's inflation into the authors' score.
8. Output: total or provisional range, band, gate status, citable claims,
   non-citable claims, and a PubPeer comment draft if a gate is hit.

## Mandatory tests (do not skip; mark U only with the reason)

Before scoring item 4, run or explicitly attempt each test that applies:

1. **Placebo / alternative-specification test.** Replace the treatment
   variable with something that cannot be the cause (elapsed time, a
   pre-period pseudo-intervention, an unrelated outcome). If the headline
   effect survives the replacement at similar size, identification fails:
   item 4 ≤ 2 and the gate fires. Example: cumulative certified shops
   replaced by elapsed weeks still gave a 45.8% reduction.
2. **Denominator recalculation.** Recompute every headline percentage
   from its numerator and denominator; state both numbers. If either is
   a model output rather than a count, say so.
3. **Comparator audit.** Name the comparator, why it is comparable, and
   what simultaneous interventions it does not absorb.
4. **Chain check.** For each hop (paper → press release → media →
   policy) quote the claim verbatim or mark U. Never attribute inflation
   to a hop you did not read.

## Output contract

End with exactly this block, filled in. No score without it.

```
Total / provisional range:
Band:
Gate: none / item N (reason)
Citable:
Non-citable:
U items and what would resolve them:
```

Self-check before finishing: every item has an evidence anchor or U;
each flaw charged once; strongest defence and criticism present;
no fraud allegation; score never stands alone.

## Hard rules

- Never allege fraud or misconduct from a score or a flag.
- Never circulate the score without the verdict and citable range.
- Never post, submit, or report anything. Drafts only; the human decides.
- Distinguish suspected problems from confirmed problems, each tied to
  primary material with page, table, or URL anchors.

---

# Scoring protocol

For human auditors and AI-assisted audits. The human keeps three gates:
the central proposition, the final verdict, and any posting or submission
decision. An AI agent prepares the audit packet; it does not publish it.

## Step 0 — Fix the claim

Write the headline claim in one sentence, with population, intervention,
comparator, outcome, and period. Separate the paper's own claim from the
expanded claim made by policy or media citation. The expansion is scored
under item 10 and the citable range, never mixed into the paper's score.

## Step 1 — Primary sources

Confirm methods, definitions, denominators, comparators, and stated
limitations from the full text, supplement, preregistration, and public
data. Name what could not be accessed; those items are U, not defects.

## Step 2 — Steelman, then criticise

Write the strongest defence and the strongest criticism, one each, before
scoring. Search for counter-evidence before asserting that data, a review,
or a mechanism is absent.

## Step 3 — Item scores with anchors

Score the ten items in `rubric/`. Each item carries: score, evidence anchor
(page / table / section / URL), strongest criticism, strongest defence,
remaining question. Charge each flaw once, to its primary item; a secondary
deduction requires a distinct documented consequence.

## Step 4 — Verdict and citable range

Report total (or provisional range), band, gate status, and two lists:
claims that may be cited, and claims that may not. Never circulate the
score alone.

## Step 5 — Audit the chain, not only the paper

If the claim reached policy through a press release or media report, run
the claim-inflation audit (`claim-inflation-audit.md`): verbatim claim at
each hop, six transformations checked, first inflating hop named. Report
the paper's score and the chain grade separately; never merge an
institution's inflation into the authors' score, and never let a faithful
report launder a weak paper.

## Item 8c forensics scope

Within the accessible record: percentage vs numerator/denominator rounding,
CI–p consistency, p-value recalculation, identical or constant-ratio or
shifted numeric series, duplicated figure panels. Legitimate explanations
(rounding, shared controls, derived values, transcription error) are
considered first. An anomaly is grounds to request an explanation, never
proof of misconduct. If forensics were not performed, mark U; never write
"no anomaly found" beyond the checked scope.

---

# Policy-Reuse Audit Rubric for COVID-Era Papers, v0.2

Author: George Kujo

> The Japanese original is authoritative in case of divergence.

Ten items × 10 points = 100 points. The purpose is not to judge whether the
authors committed misconduct, but to judge **whether the headline claim may
be cited as evidence for policy, guidelines, or news reporting** — that is,
whether it is citable for policy.

Changes from v0.1 (2026-12-28, revised after a test application to 16 papers
from George Research Watch plus 4 negative controls):

1. The rule against double-counting deductions is now explicit (each defect
   is assigned one primary item).
2. Item 8 is split into three sub-items (aggregate recalculation /
   independent verification from individual-level data and code / integrity
   forensics).
3. Genre-specific reading rules are now explicit (models, descriptive
   studies, editorials, investigative journalism, systematic reviews).
4. Calibration anchors (measured scores) are added. The verdict bands are
   unchanged (RECOVERY reached 81 points, so the 80-point band is not an
   unattainable ideal).

Note: scores for the 20 papers graded under v0.1 and scores under v0.2 are
not strictly comparable. Avoiding double-counting may raise field RCTs and
similar papers by several points. Compare only after re-scoring.

## Scoring procedure

0. **Fix the claim**: Write the headline claim to be scored in one sentence,
   stating the population, intervention, comparator, outcome, and period.
   Separate the paper's own claim from the claim as expanded by policy or
   media citation. The latter is handled under item 10 and the citable
   range; do not mix it into the paper's score.
1. Confirm methods, definitions, denominator, comparator, and stated
   limitations from primary sources (full text, supplement,
   preregistration, public data).
2. Write the strongest criticism and the strongest defence, one each, before
   scoring.
3. Attach a score and an evidence anchor (page, table, section, URL) to each
   item.
4. Report the total, the verdict, gate status, and the citable range
   (claims that may be cited / claims that may not).

## Scoring anchors (common to all items)

- 9–10: Confirmed from primary sources, with no major caveat.
- 6–8: Broadly sound, but citable for policy only with stated limits.
- 3–5: A defect that weakens the claim. The headline number cannot be cited
  on its own.
- 0–2: Fatal. The claim is not identified, or recalculation or definitions
  collapse.
- U (unchecked): Not confirmed. Do not confuse this with a defect; state the
  scope actually checked and give a provisional score as a range. If three
  or more items are U, the verdict is provisional.

## Avoiding double-counting (new in v0.2)

Each defect is deducted once, under its primary item. A deduction under a
secondary item is allowed only when a consequence distinct from the primary
item can be shown concretely, and that consequence must be stated in the
record.

| Defect | Primary item | When a secondary deduction is allowed |
|---|---|---|
| Missingness / dropout | Item 6 | Item 3 only if the denominator itself is not reported. Item 5 only if there is evidence of imbalance between groups amounting to selection bias |
| Imprecision / wide CI | Item 7 | Item 1 only if the headline wording drops the uncertainty. Item 10 only if the policy recommendation asserts more than the precision supports |
| Limits of transportability | Item 9 | Item 10 only if the authors themselves proceed to mandate or recommend for populations outside the study |
| Classification error | Item 6 | Item 2 only if the definition itself is designed to define the error away |
| Data non-sharing | Item 8b | Do not deduct under any other item. It is a transparency problem, not an error in the estimate |
| Implausible effect size | Item 9 | Item 4 only if an identification test, such as substituting an alternative variable, actually collapses the result |

## The ten items

### 1. Consistency between claim and estimand (10 points)
Does the causal language in the headline, abstract, and conclusion match the
quantity actually estimated? Are correlations, predictions, or scenario
calculations being relabelled as an "effect", "cases prevented", or "lives
saved"? Numbers that drop their conditions (population, period, outcome
definition) are deducted here.

### 2. Validity and consistency of definitions (10 points)
Are the definitions of infection, severity, death, vaccination,
asymptomatic status, intervention, and so on stated explicitly, and is the
same definition maintained across the text, figures and tables, and policy
reuse? Do the definitions define away errors or counterexamples?

### 3. Numerator, denominator, period, unit (10 points)
Does the event counted in the numerator correspond to the population in the
denominator? Are period, unit, age band, region, and changes in the testing
regime stated, and aligned on both sides of the comparison? This item is
about reporting and correspondence; missingness itself is handled under
item 6.

### 4. Comparator and counterfactual (identification) (10 points)
How is "what would have happened without the intervention" constructed?
Consider the validity of the comparator, the separation of the intervention
variable from elapsed time and epidemic phase, and whether placebo checks
are possible. If substituting an alternative variable (for example, elapsed
weeks) reproduces the same number, the effect is not identified.

### 5. Confounding, time trends, selection bias (10 points)
Are natural epidemic decline, simultaneous interventions, behaviour change,
changes in testing volume, and self-selection of subjects handled? Is what
cannot be handled folded into the conclusion?

### 6. Measurement, classification error, missingness (10 points)
Do the handling of unknown vaccination history, test sensitivity and
specificity, cause-of-death classification, and imbalance in missingness or
dropout tilt in a direction favourable to the conclusion? Is there a
sensitivity analysis? This item is the primary home for missingness and
dropout.

### 7. Statistical handling, uncertainty, robustness (10 points)
Were model choice, outcome switching, multiple comparisons, and outlier
handling fixed in advance? Does the confidence interval reflect the real
uncertainty? Does the conclusion hold under alternative specifications?
This item is the primary home for imprecision.

### 8. Recalculation, reproducibility, data integrity (10 points, sub-items)

- **8a Aggregate recalculation and internal consistency (4 points)**: Can the
  headline number be recalculated from the published aggregates, figures,
  and tables? Do the numbers in the text, abstract, figures, and tables
  agree with each other?
- **8b Independent verifiability from individual-level data and code
  (3 points)**: Can a third party actually access the individual-level data
  and analysis code? Non-sharing is deducted only here and never triggers a
  gate.
- **8c Integrity forensics (3 points)**: Are there anomalies such as shifted
  or constant-ratio numeric series, traces of random-number generation, or
  image reuse (NoFake-style checks)? An anomaly is not proof of misconduct;
  treat it as grounds to request an explanation. If forensics have not been
  performed, mark U (unchecked); do not write "no anomaly".

### 9. Real-world and external validity (10 points)
Are the size and mechanism of the effect explicable in the real world? Can
the result be transported as-is to a different population, period, country,
or institutional setting? Does the conclusion contradict the authors' own
stated limitations? This item is the primary home for transportability.

### 10. Durability under policy reuse and restraint of conclusions (10 points)
Does the claim survive being cited with its limiting conditions stripped
away? Does it leap to mandates or recommendations without comparing costs,
harms, and alternatives? Is the burden of proof placed on the intervening
side? Are the authors or institution set up to respond to post-hoc
verification and correction?

## Genre-specific reading rules (new in v0.2)

Do not assign mechanically low scores for genre mismatch. Quantitative
claims, however, are audited to the same standard regardless of genre.
Record explicitly which items were read under these rules.

- **Original effect estimation**: Score as standard.
- **Models and scenario calculations**: Read item 4 as the construction of
  the counterfactual and the provenance of parameters, and item 7 as the
  range of sensitivity analysis. If the work is explicitly presented as a
  conditional calculation, not being an RCT is not grounds for deduction. If
  it is upgraded into a causal headline, deduct under item 1.
- **Descriptive and ecological studies**: As long as the claim stays
  descriptive, read item 4 as the appropriateness of the comparison. If the
  conclusion proceeds to causation, deduct under items 1, 4, and 10 as
  usual.
- **Editorials and recommendations**: Read items 4, 7, and 8 as the quality
  of the evidence behind the recommendation. Not generating data is not
  grounds for deduction. Quantitative assertions, such as a specificity
  above 99.998%, are still audited for source and definition as usual.
- **Investigative journalism**: Read item 4 as the evidence for causal
  attribution, item 7 as the multiplicity of corroboration, and item 8 as
  the presentation of primary documents and whether a right of reply was
  published. Not being an effect estimate is not grounds for deduction.
- **Systematic reviews and meta-analyses**: Include search completeness and
  publication bias in item 5, and heterogeneity and the validity of the
  pooling method in item 7.

## Total and verdict (unchanged from v0.1)

- 80–100: Citable for policy (state the conditions).
- 65–79: Citable with stated limits.
- 50–64: Caution. Do not cite the headline number on its own.
- 35–49: Do not cite the headline claim (suspension recommended).
- 0–34: Not suitable as a basis for policy.

## Gate rules (these override the total)

- Item 4 ≤ 2: The causal effect is not identified. Regardless of the total,
  do not cite the headline causal number.
- Item 2 or 3 ≤ 2: Definitions or the denominator have collapsed, so do not
  cite rates or proportions.
- Item 8a ≤ 1: The headline number cannot be recalculated from published
  aggregates, or an internal inconsistency is unexplained, so do not cite
  until an explanation is obtained.
- Item 8c ≤ 1: There is an unexplained integrity anomaly, so do not cite
  until an explanation is obtained (this is not an assertion of misconduct).
  A low item 8b alone never triggers a gate.
- Three or more U (unchecked) items: The verdict is provisional, and the
  missing materials must be named.

## Calibration anchors (v0.1 measured scores, 2026-12-28)

| Paper | Score | Verdict | Lesson |
|---|---:|---|---|
| RECOVERY 2021, dexamethasone | 81 | Citable for policy | An objective outcome, 99.9% follow-up, and retained limits reach the 80-point band |
| DANMASK-19 2021 | 71 | Citable with stated limits | A paper that honestly reports inconclusiveness scores higher than one that writes a positive result strongly |
| Polack et al. 2020, BNT162b2 | 70 | Citable with stated limits | Even a strong RCT, as a paper at the time of publication, can top out around 70 points |
| Arashiro et al. 2024, MOTIVATE | 70 | Citable with stated limits | Strength of definition (true-severe adjudication) earns points even in an observational study |
| Abaluck et al. 2022, Bangladesh | 69 | Citable with stated limits | The ceiling for a field RCT is set by measurement, missingness, and external validity |
| Jeong et al. 2022, antigen-test isolation | 60 | Caution | The qualitative finding is citable for policy; the specific number of days is not, without recalibration |
| Kayano et al. 2023, counterfactual reproduction number | 36 | Do not cite | A model counterfactual that triggers the identification gate |
| Hirokawa et al. 2023, Yamanashi Green Zone certification | 37 | Do not cite | Recalculable but not identified still fails. Independent double-scoring differed by 3 points |

Note: The scores above are the v0.1 measured scores. After re-scoring under
v0.2 and completing the item-8c forensics, the final totals are RECOVERY 82,
Hirokawa et al. (Yamanashi) 37, and Kayano et al. 38. Verdict bands and gate
status were unchanged for all three.

## Record format

For each item, record: score / evidence (page, table, primary-source URL) /
strongest criticism / strongest defence / remaining question. If a deduction
was made under a secondary item, state the consequence specific to that
item. Do not circulate the score alone: the total must always be accompanied
by the verdict statement and the citable range.

---

# Claim-inflation audit: from paper to policy

A paper can be correct and still do damage. The paper says the effect is
limited, conditional, or uncertain; the university press release drops the
conditions; the news report states the effect as established; the policy
then cites the news version. Scoring the paper alone cannot catch this,
because the defect is not in the paper. It is in the chain.

This audit therefore scores two things separately:

1. **The paper** — the 100-point rubric, unchanged.
2. **The chain** — what happened to the claim at each hop:
   paper → institutional press release → media report → guideline / policy.

A high-scoring paper with a badly inflated chain is a finding about the
institution and the media, not about the authors. A low-scoring paper
reported faithfully is a finding about the paper. Keeping the two apart
is what makes either finding defensible.

## What to record at each hop

For every hop, copy the claim verbatim (headline and first paragraph),
with date and URL, then check six transformations:

| # | Transformation | Example |
|---|---|---|
| 1 | Uncertainty dropped | "may reduce" → "reduces"; CI deleted |
| 2 | Conditions dropped | subgroup / setting / period limits removed |
| 3 | Correlation upgraded to causation | "associated with" → "prevents" |
| 4 | Relative effect without absolute | "50% reduction" with no base rate |
| 5 | Population widened | trial participants → everyone, including groups excluded from the study |
| 6 | Outcome swapped | surrogate or composite endpoint reported as the clinical outcome |

Also record what was *added*: a policy recommendation, a mandate, or a
cost claim that the paper never made.

## Scoring the chain

Each hop is graded by how many of the six transformations it commits and
whether it adds a recommendation:

- **Faithful** — claim, conditions, and uncertainty preserved.
- **Compressed** — shortened, but no transformation that changes the
  decision the claim could support.
- **Inflated** — one or more transformations; the hop's version would
  support a stronger decision than the paper does.
- **Inverted** — the hop's version contradicts the paper's own conclusion
  (for example, citing an overall effect for a subgroup the paper found
  possibly harmed).

The audit names the hop where inflation first occurred. That is usually
the press release, which is why the institution, not only the journalist,
is in scope.

## Output

- The paper's rubric score, band, and gate status.
- The chain table: verbatim claim per hop, transformations found, grade.
- The first inflating hop, named.
- The citable claim: the strongest statement the paper itself supports,
  written so it can be quoted instead of the inflated version.

## Why this exists

Mask studies are the standing example. Trials and reviews that report a
limited, uncertain effect on respiratory infection have repeatedly been
reported as establishing that masks prevent infection, and then cited for
mandates the underlying papers never evaluated. The failure is not only
statistical; it is editorial and institutional. An audit that stops at
the paper's last page will miss where the claim actually changed.
