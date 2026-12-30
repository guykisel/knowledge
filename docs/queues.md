# Queues, capacity and throughput

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/queues.md)</span>

“We have capacity for ten.” Ten bags on the shelf, or ten handoffs a minute? A bigger shelf can prevent a spill without getting a single order to its customer sooner.

## Two kinds of capacity

- **Storage capacity** limits how much can be present at once. Compare it with the [stock](flows.md "Count bags on the shelf at one instant.").
- **Service capacity** here means how many handoffs the staff can sustain per minute under stated conditions. Compare it with the [arrival rate](flows.md#amount-or-rate "Count the bags added over an interval and divide by its duration.").
- **Throughput** here means completed handoffs per minute. A server capable of two per minute might complete only one because nobody else is ready to collect.

Suppose six customers arrive together with orders ready. One clerk takes 30 seconds per handoff. The last customer waits 150 seconds to start and leaves after 180 seconds. Space the same six arrivals 30 seconds apart and nobody waits to start. Both runs finish six handoffs in three minutes. Average throughput hides the burst.

## Three clocks

In the [café timeline](boundary.md#give-done-an-event "The same order took 6, 10 or 18 minutes depending on the events used."), the order waits four minutes before cooking, spends six in service and waits eight more for pickup. Assume handoff itself takes no time in this example.

- **Queueing time** before cooking: four minutes. The kitchen queue excludes the order being cooked. A dashboard counting all unfinished kitchen orders includes it.
- **Service time** at the cooking step: six minutes. If a cook tends several dishes at once, this isn’t six minutes of exclusive labor.
- **Time in the system** from acceptance to collection: 18 minutes. Someone measuring only kitchen response would stop at ten.

In software, [Google’s monitoring guide](https://sre.google/sre-book/monitoring-distributed-systems/) uses **latency** for time to service a request. Ask whose clock was used. A client can wait through several attempts even when every server attempt is short. A [timeout](retries.md "The client stopped waiting. The server may still be working.") can even create [more work](feedback.md#when-waiting-creates-work "Another attempt can join the queue while the original is still there.").

## From a count to a wait

Over a long, stable period, suppose the café averages six accepted but uncollected orders and completes two orders per minute. If every accepted order leaves by collection, [Little’s law](https://web.mit.edu/urban_or_book/www/book/chapter4/4.4.html) gives an average of three minutes inside: six orders divided by two orders per minute. Use the same population and boundary for both numbers. A glance at six bags on a shelf can’t predict the next customer’s wait.

[Queueing references](sources.md#following-work) · [Build latency and throughput in games](https://guykisel.github.io/game-production-engineering/flow/)
