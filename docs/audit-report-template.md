# AI Workflow Audit Report Template

Replace every `{{placeholder}}`. Aim for four pages or fewer. Put the conclusion first.

---

# {{Organization}}: AI Workflow Audit

Prepared {{date}}

## 1. Summary

- **Recommendation:** {{one sentence}}
- **Estimated recoverable time:** {{hours per year, with the range}}
- **Where to start:** {{top one or two workflows}}
- **What to leave alone for now:** {{workflows where risk or data readiness is too high}}

## 2. Where you are today

- AI maturity stage: {{1 to 5}}, with the reason
- Tools in use: {{list}}
- Rules in place: {{yes or no, what they say}}

## 3. What we looked at

{{Number}} recurring workflows across {{teams}}. Time per run was {{observed / estimated}}.

## 4. Ranked results

Paste the output of `workflow_scorer.py`.

## 5. Recommendations

For each of the top three workflows:

| | |
|---|---|
| Workflow | {{name}} |
| What changes | {{what the AI or automation does}} |
| What stays human | {{review point}} |
| Data needed | {{source and access}} |
| Risk and control | {{what could go wrong, how it is caught}} |
| Effort | {{small / medium / large}} |
| How we will measure it | {{metric, baseline, target}} |

## 6. What we are not recommending, and why

{{Workflows with high risk, poor data, or low volume}}

## 7. Assumptions and limits

- {{Assumptions from the scorer}}
- {{What was estimated rather than observed}}
- {{Anything that needs legal, compliance, or security review}}

## 8. Suggested next steps

1. {{First step, with owner and date}}
2. {{Second step}}
3. {{Review point}}
