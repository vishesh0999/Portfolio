# RetailOps: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* Targets below are proposals to be tested, not results.

## Problem and user

A planner looks after thousands of store items and cannot review them all. The system reorders the calm ones well. The sudden ones are found after the shelf is empty.

**Main user:** the planner. **Second user:** the store manager who sees the empty shelf.

## Goals

| Goal | Measure | In the simulation | First target |
|---|---|---|---|
| Catch losses early | Lost units on the list before they happen | 58% at 250 items a week | 60% |
| Respect planner time | Items to review a week | 250 | 250 or fewer |
| Useful suggestions | Suggestions accepted without edits | Not measured | 60% |
| No stock build-up | Average stock against the control stores | 5% lower with the new forecast | No higher |

**Not in the first release:** price changes, promotions planning, supplier negotiation, new products with no history.

## Requirements

| # | The product must | Done when |
|---|---|---|
| 1 | Publish the list every Monday by 7 am | Late lists fall back to last week's rule and say so |
| 2 | Rank by how unusual last week was | The rule is visible, not hidden in a model |
| 3 | Explain each row in one line | "Sold 48, usually 15. On hand covers 2 days." |
| 4 | Suggest an order and allow edits | Edit takes one tap and asks for one of five reasons |
| 5 | Order calm items without a person | Only within set quantity and value limits |
| 6 | Compare against a simple average | Shown every month, so the model must keep earning its place |
| 7 | Raise an alarm when forecasts lean one way | Triggers at 5% too high or low for two weeks |

## How it behaves

| Situation | What it does |
|---|---|
| Sales three times the usual | Top of the list, larger order suggested |
| Sales fall to zero on a steady item | Listed as "possible empty shelf or wrong count", asks the store to check |
| Planner cuts the suggestion | Accepts it, saves the reason, does not argue |
| Known event next week | Shows last year's effect beside the suggestion |
| Item has no history | Uses similar items and marks the row "low confidence" |
| Data feed is late | Holds automatic orders over the limit and tells the planner |

## Release plan

1. **Silent list** for four weeks: compare it with what planners found themselves.
2. **Two departments, half the stores,** the other half as control.
3. **Automatic orders for calm items** once planners accept 60% unedited.
4. **New forecast model,** tested against the simple average in the same stores.

**Stop rule:** pause automatic orders if stock in test stores rises more than 5% above control for two weeks.

## Risks

- **The list chases noise.** Drop rows whose jump is one large purchase.
- **Planners ignore it.** Watch review rate weekly; sit with five planners before changing the ranking.
- **Zero sales hide real demand.** Add on-hand counts before trusting low forecasts.
