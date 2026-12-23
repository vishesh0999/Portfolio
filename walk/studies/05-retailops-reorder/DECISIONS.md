# RetailOps: decisions

| Decision | Options | Choice and evidence | What would change it |
|---|---|---|---|
| What ships first | Better forecast; planner list | The list. It reaches 58% of losses at 5% of the work; the forecast saves 5% of stock | If planners already find these items |
| How to rank | Biggest sellers; ran short last week; sales jump | Sales jump: 58% against 44% and 40% | Live on-hand data, which may rank better |
| Baseline | Last week; four-week average | Four-week average. Beating a weak baseline proves little | A stronger rule already in use |
| How to choose the model | Best score in the test period; best score before it | Before it. Choosing on test results would flatter the model | Nothing. This is a rule |
| What to report | Forecast error; stock and lost sales | Stock and lost sales. 5% less error is not a business result | Never error alone |

## Why the list must be weekly

Losses move. Only 4.6% of item-weeks lose anything, and a different set of items is in trouble each week. A fixed list of "important items" goes stale, so the ranking runs again every Monday on last week's sales.
