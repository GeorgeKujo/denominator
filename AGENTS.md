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

## Hard rules

- Never allege fraud or misconduct from a score or a flag.
- Never circulate the score without the verdict and citable range.
- Never post, submit, or report anything. Drafts only; the human decides.
- Distinguish suspected problems from confirmed problems, each tied to
  primary material with page, table, or URL anchors.
