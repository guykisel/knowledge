# What survives a rollback?

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/recovery.md)</span>

Restoring a reservation system can reopen the desk and lose a booking at the same time. Test the [promise made to the customer](boundary.md "Reopening the desk and honoring existing bookings are different definitions of recovery."), including the bookings confirmed after the backup.

## A ferry reservation

At 10:00 the operator takes a backup. At 10:05 the new reservation service starts writing tickets in a format the old service can’t read. At 10:07 it confirms seat 14 for a passenger. At 10:10 the operator has to switch back.

| Recovery option | Can the old software read the records? | What happens to seat 14? |
| --- | --- | --- |
| Use the new records as they are | No, by assumption | The desk can’t verify the booking. |
| Restore the 10:00 backup alone | Yes | The seat appears available again. |
| Restore and replay an independent, compatible booking record before reopening | Yes, if replay succeeds | The desk can recover the reservation. |

In this example the important event is the first confirmation the fallback cannot reproduce. If sales were paused throughout, the same backup might suffice. If the old service already understood the new format, restoring a snapshot might not be necessary at all.

## Before changing the writer

The [AWS Builders’ Library](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) describes deploying readers that understand both formats before enabling writers to produce the new one. Check that all readers that might return during recovery have that capability. The previous release and the oldest release an operator can still deploy may differ.

In a rehearsal, create an identifiable booking after the snapshot. Recover the service, verify that the booking is honored once, and try to sell the same seat again. If a payment processor is separate, reconcile the charge as well. A test confined to the seat database cannot establish the payment outcome.

[Retries and duplicate effects](retries.md) · [Testing an analogy about lost options](analogies.md) · [When the recovery tool itself is unavailable](https://guykisel.github.io/game-production-engineering/rollback/)
