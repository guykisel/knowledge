# Metamorphic testing: checking a result by changing the question

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/metamorphic.md)</span>

A stock report contains thousands of entries. You don’t know the correct total. You do know that splitting the same entries into disjoint groups, counting each group and adding the counts should recover the original count.

**Metamorphic testing** compares related runs. A **metamorphic relation** says how the result should change, or stay the same, after a particular change to the input or calculation. The hard part is stating when the relationship must hold.

## The missing spreadsheet row

A shop has four stock records. Two are ready for sale. One is on hold. The last has not been inspected, so its status is blank. A summary shows two ready and one not ready. Where did the fourth go?

In a spreadsheet, check the actual filter rules for blanks. In the following SQL example, the unrecorded status is `NULL`. The expression `ready = 1` is **unknown** for that record. Negating it still gives unknown. A filter keeps only rows where the condition is true.

## Try it in SQLite

```sql
WITH stock(id, ready) AS (
    VALUES (11, 1), (12, 1), (13, 0), (14, NULL)
)
SELECT COUNT(*) AS total,
       COUNT(CASE WHEN ready = 1 THEN 1 END) AS yes_count,
       COUNT(CASE WHEN NOT (ready = 1) THEN 1 END) AS no_count,
       COUNT(CASE WHEN (ready = 1) IS NULL THEN 1 END) AS unknown_count
FROM stock;
```

The result is `4, 2, 1, 1`. The two-way check gives `2 + 1 ≠ 4`. Include unknown and `2 + 1 + 1 = 4`. That accounts for the missing row without claiming that the item failed inspection.

The [SQLancer project](https://github.com/sqlancer/sqlancer) describes a related technique called **ternary logic partitioning**. It compares a query with the combined results of three partitions. Here we use the same reasoning to examine a report definition. The example demonstrates expected SQL behavior.

## Try to fool the check

1. Replace `NULL` with `0`. Now the two-way check passes, but it can’t tell you whether someone recorded the right status.
2. Leave out item 14 before computing both the total and its parts. They agree on three rows. Compare with an independent inventory to find the omission.
3. Count item 13 twice and omit item 14 from the groups. The total is four again. Compare the [identities and multiplicities](counts.md), not just the count.

Use a fixed snapshot. A sale between two live queries can change membership without either query being wrong. Check whether the groups are supposed to overlap, too. An item can belong to both the refrigerated and fragile categories.

To [shrink the stock report](reduction.md), keep only the unknown row. The two-way sum is then zero while the total is one. An empty input loses that disagreement.

[Other ways to check an unfamiliar answer](oracles.md) · [SQLite expressions](https://www.sqlite.org/lang_expr.html) · [Research library](sources.md)
