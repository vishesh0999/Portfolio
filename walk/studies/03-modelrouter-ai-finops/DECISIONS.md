# ModelRouter: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| Main measure | Cost of a call, or cost of a correct answer | Cost of a correct answer, including the fixing. The best choice flips at about 1.7 cents per mistake | If mistakes really cost nothing |
| Type of router | A trained model, or a subject table | The table. Both got 78.2% with half the questions routed, and anyone can read a table | If requests don't fall into clear types |
| Unknown requests | Cheap or strong | Strong. A mistake usually costs more than 1.7 cents | If volume is huge and the stakes are tiny |
| The odd subject | Keep it, fix it or leave it out | Leave it out and report both results. 3% on a four-choice test isn't believable | If someone marks the original answers again |
| Where to start | All traffic, or a few types | Types where the strong model adds little. The gap was under 1 point in marketing and 38 points in moral scenarios | Our own results |

## What this means for a team

For most business questions, first work out what a mistake costs. That matters more than which router you pick. If a mistake costs more than a few cents, use the strong model and save money in other ways, such as shorter prompts and fewer repeat calls.
