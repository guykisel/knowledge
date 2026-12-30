# Stocks, flows and rates

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/flows.md)</span>

The pickup shelf held five bags at noon. Over the next ten minutes the kitchen added eight and customers collected six. How many are waiting now?

**Five plus eight minus six leaves seven bags.** Assume no one discarded, combined or split an order. If you count six, look for another way a bag could have left before concluding the count is wrong.

## Amount or rate?

| In the café | Term | Example reading |
| --- | --- | --- |
| Seven bags at 12:10 | Stock, level or amount on hand | 7 bags |
| Eight added over ten minutes | Total inflow over the interval | 8 bags |
| Eight divided by ten | Average arrival rate | 0.8 bags per minute |
| Two extra bags over ten minutes | Average net rate of change | 0.2 bags per minute |

**Flow** can mean the amount that moved during an interval or the rate at which it moved. Check the units. You can add eight bags to five bags. To use 0.8 bags per minute, multiply by the ten minutes first.

A stock can end where it started even if everything in it changes. Start with five bags, collect all five and replace them with five others. Two photos showing five bags each can’t tell you [which orders are still waiting](counts.md "Count order identifiers, not just bags, to find the customer who was missed.").

In “acceptance rate,” the denominator might be invitations rather than minutes. [Compare the two uses of rate](denominator.md#what-goes-below-the-line).

## Counter or gauge?

In [Prometheus](https://prometheus.io/docs/concepts/metric_types/), a **gauge** can go down as well as up. Use one for bags on the shelf. A **counter** accumulates events until it resets. Separate counters for additions and collections let you distinguish a busy interval from a quiet one even when the gauge ends where it started. Account for resets before subtracting readings.

Eight bags leaving the kitchen needn’t mean eight deliveries. Move the [boundary](boundary.md "Is the shelf inside or outside the operation that claims to be finished?") and count again. To decide whether the shelf will overflow, compare arrivals with [pickup capacity](queues.md#two-kinds-of-capacity "Here the limit is handoffs per minute, not the number of spaces on the shelf.").

[Stock and flow references](sources.md#following-work)
