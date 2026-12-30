# What a measurement leaves out

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/distinctions.md)</span>

Two children build shapes from the same four sticks. One makes a square. The other makes a straight line. Counting sticks gives the right answer both times. Can you tell which shape encloses a space?

A measurement groups possibilities together. **If two cases in the same group need different answers, the measurement alone can’t settle the question.** Even a perfectly accurate count has this limit. Repeating it won’t recover the arrangement.

## A paper pyramid

Make a triangular pyramid from four triangular panels. Label its corners 1, 2, 3 and 4. A panel marked 123 joins those three corners. Imagine checking a parts file before sending it to a cutter.

| File | Panels | Distinct corners | Panel count |
| --- | --- | ---: | ---: |
| Intended | 123, 124, 134, 234 | 4 | 4 |
| Damaged | 123, 124, 134, 123 | 4 | 4 |

Even a drawing of all four corner positions can be identical. The second file gives two copies of the base 123 and leaves the side 234 open. Assume fixed corner positions and labeled panels that can’t be reassigned.

Try counting how often each edge occurs. In the intended file every edge belongs to two panels. In the damaged file 12 appears three times and 24 only once. One edge disproves the claim that the panels fit as specified. Checking 12 alone won’t catch every possible substitution.

## Which differences should disappear?

A file that lists 234 first is still usable. Comparing the entire text would reject it. For this job, sort the digits within each panel and [count copies](counts.md) of each resulting label. Compare those counts with the plan. This ignores both list order and the order of corners within a panel.

That last choice matters. If the corner order tells a renderer which side faces out, 123 and 132 may need different treatment. The same comparison now hides a relevant change.

Try this with a seating chart. Swap two guests without changing the guest list or the occupied seats. Which question can you still answer: how many meals to prepare, or where to deliver the allergy-safe meal?

When designing a [test](oracles.md), keep two examples: a harmless change the test should accept and a harmful one that leaves today’s measurement untouched.
