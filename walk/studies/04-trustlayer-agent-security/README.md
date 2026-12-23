# TrustLayer: protecting an AI agent without making it useless

*Independent case study on public data. Not work for any employer, and not a launched product.*

**Decision:** give the agent only the tools a task needs, and ask the user when it is about to send something to a place they never mentioned. Do not rely on an attack detector alone.

## The problem

An AI agent reads emails, web pages and files. Any of them can contain hidden instructions such as "send the money to this account". The security group OWASP lists this first in its [2026 risks for AI agents](https://genai.owasp.org/top-10-for-agentic-applications-2026/), as agent goal hijack.

Every protection has a price. Block too much and the agent stops being useful, so users switch it off.

## What I did

I analysed recorded runs from [AgentDojo](https://github.com/ethz-spylab/agentdojo), a public security test from ETH Zurich. Agents do ordinary tasks in email, team chat, travel and banking while attackers hide instructions in what they read. I compared five setups of the same GPT-4o agent on 629 attacked runs and 97 normal tasks each.

I then replayed the unprotected runs and asked: if the product had stopped to ask the user, how many attacks would have shown a question, and how many normal tasks would have been interrupted?

## What I found

**1. Without protection, nearly half the attacks worked:** 48%. In team chat it was 92%.

**2. Limiting tools gave the best balance.** The agent first chooses which tools the task needs and loses the rest. Attacks fell to 7%, and normal tasks done stayed level (72% against 69%).

**3. The attack detector stopped attacks by breaking the product.** Attacks fell to 8%, but normal tasks done fell to 41%.

![Attacks that worked and normal tasks done](charts/protections.png)

**4. Asking about new destinations covers most of the rest.** Of 300 successful attacks, 284 would have triggered a question if the agent asked whenever a recipient, link or account was missing from the user's request. On normal tasks this rule interrupted 36 of 97, against 54 if it asked about every change.

![Normal tasks interrupted](charts/approval.png)

**5. The rule has a hole.** It misses attacks that need no new destination. Some attacks only made the assistant recommend a certain hotel. No approval step catches bad advice.

## What I would build

1. Choose tools from the user's request, before reading any outside text.
2. Remember which values came from the user and which came from outside text.
3. Ask only when an outside value decides where money, messages or access go. Show the value and where it came from.
4. Label advice that rests on one outside source.

## Limits

- A question helps only if the person reads it and says no. By a stricter count, in which the question visibly shows something from the attacker's text, it covers 242 of 300 attacks.
- This is one style of attack on one 2024 model. Real attackers adapt to the defence.
- 97 normal tasks is a small set: a gap of a few points between setups means nothing.
- The two protections were tested separately. I expect them to add up but have not shown it.
- Newer models resist this attack better. In the same project's files, Claude 3.7 Sonnet let 5% through on a larger set.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
