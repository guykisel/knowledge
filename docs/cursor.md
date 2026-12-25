# When a timestamp cursor skips records

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/cursor.md)</span>

A ticket desk sends admissions to a central office two at a time. Three people entered during minute 10. The first page contains tickets 1 and 2. Asking for entries **after minute 10** skips ticket 3. Asking for entries **from minute 10 onward** can return the same first page forever.

A **cursor** records where to resume. For a fixed list, save the last minute and ticket ID together. For a changing list, also ask whether anything can arrive behind that position.

## Keyset pagination on a fixed list

Use non-null integer minutes and unique ticket IDs. This SQLite example assumes one admission per ticket.

```sql
CREATE TABLE arrivals (minute INTEGER NOT NULL, id INTEGER PRIMARY KEY);
INSERT INTO arrivals VALUES (10,1), (10,2), (10,3), (11,4);
SELECT minute, id FROM arrivals ORDER BY minute, id LIMIT 2;
```

The first page ends at `(10,2)`. Keep the ordering and page size unchanged. Vary only the condition for the next page.

| Condition | Ticket IDs returned | Result |
| --- | --- | --- |
| `minute > 10` | 4 | Skips 3 |
| `minute >= 10` | 1, 2 | Repeats the first page |
| `(minute, id) > (10, 2)` | 3, 4 | Finishes the list |

The pair comparison first checks the minute. Within the same minute it checks the ID. All 24 insertion orders gave these results on SQLite 3.45.3.

## Late data after the first page

Start again with tickets 1, 3 and 4. Ticket 2 was recorded at another desk that has not sent its entries yet. The office reads tickets 1 and 3 and saves `(10,3)`. Insert `(10,2)` before the second query.

```sql
SELECT minute, id FROM arrivals
WHERE (minute, id) > (10, 3)
ORDER BY minute, id LIMIT 2;
```

The office gets only ticket 4. A fresh inventory contains all four. In a separate trial, insert `(10,5)` instead: the query gets 5 and 4. Both late tickets had the same minute. Only ticket 5 sorted after the cursor. The result held for all six initial insertion orders in each trial.

A unique ordering tells you where an entry belongs. It cannot tell you that every earlier entry has arrived.

## Would a serial number solve it?

Suppose the desks reserve IDs centrally, but send completed records separately. The office has received 1 and 3. It saves 3 and next asks for `id > 3`. Ticket 2 can still arrive too late. Moving the counter to the office and assigning a new number **when each record becomes visible** would put that late arrival after 3. Keep the original admission time for attendance reports.

A database sequence alone need not have this property. [PostgreSQL’s transaction isolation documentation](https://www.postgresql.org/docs/current/transaction-iso.html) distinguishes the visibility of sequence changes from that of the rows being written. A transaction holding a lower number can finish later. Check what orders publication, not just what assigns numbers.

## What can close the books?

- **Fixed report:** Read one consistent snapshot. Say when it was taken. An entry received after that cutoff belongs to a later snapshot.
- **Delayed uploads:** If each desk issues consecutive local numbers, track missing numbers per desk. Require a closing count from every expected desk. A desk that never connected cannot be discovered from its admissions alone.
- **Provisional totals:** Publish a count that can be revised. If you reread an overlap, [deduplicate by admission identity](counts.md) and test a delay longer than the overlap. Without a reliable delay bound, schedule reconciliation against the original records.

Stream processors use a **watermark** to express progress in event time. [Apache Beam](https://beam.apache.org/documentation/programming-guide/) allows results to be updated for late data. A ticket office still needs a rule for when corrections stop and what happens to later arrivals.

[What a passing check leaves out](selection.md) · [Repeating an operation](retries.md) · [Research library](sources.md)
