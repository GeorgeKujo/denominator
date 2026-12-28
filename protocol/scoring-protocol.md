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
