# Choosing the next observation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/questions.md)</span>

If several explanations fit the evidence, look for [an observation that would change what you do next](waiting.md "Even a decisive answer may arrive after the chance to act has passed.").

## One afternoon in a test lab

A team has time for one more device run. It wants to know whether it can drop a slow check from a short screening suite while still catching two known faults. The table is synthetic. A question mark means nobody has observed that combination.

| Check | Fault A | Fault B | Fault C | Fault D |
| --- | --- | --- | --- | --- |
| Fast check | Catches | ? | ? | ? |
| Slow check | Misses | Catches | Catches | ? |

Only A and B are mandatory for this particular screen. C and D are tracked in a separate investigation.

Run the fast check against B. If it catches B, it has demonstrated both required catches. If it misses B, keep the slow check or find another way to catch B. Filling any of the other three blanks leaves this choice unresolved.

[When two explanations fit every timing result](aliasing.md), the same approach helps choose a run where they disagree.

## Change the decision

If C becomes mandatory too, a miss on B still rules out using the fast check alone. A catch on B is no longer sufficient. The next useful run depends on what happened in the previous one.

If the question is instead “What fraction of future faults will we catch?”, this exercise is inadequate. The faults were selected because the team already knew about them. Choosing the most revealing blank to fill won’t turn them into a representative sample. Even the broader suite can miss a fault.

For an [intermittent result](intermittent.md), repeat under comparable conditions before treating a single run as a reliable distinction. Track which cases actually executed, not just the number of green runs.

[Comparing identities](counts.md) · [What selection misses](selection.md) · [Test selection in game development](https://guykisel.github.io/game-production-engineering/game/test-selection/)
