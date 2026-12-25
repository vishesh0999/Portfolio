# EvalPilot: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

## The problem and who has it

A product manager has to decide if an AI feature can go live. Today the evidence is usually a demo and a spreadsheet with one average score.

**Main user:** the product manager who signs off the release. **Second user:** the reviewer who labels the answers.

## Goals

| Goal | How we measure it | First target |
|---|---|---|
| Stop bad releases | Releases that later turn out to be over the error limit | Under 1 in 20 |
| Keep decisions quick | Time from test set to decision | 2 working days |
| Spend review time well | Bad answers caught in the riskiest quarter | 55% or more (it was 57% at 27% reviewed in the test) |

**Not in the first release:** fixing answers automatically, scoring tone or style, picking a model for the team.

## Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Ask for an error limit for each task before testing starts | The limit is locked once results are visible |
| 2 | Report each task separately | No overall score appears anywhere |
| 3 | Decide on the top of the 95% range | 1 error in 20 shows "Not enough tests", never "Release" |
| 4 | Say how many more answers are needed | The number updates as results come in |
| 5 | Put the riskiest answers first for review | Reviewers see the unsupported words highlighted |
| 6 | Keep a hidden test set | People who write the prompts can't open it |
| 7 | Test again after any change to the model, prompt or documents | A change without a new test blocks the release |
| 8 | Check the reviewers too | 10% of answers get two reviewers, and we show how often they agree |

## What happens when

| Situation | What it does |
|---|---|
| Top of the range is under the limit | **Release**, and saves the evidence |
| Bottom of the range is over the limit | **Hold**, and lists the five most common mistakes |
| The limit falls inside the range | **Not enough tests**, and says how many more to run |
| One task fails and the others pass | Releases only the tasks that passed |
| Reviewers often disagree | Pauses the decision and asks for a clearer rule |
| Errors go up after launch | Warns the owner and suggests going back to the last version |

## Release plan

1. Run it on two past releases where we already know how things turned out.
2. Make it required for question answering only.
3. Add the checker once 500 of our own answers are labelled.

**When we stop:** if the gate passes two releases in a quarter that later go over their limit, we go back to full human review and rebuild the test set.

## Risks

- **Teams learn the test.** Replace a third of the hidden set every quarter.
- **The limit is a guess.** Work it out from what one wrong answer costs, and agree it with the business owner.
- **Labelling is slow.** The checker picks what to label first, but the score always comes from a random sample.
