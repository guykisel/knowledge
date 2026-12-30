# When information is worth waiting for

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/waiting.md)</span>

At noon you’re organizing an outdoor class. A hall costs $40 to reserve, with no refund. Rain would force you to cancel at a loss of $100 without the hall. A perfect forecast arrives at 12:15. Should you wait?

**When does the hall stop taking bookings?** Knowing the weather helps only if you can still use the answer.

## First, hold the choices fixed

Suppose bookings stay open until 12:30, the hall is guaranteed available and the chance of rain is one in four. Ignore other costs. The goal is to minimize average loss over many similar classes.

| Plan | Loss in sun | Loss in rain | Average loss |
| --- | ---: | ---: | ---: |
| Reserve now | $40 | $40 | $40 |
| Never reserve | $0 | $100 | $25 |
| Wait and reserve only for rain | $0 | $40 | $10 |

Picture four classes, three sunny and one rainy. Reserving every time costs $160. Never reserving costs $100. Using the forecast costs $40. Divide by four to get the last column.

The **value of information** here is $15 per class: the improvement from $25 to $10 over the best choice without the forecast. Comparing with the $40 plan would make the forecast look twice as valuable. At a fee of $16, even a perfect forecast costs more than it saves.

## Now move the deadline

Suppose bookings close at 12:10. At 12:15 the forecast can still tell you whether to cancel, but it can’t help you reserve. For the booking decision it’s worth zero. With the original odds, waiting happens to cost the same on average as the best immediate choice.

Change the chance of rain to one in two. Now reserving at noon costs $40 against an average cancellation loss of $50. Waiting past the cutoff costs an extra $10 on average. The forecast didn’t make the decision worse. **Waiting removed an option.**

If cancellation is unacceptable even once, the average loss is the wrong rule for choosing. Reserve before the cutoff or find another guaranteed fallback.

Draw two lines for your own decision: when you’ll know and [when you last have time to act](time.md). If acting takes five minutes, a 12:10 cutoff means starting by 12:05. See the [decision theory source](sources.md#evidence-and-measurement) for the general comparison.
