"""Select applicable checks or compare flat, unit-labelled upper bounds offline."""
import argparse
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

CHECKS = {
    "copy": "wrap focus accessible-name",
    "component": "component interaction keyboard axe visual",
    "identity": "unit integration session recovery permission-matrix E2E",
    "api": "schema provider-contract compatibility denied-case",
    "checkout": "unit integration concurrency provider-contract E2E reconciliation",
    "migration": "compatibility integrity interrupted-backfill restore",
    "traffic": "load stress spike soak recovery",
    "tracking": "consent storage egress withdrawal erasure restore",
    "release": "applicable-CI smoke monitoring rollback-readiness",
}

def select(changes):
    return list(dict.fromkeys(test for change in changes for test in CHECKS[change].split()))

def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate metric")
    return dict(items)

def metrics(path):
    data = json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique, parse_float=Decimal, parse_int=Decimal)
    if not isinstance(data, dict) or not data:
        raise ValueError("expected nonempty object")
    for name, value in data.items():
        if (not name.strip() or not isinstance(value, Decimal)
                or not value.is_finite() or value < 0):
            raise ValueError("invalid metric")
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    plan = modes.add_parser("plan")
    plan.add_argument("changes", nargs="+", choices=sorted(CHECKS))
    budget = modes.add_parser("budget")
    budget.add_argument("limits", type=Path)
    budget.add_argument("observed", type=Path)
    args = parser.parse_args()
    if args.mode == "plan":
        print("Suggested checks only:", *select(args.changes))
        return 0
    try:
        limits, actual = metrics(args.limits), metrics(args.observed)
        if limits.keys() != actual.keys():
            raise ValueError("metric sets differ")
    except (ValueError, OSError, OverflowError, RecursionError, InvalidOperation) as error:
        parser.error(str(error))
    failures = {k: [actual[k], limit] for k, limit in limits.items() if actual[k] > limit}
    # Preserve exact JSON numeric values, including signed exponents.
    rows = [f'{json.dumps(name)}: [{a}, {b}]' for name,(a,b) in sorted(failures.items())]
    print('{"exceeded": {' + ', '.join(rows) + '}}')
    return int(bool(failures))

if __name__ == "__main__":
    raise SystemExit(main())
