# How much time is left to act?

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/time.md)</span>

For a deadline, measure when someone can finish the correction. An earlier alert helps only to the extent that it leaves more usable time.

## A printing deadline

A print shop accepts replacement artwork until 3:00 p.m. Two hypothetical checks catch the same missing font.

| Check | Alert arrives | Identify the font, replace it and confirm receipt | Ready | Time left |
| --- | --- | ---: | --- | ---: |
| “Invalid artwork” | 2:42 | 21 min | 3:03 | −3 min |
| Names the page and font | 2:49 | 8 min | 2:57 | 3 min |

The later alert works in this example. If the replacement upload waits five minutes in a [queue](queues.md#three-clocks "Time waiting to start counts against the deadline even if the upload itself is fast."), both miss the cutoff. A faster check, a clearer message and a reserved upload slot address different delays.

The [Google SRE monitoring chapter](https://sre.google/sre-book/monitoring-distributed-systems/) asks whether an alert warrants urgent action. To apply that question to a build failure, give someone only the information available when the alert arrived. Which input can they correct? Can they submit and confirm the replacement before the next build starts?

## Measuring the interval

Use a common time reference for appointments. For elapsed time inside one process, a **monotonic clock** won’t jump backward when the system time is corrected. In [Python](https://docs.python.org/3/library/time.html), subtract two readings of `time.monotonic()`; the origin of those values is unspecified. Don’t subtract readings from unrelated machines to reconstruct a handoff.

A system that blocks invalid work automatically can prevent waste even when nobody can fix the input in time. Report the two outcomes separately: did the bad job start, and did the replacement meet the deadline?

[When a timestamp skips records](cursor.md) · [Checking which work gets examined](selection.md) · [Choosing what to measure next](questions.md)
