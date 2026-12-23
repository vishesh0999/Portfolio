# ShopMind: product requirements

*Independent case study on public data. Not work for any employer, and not a launched product.* Targets below are proposals to be tested, not results.

## Problem and user

A shopper asks an AI agent to fix an order. The agent is usually right, but not in the same way each time, and the shopper cannot see the exact change before it is sent.

**Main user:** a shopper changing, returning or exchanging an order. **Second user:** the service agent who receives handovers.

## Goals

| Goal | Measure | Today, in the test data | First target |
|---|---|---|---|
| Fewer wrong changes | Wrong changes per 100 requests | 14.9 (Claude), 18.5 (GPT-4o) | 3 or fewer |
| Keep it quick | Requests needing review | 32 to 35 per 100 with the second run | 25 or fewer |
| Easy recovery | Wrong changes undone within an hour | Not measured | 90% |

**Not in the first release:** new purchases, payment method changes, price negotiation.

## Requirements

| # | The product must | Done when |
|---|---|---|
| 1 | Hold every change as a draft before sending | No store call happens without a saved draft |
| 2 | Run the request a second time, separately | The second run never sees the first one's answer |
| 3 | Compare the exact order, item and address values | Item order is ignored; any other difference counts |
| 4 | Show a receipt built from store data | Old value, new value and money moved are all visible |
| 5 | Offer Undo wherever the store allows it | Undo works for 30 minutes or until the order ships |
| 6 | Hand over with context | The person sees both drafts and the conversation |
| 7 | Log who approved what | Every change links to a draft, a rule and an approver |

## How it behaves

| Situation | What the shopper sees |
|---|---|
| Both runs agree, change can be undone | "Done", a receipt and Undo |
| Both runs agree, cannot be undone | Receipt first, sent only after a tap |
| Runs disagree | "I want to check this with you", with the two options side by side |
| Shopper asks for something outside the rules | A plain no, the reason, and a person if wanted |
| Store system is down | Nothing is sent; the draft is saved and the shopper is told |
| Second run is slow (over 8 seconds) | Treated as no agreement, so the shopper gets the receipt |

## Release plan

1. **Silent test:** drafts only, people do the work, compare. Move on after 500 requests at 3 or fewer wrong per 100.
2. **Receipt on everything:** test the receipt against the chat "yes" with half the users each.
3. **Address changes and returns act alone** when both runs agree. In the test data these were more often right than item exchanges.
4. **Add cancel and exchange** if step 3 holds for four weeks.

**Stop rule:** switch off acting alone if wrong changes pass 5 per 100 in any week, or if anyone's order is changed by another customer's request.

## Risks

- **People tap without reading.** Track how often receipts are rejected; if almost never, seed known test cases.
- **Double model cost.** Skip the second run for questions that change nothing.
- **Both runs share a blind spot.** Test a different model as the second runner.
