# ModelRouter: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* Targets below are proposals to be tested, not results.

## Problem and user

Finance sees the AI bill grow. Product teams choose the biggest model to be safe. Nobody can say what a correct answer costs.

**Main user:** the product manager who owns an AI feature. **Second user:** the finance partner who owns the budget.

## Goals

| Goal | Measure | First target |
|---|---|---|
| Spend less for the same result | Total cost per correct answer, including fixing mistakes | 20% lower than using the strong model for everything, on low-risk requests |
| No hidden quality loss | Accuracy gap to the strong model, by request type | 2 points or less |
| Clear ownership | AI spend linked to a feature and an owner | 95% |

**Not in the first release:** choosing between more than two models, training our own model, billing other teams.

## Requirements

| # | The product must | Done when |
|---|---|---|
| 1 | Store a cost of mistake for each request type | No type can be routed without one |
| 2 | Route from a readable table | A product manager can change a row and see the expected effect first |
| 3 | Send unknown request types to the strong model | New types never go to the cheap model by default |
| 4 | Send 2% of traffic to both models | Accuracy by type updates every week |
| 5 | Report cost per correct answer | Shown next to cost per call, by feature |
| 6 | Flag impossible scores | Any type scoring below guessing is held for a data check |
| 7 | Fall back when a model fails | The other model answers, and the switch is logged |

## How it behaves

| Situation | What it does |
|---|---|
| Low cost of mistake, small quality gap | Cheap model |
| High cost of mistake | Strong model, whatever the price |
| Unknown request type | Strong model, and adds the type to a list to review |
| Cheap model drops more than 2 points | That row moves to the strong model and the owner is told |
| Budget is nearly used | Tells the owner; never lowers quality without approval |
| Prices change | Recalculates and proposes new rows, does not apply them alone |

## Release plan

1. **Measure only:** two weeks of cost and cost of mistakes by type.
2. **Shadow:** both models answer 2% of traffic; people grade the differences.
3. **Route two low-risk types.** Compare cost per correct answer with a control group.
4. **Add types one at a time.**

**Stop rule:** if a routed type costs more per correct answer than the strong model for two weeks, move it back.

## Risks

- **The cost of a mistake is a guess.** Agree a low and a high figure; route only if both give the same answer.
- **Savings look good while complaints rise.** Report both on one page.
- **Work to maintain it exceeds the saving.** Skip routing if the monthly saving is below one day of team time.
