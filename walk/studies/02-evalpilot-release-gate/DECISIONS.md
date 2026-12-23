# EvalPilot: decisions

| Decision | Options | Choice and evidence | What would change it |
|---|---|---|---|
| What to release | Everything; nothing; by task | By task. 4.4% and 28.1% are not the same product | If users cannot tell the features apart |
| Pass rule | Score under limit; top of range under limit | Top of range. At 20 tests a bad release passed 51% against 0% | If releases can be reversed in minutes at no cost |
| Which model | GPT-4 for all; mix | GPT-4 for questions only. On the other tasks the ranges overlap | Fresh data on current models |
| Checker | Another AI model as judge; simple text signals | Simple signals first. It ranks a bad answer above a good one 84% of the time and can be explained | If an AI judge is clearly better on local labels |
| Use of the checker | Block answers; send to review | Review. 25% of flagged answers were fine, too many to block | If that false alarm rate falls under 5% |

## What this does not settle

GPT-4's 4.4% on questions is under 5%, but with 961 answers its range reaches 5.9%. By my own rule it is **not enough tests**. "Question answering first" means first in line, not already passed.
