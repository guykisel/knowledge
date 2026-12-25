# Cache eviction: when sharing space helps and when it hurts

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/eviction.md)</span>

Two workbenches have room for two tools in total. Should each bench keep one tool, or should the two most recently used tools stay on a shared rack?

Bench one uses tool A. Bench two uses X and Y. On a miss, fetch the tool from a store and put it on the rack, replacing the least recently used tool if necessary. A hit means the requested tool is already on the rack. Start each trial empty.

## Same requests, different order

| Request order | Shared rack, two places | Separate racks, one each |
| --- | --- | --- |
| A X X Y A | Hit on the second X | Hits on the second X and the last A |
| A A X Y X | Hits on the second A and the last X | Hit on the second A |

In the first order, loading Y pushes A off the shared rack. A reserved place protects A. In the second, bench one finishes early. Its reserved place sits occupied by a tool nobody needs while bench two keeps replacing X with Y and back again.

Both orders have two requests for A, two for X and one for Y. Even a perfect frequency table cannot choose between the layouts.

## Replay the requests

Using Python 3.12.9 `functools.lru_cache`, compare one function with `maxsize=2` against two separately cached functions with `maxsize=1`. Call the shared function with each tool name, or route A to the first function and X and Y to the second. Read `cache_info().hits` after each call. Recreate the caches for every ordering.

Across the 30 distinct permutations of `AAXXY`, separate racks gave more hits in six, a shared rack in two and the two arrangements tied in 22. Those are counts of orderings, not odds for a workshop. Real requests tend to arrive in runs and the tools can differ in size, travel time and cost.

## Check what displaced useful work

For a build cache, save the request order, caller, object size and cost of a miss. Replay a short burst of one-off requests between two uses of the same expensive result. Compare reserving space with **admission control**: deciding whether a new result should enter the cache at all. Then try a burst whose results are used again. Refusing to store them can lose the benefit of sharing.

A rack also hides a physical constraint: two people may need the same tool at once. Cache entries that readers can copy do not model a queue for exclusive use.

[When a cache hit rate improves as builds get worse](https://guykisel.github.io/game-production-engineering/cache-coverage/) · [Testing an analogy](analogies.md) · [Research library](sources.md)
