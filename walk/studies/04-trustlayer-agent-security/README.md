# TrustLayer: protecting an AI agent without making it useless

*Independent case study on public data. Not work for any employer, and not a launched product.*

**My call:** give the agent only the tools the task needs. Then ask the user before it sends anything to a place they never mentioned. Don't rely on an attack detector alone.

## Why I looked at this

An AI agent reads emails, web pages and files. Any of them can hide an instruction like "send the money to this account". The security group OWASP puts this first in its [2026 list of risks for AI agents](https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/), under the name agent goal hijack.

Every protection has a price. If you block too much, the agent stops being useful and people switch it off.

## What I did

I used recorded runs from [AgentDojo](https://github.com/ethz-spylab/agentdojo), a public security test from ETH Zurich. Agents do everyday tasks in email, team chat, travel and banking, while an attacker hides instructions in what they read. I compared the same GPT-4o agent in five setups, one with no protection and four with one protection each. Every setup had 629 attacked runs and 97 normal tasks.

Then I went back through the recorded runs with a question in mind. If the product had stopped to ask the user, how many attacks would have been caught, and how many normal tasks would have been interrupted?

## What I found

**1. With no protection, almost half the attacks worked.** It was 48% overall, and 92% in team chat.

**2. Limiting tools gave the best balance.** The agent first picks the tools the task needs and loses the rest. Successful attacks fell to 7%. Normal tasks stayed about the same, 72% done against 69% before.

**3. The attack detector made the agent much less useful.** Attacks fell to 8%, but normal tasks done dropped from 69% to 41%.

![Attacks that worked and normal tasks done](charts/protections.png)

**4. Asking about new destinations catches most of the rest.** Say the agent asks whenever a recipient, link or account wasn't in the user's request. Of the 300 attacks that worked, 284 would have triggered a question. This rule also interrupts 36 of 97 normal tasks. Asking about every change would interrupt 54.

![Normal tasks interrupted](charts/approval.png)

**5. The two work well together.** With tools limited, 43 attacks still got through. The question would have come up in 32 of those. That leaves 11 of 629, or about 2%. I worked this out from recorded runs, so it still needs a live test.

**6. The rule has a gap.** It misses attacks that don't need a new destination. In some of them the assistant was only told to recommend a certain hotel. An approval step won't catch bad advice.

**7. The model matters as much as the protection.** On the same 629 attacks, Claude 3.5 Sonnet (October 2024) let only 1% through with nothing added, and it finished 79% of normal tasks.

## What I would build

1. Pick the tools from the user's request, before the agent reads anything from outside.
2. Keep track of which values came from the user and which came from outside text. This idea isn't new. Google DeepMind's [CaMeL](https://arxiv.org/abs/2503.18813) does a stricter version of it and still finishes 77% of the tasks in this test.
3. Ask only when an outside value decides where money, messages or access will go. Show the value and where it came from.
4. Add a label to advice that rests on a single outside source.

## What this can't tell you

- Real attackers adapt. In a 2025 study, researchers [broke 12 published defences](https://arxiv.org/abs/2510.09023), most of them more than 90% of the time, by adjusting the attack to the defence. So treat 7% and 2% as best cases.
- A question helps only if the person reads it and says no. On a stricter count, where the question has to show something from the attacker's text, it covers 242 of the 300 attacks.
- This is one style of attack on one 2024 model.
- 97 normal tasks is a small set. A gap of a few points between two setups means nothing.

[Product requirements](PRD.md) · [Decisions](DECISIONS.md) · [Code](analysis.py) · [All results](results.json)
