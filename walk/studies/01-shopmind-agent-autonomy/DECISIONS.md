# ShopMind: decisions

| Decision | Options | What I chose and why | What would change my mind |
|---|---|---|---|
| What counts as reliable | Right on average, or right every time | Every time. 69% on one try becomes 36% across eight | If customers almost never repeat a type of request |
| What counts as approval | A yes in the chat, or a receipt from shop data | The receipt. A yes came before 90% of Claude's wrong changes and 93% of its right ones | If the receipt does no better in a live test |
| When the agent acts alone | Always, when two runs agree, or not yet | Not yet. Two matching runs cut wrong changes by 63% to 75%, but 1 in 10 of what's left is still wrong | A newer model that gets under 2 in 100 |
| How many runs | Two, three or four | Two. With four, a person checks 57% to 66% of the changes, so there's little left to automate | If model calls get much cheaper and review stays expensive |
| What goes first | Exchanges, or returns and addresses | Returns and order addresses. Claude got 88% and 89% of these exactly right, against 76% for exchanges | If a lost parcel turns out to cost more than a wrong exchange |
| Ask the model how sure it is | Use its confidence, or use agreement | Agreement. I can check it, and this data has no confidence score to test | If a confidence score works as well at half the cost |

## Two things I got wrong first

My first version treated "a person approves every change" as zero mistakes. Then I read the agent's rules and saw that approval was already required, so I dropped that line and counted how often a yes came before a wrong change.

My second version said 90% of wrong changes came after a yes, and stopped there. That sounds shocking until you check the right changes too, where it was 93%. The honest point is that the yes doesn't separate good changes from bad ones.
