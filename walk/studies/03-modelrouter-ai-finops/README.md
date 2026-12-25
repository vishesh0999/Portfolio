# ModelRouter: when is the expensive AI model worth it?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**My call:** start with what a mistake costs you. If a wrong answer costs more than a few cents, use the strong model and look for savings somewhere else. If you do route, start with a simple table of topics.

## Why I looked at this

AI bills have become a management problem. In the FinOps Foundation's [2026 survey](https://data.finops.org/) of 1,192 people, 98% said they now manage AI spending. A popular answer is routing, where easy questions go to a cheap model and hard ones go to an expensive one. I wanted to know when that really saves money.

## What I did

I used the public test files from [RouteLLM](https://github.com/lm-sys/RouteLLM), where GPT-4 Turbo and the much cheaper Mixtral 8x7B answered the same questions. After I removed one broken subject (more on that below), I had 13,772 exam questions and 1,319 maths problems.

I built two simple routers and tested them only on questions they hadn't seen. Then I added the part that most cost comparisons leave out, which is the cost of being wrong.

## What I found

**1. The strong model is better, but you don't always need it.** On the exam questions it got 82% right and the cheap one got 69%. On 64% of the questions both were right.

**2. A simple table did as well as my trained router.** Send half the questions to the strong model at random and you get 75.4% right. A small router that I trained on the question text got 78.2%. A plain table of which subjects gain the most also got 78.2%. A perfect router would reach 86.9%, so both leave a lot on the table.

![Accuracy by share sent to the strong model](charts/routing.png)

**3. The break-even point is under two cents.** The strong model cost about 115 times more for each maths answer (0.37 cents against 0.003). Even so, once a wrong answer costs you more than 1.7 cents, using the strong model for everything beats using the cheap one for everything. The likely range is 1.5 to 2.0 cents.

**4. Routing pays in a narrow band.** If a mistake costs 1 cent, send almost everything to the cheap model. At 2 cents, send about 70% to the strong one. At 5 cents, send about 95%.

**5. Even at its best, the saving is small.** Near the break-even point, the best mix costs about 10% less than using one model for everything. At 2 cents it saves 7%, and at 5 cents about 2%. These totals include the cost of mistakes.

![Best routing share by cost of a mistake](charts/break-even.png)

## The broken data I found

In one subject, high school maths, GPT-4 Turbo scored 3%. These are questions with four choices, so blind guessing gets about 25%. A score that far below guessing tells me the marking went wrong. I left out those 270 questions. If I keep them, GPT-4 Turbo drops from 82.1% to 80.6%, and a router would learn to avoid it for maths.

## What I would build

A routing table that a product manager can read and edit. Each row is a type of request, with the cost of a mistake and the model to use. A small random sample always goes to both models, so we can see if the table is still right.

## What this can't tell you

- The prices are the ones in the [RouteLLM paper](https://arxiv.org/abs/2406.18665): $10 in and $30 out per million tokens for GPT-4 Turbo, and $0.24 for Mixtral. They're old. The break-even point moves with the price, so if the strong model gets ten times cheaper and the quality gap stays the same, it drops from 1.7 cents to about 0.16.
- My table used the exam's own subject labels. A real product has to work out the topic of each request first, and it will sometimes get that wrong.
- My router is a basic one. The routers in the RouteLLM paper are stronger, and I didn't test them here.
- I estimated the token counts for the maths problems at four characters per token.
- Exam questions have one right answer. Support and shopping questions often don't.
- I didn't count speed, outages or the cost of running a router.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
