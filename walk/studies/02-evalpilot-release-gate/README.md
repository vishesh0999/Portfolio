# EvalPilot: is this AI assistant ready to release?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**My call:** test question answering first, because it's the closest to ready. Hold the feature that writes descriptions from data. And pass a release only when the worst likely error rate is under the limit.

## Why I looked at this

A lot of teams approve an AI assistant after trying a few dozen questions. Two things can go wrong. A small test can pass by luck, and one average score can hide a feature that isn't ready.

It's also a skill that employers ask for. In [one 2026 count of 2,448 AI product manager ads](https://theaiproductmanagerblueprint.com/ai-product-manager-hiring-report-2026/), about one in five named evaluation.

## What I did

I used [RAGTruth](https://github.com/ParticleMedia/RAGTruth), a public set of 17,790 answers from six AI models. People read every answer and marked each claim that the source text didn't support. I left out 173 answers that were refusals or cut off, which gave me 17,617.

I measured the error rate for each type of task. I worked out the odds of passing a release test at different test sizes. And I trained a small checker that flags risky answers without calling another AI model.

## What I found

**1. The average hides the problem.** GPT-4 made an unsupported claim in 13.8% of its answers. Split by task, that was 4.4% when answering questions, 7.8% in summaries and 28.1% when describing a business from its data.

![Error rate by task and model](charts/by-task.png)

**2. The bigger model wasn't always better.** GPT-4 beat GPT-3.5 at answering questions, 4.4% against 8.1%. On summaries and descriptions I compared the two on the same source texts and couldn't find a clear winner.

**3. Small tests let bad releases through.** Take an assistant that is wrong 8.1% of the time, with a limit of 5%. It should fail. With 20 test questions it passes 51% of the time. With 100 questions it still passes 17% of the time.

![Chance that a bad release passes](charts/gate.png)

**4. A strict rule fixes that, but you have to test more.** My rule looks at the top of the likely range, not at the score. Twenty perfect answers aren't enough, because the real error rate could still be as high as 16%. You need at least 73 answers with no mistakes to show it's under 5%. If the assistant is really wrong 2% of the time, plan for about 340 answers to have a good chance (80%) of passing. At 3%, plan for about 850.

**5. A cheap checker helps, but not everywhere.** Across all six models, sending the riskiest 27% of answers to a person caught 57% of the bad ones. The share of bad answers reaching users fell from 35% to 15%. With only the two GPT models, where bad answers are rarer, it caught 66%. For descriptions written from data, 42% would still be bad after review. Checking can't rescue that feature.

## What I would build

A release page with one row for each task. Each row shows how many answers were checked, how many were wrong, the likely range, and one of three results: **Release**, **Hold** or **Not enough tests**. There is no single overall score.

## What this can't tell you

- The models are from 2023. Use the method and measure your own rates.
- I counted every unsupported claim, even small ones. Many products would care more about the serious ones.
- The checker learned from these same six models. A new model needs new labels.
- The source texts are news, reviews and web pages, so company documents may behave differently.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
