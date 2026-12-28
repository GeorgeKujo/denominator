#!/usr/bin/env python3
"""denominator CLI: start an audit packet, run the synthetic self-test.

Usage:
  python3 checks/denominator.py new --doi 10.1056/NEJMoa2021436
  python3 checks/denominator.py new --title "Some paper title"
  python3 checks/denominator.py new --pdf path/to/paper.pdf
  python3 checks/denominator.py selftest

No third-party dependencies. The packet is a directory with paper/,
supplement/, data/, chain/, and report/ subdirectories plus report and
PubPeer-draft templates. Scoring itself follows AGENTS.md and the
protocol; this tool only sets up the workspace and verifies the checks.
"""

import argparse
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from denominator_checks import (  # noqa: E402
    correlation_p_check,
    percent_check,
    ratio_ci_p_check,
    series_relation,
)

REPORT_TEMPLATE = """# Audit report: {label}

## Headline claim (one sentence)
Population / intervention / comparator / outcome / period:

## Strongest defence

## Strongest criticism

## Item scores (evidence anchor per item)
| Item | Score | Evidence | Remaining question |
|---|---:|---|---|
| 1 Claim-estimand | /10 | | |
| 2 Definitions | /10 | | |
| 3 Numerator/denominator | /10 | | |
| 4 Identification | /10 | | |
| 5 Confounding | /10 | | |
| 6 Measurement/missingness | /10 | | |
| 7 Statistics/robustness | /10 | | |
| 8a Recalculation | /4 | | |
| 8b Data/code access | /3 | | |
| 8c Forensics (checked scope: ) | /3 | | |
| 9 External validity | /10 | | |
| 10 Citation restraint | /10 | | |

Total / band / gate:

## Claim-inflation chain
| Hop | Verbatim claim | Transformations | Grade |
|---|---|---|---|
| Paper | | | |
| Press release | | | |
| Media | | | |
| Guideline/policy | | | |

First inflating hop:

## Citable claims

## Non-citable claims
"""

PUBPEER_TEMPLATE = """# PubPeer comment draft: {label}

Draft only. Do not post without the maintainer's decision.
State the finding, the primary-source anchor, the strongest defence,
and the explanation requested. Do not allege misconduct.
"""


def slugify(text):
    slug = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    return slug[:80] or "audit"


def cmd_new(args):
    if args.doi:
        label, slug = args.doi, slugify(args.doi)
    elif args.title:
        label, slug = args.title, slugify(args.title)
    elif args.pdf:
        if not os.path.isfile(args.pdf):
            print(f"error: PDF not found: {args.pdf}")
            return 1
        label = os.path.basename(args.pdf)
        slug = slugify(os.path.splitext(label)[0])
    else:
        print("error: give --doi, --title, or --pdf")
        return 1

    root = os.path.join(args.out, slug)
    if os.path.exists(root):
        print(f"error: already exists: {root}")
        return 1
    for sub in ("paper", "supplement", "data", "chain", "report"):
        os.makedirs(os.path.join(root, sub))
    if args.pdf:
        shutil.copy2(args.pdf, os.path.join(root, "paper", label))
    with open(os.path.join(root, "report", "audit-report.md"), "w") as f:
        f.write(REPORT_TEMPLATE.format(label=label))
    with open(os.path.join(root, "report", "pubpeer-draft.md"), "w") as f:
        f.write(PUBPEER_TEMPLATE.format(label=label))
    print(f"audit packet created: {root}")
    print("next: read AGENTS.md, then fix the headline claim in "
          "report/audit-report.md")
    return 0


def cmd_selftest(_args):
    """Synthetic-data test: known-good and known-bad values."""
    checks = [
        ("percent consistent", percent_check(1146, 5413, 21.2)["consistent"]),
        ("percent inconsistent flagged",
         not percent_check(817, 4000, 20.1)["consistent"]),
        ("ratio CI consistent",
         ratio_ci_p_check(0.65, 0.51, 0.82)["consistent"]),
        ("impossible rho/p flagged",
         not correlation_p_check(0.760, 48, 0.045)["consistent"]),
        ("constant-ratio series detected",
         series_relation([1.0, 2.0, 4.0],
                         [1.39388133, 2.78776266, 5.57552532]) is not None),
        ("unrelated series clean",
         series_relation([1.0, 2.0, 4.0], [1.1, 2.9, 3.7]) is None),
    ]
    failed = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(("ok  " if ok else "FAIL"), name)
    print("PASS" if not failed else f"FAIL ({len(failed)} checks)")
    return 0 if not failed else 1


def main():
    parser = argparse.ArgumentParser(prog="denominator")
    sub = parser.add_subparsers(dest="command", required=True)
    p_new = sub.add_parser("new", help="create an audit packet")
    p_new.add_argument("--doi")
    p_new.add_argument("--title")
    p_new.add_argument("--pdf")
    p_new.add_argument("--out", default="audits")
    p_new.set_defaults(func=cmd_new)
    p_test = sub.add_parser("selftest", help="run synthetic-data checks")
    p_test.set_defaults(func=cmd_selftest)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
