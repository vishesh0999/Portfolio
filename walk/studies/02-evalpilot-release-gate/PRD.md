# EvalPilot: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* Targets below are proposals to be tested, not results.

## Problem and user

A product manager must decide whether an AI feature can go live. Today the evidence is a demo and a spreadsheet with one average.

**Main user:** the product manager who signs the release. **Second user:** the reviewer who labels answers.

## Goals

| Goal | Measure | First target |
|---|---|---|
| Stop bad releases | Releases later found over the error limit | Under 1 in 20 |
| Keep decisions quick | Time from test set to decision | 2 working days |
| Spend review time well | Share of bad answers caught in the riskiest quarter | 55% or more (it was 57% at 27% reviewed in the test) |

**Not in the first release:** automatic fixes, rating tone or style, choosing a model for the team.

## Requirements

| # | The product must | Done when |
|---|---|---|
| 1 | Require a limit for each task before testing starts | The limit is locked once results are visible |
| 2 | Report every task separately | No blended score appears anywhere |
| 3 | Decide on the top of the 95% range | 1 error in 20 shows "Not enough tests", not "Release" |
| 4 | Say how many more answers are needed | The number updates as results arrive |
| 5 | Rank answers by risk for review | Reviewers see the unsupported words highlighted |
| 6 | Keep a hidden test set | Prompt authors cannot open it |
| 7 | Re-run on any model, prompt or document change | A change with no re-run blocks the release |
| 8 | Check the reviewers | 10% of answers get two reviewers; their agreement is shown |

## How it behaves

| Situation | What it does |
|---|---|
| Top of range under the limit | **Release**, with the evidence saved |
| Bottom of range over the limit | **Hold**, with the five most common error types |
| Limit falls inside the range | **Not enough tests**, and how many more to run |
| One task fails, others pass | Releases only the passing tasks |
| Reviewers disagree often | Pauses the decision and asks for a clearer rule |
| Errors rise after launch | Alerts the owner and suggests returning to the last version |

## Release plan

1. Use it beside the current process on two past releases with known outcomes.
2. Make it required for question answering only.
3. Add the risk checker once 500 local answers are labelled.

**Stop rule:** if the gate passes a release that later breaks its limit twice in a quarter, return to full human review and rework the test set.

## Risks

- **Teams tune to the test.** Rotate a third of the hidden set each quarter.
- **The limit is arbitrary.** Set it from the cost of one wrong answer, agreed with the business owner.
- **Labels are slow.** The checker chooses what to label first, but a random sample is always kept for the score.
