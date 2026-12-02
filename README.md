# AI Workflow Audit Toolkit

[![tests](https://github.com/zackhmartin-dot/ai-workflow-audit-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/zackhmartin-dot/ai-workflow-audit-toolkit/actions/workflows/tests.yml)

A practical kit for finding which repetitive work in a business is worth automating with AI, and which isn't.

Most AI projects start with a tool. This one starts with the work: what repeats, how long it takes, how risky mistakes are, and whether the data is ready.

## What's inside

| Path | What it is |
|---|---|
| `docs/discovery-questions.md` | Interview questions for finding repeatable workflows and constraints |
| `docs/ai-maturity-model.md` | Five stages of AI use, and how to pick the next meaningful step |
| `docs/audit-report-template.md` | Fill-in structure for the final report |
| `examples/workflows.csv` | Fictional workflow inventory (eight rows) |
| `examples/sample-audit-report.md` | A complete sample report built from that inventory |
| `workflow_scorer.py` | A small Python script that ranks workflows by estimated recoverable hours |
| `tests/` | Unit tests for the scorer |

## The method in four steps

1. **Inventory.** List every workflow that repeats weekly. Capture frequency, time per run, people involved.
2. **Rate.** Score each on three things: how rule-driven it is, how ready the data is, and how costly a mistake would be.
3. **Rank.** The script combines hours spent with fit to estimate hours that could realistically be recovered.
4. **Recommend.** Pick the next step for the organization's maturity. Don't pitch advanced systems to a team that hasn't built habits yet.

## Quick start

Requires Python 3.9 or newer. No dependencies.

```bash
python workflow_scorer.py examples/workflows.csv
python workflow_scorer.py examples/workflows.csv --weeks 46 --hourly-cost 55
python -m unittest discover -s tests
```

### Input columns

| Column | Meaning |
|---|---|
| `workflow` | Name of the recurring task |
| `owner_role` | Who does it |
| `frequency_per_week` | Runs per week |
| `minutes_per_run` | Minutes per run, per person |
| `people_involved` | People doing it each time |
| `rule_based` | 1 to 5, how rule-driven the work is (5 = very) |
| `data_ready` | 1 to 5, how clean and accessible the inputs are (5 = very) |
| `risk_if_wrong` | 1 to 5, cost of a mistake (5 = severe) |
| `human_review` | `yes` or `no`, whether a person still checks the output |

### How it scores

- **Fit score** = (rule_based + data_ready + (6 - risk_if_wrong)) / 15 x 100
- **Annual hours** = frequency x minutes / 60 x people x weeks
- **Recoverable hours** = annual hours x fit score x recovery rate
- Recovery rate is 60 percent when a person reviews the output, 85 percent when fully automated.

These are starting assumptions, not facts. Time per run should be observed, not guessed, before any number goes in front of a client.

## Limits

- The script ranks candidates. It does not decide. A high score with sensitive data or legal exposure still needs a person to judge.
- Ratings are subjective. Have two people rate independently and compare.
- Savings are estimates. They ignore setup time, tool cost, and maintenance.

## Notes

The sample company, workflows, and numbers are fictional. MIT license.

Built by Zack Martin.
