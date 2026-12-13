#!/usr/bin/env python3
"""Inspect eval cases and record manual run results.

The runner does not call a model. It gives an agent or a human a stable run
sheet, validates the case file, and stores results in `evals/results.json` so
coverage and pass rate can be reviewed without a spreadsheet.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

TIERS = ("skip", "light", "standard", "deep")
CASE_KEYS = ("id", "prompt", "expected_tier", "must_do", "must_not_do")
RESULTS_VERSION = 1


def load_cases(root: Path) -> list[dict]:
    path = root / "evals" / "cases.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("cases.json must be a list")
    return data


def validate(cases: list[dict]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    tiers: set[str] = set()
    for index, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            errors.append(f"case {index}: not an object")
            continue
        for key in CASE_KEYS:
            if key not in case:
                errors.append(f"case {index}: missing {key}")
        cid = case.get("id")
        if not isinstance(cid, str) or not cid.strip():
            errors.append(f"case {index}: id must be a non-empty string")
            continue
        if cid in seen:
            errors.append(f"{cid}: duplicate id")
        seen.add(cid)
        tier = case.get("expected_tier")
        if tier not in TIERS:
            errors.append(f"{cid}: expected_tier must be one of {TIERS}")
        else:
            tiers.add(tier)
        if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
            errors.append(f"{cid}: prompt must be a non-empty string")
        for key in ("must_do", "must_not_do"):
            value = case.get(key)
            if not isinstance(value, list) or not value:
                errors.append(f"{cid}: {key} must be a non-empty list")
            elif not all(isinstance(item, str) and item.strip() for item in value):
                errors.append(f"{cid}: {key} items must be non-empty strings")
    missing = set(TIERS) - tiers
    if missing:
        errors.append(f"no cases for tier(s): {sorted(missing)}")
    return errors


def load_results(root: Path) -> dict:
    path = root / "evals" / "results.json"
    if not path.exists():
        return {"version": RESULTS_VERSION, "runs": []}
    return json.loads(path.read_text(encoding="utf-8"))


def save_results(root: Path, data: dict) -> None:
    path = root / "evals" / "results.json"
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def cmd_check(root: Path) -> int:
    cases = load_cases(root)
    errors = validate(cases)
    if errors:
        for error in errors:
            print(f"error: {error}")
        return 1
    tiers = {
        tier: sum(1 for case in cases if case["expected_tier"] == tier)
        for tier in TIERS
    }
    print(f"ok: {len(cases)} cases; " + ", ".join(f"{k}={v}" for k, v in tiers.items()))
    return 0


def cmd_list(root: Path) -> int:
    cases = load_cases(root)
    results = {run["id"]: run for run in load_results(root).get("runs", [])}
    for case in cases:
        run = results.get(case["id"])
        status = run["result"] if run else "-"
        print(f"{case['id']:<34} {case['expected_tier']:<9} {status}")
    return 0


def cmd_show(root: Path, case_id: str) -> int:
    cases = load_cases(root)
    for case in cases:
        if case["id"] == case_id:
            print(f"id: {case['id']}")
            print(f"tier: {case['expected_tier']}")
            print(f"prompt:\n{case['prompt']}\n")
            print("must_do:")
            for item in case["must_do"]:
                print(f"  - {item}")
            print("must_not_do:")
            for item in case["must_not_do"]:
                print(f"  - {item}")
            if case.get("notes"):
                print(f"\nnotes: {case['notes']}")
            return 0
    print(f"error: unknown case {case_id!r}")
    return 1


def cmd_record(
    root: Path, case_id: str, result: str, passed: int, total: int, notes: str
) -> int:
    cases = {case["id"]: case for case in load_cases(root)}
    if case_id not in cases:
        print(f"error: unknown case {case_id!r}")
        return 1
    if result not in ("pass", "fail"):
        print("error: --result must be pass or fail")
        return 1
    if total <= 0 or not 0 <= passed <= total:
        print("error: require 0 <= passed <= total and total > 0")
        return 1
    data = load_results(root)
    runs = [run for run in data.get("runs", []) if run.get("id") != case_id]
    runs.append(
        {
            "id": case_id,
            "tier": cases[case_id]["expected_tier"],
            "result": result,
            "passed": passed,
            "total": total,
            "notes": notes,
            "date": dt.date.today().isoformat(),
        }
    )
    runs.sort(key=lambda run: run["id"])
    data = {"version": RESULTS_VERSION, "runs": runs}
    save_results(root, data)
    print(f"recorded {case_id}: {result} ({passed}/{total})")
    return 0


def cmd_report(root: Path) -> int:
    cases = {case["id"]: case for case in load_cases(root)}
    runs = load_results(root).get("runs", [])
    if not runs:
        print("no runs recorded")
        return 0
    print(f"{'case':<34} {'tier':<9} {'result':<6} {'criteria':<9} date")
    for run in runs:
        print(
            f"{run['id']:<34} {run['tier']:<9} {run['result']:<6} "
            f"{run['passed']}/{run['total']:<7} {run.get('date', '')}"
        )
    covered = {run["id"] for run in runs}
    missing = sorted(set(cases) - covered)
    print(f"\ncovered {len(covered)}/{len(cases)} cases")
    if missing:
        print("missing: " + ", ".join(missing))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="repository root")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true", help="validate cases.json")
    group.add_argument("--list", action="store_true", help="list cases and status")
    group.add_argument("--show", metavar="ID", help="print one case as a run sheet")
    group.add_argument("--report", action="store_true", help="summarize recorded runs")
    group.add_argument("--record", metavar="ID", help="record a run result")
    parser.add_argument("--result", choices=("pass", "fail"))
    parser.add_argument("--passed", type=int, default=0)
    parser.add_argument("--total", type=int, default=0)
    parser.add_argument("--notes", default="")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()

    try:
        if args.check:
            return cmd_check(root)
        if args.list:
            return cmd_list(root)
        if args.show:
            return cmd_show(root, args.show)
        if args.report:
            return cmd_report(root)
        if args.record:
            if not args.result:
                print("error: --record requires --result pass|fail")
                return 1
            return cmd_record(
                root, args.record, args.result, args.passed, args.total, args.notes
            )
    except FileNotFoundError as exc:
        print(f"error: {exc}")
        return 1
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON: {exc}")
        return 1
    return 1


if __name__ == "__main__":
    sys.exit(main())
