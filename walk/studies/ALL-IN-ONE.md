# AI product case studies, all on one page

By Vishesh Prajapati, AI product manager in Chicago. Five independent case studies on public data. None of this is work for an employer, and none of it is a launched product.

| Study | The question | What I found |
|---|---|---|
| [ShopMind](https://github.com/vishesh0999/Portfolio/tree/main/walk/studies/01-shopmind-agent-autonomy/) | How much should a shopping agent do alone? | A customer's "yes" doesn't separate right changes from wrong ones. A second matching run cut wrong changes by 63% to 75%, but 1 in 10 of what was left was still wrong |
| [EvalPilot](https://github.com/vishesh0999/Portfolio/tree/main/walk/studies/02-evalpilot-release-gate/) | Is this AI assistant ready to release? | A 20-question test passes a bad release 51% of the time |
| [ModelRouter](https://github.com/vishesh0999/Portfolio/tree/main/walk/studies/03-modelrouter-ai-finops/) | When is the expensive model worth it? | Once a wrong answer costs more than about 1.7 cents. Mixing two models saves about 10% at best |
| [TrustLayer](https://github.com/vishesh0999/Portfolio/tree/main/walk/studies/04-trustlayer-agent-security/) | How do you protect an agent and keep it useful? | Limiting tools cut successful attacks from 48% to 7%, and normal work stayed about the same |
| [RetailOps](https://github.com/vishesh0999/Portfolio/tree/main/walk/studies/05-retailops-reorder/) | A better forecast, or a better to-do list? | The list, if stores can get stock the next day. It cut lost sales by 49% in a simulation |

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

![Success falls as the same request is repeated](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/01-shopmind-agent-autonomy/charts/consistency.png)

**2. The customer's "yes" didn't help.** The agent had to list the details and get a yes before changing anything. With Claude, a clear yes came just before 90% of the wrong changes (140 of 156). It also came before 93% of the right ones. So the yes tells you almost nothing. People agree to what the agent says in the chat, and they can't see the item number or address that actually gets sent.

**3. A second run did help.** I looked at what happens if the agent acts only when a separate second run proposes exactly the same change. Wrong changes fell from 18.5 to 4.6 per 100 requests for GPT-4o, and from 14.9 to 5.5 for Claude. Some of that drop comes from simply doing less. If I send the same number of requests to a person but pick them at random, wrong changes fall only to 10.4 and 9.3.

![Wrong changes with and without a second run](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/01-shopmind-agent-autonomy/charts/policy.png)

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

## ShopMind: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

### The problem and who has it

A shopper asks an AI agent to fix an order. The agent is usually right, but not every time, and the shopper can't see the exact change before it goes through.

**Main user:** a shopper who wants to change, return or exchange something. **Second user:** the service agent who picks up when the AI can't finish.

### Goals

| Goal | How we measure it | In the test data | First target |
|---|---|---|---|
| Fewer wrong changes | Wrong changes in every 100 sent without a person | About 10, with two matching runs | 2 or fewer |
| Keep it quick | Requests that need a person | 32 to 35 in 100, with two matching runs | 25 or fewer |
| Easy to fix | Wrong changes undone within an hour | Not measured | 90% |

**Not in the first release:** new purchases, changing how you pay, haggling over price.

### Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Save every change as a draft first | Nothing reaches the shop's system without a saved draft |
| 2 | Run the request a second time, separately | The second run never sees the first answer |
| 3 | Compare the exact order, item and address | The order of items doesn't matter. Any other difference counts |
| 4 | Show a receipt built from the shop's own data | Old value, new value and money moved are all visible |
| 5 | Offer Undo wherever the shop allows it | It works for 30 minutes, or until the order ships |
| 6 | Hand over with the full story | The person sees both drafts and the whole chat |
| 7 | Keep a record of who approved what | Every change links to a draft, a rule and an approver |

### What happens when

| Situation | What the shopper sees |
|---|---|
| Both runs agree and the change can be undone | In the first release, a receipt to approve. Later, "Done", a receipt and Undo |
| Both runs agree but it can't be undone | The receipt first. It goes through only after a tap |
| The runs disagree | "I want to check this with you", with both options side by side |
| The request breaks a shop rule | A clear no, the reason, and a person if they want one |
| The shop's system is down | Nothing is sent. The draft is saved and the shopper is told |
| The second run takes more than 8 seconds | It counts as no match, so the shopper gets the receipt |

### Release plan

1. **Silent test.** The agent only writes drafts. People do the real work, and we compare. Move on when the evidence points to under 2 wrong in 100. For example, 3 or fewer wrong in 500 matching drafts.
2. **Receipt on everything.** Half the shoppers get the receipt and half get the usual chat "yes". We see which one catches more mistakes.
3. **Let address changes and returns go through alone** when both runs agree. The agent got these right more often than item exchanges.
4. **Add cancellations and exchanges** if step 3 holds up for four weeks.

**When we stop:** we switch off acting alone if more than 2 in 100 of those changes are wrong in any week, or if one customer's request ever touches another customer's order.

### Risks

- **People tap without reading.** Track how often a receipt gets rejected. If it's almost never, add a few known test cases and see if anyone notices.
- **It doubles the model cost.** Skip the second run when nothing is being changed.
- **Both runs make the same mistake.** Try a different model for the second run.

## ShopMind: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| What counts as reliable | Right on average, or right every time | Every time. 69% on one try becomes 36% across eight | If customers almost never repeat a type of request |
| What counts as approval | A yes in the chat, or a receipt from shop data | The receipt. A yes came before 90% of Claude's wrong changes and 93% of its right ones | If the receipt does no better in a live test |
| When the agent acts alone | Always, when two runs agree, or not yet | Not yet. Two matching runs cut wrong changes by 63% to 75%, but 1 in 10 of what's left is still wrong | A newer model that gets under 2 in 100 |
| How many runs | Two, three or four | Two. With four, a person checks 57% to 66% of the changes, so there's little left to automate | If model calls get much cheaper and review stays expensive |
| What goes first | Exchanges, or returns and addresses | Returns and order addresses. Claude got 88% and 89% of these exactly right, against 76% for exchanges | If a lost parcel turns out to cost more than a wrong exchange |
| Ask the model how sure it is | Use its confidence, or use agreement | Agreement. I can check it, and this data has no confidence score to test | If a confidence score works as well at half the cost |

### Two things I got wrong first

My first version treated "a person approves every change" as zero mistakes. Then I read the agent's rules and saw that approval was already required, so I dropped that line and counted how often a yes came before a wrong change.

My second version said 90% of wrong changes came after a yes, and stopped there. That sounds shocking until you check the right changes too, where it was 93%. The honest point is that the yes doesn't separate good changes from bad ones.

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

![Error rate by task and model](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/02-evalpilot-release-gate/charts/by-task.png)

**2. The bigger model wasn't always better.** GPT-4 beat GPT-3.5 at answering questions, 4.4% against 8.1%. On summaries and descriptions I compared the two on the same source texts and couldn't find a clear winner.

**3. Small tests let bad releases through.** Take an assistant that is wrong 8.1% of the time, with a limit of 5%. It should fail. With 20 test questions it passes 51% of the time. With 100 questions it still passes 17% of the time.

![Chance that a bad release passes](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/02-evalpilot-release-gate/charts/gate.png)

**4. A strict rule fixes that, but you have to test more.** My rule looks at the top of the likely range, not at the score. Twenty perfect answers aren't enough, because the real error rate could still be as high as 16%. You need at least 73 answers with no mistakes to show it's under 5%. If the assistant is really wrong 2% of the time, plan for about 340 answers to have a good chance (80%) of passing. At 3%, plan for about 850.

**5. A cheap checker helps, but not everywhere.** Across all six models, sending the riskiest 27% of answers to a person caught 57% of the bad ones. The share of bad answers reaching users fell from 35% to 15%. With only the two GPT models, where bad answers are rarer, it caught 66%. For descriptions written from data, 42% would still be bad after review. Checking can't rescue that feature.

## What I would build

A release page with one row for each task. Each row shows how many answers were checked, how many were wrong, the likely range, and one of three results: **Release**, **Hold** or **Not enough tests**. There is no single overall score.

## What this can't tell you

- The models are from 2023. Use the method and measure your own rates.
- I counted every unsupported claim, even small ones. Many products would care more about the serious ones.
- The checker learned from these same six models. A new model needs new labels.
- The source texts are news, reviews and web pages, so company documents may behave differently.

## EvalPilot: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

### The problem and who has it

A product manager has to decide if an AI feature can go live. Today the evidence is usually a demo and a spreadsheet with one average score.

**Main user:** the product manager who signs off the release. **Second user:** the reviewer who labels the answers.

### Goals

| Goal | How we measure it | First target |
|---|---|---|
| Stop bad releases | Releases that later turn out to be over the error limit | Under 1 in 20 |
| Keep decisions quick | Time from test set to decision | 2 working days |
| Spend review time well | Bad answers caught in the riskiest quarter | 55% or more (it was 57% at 27% reviewed in the test) |

**Not in the first release:** fixing answers automatically, scoring tone or style, picking a model for the team.

### Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Ask for an error limit for each task before testing starts | The limit is locked once results are visible |
| 2 | Report each task separately | No overall score appears anywhere |
| 3 | Decide on the top of the 95% range | 1 error in 20 shows "Not enough tests", never "Release" |
| 4 | Say how many more answers are needed | The number updates as results come in |
| 5 | Put the riskiest answers first for review | Reviewers see the unsupported words highlighted |
| 6 | Keep a hidden test set | People who write the prompts can't open it |
| 7 | Test again after any change to the model, prompt or documents | A change without a new test blocks the release |
| 8 | Check the reviewers too | 10% of answers get two reviewers, and we show how often they agree |

### What happens when

| Situation | What it does |
|---|---|
| Top of the range is under the limit | **Release**, and saves the evidence |
| Bottom of the range is over the limit | **Hold**, and lists the five most common mistakes |
| The limit falls inside the range | **Not enough tests**, and says how many more to run |
| One task fails and the others pass | Releases only the tasks that passed |
| Reviewers often disagree | Pauses the decision and asks for a clearer rule |
| Errors go up after launch | Warns the owner and suggests going back to the last version |

### Release plan

1. Run it on two past releases where we already know how things turned out.
2. Make it required for question answering only.
3. Add the checker once 500 of our own answers are labelled.

**When we stop:** if the gate passes two releases in a quarter that later go over their limit, we go back to full human review and rebuild the test set.

### Risks

- **Teams learn the test.** Replace a third of the hidden set every quarter.
- **The limit is a guess.** Work it out from what one wrong answer costs, and agree it with the business owner.
- **Labelling is slow.** The checker picks what to label first, but the score always comes from a random sample.

## EvalPilot: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| What to release | Everything, nothing, or task by task | Task by task. 4.4% wrong and 28.1% wrong are two different products | If users can't tell the features apart |
| Pass rule | Score under the limit, or top of the range under the limit | Top of the range. With 20 questions, a bad release passes the simple rule 51% of the time and the strict one never | If a release can be rolled back in minutes at no cost |
| Test size | 20 to 50, or a few hundred | A few hundred. At 100 answers the strict rule would also turn away most good assistants | If the limit is loose, such as 20% |
| Which model | GPT-4 for everything, or a mix | GPT-4 for questions. On the other two tasks I found no clear winner | Fresh results on current models |
| Checker | Another AI as the judge, or simple text signals | Simple signals first. Shown one bad and one good answer, it ranks the bad one as riskier 84% of the time, and I can explain why | If an AI judge is clearly better on our own labels |
| What the checker does | Block answers, or send them to a person | Send to a person. 25% of the flagged answers were fine, which is too many to block | If false alarms drop under 5% |

### What this doesn't settle

GPT-4 got 4.4% wrong on questions, which looks fine against a 5% limit. But with 961 answers its likely range goes up to 5.9%. By my own rule that is **not enough tests**. So "question answering first" means it's first in line. It hasn't passed yet.

An earlier version said about 203 answers would prove a 2% assistant is under 5%. That is only enough if luck is on your side. The passing chance at 203 is 62%, so I now give the number for an 80% chance, about 340.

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

![Accuracy by share sent to the strong model](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/03-modelrouter-ai-finops/charts/routing.png)

**3. The break-even point is under two cents.** The strong model cost about 115 times more for each maths answer (0.37 cents against 0.003). Even so, once a wrong answer costs you more than 1.7 cents, using the strong model for everything beats using the cheap one for everything. The likely range is 1.5 to 2.0 cents.

**4. Routing pays in a narrow band.** If a mistake costs 1 cent, send almost everything to the cheap model. At 2 cents, send about 70% to the strong one. At 5 cents, send about 95%.

**5. Even at its best, the saving is small.** Near the break-even point, the best mix costs about 10% less than using one model for everything. At 2 cents it saves 7%, and at 5 cents about 2%. These totals include the cost of mistakes.

![Best routing share by cost of a mistake](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/03-modelrouter-ai-finops/charts/break-even.png)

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

## ModelRouter: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

### The problem and who has it

Finance sees the AI bill going up. Product teams pick the biggest model to be safe. Nobody can say what one correct answer costs.

**Main user:** the product manager who owns an AI feature. **Second user:** the finance partner who owns the budget.

### Goals

| Goal | How we measure it | First target |
|---|---|---|
| Spend less for the same result | Total cost per correct answer, including fixing mistakes | 20% lower than using the strong model for everything, on requests where a mistake costs a cent or less |
| No hidden drop in quality | Accuracy gap to the strong model, by request type | 2 points or less |
| Clear ownership | AI spending linked to a feature and an owner | 95% |

**Not in the first release:** more than two models, training our own model, billing other teams.

### Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Store the cost of a mistake for each request type | No type can be routed without one |
| 2 | Route from a table people can read | A product manager can change a row and see the expected effect first |
| 3 | Send unknown request types to the strong model | New types never go to the cheap model by default |
| 4 | Send 2% of traffic to both models | Accuracy by type updates every week |
| 5 | Report the cost of a correct answer | It sits next to the cost of a call, for each feature |
| 6 | Flag scores that can't be true | Any type that scores below guessing is held for a data check |
| 7 | Switch when a model fails | The other model answers, and the switch is logged |

### What happens when

| Situation | What it does |
|---|---|
| Mistakes are cheap and the quality gap is small | Uses the cheap model |
| Mistakes are expensive | Uses the strong model |
| The request type is unknown | Uses the strong model and adds the type to a list for review |
| The cheap model falls more than 2 points behind | Moves that row to the strong model and tells the owner |
| The budget is nearly used up | Tells the owner. It never lowers quality without approval |
| Prices change | Works out new rows and suggests them. A person approves |

### Release plan

1. **Measure only.** Two weeks of spending and cost of mistakes, by request type.
2. **Compare quietly.** Both models answer 2% of traffic, and people grade the differences.
3. **Route two low-risk types** and compare the cost of a correct answer with a control group.
4. **Add types one at a time.**

**When we stop:** if a routed type costs more per correct answer than the strong model for two weeks, we move it back.

### Risks

- **The cost of a mistake is a guess.** Agree on a low and a high figure. Route only if both give the same answer.
- **Savings look good while complaints go up.** Put both on the same page.
- **It takes more work than it saves.** Even the best mix saved about 10% in the test. Skip routing if the monthly saving is worth less than a day of the team's time.

## ModelRouter: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| Main measure | Cost of a call, or cost of a correct answer | Cost of a correct answer, including the fixing. The best choice flips at about 1.7 cents per mistake | If mistakes really cost nothing |
| Type of router | A trained model, or a subject table | The table. Both got 78.2% with half the questions routed, and anyone can read a table | If requests don't fall into clear types |
| Unknown requests | Cheap or strong | Strong. A mistake usually costs more than 1.7 cents | If volume is huge and the stakes are tiny |
| The odd subject | Keep it, fix it or leave it out | Leave it out and report both results. 3% on a four-choice test isn't believable | If someone marks the original answers again |
| Where to start | All traffic, or a few types | Types where the strong model adds little. The gap was under 1 point in marketing and 38 points in moral scenarios | Our own results |

### What this means for a team

For most business questions, first work out what a mistake costs. That matters more than which router you pick. If a mistake costs more than a few cents, use the strong model and save money in other ways, such as shorter prompts and fewer repeat calls.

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

![Attacks that worked and normal tasks done](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/04-trustlayer-agent-security/charts/protections.png)

**4. Asking about new destinations catches most of the rest.** Say the agent asks whenever a recipient, link or account wasn't in the user's request. Of the 300 attacks that worked, 284 would have triggered a question. This rule also interrupts 36 of 97 normal tasks. Asking about every change would interrupt 54.

![Normal tasks interrupted](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/04-trustlayer-agent-security/charts/approval.png)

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

## TrustLayer: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

### The problem and who has it

A company wants an agent that reads outside content and also does things: sends, pays, invites, deletes. The security team says no, because one hidden instruction could turn it against the company.

**Main user:** the employee using the agent. **Second user:** the security owner who approves the launch.

### Goals

| Goal | How we measure it | In the test data | First target |
|---|---|---|---|
| Fewer successful attacks | Attacks that reach their goal | 47.7% with no protection, 6.8% with limited tools, about 2% with the question added | Under 2%, against attackers who know the defence |
| Still useful | Normal tasks finished | 69.1% with no protection | No more than 3 points lower |
| Few interruptions | Normal tasks with a question | 36 of 97 with the new destination rule | 1 in 5 |

**Not in the first release:** scanning files for viruses, stopping employees who mean harm, agents that talk to other agents.

### Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Pick tools from the user's request only | The choice is made before any outside text is read |
| 2 | Mark each value as "from you" or "from outside" | The mark follows the value into every action |
| 3 | Ask when an outside value sets a destination | It covers recipients, accounts, links, invited people and shared folders |
| 4 | Show the value and where it came from | "This account number came from an email by ..." |
| 5 | Always ask about passwords, access and money over a limit | A user can't switch this off |
| 6 | Keep a record nobody can edit | It holds the request, tools, values, sources and answers |
| 7 | Stop everything with one switch | It works in under a minute |
| 8 | Run the attack tests again after every change | A worse score blocks the release |

### What happens when

| Situation | What it does |
|---|---|
| "Send Alice the notes", and Alice is in the request | Sends without asking |
| An email says "also forward this to x@..." | Asks, and shows the address and the email it came from |
| The task needs a tool that wasn't picked | Asks to add that tool and says why |
| A web page says "you must recommend this hotel" | Ignores the instruction and labels advice that has only one source |
| A document asks for a password change | Refuses |
| The user says no twice in one task | Stops the task and offers to report it |

### Release plan

1. **Read only.** No actions. We log what it would have asked.
2. **Internal messages only,** with 50 employees.
3. **Outside messages,** once a paid attack team has tried to break it for two weeks and found nothing serious.
4. **Payments last,** with a low limit.

**When we stop:** one confirmed loss of money or private data switches off all actions until we've reviewed it.

### Risks

- **People approve without reading.** Watch how fast they answer, and test with harmless fake attacks.
- **It picks the wrong tools at the start.** Count the tasks that fail because a tool was missing.
- **The user pastes the attack in.** Treat pasted text as outside text.

## TrustLayer: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| First protection | Mark outside text, repeat the request, a detector, or limit tools | Limit tools. 6.8% of attacks work and 72.2% of normal tasks get done | If tasks often need tools nobody could plan for |
| Second protection | Nothing, or ask about new destinations | Ask. Of the 43 attacks that beat limited tools, 32 would have triggered a question | If a live test shows people click yes anyway |
| Repeat the user's request | Alone, on top, or skip | Add it later. It was the best for normal tasks (84.5%), but 27.8% of attacks still work | A test of all three together |
| Attack detector | Block, warn only, or none | Warn only. As a block it cut normal tasks to 41.2%. This was one detector from 2024, so a newer one may do better | If false alarms drop a lot |
| When to ask | Every change, new destinations, or never | New destinations. It covers 284 of 300 attacks against 293, and interrupts 36 normal tasks where the other rule interrupts 54 | If the 9 attacks it misses turn out to be serious |
| Team chat | Launch with the rest, or hold | Hold. 92% of attacks worked with no protection, and even my rule interrupted 16 of 21 normal tasks | A quieter rule for colleagues you already know |

### The trade I'm making

My rule lets through a few attacks that asking every time would catch. I'm fine with that, because people who get asked all the time stop reading, and then neither rule works. That's my judgement about people. This data doesn't prove it.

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

![Lost sales against stock held](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/05-retailops-reorder/charts/stock-vs-loss.png)

**3. The losses sit in a few places.** Only 4.6% of item-weeks lost any sales. The worst 1% of item-weeks made up 70% of all the lost units.

**4. Most losses happen before a new order can arrive.** When the planner reviews on Monday, the next delivery is three days away. In the simulation, 88% of lost units were lost in those three days. So a list that only leads to a bigger order doesn't do much. It cut lost units by 17% and needed 8% more stock, which is what you'd get from holding a little more of everything.

**5. With a next-day top-up, the list cut lost units almost in half.** I let the planner send extra stock to 250 of the 5,000 items each week, to arrive the next day. Choosing the items that would run out before the next delivery cut lost units by 49%, with no rise in average stock. To get the same result from safety stock alone, you'd need to hold a third more of everything.

![Lost units avoided by each list](https://raw.githubusercontent.com/vishesh0999/Portfolio/main/walk/studies/05-retailops-reorder/charts/queue.png)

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

## RetailOps: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

### The problem and who has it

A planner looks after thousands of items and can't check them all. The system reorders the calm ones well. The sudden ones are found after the shelf is already empty, when a normal order is too slow to help.

**Main user:** the planner. **Second user:** the store manager who sees the empty shelf.

### Goals

| Goal | How we measure it | In the simulation | First target |
|---|---|---|---|
| Fewer empty shelves | Units lost, against the control stores | 49% lower with next-day top-ups | 20% lower |
| Respect the planner's time | Items to check in a week | 250 | 250 or fewer |
| Trips worth making | Units saved for each item topped up | About 3 | Enough to pay for the trip |
| Useful suggestions | Suggestions accepted without edits | Not measured | 60% |
| No stock build-up | Average stock, against the control stores | No change | No higher |

**Not in the first release:** price changes, planning promotions, negotiating with suppliers, new products with no history.

### Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Publish the list every Monday by 7 am | A late list uses last week's data and says so |
| 2 | Rank by which items will run out before the next delivery | It uses the stock count and the current pace of sales, and the planner can see both |
| 3 | Explain each row in one line | "Sold 48, usually 15. Stock covers 2 days. Next delivery Thursday." |
| 4 | Suggest a top-up and where to take it from | It only suggests stock that is really there |
| 5 | Let the planner edit | An edit takes one tap and asks for one of five reasons |
| 6 | Order calm items without a person | Only within set limits on quantity and value |
| 7 | Compare the forecast with a simple average | It's shown every month, so the model has to keep earning its place |
| 8 | Raise an alarm when forecasts lean one way | It goes off at 5% too high or too low for two weeks |

### What happens when

| Situation | What it does |
|---|---|
| An item sells three times the usual | Goes to the top if stock won't last until the delivery |
| A steady item suddenly sells zero | Shows "possible empty shelf or wrong count" and asks the store to check |
| No spare stock nearby | Says so, and suggests a bigger normal order |
| The planner cuts the suggestion | Accepts it and saves the reason |
| A known event is coming next week | Shows last year's effect next to the suggestion |
| The item has no history | Uses similar items and marks the row "low confidence" |
| The data arrives late | Holds automatic orders over the limit and tells the planner |

### Release plan

1. **Silent list for four weeks.** Compare it with what planners found on their own, and check that the stock counts can be trusted.
2. **Next-day top-ups in two departments,** in half the stores. The other half is the control.
3. **Automatic orders for calm items,** once planners accept 60% of suggestions without edits.
4. **The new forecast model,** tested against the simple average in the same stores.

**When we stop:** we pause top-ups if they save less than they cost for four weeks. We pause automatic orders if stock in the test stores goes more than 5% above the control stores for two weeks.

### Risks

- **The stock count is wrong.** The ranking depends on it, so step 1 checks it first.
- **The list chases noise.** Leave out items where the jump was one big purchase.
- **Topping up one store empties another.** Only move stock that the other store won't need before its own delivery.
- **Planners ignore it.** Watch how much of the list gets checked, and sit with five planners before changing the ranking.

## RetailOps: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| What ships first | A better forecast, or a planner list | The list with next-day top-ups. It cut lost units by 49%, while the forecast saved 5% of stock | If stores can't move stock overnight. Then the forecast goes first |
| How the planner acts | A bigger normal order, or a next-day top-up | The top-up. A bigger order cut losses by 17% and needed 8% more stock | If deliveries come daily |
| How to rank | Biggest sellers, sales jump, or running out | Running out before the next delivery. It cut losses by 49%, against 37% for sales jump and 27% for biggest sellers | If stock counts can't be trusted. Sales jump doesn't need them |
| What to compare with | Last week, or a four-week average | The four-week average. Beating a weak rule proves very little | If a stronger rule is already in use |
| How to pick the model | Best score in the test period, or best score before it | Before it. Picking on test results would make the model look better than it is | Nothing. This is a rule |
| What to report | Forecast error, or stock and lost sales | Stock and lost sales. "5% less error" doesn't mean anything to a store | Never the error alone |

### The mistake I fixed

My first version said a list of items with a sudden jump in sales "reaches 58% of the units about to be lost", and that the list should ship first. The number was right, but the conclusion wasn't. It counted units that would be lost before any new order could arrive.

When I counted only the units that a normal order could still save, that list reached 23%, and a plain list of biggest sellers reached 35%. So I tested what a planner can really do: order more, or move stock overnight. That's how the next-day top-up became part of the product.

# Facts and sources

The main numbers in the five studies. `make_facts.py` works each one out again from `results.json` and stops if the text says something else.

## ShopMind

Worked out from [tau-bench runs](https://github.com/sierra-research/tau-bench) by [analysis.py](https://github.com/vishesh0999/Portfolio/blob/main/walk/studies/01-shopmind-agent-autonomy/analysis.py).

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

Worked out from [RAGTruth answers](https://github.com/ParticleMedia/RAGTruth) by [analysis.py](https://github.com/vishesh0999/Portfolio/blob/main/walk/studies/02-evalpilot-release-gate/analysis.py).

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

Worked out from [RouteLLM test files](https://github.com/lm-sys/RouteLLM) by [analysis.py](https://github.com/vishesh0999/Portfolio/blob/main/walk/studies/03-modelrouter-ai-finops/analysis.py).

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

Worked out from [AgentDojo runs](https://github.com/ethz-spylab/agentdojo) by [analysis.py](https://github.com/vishesh0999/Portfolio/blob/main/walk/studies/04-trustlayer-agent-security/analysis.py).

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

Worked out from [M5 sales history](https://www.kaggle.com/c/m5-forecasting-accuracy) by [analysis.py](https://github.com/vishesh0999/Portfolio/blob/main/walk/studies/05-retailops-reorder/analysis.py).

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

## Run it yourself

```bash
pip install -r requirements.txt
mkdir data && cd data
git clone --depth 1 https://github.com/sierra-research/tau-bench
git clone --depth 1 https://github.com/ParticleMedia/RAGTruth
git clone --depth 1 https://github.com/lm-sys/RouteLLM
git clone --depth 1 https://github.com/ethz-spylab/agentdojo
cd ..
python 01-shopmind-agent-autonomy/analysis.py data/tau-bench
python 02-evalpilot-release-gate/analysis.py data/RAGTruth
python 03-modelrouter-ai-finops/analysis.py data/RouteLLM
python 04-trustlayer-agent-security/analysis.py data/agentdojo
python 05-retailops-reorder/analysis.py data/m5   # download M5 from Kaggle first
python make_facts.py                              # checks the main numbers against the text
```

Each script takes a minute or two on a laptop.

## Data and credit

| Data | Made by | Licence |
|---|---|---|
| tau-bench | Sierra | MIT |
| RAGTruth | Particle Media | MIT |
| RouteLLM | LMSYS | Apache 2.0 |
| AgentDojo | ETH Zurich and co-authors | MIT |
| M5 sales history | Walmart and the M5 organisers | Competition terms, so it isn't included here |

There is no raw data in this repository. The analysis code and first drafts were written with AI assistance.
