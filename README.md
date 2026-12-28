# denominator

**Can this headline number be cited as evidence for a policy decision?**

`denominator` is an audit rubric and protocol for post-publication review of
policy-facing scientific claims. It scores a paper's headline claim on ten
items (10 points each, 100 total): claim–estimand consistency, definitions,
numerator/denominator/period/unit, counterfactual identification,
confounding, measurement and missingness, statistical robustness,
recalculation and data integrity, external validity, and restraint in
policy citation.

Tools such as NoFake ask whether the data were fabricated — shifted,
rescaled, or copied series, reused images. `denominator` asks the next
question: **even if every number recalculates cleanly, does the headline
claim hold up as a basis for policy?** A paper can pass numerical forensics
and still fail here, because its effect was never identified, its
denominator does not match its numerator, or its caveats were stripped on
the way into a guideline. Numerical and image forensics are included as
item 8c; they complement, and do not replace, the design audit.

## The paper is not the whole problem

A paper can be correct and still do damage. The paper says the effect is
limited or uncertain; the university press release drops the conditions;
the news report states the effect as established; policy then cites the
news version. Mask studies are the standing example: limited, uncertain
effects reported as proven prevention, then cited for mandates the papers
never evaluated.

So `denominator` scores two things separately: the paper (the rubric),
and the chain — paper → press release → media → guideline — recording at
each hop whether uncertainty, conditions, or the base rate were dropped,
correlation was upgraded to causation, or the population was widened
beyond the study. The audit names the hop where the claim first inflated.
A high-scoring paper with an inflated chain is a finding about the
institution and the media, not the authors. See
`protocol/claim-inflation-audit.md`.

## What this is not

- Not a fraud detector. A low score means "do not cite the headline number
  for this decision", not "the authors committed misconduct".
- An automated flag is a signal to inspect, never a finding.
- Unknown is kept apart from defective. Items that could not be checked are
  marked U and the total is given as a provisional range.

## Gate rules override the total

- Identification (item 4) ≤ 2: the causal headline number is not citable,
  whatever the total.
- Definition or denominator (items 2–3) ≤ 2: rates and proportions are not
  citable.
- Aggregate recalculation (item 8a) ≤ 1 or integrity forensics (item 8c)
  ≤ 1: not citable until an explanation is obtained. Non-sharing of data
  (item 8b) alone never triggers a gate.

## Calibration

The rubric was calibrated on 20 papers: 16 from a curated watchlist of
COVID-era policy-facing papers, plus 4 negative controls chosen to avoid
conclusion-direction bias (RECOVERY dexamethasone, DANMASK-19, Polack et
al. BNT162b2, Abaluck et al. Bangladesh mask RCT). The watchlist is a
selected sample; its score distribution is **not** a prevalence estimate
for any field. See `calibration/calibration-20.csv`.

Two calibration results state the design intent:

- Hirokawa et al. (Yamanashi Green Zone certification) scored the only
  8c = 3/3 — clean numerics — and still fails, because replacing cumulative
  certifications with elapsed weeks reproduces the headline 45.3% reduction.
  The effect is not identified.
- DANMASK-19, an honestly inconclusive RCT, outscored trials with stronger
  positive conclusions. The rubric rewards claim restraint, not a desirable
  direction.

## Quick start

```bash
python3 checks/denominator.py selftest          # synthetic-data checks, prints PASS
python3 checks/denominator.py new --doi 10.1056/NEJMoa2021436
```

The second command creates an audit packet (`paper/`, `supplement/`,
`data/`, `chain/`, `report/`) with report and PubPeer-draft templates.
AI agents should read `AGENTS.md` first; it fixes the workflow and the
hard rules (no fraud allegations, no posting, score never circulates
alone). Python 3, no dependencies.

## Repository layout

- `rubric/` — the rubric (Japanese original; English translation in progress)
- `protocol/` — scoring protocol for human and AI-assisted audits
- `calibration/` — calibration scores for the 20 papers
- `checks/` — item-8c numeric consistency checks (Python, no dependencies)
- `examples/` — worked examples with citable / non-citable claim ranges

## Status

Pre-release. Rubric v0.2; calibration complete including item-8c forensics
on all 20 papers.

## License

Code (`checks/`) is MIT-licensed. Documentation, rubric, protocol,
examples, and calibration data are licensed under CC BY 4.0. See `NOTICE`,
`LICENSE-MIT`, and `LICENSE-CC-BY-4.0`.

日本語版: [README.ja.md](README.ja.md)
