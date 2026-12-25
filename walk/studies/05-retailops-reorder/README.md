# RetailOps: a better forecast, or a better to-do list?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**My call:** build the to-do list first, but only if stores can get a top-up the next day. If the only way to act is the normal order, the list comes too late, and the money is better spent on the forecast.

## Why I looked at this

Shops lose sales when shelves are empty, and they tie up money when the stockroom is full. The usual AI pitch is a more accurate forecast. I wanted to know how much of that accuracy reaches the shelf, and where a planner's limited time makes the biggest difference.

## What I did

I used Walmart's public sales history from the [M5 competition](https://www.kaggle.com/c/m5-forecasting-accuracy), which has daily sales for ten stores from 2011 to 2016. I took 5,000 random store items with steady sales and compared three forecasts between 20 November 2015 and 22 May 2016. One repeats last week. One averages the last four weeks. The third is a machine learning model that uses sales, price, calendar and season.

Then I simulated the ordering. Every item is reviewed once a week, deliveries take three days, and a sale is lost if the shelf is empty.

## What I found

**1. Machine learning was better, but not by much.** Over the ten days that each order has to cover, its error was 31.9% of sales. The four-week average had 33.5%, and repeating last week had 38.0%.

**2. That saved about 5% of stock.** At the same service level, with 3% of demand lost, the machine learning model needed 5% less stock than the four-week average.

![Lost sales against stock held](charts/stock-vs-loss.png)

**3. The losses sit in a few places.** Only 4.6% of item-weeks lost any sales. The worst 1% of item-weeks made up 70% of all the lost units.

**4. Most losses happen before a new order can arrive.** When the planner reviews on Monday, the next delivery is three days away. In the simulation, 88% of lost units were lost in those three days. So a list that only leads to a bigger order doesn't do much. It cut lost units by 17% and needed 8% more stock, which is what you'd get from holding a little more of everything.

**5. With a next-day top-up, the list cut lost units almost in half.** I let the planner send extra stock to 250 of the 5,000 items each week, to arrive the next day. Choosing the items that would run out before the next delivery cut lost units by 49%, with no rise in average stock. To get the same result from safety stock alone, you'd need to hold a third more of everything.

![Lost units avoided by each list](charts/queue.png)

**6. The trip has to be worth it.** For each item, the planner sends about 10 units and saves about 3 sales that would have been lost. If the trip costs more than the profit on 3 units, skip it. Best sellers that needed a top-up saved about 8 each, so a store with little time should start there.

## What I would build

A Monday list of up to 250 items for each planner. Each row shows what changed, how many days of stock are left, and how much to send. The planner accepts it, edits it or skips it, and every edit is saved so the next list gets better.

## What this can't tell you

- It assumes the extra stock is close by, in a back room, another store or a warehouse. If it isn't, the list can't help.
- Recorded sales aren't the same as demand. If a shelf was empty in real life, the data just shows zero.
- The ordering rules are mine, not Walmart's. I didn't test ordering twice a week, which could also close the three-day gap.
- The machine learning model forecast 8.9% too low in the test period, after only 1.9% too low in the weeks before. A live product would need an alarm for that.
- The competition winners built stronger models. Mine is a fair first version.
- I ran it again on two other random sets of 5,000 items. The top-up list cut lost units by 49% both times.

Researchers who studied the same Walmart data found [something similar](https://ideas.repec.org/a/for/ijafaa/y2023i68p40-44.html). Better forecasts helped, but a better stock policy could help even more.

The M5 data belongs to its owners, so it isn't included here. You can download it from the competition page to run the code.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
