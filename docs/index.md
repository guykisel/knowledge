# Applied Curiosity

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/index.md)</span>

A warehouse ships twelve boxes for twelve orders. One customer gets two boxes. Another gets nothing. How would you spot that mistake in a test report?

[Comparing lists when the totals agree](counts.md) starts with a packing list and ends with a database query you can try.

[Find a word with several meanings](meanings.md) · [Follow an idea from a simple example to a harder problem](meanings.md#build-up-to-a-harder-problem)

## Questions to start with

| What happened? | What to investigate |
| --- | --- |
| Two shapes use the same parts. Are they interchangeable? | [Find what the measurement leaves out](distinctions.md) |
| A perfect forecast is coming. Should we wait? | [Price the information and check the deadline](waiting.md) |
| The test passed. Did it run on the change that mattered? | [Follow the selection rules](selection.md) |
| The alarm arrived early. Why was the fix still late? | [Work back from the deadline](time.md) |
| We restored the backup. What happened to the last booking? | [Find the point where recovery changed](recovery.md) |
| The reply never arrived. Is it safe to try again? | [Separate attempts from effects](retries.md) |
| Nobody edited the file. Why did its bytes change? | [Compare Git attributes and Perforce file types](policy.md) |

## Following one order through a café

The kitchen is finished. The customer is still waiting. [Where does “done” happen?](boundary.md "Ready on the shelf and collected by the customer are different finish lines.") Follow the bags to see [why the shelf fills](flows.md "Eight added and six collected means two more waiting, whatever the starting count."), how [a queue forms](queues.md "The same six customers can wait very different times depending on when they arrive.") and when [a correction makes things worse](feedback.md "The cook can start a second batch before seeing the effect of the first.").

## Following data through a system

- [Check a CSV round trip](csv.md) when a missing answer becomes a blank one.
- [Trace a warning to the right file](prefix.md) when two paths become one.
- [Compare staged and working files](staged.md) when the same size check gives opposite answers.
- [Compare files after a same-size edit](filecmp.md) when an old result survives a deep comparison.
- [Resume a paged report](cursor.md) when several entries share a timestamp or arrive late.
- [Replay cache requests](eviction.md) when two teams share storage.

## Designing a test

[Four runs can cover every pair of settings](pairwise.md) and still leave [two explanations for a slowdown](aliasing.md). Follow the same example from software testing into experimental design.

If you don’t know the right answer, [compare two route planners](oracles.md) or [look for a missing row by changing the calculation](metamorphic.md).

[Try an automatic fix on an animation importer](repair.md). A broken first frame hides the difference between two implementations. A broken second frame reveals it.

## Investigating a failure

- [Shrink a failing input](reduction.md) without accepting an unrelated error as the answer.
- [Find the change that introduced a problem](bisect.md) with Git or Perforce P4. One deliberately wrong result moves the apparent boundary in an eight-commit example.
- [Decide what a rerun can establish](intermittent.md). Ten labels from one roll of paper can tell you less than ten labels from ten rolls.

## How ideas travel

- [Testing an analogy](analogies.md) takes a puzzle designer’s question into an equipment rental shop.
- [Choosing the next observation](questions.md) asks which of four missing measurements is worth paying for.
- [Research library](sources.md) lists sources, what they establish and where the examples go beyond them.

[About this collection](about.md) · [Game Production Engineering](https://guykisel.github.io/game-production-engineering/) · [Lintpile](https://github.com/guykisel/lintpile)
