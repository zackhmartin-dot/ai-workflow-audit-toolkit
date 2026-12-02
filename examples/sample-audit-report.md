# Harbor Outfitters: AI Workflow Audit (sample)

**This is a fictional example.** Harbor Outfitters is a made-up regional retailer. All workflows and numbers are invented to demonstrate the method. The ranked table below is the real output of `workflow_scorer.py` run on `examples/workflows.csv`.

## 1. Summary

- **Recommendation:** Start with two workflows: meeting notes to action items and inbound lead routing. Pilot customer FAQ replies with human review. Leave contract review alone.
- **Estimated recoverable time:** about 1,000 hours per year across eight workflows, using the default assumptions. Treat that as an upper-end estimate until time per run is observed.
- **Where to start:** Meeting notes to action items (high fit, low risk, easy to pilot) and lead routing (high volume, rule-driven).
- **What to leave alone for now:** Contract clause review. Low fit, high cost of error.

## 2. Where you are today

- AI maturity stage: **2, Scattered.** Several people use chat tools with their own prompts. There is no shared set of instructions and no written rule about what can be pasted.
- Next meaningful step: write a one-page usage policy and a shared set of instructions before connecting anything to company data.

## 3. What we looked at

Eight recurring workflows across marketing, sales operations, finance, support, content, and operations. Times per run were stated by the owners, not observed. The first task in the pilot is to time each one.

## 4. Ranked results

| Rank | Workflow | Owner | Hours/yr | Fit (0-100) | Recoverable hrs/yr | Est. value |
|---:|---|---|---:|---:|---:|---:|
| 1 | Customer FAQ email replies | Support | 720 | 60 | 259 | $12,960 |
| 2 | Meeting notes to action items | Team leads | 432 | 87 | 225 | $11,232 |
| 3 | Inbound lead intake and routing | Sales operations | 320 | 80 | 218 | $10,880 |
| 4 | Competitor price check | E-commerce manager | 180 | 73 | 112 | $5,610 |
| 5 | First-draft product descriptions | Content | 160 | 73 | 70 | $3,520 |
| 6 | Invoice data entry | Finance | 120 | 67 | 48 | $2,400 |
| 7 | Weekly performance report assembly | Marketing manager | 96 | 80 | 46 | $2,304 |
| 8 | Contract clause review | Operations | 144 | 33 | 29 | $1,440 |

**Total estimated recoverable:** 1,007 hours/yr (about $50,346).

Assumptions: 48 working weeks, $50 per hour loaded cost, 60 percent recovery with human review and 85 percent without.

## 5. Recommendations

### Meeting notes to action items

| | |
|---|---|
| What changes | A reusable skill turns raw notes into decisions, owned actions, and open questions |
| What stays human | The team lead reviews and sends the follow-up |
| Data needed | Meeting notes pasted or exported by the lead |
| Risk and control | Missing owners are flagged, never guessed |
| Effort | Small |
| Measure | Minutes from meeting end to follow-up sent. Baseline: 15 |

### Inbound lead intake and routing

| | |
|---|---|
| What changes | Form submissions are classified and routed by fixed rules |
| What stays human | A weekly spot check of 20 routed leads |
| Data needed | Form fields and the current routing rules, written down |
| Risk and control | Unmatched leads go to a person, not a default owner |
| Effort | Medium |
| Measure | Time to first response and routing error rate on the weekly sample |

### Customer FAQ email replies (pilot only)

| | |
|---|---|
| What changes | Drafts replies from an approved answer library |
| What stays human | Every reply is reviewed before sending during the pilot |
| Data needed | A cleaned answer library (not yet in place) |
| Risk and control | Replies about refunds, safety, or legal terms are escalated automatically |
| Effort | Medium. The answer library is the real work |
| Measure | Review edit rate, and handling time per ticket |

## 6. What we are not recommending, and why

- **Contract clause review.** Fit score 33. Mistakes are costly, data readiness is poor, and the work needs legal judgment.
- **Invoice data entry (for now).** Moderate fit, but accuracy matters and the invoice formats are inconsistent. Revisit once a standard intake format exists.

## 7. Assumptions and limits

- Time per run was reported by owners and needs observation before committing.
- Setup time, tool cost, and maintenance are not included in the savings.
- The FAQ workflow ranks first by hours, but its fit score is only 60. Largest pool of hours does not mean best first project.
- Any workflow touching customer personal data needs a privacy review first.
- This sample is not legal, tax, or compliance advice.

## 8. Suggested next steps

1. Week 1: Write a one-page AI usage policy. Owner: operations lead.
2. Week 1 to 2: Time each of the top four workflows for three runs.
3. Week 2 to 4: Pilot meeting notes to actions with two team leads.
4. Week 4: Review the measured results. Decide on lead routing.
