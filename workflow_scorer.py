#!/usr/bin/env python3
"""Rank business workflows by estimated hours recoverable with AI or automation.

Reads a CSV of workflows, scores how well each one fits automation, and
estimates recoverable hours per year. Output is a markdown table.

All numbers are estimates built from the inputs and the assumptions below.
Change the assumptions with command-line flags and re-run.

Usage:
    python workflow_scorer.py examples/workflows.csv
    python workflow_scorer.py examples/workflows.csv --weeks 46 --hourly-cost 55
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from typing import List

REQUIRED_COLUMNS = [
    "workflow",
    "owner_role",
    "frequency_per_week",
    "minutes_per_run",
    "people_involved",
    "rule_based",
    "data_ready",
    "risk_if_wrong",
    "human_review",
]

# Assumptions (documented, adjustable)
DEFAULT_WEEKS_PER_YEAR = 48
RECOVERY_WITH_REVIEW = 0.60  # share of time saved when a person still reviews output
RECOVERY_WITHOUT_REVIEW = 0.85  # share of time saved when fully automated


class InputError(ValueError):
    """Raised when the CSV has missing columns or invalid values."""


@dataclass
class Workflow:
    name: str
    owner_role: str
    frequency_per_week: float
    minutes_per_run: float
    people_involved: int
    rule_based: int  # 1 to 5: how rule-driven is the work
    data_ready: int  # 1 to 5: how clean and accessible is the input data
    risk_if_wrong: int  # 1 to 5: cost of a mistake (5 = severe)
    human_review: bool


@dataclass
class Result:
    workflow: Workflow
    annual_hours: float
    fit_score: float
    recoverable_hours: float
    recoverable_value: float


def _number(row: dict, key: str, line: int, minimum: float = 0) -> float:
    try:
        value = float(row[key])
    except (TypeError, ValueError):
        raise InputError(f"Line {line}: '{key}' must be a number, got {row[key]!r}")
    if value < minimum:
        raise InputError(f"Line {line}: '{key}' must be at least {minimum}, got {value}")
    return value


def _scale(row: dict, key: str, line: int) -> int:
    value = _number(row, key, line, minimum=1)
    if value > 5 or int(value) != value:
        raise InputError(f"Line {line}: '{key}' must be a whole number from 1 to 5, got {row[key]!r}")
    return int(value)


def parse_row(row: dict, line: int) -> Workflow:
    review = str(row["human_review"]).strip().lower()
    if review not in {"yes", "no"}:
        raise InputError(f"Line {line}: 'human_review' must be yes or no, got {row['human_review']!r}")
    return Workflow(
        name=row["workflow"].strip(),
        owner_role=row["owner_role"].strip(),
        frequency_per_week=_number(row, "frequency_per_week", line),
        minutes_per_run=_number(row, "minutes_per_run", line),
        people_involved=int(_number(row, "people_involved", line, minimum=1)),
        rule_based=_scale(row, "rule_based", line),
        data_ready=_scale(row, "data_ready", line),
        risk_if_wrong=_scale(row, "risk_if_wrong", line),
        human_review=review == "yes",
    )


def load_workflows(path: str) -> List[Workflow]:
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise InputError(f"Missing columns: {', '.join(missing)}")
        workflows = [parse_row(row, i) for i, row in enumerate(reader, start=2)]
    if not workflows:
        raise InputError("No workflows found in the file.")
    return workflows


def annual_hours(w: Workflow, weeks: int = DEFAULT_WEEKS_PER_YEAR) -> float:
    """Total person-hours per year spent on this workflow."""
    return w.frequency_per_week * w.minutes_per_run / 60 * w.people_involved * weeks


def fit_score(w: Workflow) -> float:
    """0 to 100. Higher means a better candidate for automation.

    Rewards rule-based work and ready data. Penalizes high cost of a mistake.
    """
    return (w.rule_based + w.data_ready + (6 - w.risk_if_wrong)) / 15 * 100


def recoverable_hours(w: Workflow, weeks: int = DEFAULT_WEEKS_PER_YEAR) -> float:
    factor = RECOVERY_WITH_REVIEW if w.human_review else RECOVERY_WITHOUT_REVIEW
    return annual_hours(w, weeks) * fit_score(w) / 100 * factor


def score_all(workflows: List[Workflow], weeks: int, hourly_cost: float) -> List[Result]:
    results = []
    for w in workflows:
        hours = recoverable_hours(w, weeks)
        results.append(
            Result(
                workflow=w,
                annual_hours=annual_hours(w, weeks),
                fit_score=fit_score(w),
                recoverable_hours=hours,
                recoverable_value=hours * hourly_cost,
            )
        )
    return sorted(results, key=lambda r: r.recoverable_hours, reverse=True)


def render_markdown(results: List[Result], weeks: int, hourly_cost: float) -> str:
    lines = [
        "| Rank | Workflow | Owner | Hours/yr | Fit (0-100) | Recoverable hrs/yr | Est. value |",
        "|---:|---|---|---:|---:|---:|---:|",
    ]
    for rank, r in enumerate(results, start=1):
        lines.append(
            f"| {rank} | {r.workflow.name} | {r.workflow.owner_role} | "
            f"{r.annual_hours:,.0f} | {r.fit_score:.0f} | "
            f"{r.recoverable_hours:,.0f} | ${r.recoverable_value:,.0f} |"
        )
    total_hours = sum(r.recoverable_hours for r in results)
    total_value = sum(r.recoverable_value for r in results)
    lines += [
        "",
        f"**Total estimated recoverable:** {total_hours:,.0f} hours/yr (about ${total_value:,.0f}).",
        "",
        "Assumptions:",
        f"- {weeks} working weeks per year",
        f"- ${hourly_cost:,.0f} per hour fully loaded labor cost",
        f"- Recovery rate {RECOVERY_WITH_REVIEW:.0%} when a person reviews output, "
        f"{RECOVERY_WITHOUT_REVIEW:.0%} when fully automated",
        "- Fit score = (rule_based + data_ready + (6 - risk_if_wrong)) / 15 x 100",
        "- Estimates only. Validate time per run by observing the work before committing.",
    ]
    return "\n".join(lines)


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("csv_path", help="Path to the workflows CSV")
    parser.add_argument("--weeks", type=int, default=DEFAULT_WEEKS_PER_YEAR, help="Working weeks per year")
    parser.add_argument("--hourly-cost", type=float, default=50.0, help="Fully loaded cost per hour")
    args = parser.parse_args(argv)

    if args.weeks <= 0 or args.hourly_cost < 0:
        print("Error: --weeks must be positive and --hourly-cost cannot be negative.", file=sys.stderr)
        return 2
    try:
        workflows = load_workflows(args.csv_path)
    except (InputError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    results = score_all(workflows, args.weeks, args.hourly_cost)
    print(render_markdown(results, args.weeks, args.hourly_cost))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
