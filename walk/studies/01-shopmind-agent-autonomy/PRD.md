# ShopMind: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* The targets below are my proposals. Nobody has hit them yet.

## The problem and who has it

A shopper asks an AI agent to fix an order. The agent is usually right, but not every time, and the shopper can't see the exact change before it goes through.

**Main user:** a shopper who wants to change, return or exchange something. **Second user:** the service agent who picks up when the AI can't finish.

## Goals

| Goal | How we measure it | In the test data | First target |
|---|---|---|---|
| Fewer wrong changes | Wrong changes in every 100 sent without a person | About 10, with two matching runs | 2 or fewer |
| Keep it quick | Requests that need a person | 32 to 35 in 100, with two matching runs | 25 or fewer |
| Easy to fix | Wrong changes undone within an hour | Not measured | 90% |

**Not in the first release:** new purchases, changing how you pay, haggling over price.

## Requirements

| # | The product must | It's done when |
|---|---|---|
| 1 | Save every change as a draft first | Nothing reaches the shop's system without a saved draft |
| 2 | Run the request a second time, separately | The second run never sees the first answer |
| 3 | Compare the exact order, item and address | The order of items doesn't matter. Any other difference counts |
| 4 | Show a receipt built from the shop's own data | Old value, new value and money moved are all visible |
| 5 | Offer Undo wherever the shop allows it | It works for 30 minutes, or until the order ships |
| 6 | Hand over with the full story | The person sees both drafts and the whole chat |
| 7 | Keep a record of who approved what | Every change links to a draft, a rule and an approver |

## What happens when

| Situation | What the shopper sees |
|---|---|
| Both runs agree and the change can be undone | In the first release, a receipt to approve. Later, "Done", a receipt and Undo |
| Both runs agree but it can't be undone | The receipt first. It goes through only after a tap |
| The runs disagree | "I want to check this with you", with both options side by side |
| The request breaks a shop rule | A clear no, the reason, and a person if they want one |
| The shop's system is down | Nothing is sent. The draft is saved and the shopper is told |
| The second run takes more than 8 seconds | It counts as no match, so the shopper gets the receipt |

## Release plan

1. **Silent test.** The agent only writes drafts. People do the real work, and we compare. Move on when the evidence points to under 2 wrong in 100. For example, 3 or fewer wrong in 500 matching drafts.
2. **Receipt on everything.** Half the shoppers get the receipt and half get the usual chat "yes". We see which one catches more mistakes.
3. **Let address changes and returns go through alone** when both runs agree. The agent got these right more often than item exchanges.
4. **Add cancellations and exchanges** if step 3 holds up for four weeks.

**When we stop:** we switch off acting alone if more than 2 in 100 of those changes are wrong in any week, or if one customer's request ever touches another customer's order.

## Risks

- **People tap without reading.** Track how often a receipt gets rejected. If it's almost never, add a few known test cases and see if anyone notices.
- **It doubles the model cost.** Skip the second run when nothing is being changed.
- **Both runs make the same mistake.** Try a different model for the second run.
