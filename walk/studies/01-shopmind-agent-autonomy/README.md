# ShopMind: how much should a shopping agent do alone?

*Independent case study on public data. Not work for any employer, and not a launched product.*

**My call:** let the agent prepare changes to an order, but don't let it send them alone yet. When it does start acting alone, a second run that reaches the same answer is the least I would ask for.

## Why I looked at this

Shopping agents are starting to act for people. In October 2026 Walmart said that [each AI agent will get its own profile](https://thenextweb.com/news/walmart-ai-agents-shop-agent-profiles) in a customer's account. The customer approves every purchase, or sets a spending limit and lets the agent buy within it.

I wanted to know when it is safe to stop asking. If an agent gives you a wrong answer, you can ignore it. If it sends your parcel to the wrong address, someone has to find the mistake and fix it.

## What I did

I used 1,380 recorded conversations from [tau-bench](https://github.com/sierra-research/tau-bench), a public test where an AI agent handles customer service for an online shop. It has 115 customer requests. GPT-4o tried each one 4 times and Claude 3.5 Sonnet tried each one 8 times, so I could see how often the same agent handles the same request differently.

Then I compared every change the agent made (cancel, return, exchange, new address) with the correct one.

## What I found

**1. Getting it right once doesn't mean much.** Claude solved 69% of requests on a single try. It solved only 36% of them on all eight tries. GPT-4o went from 60% on one try to 38% on all four.

![Success falls as the same request is repeated](charts/consistency.png)

**2. The customer's "yes" didn't help.** The agent had to list the details and get a yes before changing anything. With Claude, a clear yes came just before 90% of the wrong changes (140 of 156). It also came before 93% of the right ones. So the yes tells you almost nothing. People agree to what the agent says in the chat, and they can't see the item number or address that actually gets sent.

**3. A second run did help.** I looked at what happens if the agent acts only when a separate second run proposes exactly the same change. Wrong changes fell from 18.5 to 4.6 per 100 requests for GPT-4o, and from 14.9 to 5.5 for Claude. Some of that drop comes from simply doing less. If I send the same number of requests to a person but pick them at random, wrong changes fall only to 10.4 and 9.3.

![Wrong changes with and without a second run](charts/policy.png)

**4. It still isn't good enough.** Look only at the changes the agent would send alone after two runs agree. About 1 in 10 is still wrong, for both models. With four matching runs it was 3 in 100 for GPT-4o and 7 in 100 for Claude, and by then a person is checking most of the changes anyway.

**5. It costs review time.** With two runs, about 35 of every 100 requests go to a person with GPT-4o, and 32 with Claude. Every request also needs a second model call.

## What I would build

1. The agent works out the change and saves it as a draft.
2. A second run does the same job without seeing the first draft.
3. The customer sees a receipt with the old value, the new value and the money moved. The numbers come from the shop's system, so the model can't misreport them.
4. If the two drafts differ, the customer sees both options, or a person takes over.
5. Once the error rate is low enough, matching drafts that can be undone go through alone, with a receipt and an Undo button.

## What this can't tell you

- The customers were played by another AI. Real people may read more carefully, or less.
- These are 2024 models. I would expect newer ones to do better, so use the method and measure your own numbers.
- The test has mistakes of its own. Amazon later published [a corrected copy](https://github.com/amazon-agi/tau2-bench-verified) of a newer version, and for 10 of these 115 requests its correct answer is different. I ran everything again without those 10. The second run still cut wrong changes by 75% for GPT-4o and 65% for Claude.
- With only 115 requests the exact size of the drop is uncertain. The likely range is 64% to 86% for GPT-4o and 50% to 78% for Claude.
- The receipt is my idea. Nothing in this data shows that it works, so the plan tests it first.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
