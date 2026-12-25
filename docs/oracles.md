# Test oracles: how do you know the answer is right?

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/oracles.md)</span>

A route planner returns a trip lasting 47 minutes. It starts and ends at the right stations. Is that the fastest available trip?

A **test oracle** is a way to decide whether an observed result is acceptable. Checking the endpoints answers one question. Checking optimality requires more evidence.

## Four checks for one journey

| Check | What it could reveal | What it could miss |
| --- | --- | --- |
| Work out a tiny timetable by hand. | The planner overlooks a faster direct service. | A problem that needs a much larger network. |
| Replay the proposed itinerary against the timetable. | A connection leaves before the traveler arrives. | A valid but unnecessarily long journey. |
| Compare two independent planners on the same timetable. | They disagree on the earliest possible arrival. | Both read the same incomplete calendar. |
| Add a service without removing or changing any others. | The best reported arrival gets later. | Both answers are equally late. |

The last check is valid for an earliest-arrival search with the same origin, destination, departure constraint and transfer rules. It could fail for a different goal, such as choosing the cheapest journey under an hour. The new service could be cheaper and slower.

## Disagreement is a starting point

Comparing implementations is called **differential testing**. [SQLite’s testing overview](https://sqlite.org/testing.html) describes running SQL statements against several database engines. Before treating different output as a defect, check that the systems promise the same behavior. For example, a query with no ordering requirement can return the same rows in a different order. Sorting for comparison would hide a bug if the contract actually promised a particular order.

For the route planners, confirm the service date, time zone, accessibility settings and minimum transfer time. If all agree, ask each planner for a concrete itinerary. A valid 42-minute trip disproves a claim that 47 minutes is the fastest. You still haven’t proved that 42 is optimal.

Once the planners disagree, try [reducing the timetable](reduction.md). Keep the same two arrival times as a starting check. Reject a smaller case where one planner simply fails to load the timetable.

## A check worth keeping

Keep a small case with a known answer alongside checks that relate several runs. A program that always reports “no journey” can satisfy a weak rule that adding a service never makes a trip slower, especially if the comparison skips missing results. Include a case where adding the first usable train must turn “no journey” into a specific arrival time.

[Metamorphic testing with a spreadsheet example](metamorphic.md) · [Selecting input combinations](pairwise.md) · [Sources and limits](sources.md)
