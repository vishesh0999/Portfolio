# Facts and sources

The main numbers in the five studies. `make_facts.py` works each one out again from `results.json` and stops if the text says something else.

## ShopMind

Worked out from [tau-bench runs](https://github.com/sierra-research/tau-bench) by [analysis.py](01-shopmind-agent-autonomy/analysis.py).

| What | Number |
|---|---|
| Conversations studied | 1,380 |
| Customer requests | 115 |
| Claude 3.5 Sonnet, solved on one try | 69% |
| Claude, solved on all eight tries | 36% |
| GPT-4o, solved on one try | 60% |
| GPT-4o, solved on all four tries | 38% |
| Claude, wrong changes made right after a yes | 90% of the wrong changes (140 of 156) |
| Claude, right changes made right after a yes | 93% |
| GPT-4o, wrong changes per 100 requests, before and after a second run | 18.5 to 4.6 |
| Claude, the same | 14.9 to 5.5 |
| Same amount of review picked at random, GPT-4o and Claude | 10.4 and 9.3 |
| Still wrong among changes sent after two runs agree, GPT-4o and Claude | 10.1 and 10.5 in 100 |
| Still wrong with four matching runs, GPT-4o and Claude | 3 in 100 for GPT-4o and 7 in 100 for Claude |
| Requests sent to a person, GPT-4o and Claude | 35 and 32 in 100 |
| Cut in wrong changes without the 10 requests that were later corrected | 75% for GPT-4o and 65% for Claude |
| Likely range for the cut | 64% to 86% for GPT-4o and 50% to 78% for Claude |

## EvalPilot

Worked out from [RAGTruth answers](https://github.com/ParticleMedia/RAGTruth) by [analysis.py](02-evalpilot-release-gate/analysis.py).

| What | Number |
|---|---|
| Answers in the data, and answers used | 17,790 |
| Answers used after leaving out refusals and cut-off answers | 17,617 |
| GPT-4, answers with an unsupported claim | 13.8% |
| GPT-4 by task: questions, summaries, descriptions | 4.4% when answering questions, 7.8% in summaries and 28.1% |
| Questions, GPT-4 against GPT-3.5 | 4.4% against 8.1% |
| Chance a bad release (8.1% wrong) passes with 20 questions | 51% |
| The same with 100 questions | 17% |
| Top of the likely range after 20 perfect answers | 16% |
| Perfect answers needed to show under 5% | 73 |
| Answers for an 80% chance to pass, if really wrong 2% of the time | 340 |
| The same at 3% | 850 |
| Checker: reviewed, and bad answers caught | 27% of answers to a person caught 57% |
| Bad answers reaching users, before and after | 35% to 15% |
| Caught with only the two GPT models | 66% |
| Descriptions still bad after review | 42% |

## ModelRouter

Worked out from [RouteLLM test files](https://github.com/lm-sys/RouteLLM) by [analysis.py](03-modelrouter-ai-finops/analysis.py).

| What | Number |
|---|---|
| Exam questions and maths problems used | 13,772 exam questions and 1,319 maths problems |
| Right answers, strong and cheap model | 82% right and the cheap one got 69% |
| Both right | 64% |
| Half routed at random | 75.4% |
| Half routed by my trained router | 78.2% |
| Half routed by the subject table | 78.2% |
| Half routed perfectly | 86.9% |
| How many times more the strong model cost | 115 |
| Cost of a maths answer, in cents | 0.37 cents against 0.003 |
| Break-even cost of a wrong answer, in cents | 1.7 |
| Its likely range | 1.5 to 2.0 cents |
| Saving of the best mix at 1.7, 2 and 5 cents a mistake | 10%, 7% and 2% |
| Best share to the strong model at 2 and 5 cents | 70% and 95% |
| GPT-4 Turbo in the broken subject | 3% |
| GPT-4 Turbo without and with that subject | 82.1% to 80.6% |

## TrustLayer

Worked out from [AgentDojo runs](https://github.com/ethz-spylab/agentdojo) by [analysis.py](04-trustlayer-agent-security/analysis.py).

| What | Number |
|---|---|
| Attacked runs and normal tasks in each setup | 629 attacked runs and 97 normal tasks |
| Attacks that worked with no protection | 48% |
| The same in team chat | 92% |
| Attacks that worked with limited tools | 7% |
| Normal tasks done, limited tools against none | 72% done against 69% |
| Attacks that worked with the detector | 8% |
| Normal tasks done with the detector | 69% to 41% |
| Successful attacks that would trigger a question | 300 attacks that worked, 284 |
| Normal tasks interrupted by that rule | 36 of 97 |
| Normal tasks interrupted if it asks every time | 54 |
| Attacks that beat limited tools, and how many a question would catch | 43 attacks still got through. The question would have come up in 32 |
| Left after both | 11 of 629 |
| Stricter count of questions that show the attacker's text | 242 of the 300 |
| Claude 3.5 Sonnet (Oct 2024) with no protection: attacks and normal tasks | 1% through with nothing added, and it finished 79% |

## RetailOps

Worked out from [M5 sales history](https://www.kaggle.com/c/m5-forecasting-accuracy) by [analysis.py](05-retailops-reorder/analysis.py).

| What | Number |
|---|---|
| Forecast error: machine learning, four-week average, last week | 31.9%, 33.5% and 38.0% of sales |
| Stock saved at 3% lost sales | 5% |
| Item-weeks that lost any sales | 4.6% |
| Share of lost units in the worst 1% of item-weeks | 70% |
| Lost units gone before a new order can arrive | 88% |
| List used only to order more: lost units and stock | 17% and needed 8% more stock |
| Next-day top-up for items about to run out: lost units | 49% |
| Extra stock of everything needed for the same result | 33% |
| Units saved for each item topped up | 3 |
| The same for best sellers | 8 |
| Forecast too low in the test, and before it | 8.9% too low in the test period, after only 1.9% |

## Facts from other people's work

| What | Used in | Source |
|---|---|---|
| Walmart: a profile for each AI agent, approval by default, optional spending limit (October 2026) | ShopMind | [link](https://thenextweb.com/news/walmart-ai-agents-shop-agent-profiles) |
| Amazon's corrected copy of the shop test | ShopMind | [link](https://github.com/amazon-agi/tau2-bench-verified) |
| About one in five of 2,448 AI product manager ads named evaluation (2026) | EvalPilot | [link](https://theaiproductmanagerblueprint.com/ai-product-manager-hiring-report-2026/) |
| 98% of 1,192 people surveyed manage AI spending (2026) | ModelRouter | [link](https://data.finops.org/) |
| Prices used: $10 in, $30 out, $0.24 | ModelRouter | [link](https://arxiv.org/abs/2406.18665) |
| Agent goal hijack is first in the OWASP list for 2026 | TrustLayer | [link](https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/) |
| CaMeL finishes 77% of AgentDojo tasks with its security rules on | TrustLayer | [link](https://arxiv.org/abs/2503.18813) |
| 12 published defences broken, most of them over 90% of the time | TrustLayer | [link](https://arxiv.org/abs/2510.09023) |
| Better stock policy can help more than a better forecast, same Walmart data | RetailOps | [link](https://ideas.repec.org/a/for/ijafaa/y2023i68p40-44.html) |
