# Delta debugging: shrinking a failure without changing it

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/reduction.md)</span>

A seating plan has 400 bookings. Two people hold the same seat. A much smaller file would help the person fixing the importer, provided it still demonstrates the double booking.

## Decide what must survive

Suppose deleting the header makes the importer reject the whole file. A check for “any error” would accept that as a successful reproduction. Instead, ask whether the import completed and two distinct confirmed bookings were assigned the same seat on the same trip.

| Observation | Decision about this smaller input |
| --- | --- |
| The two confirmed bookings still collide. | Keep the reduction. |
| The import completes with distinct seats. | This candidate no longer shows the failure. |
| The file won’t load, or the booking service is down. | Unresolved. This run didn’t answer the question. |

This decision rule is often called an **interestingness test**. The [LLVM reducer manual](https://llvm.org/docs/CommandGuide/llvm-reduce.html) shows one that looks for a specific diagnostic. For the seating plan, an observable conflict is more useful than a text match: the reporter could change the wording without correcting the assignment.

## Try removing groups

**Delta debugging** systematically tests smaller sets of inputs or changes. Start with a failing case, try chunks and their complements, and adjust the granularity. Keep the original. Restore the same starting state before each run so a previous import can’t supply the second booking.

For a small example, try three rows:

| Booking | Seat request |
| --- | --- |
| A | 14 |
| B | 14 |
| C | 22 |

If deleting C preserves the conflict, keep A and B. Deleting either of those removes the conflict. With a booking row as the unit, the pair is **1-minimal**: no single deletion still demonstrates the failure. You might still be able to remove fields from each row.

## Why minimal doesn’t mean smallest

Imagine a validator that rejects a submission if it contains either two conflicting options A and B together, or an unsupported option C by itself. Starting with all three, deleting C first leaves a 1-minimal pair. Deleting A and B together leaves a smaller failing case. The test “submission rejected” accepts both explanations. Requiring the specific conflict would exclude C alone.

Keep the smallest case you can explain, then verify that the proposed fix also handles the original. A reduction can preserve a symptom without preserving every cause.

[Finding the revision where behavior changed](bisect.md) · [When the same input sometimes passes](intermittent.md) · [Original paper and practical tools](sources.md)
