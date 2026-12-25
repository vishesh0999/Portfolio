# ModelRouter: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

## The problem and who has it

Finance sees the AI bill going up. Product teams pick the biggest model to be safe. Nobody can say what one correct answer costs.

**Main user:** the product manager who owns an AI feature. **Second user:** the finance partner who owns the budget.

## Goals

| Goal | How we measure it | First target |
|---|---|---|
| Spend less for the same result | Total cost per correct answer, including fixing mistakes | 20% lower than using the strong model for everything, on requests where a mistake costs a cent or less |
| No hidden drop in quality | Accuracy gap to the strong model, by request type | 2 points or less |
| Clear ownership | AI spending linked to a feature and an owner | 95% |

**Not in the first release:** more than two models, training our own model, billing other teams.

## Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Store the cost of a mistake for each request type | No type can be routed without one |
| 2 | Route from a table people can read | A product manager can change a row and see the expected effect first |
| 3 | Send unknown request types to the strong model | New types never go to the cheap model by default |
| 4 | Send 2% of traffic to both models | Accuracy by type updates every week |
| 5 | Report the cost of a correct answer | It sits next to the cost of a call, for each feature |
| 6 | Flag scores that can't be true | Any type that scores below guessing is held for a data check |
| 7 | Switch when a model fails | The other model answers, and the switch is logged |

## What happens when

| Situation | What it does |
|---|---|
| Mistakes are cheap and the quality gap is small | Uses the cheap model |
| Mistakes are expensive | Uses the strong model |
| The request type is unknown | Uses the strong model and adds the type to a list for review |
| The cheap model falls more than 2 points behind | Moves that row to the strong model and tells the owner |
| The budget is nearly used up | Tells the owner. It never lowers quality without approval |
| Prices change | Works out new rows and suggests them. A person approves |

## Release plan

1. **Measure only.** Two weeks of spending and cost of mistakes, by request type.
2. **Compare quietly.** Both models answer 2% of traffic, and people grade the differences.
3. **Route two low-risk types** and compare the cost of a correct answer with a control group.
4. **Add types one at a time.**

**When we stop:** if a routed type costs more per correct answer than the strong model for two weeks, we move it back.

## Risks

- **The cost of a mistake is a guess.** Agree on a low and a high figure. Route only if both give the same answer.
- **Savings look good while complaints go up.** Put both on the same page.
- **It takes more work than it saves.** Even the best mix saved about 10% in the test. Skip routing if the monthly saving is worth less than a day of the team's time.
