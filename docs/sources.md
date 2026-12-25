# Research library

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/sources.md)</span>

These are starting points for checking specific claims. The examples in this collection are invented unless identified otherwise. A product manual establishes behavior within its documented scope, not how often a problem occurs.

## Evidence and measurement

- [PostgreSQL: SELECT, EXCEPT clause](https://www.postgresql.org/docs/current/sql-select.html). The distinction between `EXCEPT` and `EXCEPT ALL` explains why duplicate rows matter in [list comparison](counts.md). Other database engines may support different syntax.
- [GitHub Actions: Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). The `paths` and `paths-ignore` sections describe workflow selection, not which inputs a tool inside a job examines. See [translation review](selection.md).
- [Python: time.monotonic](https://docs.python.org/3/library/time.html). The time reference is unspecified; differences between readings are meaningful. See [time left to act](time.md).
- [Google SRE: Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/). The discussion of actionable alerts motivates the [deadline example](time.md). The print shop timings are illustrative, not reported results.

## State and recovery

- [AWS Builders’ Library: Ensuring rollback safety during deployments](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/). The two-phase deployment discussion explains separating support for reading a format from enabling writes. Compare [restoring a reservation](recovery.md).
- [Amazon SQS: At-least-once delivery](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html). The service documents a duplicate delivery case. The [ticket printer](retries.md) is a separate illustration of ambiguous outcomes, not an SQS implementation.
- [Hypothesis: Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html). Rules, preconditions and invariants give a way to explore sequences like the ones in [testing an analogy](analogies.md). Generating a counterexample and proving there are none are different tasks.

## File handling

- [Git: gitattributes](https://git-scm.com/docs/gitattributes). Read the `text` and `eol` sections together. Attributes, configuration and stored bytes affect the result.
- [Perforce: p4 typemap](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_typemap.html) and [p4 client](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html). Compare when a type gets assigned with the workspace’s `LineEnd` behavior. See [policy changes](policy.md).

## Test coverage and experimental design

- Kuhn, Kacker and Lei, [Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final), NIST SP 800-142, DOI `10.6028/NIST.SP.800-142`. The [report](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf) separates input coverage from checking results (§2.2) and describes constraints (§3.3.1). The [three-switch example](pairwise.md) is a small constructed case, not a measured defect rate.
- NIST/SEMATECH engineering statistics handbook: [half of a three-factor design](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3341.htm), [confounding](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3343.htm) and [mirror-image foldover](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3381.htm). These are connected sections of the same handbook. The [importer timings](aliasing.md) illustrate its column relationships, not the real cost of any texture operation.
- [Randomized blocks](https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm) group comparable runs around a nuisance factor such as the machine. Blocking can address a known source of variation; it cannot make two identical prediction patterns distinguishable.

## More examples

[Game Production Engineering](https://guykisel.github.io/game-production-engineering/) applies related questions to studio workflows. [Lintpile](https://github.com/guykisel/lintpile) is a static analysis project. These related projects are places to explore applications, not independent evaluations of this collection.
