# RetailOps: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| What ships first | A better forecast, or a planner list | The list with next-day top-ups. It cut lost units by 49%, while the forecast saved 5% of stock | If stores can't move stock overnight. Then the forecast goes first |
| How the planner acts | A bigger normal order, or a next-day top-up | The top-up. A bigger order cut losses by 17% and needed 8% more stock | If deliveries come daily |
| How to rank | Biggest sellers, sales jump, or running out | Running out before the next delivery. It cut losses by 49%, against 37% for sales jump and 27% for biggest sellers | If stock counts can't be trusted. Sales jump doesn't need them |
| What to compare with | Last week, or a four-week average | The four-week average. Beating a weak rule proves very little | If a stronger rule is already in use |
| How to pick the model | Best score in the test period, or best score before it | Before it. Picking on test results would make the model look better than it is | Nothing. This is a rule |
| What to report | Forecast error, or stock and lost sales | Stock and lost sales. "5% less error" doesn't mean anything to a store | Never the error alone |

## The mistake I fixed

My first version said a list of items with a sudden jump in sales "reaches 58% of the units about to be lost", and that the list should ship first. The number was right, but the conclusion wasn't. It counted units that would be lost before any new order could arrive.

When I counted only the units that a normal order could still save, that list reached 23%, and a plain list of biggest sellers reached 35%. So I tested what a planner can really do: order more, or move stock overnight. That's how the next-day top-up became part of the product.
