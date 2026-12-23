# EvalPilot: is this AI assistant ready to release?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**Decision:** release question answering first, hold the feature that writes descriptions from data, and pass a release only when the worst likely error rate is under the limit.

## The problem

Teams often approve an AI assistant after trying a few dozen questions. That leaves two gaps: a small test can pass by luck, and one average score can hide a feature that is not ready.

Employers now ask product managers for this skill. In [one study of 2,448 AI product manager ads](https://theaiproductmanagerblueprint.com/ai-product-manager-hiring-report-2026/) from September 2026, about one in five named evaluation.

## What I did

I used [RAGTruth](https://github.com/ParticleMedia/RAGTruth): 17,790 answers from six AI models, each checked by people who marked every claim the source text did not support. After removing refusals and cut-off answers I had 17,617.

I measured error rates by task, simulated thousands of release tests of different sizes, and trained a low-cost checker that flags risky answers without calling another AI model.

## What I found

**1. The average hides the problem.** GPT-4 made an unsupported claim in 13.8% of answers overall. By task it was 4.4% for questions, 7.8% for summaries and 28.1% for descriptions written from business data.

![Error rate by task and model](charts/by-task.png)

**2. The bigger model was not better everywhere.** GPT-4 beat GPT-3.5 on questions (4.4% against 8.1%). On the other two tasks the ranges overlap, so this data shows no clear winner.

**3. Small tests pass bad releases.** An assistant wrong 8.1% of the time should fail a 5% limit. With 20 test questions it passed 51% of the time. When I required the top of the 95% range to be under the limit, it almost never passed.

![Chance that a bad release passes](charts/gate.png)

**4. A strict gate needs a real margin.** A model that is truly wrong 2% of the time needs about 203 checked answers to prove it is under 5%. At 3% it needs about 457. GPT-4 at 4.4% is so close to the limit that even 400 answers prove it only 7% of the time.

**5. A low-cost checker helps, but not everywhere.** Sending the riskiest 27% of answers to a person caught 57% of the bad ones. Unsupported answers reaching users fell from 35% to 15% across all six models. For descriptions from data, 42% would still be bad, so review cannot rescue that feature.

## What I would build

A release page with one row per task: answers checked, errors found, likely range, and one of three results: **Release**, **Hold**, or **Not enough tests**. It never shows a single blended score.

## Limits

- The models are from 2023. Use the method, not the rates.
- I count any unsupported claim, including small ones. Many products would weigh serious errors more.
- The checker learned from the same six models. A new model needs fresh labels.
- The source pages are news, reviews and web passages, not company documents.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
