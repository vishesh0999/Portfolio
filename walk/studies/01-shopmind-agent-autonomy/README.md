# ShopMind: how much should a shopping agent do alone?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**Decision:** let the agent change an order by itself only when a second, silent run proposes exactly the same change. Everything else goes to the customer as a before-and-after receipt, or to a person.

## The problem

Shopping agents are moving from answering to acting. In October 2026 Walmart [announced agent profiles](https://thenextweb.com/news/walmart-ai-agents-shop-agent-profiles) in which a person approves each purchase unless they set a spending limit. That leaves a product question open: when is it safe to stop asking?

A wrong answer can be ignored. A wrong refund, address or exchange has to be found and undone.

## What I did

I analysed 1,380 recorded conversations from [tau-bench](https://github.com/sierra-research/tau-bench), a public test in which an AI agent handles retail service requests against a store database. There are 115 requests. GPT-4o tried each one 4 times and Claude 3.5 Sonnet 8 times, so I could see how often the same agent gives a different result for the same request.

For every run I compared each change the agent made (cancel, return, exchange, new address) with the correct change.

## What I found

**1. One success says little about the next try.** Claude 3.5 Sonnet solved 69% of requests on one try, but only 36% on all eight. GPT-4o fell from 60% to 38% over four.

![Success falls as the same request is repeated](charts/consistency.png)

**2. A "yes" in the chat did not prevent wrong changes.** The agent's rules already required it to list the details and get a yes first. In failed runs, GPT-4o still made 95 wrong changes, and in 80 of them the customer's last message contained a clear yes. For Claude it was 140 of 156. The customer agreed to a sentence, not to the exact item number or address sent to the store.

**3. A second run is a useful warning light.** When two separate runs proposed the same set of changes, wrong changes fell from 18.5 to 4.6 per 100 requests for GPT-4o, and from 14.9 to 5.5 for Claude.

![Wrong changes with and without a second run](charts/policy.png)

**4. The price is review work.** About 35 of every 100 requests (GPT-4o) and 32 (Claude) would go to review, and each request costs a second model run.

## What I would build

1. The agent works out the change but does not send it.
2. A second run does the same work without seeing the first.
3. Same change, and the change can be undone: send it, show a receipt, offer Undo.
4. Different change, or one that cannot be undone: show old value, new value and money moved, taken from the store system and not written by the model.
5. Two rejections in a row: hand over to a person with the full history.

## Limits

- The customers were simulated by another AI. Real people may read more carefully, or less.
- These are 2024 models. The method carries over; the percentages do not.
- Two agreeing runs can both be wrong: 4.6 to 5.5 wrong changes per 100 requests remain.
- A change counts as wrong when it differs from the test's answer key, which can itself contain mistakes. Some "wrong" changes were right but incomplete.
- The receipt is my proposal. This data cannot show that it works, so the PRD tests it before the agent may act alone.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
