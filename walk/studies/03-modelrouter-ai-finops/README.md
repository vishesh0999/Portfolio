# ModelRouter: when is the expensive AI model worth it?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**Decision:** route by the cost of a mistake, not by the price of the model. Start with a simple table of topics, and send everything important to the strong model.

## The problem

AI spending is now a management problem: in the FinOps Foundation's [2026 survey](https://data.finops.org/) of 1,192 respondents, 98% said they manage it. A common answer is routing: send easy questions to a cheap model and hard ones to an expensive one. I wanted to know when that really saves money.

## What I did

I used the public test files from [RouteLLM](https://github.com/lm-sys/RouteLLM), where GPT-4 Turbo and the much cheaper Mixtral 8x7B answered the same 15,091 questions (13,772 exam questions and 1,319 maths problems) after one repair described below. I built two routers, tested them only on questions they had not seen, and added the cost of being wrong.

## What I found

**1. The strong model is better, but not always needed.** On exam questions it scored 82% against 69%. On 64% of questions both were right.

**2. A lookup table matched a trained router.** Sending half the questions to the strong model at random gives 75.4%. A trained text router gives 78.2%, and a plain table of average gain by subject gives 78.2%. Perfect routing would give 86.9%, so both leave plenty on the table.

![Accuracy by share sent to the strong model](charts/routing.png)

**3. The break-even is under two cents.** The strong model cost about 115 times more per maths answer (0.37 cents against 0.003). Even so, if one wrong answer costs the business more than 1.7 cents, using it for everything beats using the cheap model for everything.

**4. Routing has a narrow sweet spot.** With mistakes at 1 cent, send almost everything to the cheap model. At 2 cents, send about 70% to the strong one. At 5 cents, send about 95%.

![Best routing share by cost of a mistake](charts/break-even.png)

## The data problem I found

In one subject, high school mathematics, GPT-4 Turbo scored 3%. These are four-choice questions, so guessing scores about 25%. A result that far below guessing points to a scoring fault, not a weak model. I left those 270 questions out. With them in, GPT-4 Turbo's average drops from 82.1% to 80.6%, and a router would wrongly learn to avoid it for maths.

## What I would build

A routing table that a product manager can read and edit: one row per type of request, with the cost of a mistake, the model used, and a small random sample always sent to both models to check that the table is still right.

## Limits

- Prices are the ones in the [RouteLLM paper](https://arxiv.org/html/2406.18665v4): $10 and $30 per million tokens in and out for GPT-4 Turbo, $0.24 for Mixtral. They are old. Change them at the top of the money section in the code.
- Token counts for the maths problems are estimated at four characters each.
- Exam questions have one right answer. Support and shopping questions often do not.
- Speed, outages and the running cost of a router are not included.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
