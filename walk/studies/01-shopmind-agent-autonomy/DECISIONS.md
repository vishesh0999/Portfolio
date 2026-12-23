# ShopMind: decisions

| Decision | Options | Choice and evidence | What would change it |
|---|---|---|---|
| What counts as reliable | Average success; success every time | Every time. 69% on one try is 36% across eight | If customers rarely repeat a request type |
| What approval means | Yes in chat; receipt from store data | Receipt. 90% (Claude) and 84% (GPT-4o) of wrong changes followed a yes | If the receipt does no better in a live test |
| When to act alone | Always; by action type; when two runs agree | Two runs agree. It cut wrong changes by 63% to 75% | If model cost per request beats the cost of review |
| What goes first | Exchanges; returns and addresses | Returns and order addresses. Claude's exact match was 88% and 89%, against 76% for exchanges | If the cost of a wrong address (a lost parcel) proves higher |
| Asking the model how sure it is | Use its confidence; use agreement | Agreement. It can be checked; this data has no confidence score to test | If a calibrated score matches it at half the cost |

## A correction made during the work

An early version of the analysis treated "a person approves every change" as zero mistakes. The agent's rules showed that approval was already required, so that line was removed and replaced with a count of how often a yes came before a wrong change.
