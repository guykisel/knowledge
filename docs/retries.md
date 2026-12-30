# When is it safe to retry a request?

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/retries.md)</span>

A **retry** is another attempt to carry out the same request. A [timeout](feedback.md#when-waiting-creates-work "Trying again can add work to the very queue that caused the delay.") says the caller stopped waiting. It leaves open whether the operation happened.

## The last ticket in a printer

A kiosk asks a printer to issue ticket 73. The reply never reaches the kiosk. Consider two histories:

1. The printer ran out of paper before printing.
2. The printer printed the ticket, then lost the connection before replying.

The kiosk saw the same timeout in both. Printing again solves one case and may produce a second valid-looking ticket in the other.

**Idempotence** means repeating an operation has the same intended effect as doing it once. The effect needs a name. A booking service might recognize a repeated request identifier and return the existing ticket number. The printer may still dispense two slips. A gate that admits ticket 73 only once protects a different outcome again.

## What to record

| Identity | Question |
| --- | --- |
| Booking request | Was this the same purchase or a second intentional purchase? |
| Delivery attempt | How many times did a worker receive the request? |
| Ticket and admission record | How many admissions did it authorize, and how many occurred? |

[Amazon SQS standard queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html) illustrate why consumers may encounter the same message again. Delivery behavior alone doesn’t establish what a particular consumer does about duplicates.

For a controlled check, interrupt confirmation after recording a booking. Repeat the original request, then make a separate purchase with similar details. Verify that the first purchase wasn’t duplicated and the second wasn’t suppressed. If the service forgets past identifiers after a time limit, repeat on either side of that limit.

[What a passing rerun tells you](intermittent.md) · [Comparing lists with duplicates](counts.md) · [Recovery after a booking](recovery.md)
