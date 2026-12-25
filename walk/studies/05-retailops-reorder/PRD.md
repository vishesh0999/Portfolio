# RetailOps: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

## The problem and who has it

A planner looks after thousands of items and can't check them all. The system reorders the calm ones well. The sudden ones are found after the shelf is already empty, when a normal order is too slow to help.

**Main user:** the planner. **Second user:** the store manager who sees the empty shelf.

## Goals

| Goal | How we measure it | In the simulation | First target |
|---|---|---|---|
| Fewer empty shelves | Units lost, against the control stores | 49% lower with next-day top-ups | 20% lower |
| Respect the planner's time | Items to check in a week | 250 | 250 or fewer |
| Trips worth making | Units saved for each item topped up | About 3 | Enough to pay for the trip |
| Useful suggestions | Suggestions accepted without edits | Not measured | 60% |
| No stock build-up | Average stock, against the control stores | No change | No higher |

**Not in the first release:** price changes, planning promotions, negotiating with suppliers, new products with no history.

## Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Publish the list every Monday by 7 am | A late list uses last week's data and says so |
| 2 | Rank by which items will run out before the next delivery | It uses the stock count and the current pace of sales, and the planner can see both |
| 3 | Explain each row in one line | "Sold 48, usually 15. Stock covers 2 days. Next delivery Thursday." |
| 4 | Suggest a top-up and where to take it from | It only suggests stock that is really there |
| 5 | Let the planner edit | An edit takes one tap and asks for one of five reasons |
| 6 | Order calm items without a person | Only within set limits on quantity and value |
| 7 | Compare the forecast with a simple average | It's shown every month, so the model has to keep earning its place |
| 8 | Raise an alarm when forecasts lean one way | It goes off at 5% too high or too low for two weeks |

## What happens when

| Situation | What it does |
|---|---|
| An item sells three times the usual | Goes to the top if stock won't last until the delivery |
| A steady item suddenly sells zero | Shows "possible empty shelf or wrong count" and asks the store to check |
| No spare stock nearby | Says so, and suggests a bigger normal order |
| The planner cuts the suggestion | Accepts it and saves the reason |
| A known event is coming next week | Shows last year's effect next to the suggestion |
| The item has no history | Uses similar items and marks the row "low confidence" |
| The data arrives late | Holds automatic orders over the limit and tells the planner |

## Release plan

1. **Silent list for four weeks.** Compare it with what planners found on their own, and check that the stock counts can be trusted.
2. **Next-day top-ups in two departments,** in half the stores. The other half is the control.
3. **Automatic orders for calm items,** once planners accept 60% of suggestions without edits.
4. **The new forecast model,** tested against the simple average in the same stores.

**When we stop:** we pause top-ups if they save less than they cost for four weeks. We pause automatic orders if stock in the test stores goes more than 5% above the control stores for two weeks.

## Risks

- **The stock count is wrong.** The ranking depends on it, so step 1 checks it first.
- **The list chases noise.** Leave out items where the jump was one big purchase.
- **Topping up one store empties another.** Only move stock that the other store won't need before its own delivery.
- **Planners ignore it.** Watch how much of the list gets checked, and sit with five planners before changing the ranking.
