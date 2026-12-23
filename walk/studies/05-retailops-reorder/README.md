# RetailOps: a better forecast, or a better to-do list?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**Decision:** ship the weekly list of items that need a planner first. Improve the forecast second. In this test the list was the bigger win.

## The problem

Stores lose sales when shelves are empty and lose money when stockrooms are full. The usual AI pitch is a more accurate forecast. I wanted to know how much of that accuracy reaches the shelf, and where a planner's limited time matters most.

## What I did

I used Walmart's public sales history from the [M5 competition](https://www.kaggle.com/c/m5-forecasting-accuracy): daily unit sales for ten stores from 2011 to 2016. I took 5,000 random store items with steady sales, and compared three forecasts over 2015-11-20 to 2016-05-22: repeat last week, average the last four weeks, and a machine learning model using sales, price, calendar and season.

I then simulated ordering. Every item is reviewed weekly, deliveries take three days, and unmet demand is lost.

## What I found

**1. Machine learning was better, but not by much.** Its error over the ten days each order must cover was 31.9% of sales, against 33.5% for the four-week average and 38.0% for repeating last week.

**2. At the same service level it needed 5% less stock** than the four-week average, with 3% of demand lost in both cases.

![Lost sales against stock held](charts/stock-vs-loss.png)

**3. Losses are concentrated.** Only 4.6% of item-weeks lost any sales, and the worst 1% of item-weeks made up 70% of all lost units.

**4. A simple list finds many of them in time.** If a planner checks 250 of the 5,000 items each week, choosing those whose last week jumped above their usual level reaches 58% of the units about to be lost. Choosing the biggest sellers reaches 44%. A random list reaches 6%.

![Share of lost units each list reaches](charts/queue.png)

## What I would build

A Monday list of 250 items for each planner. Each row shows what changed, the suggested order, and the reason in one line. The planner accepts, edits or skips, and every edit is saved to improve the next list.

## Limits

- Recorded sales are not true demand. If a shelf was empty in real life, the data shows zero.
- The ordering rules (weekly review, three days, no minimum order, no shelf limit) are mine, not Walmart's.
- "Reaches" means the item was on the list. It does not prove the planner would have fixed it.
- The machine learning model forecast 8.9% too low in the test period, after only 1.9% too low in the weeks before it. A live product needs a drift alarm.
- Competition winners built stronger models. Mine is a fair first version, not the best possible.

The M5 data belongs to its owners and is not included here. Download it from the competition page to run the code.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
