# Comparing lists when the totals agree

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/counts.md)</span>

One shipment per order is a stronger promise than twelve shipments for twelve orders. Check which orders shipped and how often.

## A small packing list

Nine of the twelve orders match exactly. Here are the last three:

| Order | Expected shipments | Recorded shipments | Difference |
| --- | ---: | ---: | --- |
| 10 | 1 | 1 | None |
| 11 | 1 | 2 | One extra |
| 12 | 1 | 0 | One missing |

[A total loses identity.](distinctions.md "Counting parts can miss a change in how they fit together.") A set keeps identity but loses repetition. A **multiset** keeps both. That matters even if every order appears: shipping two units of A and one of B instead of one A and two Bs preserves both the total and the set of product names.

## Try the two directions

In [PostgreSQL](https://www.postgresql.org/docs/current/sql-select.html), `EXCEPT ALL` subtracts matching rows one copy at a time. Plain `EXCEPT` removes duplicates. This example needs no tables.

```sql
WITH expected(id) AS (VALUES (10), (11), (12)),
     observed(id) AS (VALUES (10), (11), (11))
SELECT 'missing' AS kind, id FROM (
    SELECT id FROM expected EXCEPT ALL SELECT id FROM observed
) AS missing
UNION ALL
SELECT 'extra', id FROM (
    SELECT id FROM observed EXCEPT ALL SELECT id FROM expected
) AS extra;
```

Expected rows, in either order: `missing 12` and `extra 11`. Replace both occurrences of `EXCEPT ALL` with `EXCEPT`. The missing order remains visible, but the extra copy disappears.

A different problem occurs when a filter silently omits [records with unknown status](metamorphic.md).

Two different identifiers can also [collapse to one during conversion](prefix.md). Keep the original identifiers until you have checked the mapping.

## Transferring the check to test reports

Compare the planned test cases with the cases that actually ran, including the target and configuration in each identity. Keep the result out of that identity. Otherwise, a change from pass to fail looks like one missing test and one new test.

An extra execution could be an intentional [retry](retries.md). A repeated log line might be one execution reported twice. Check attempt identifiers before concluding that work was duplicated. If the plan itself left a case out, both lists can agree. That calls for a [selection check](selection.md).
