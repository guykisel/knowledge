# Where does the work end?

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/boundary.md)</span>

“We finished all the orders.” The kitchen has an empty order rail. The pickup shelf is full. The customers are still waiting.

A **system boundary** says what you’re including in an explanation. For a cook deciding whether to start another dish, the rail might be enough. For a customer deciding whether there’s time to eat before a train, the shelf matters too.

## Give “done” an event

Follow one order. The café accepts it at 8:00, starts cooking at 8:04, puts it on the shelf at 8:10 and hands it over at 8:18.

| Whose question? | Start → finish | Elapsed time |
| --- | --- | ---: |
| How long did the cook spend on it? | Cooking starts → shelf | 6 min |
| How long until it was ready? | Acceptance → shelf | 10 min |
| How long until I had it? | Acceptance → handoff | 18 min |

A team might label any of these “time per order.” Keep the events beside the number. Even the 18 minutes leave out the line before ordering. See [waiting time and service time](queues.md#three-clocks "Four minutes before cooking and eight after it are both waits for the customer.").

## What crosses the line?

Draw a box around the kitchen. Moving a bag to the shelf counts as an exit. Draw a box around the kitchen and shelf together. The same move is now internal. No bag left the larger box. That difference determines [which departures to subtract](flows.md "Subtract the bag only when it leaves the part of the café you’re counting.").

The box can describe a promise rather than a place. In a [ticket retry](retries.md "One purchase, two pieces of paper and one admission can all be true."), does “once” refer to charging the customer, printing the ticket or admitting someone?

[Read about boundaries and flows](sources.md#following-work)
