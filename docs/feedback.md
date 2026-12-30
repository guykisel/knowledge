# Feedback, delay and repeated work

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/feedback.md)</span>

A sign above the counter shows how many bags are waiting. That’s a measurement. When the cook uses it to slow new orders, today’s shelf count changes what will be on the shelf a few minutes later. That closes a **feedback loop**.

## Positive and negative describe direction

**Balancing feedback** (often called **negative feedback**) counteracts a change. More bags → fewer new starts → fewer bags added later. Customers must still collect bags for the [level](flows.md "Stopping additions won’t remove the bags already waiting.") to fall.

**Reinforcing feedback** (often called **positive feedback**) amplifies a change. The words don’t grade the outcome. A positive customer review is praise. It says nothing by itself about whether future reviews will multiply.

## When waiting creates work

A busy ordering service responds slowly. More callers reach their [timeout](retries.md "A missing reply doesn’t prove the order failed.") and try again. If both attempts consume scarce processing time, the extra work can lengthen the [queue](queues.md "Count attempts waiting for a worker separately from distinct customer orders.") and make even more callers time out. This is reinforcing feedback.

Count attempts per order alongside completed orders. If attempts rise while orders stay flat, investigate retries. Also check whether one slow dependency caused both symptoms. Compare the same invented burst in a test environment with and without a second attempt. Track successful orders as well as waiting time: suppressing retries can lose legitimate recoveries.

## Why a correction can overshoot

Suppose each tray takes five minutes. The target is ten bags, the shelf holds eight and nobody collects during the next five minutes. At noon the cook starts two bags. At 12:01 the shelf still shows eight. Starting another two now will leave twelve if nobody collects before both trays arrive. The cook was trying to correct a shortage both times.

Before starting more, include the trays already committed. Now change the example: what if customers collect four bags before the trays arrive? A count of work in progress helps, but it can’t predict demand.

[Systems lectures and engineering accounts](sources.md#following-work) · [How much time is left to act?](time.md)
