# EvalPilot: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| What to release | Everything, nothing, or task by task | Task by task. 4.4% wrong and 28.1% wrong are two different products | If users can't tell the features apart |
| Pass rule | Score under the limit, or top of the range under the limit | Top of the range. With 20 questions, a bad release passes the simple rule 51% of the time and the strict one never | If a release can be rolled back in minutes at no cost |
| Test size | 20 to 50, or a few hundred | A few hundred. At 100 answers the strict rule would also turn away most good assistants | If the limit is loose, such as 20% |
| Which model | GPT-4 for everything, or a mix | GPT-4 for questions. On the other two tasks I found no clear winner | Fresh results on current models |
| Checker | Another AI as the judge, or simple text signals | Simple signals first. Shown one bad and one good answer, it ranks the bad one as riskier 84% of the time, and I can explain why | If an AI judge is clearly better on our own labels |
| What the checker does | Block answers, or send them to a person | Send to a person. 25% of the flagged answers were fine, which is too many to block | If false alarms drop under 5% |

## What this doesn't settle

GPT-4 got 4.4% wrong on questions, which looks fine against a 5% limit. But with 961 answers its likely range goes up to 5.9%. By my own rule that is **not enough tests**. So "question answering first" means it's first in line. It hasn't passed yet.

An earlier version said about 203 answers would prove a 2% assistant is under 5%. That is only enough if luck is on your side. The passing chance at 203 is 62%, so I now give the number for an 80% chance, about 340.
