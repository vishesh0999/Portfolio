# ModelRouter: decisions

| Decision | Options | Choice and evidence | What would change it |
|---|---|---|---|
| Main measure | Cost per call; cost per correct answer | Per correct answer, with the cost of fixing. The answer flips at 1.7 cents per mistake | If all mistakes truly cost nothing |
| Router type | Trained model; subject table | Table. 78.2% against 78.2% at half routed, and anyone can read it | If requests do not fall into clear types |
| Default for unknown requests | Cheap; strong | Strong. A mistake usually costs more than 1.7 cents | If volume is huge and stakes are tiny |
| Suspicious subject | Keep; fix; leave out | Leave out and report both. 3% on a four-choice test is not believable | If the original answers are re-scored |
| Where to start | All traffic; a few types | Types with little gain. The gap was under 1 point in marketing and 38 in moral scenarios | Local results |

## What this means for a team

For most business questions the first step is to work out what a mistake costs, not which router to buy. If a mistake costs more than a few cents, use the strong model and look for savings elsewhere, such as shorter prompts or fewer repeat calls.
