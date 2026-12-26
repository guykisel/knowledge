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

## Checking answers without a complete reference result

- Segura, Fraser, Sánchez and Ruiz-Cortés, [A Survey on Metamorphic Testing](https://eprints.whiterose.ac.uk/id/eprint/110335/), DOI `10.1109/TSE.2016.2532875`. The [author manuscript](https://eprints.whiterose.ac.uk/id/eprint/110335/1/segura16-tse.pdf) describes designing follow-up inputs around necessary properties. The [journey examples](oracles.md) distinguish a property of the requested optimum from a property of any route.
- [How SQLite Is Tested](https://sqlite.org/testing.html), SQL Logic Test section. The project describes cross-engine comparisons. Agreement doesn’t establish that two implementations are independent or that they meet a particular user’s requirements.
- Rigger and Su, [Finding Bugs in Database Systems via Query Partitioning](https://doi.org/10.1145/3428279), abstract consulted. The [SQLancer project description](https://github.com/sqlancer/sqlancer/tree/a513c87781ed879e5aae6bc78f8b6c6056bd7a99) describes the three-way version. These describe the same research line, not independent replications.
- SQLite’s [expression rules](https://www.sqlite.org/lang_expr.html) explain what `NULL` does in the [stock report](metamorphic.md). The example checks one report, not the database engine. A count comparison is weaker than comparing the underlying rows.
- [Ruff RUF015](https://docs.astral.sh/ruff/rules/unnecessary-iterable-allocation-for-first-element/) documents the change in evaluation and exception type in the [animation importer](repair.md). The command and input comparisons use Ruff 0.17.8 and CPython 3.12.9.
- Pham and colleagues, [Verification Loops in Agentic Workflows](https://arxiv.org/html/2612.35337v1), preprint, sections 7–8. Their experiments distinguish checking the same starting answers from generating fresh ones. On 100 arithmetic problems, four policies scored 97 correct each. Validation used 200 calls against 100 for one pass and triggered no repairs. This sample does not establish equivalent performance or predict results on code.

## Simplifying and isolating failures

- Zeller and Hildebrandt, [Simplifying and Isolating Failure-Inducing Input](https://www.st.cs.uni-saarland.de/papers/tse2002/tse2002.pdf), DOI `10.1109/32.988498`. The paper distinguishes global minima from 1-minimality and permits unresolved tests. The [seating example](reduction.md) illustrates the distinction; it is not a benchmark of the algorithm.
- The [SQLancer project](https://github.com/sqlancer/sqlancer) describes reducing statements after a discrepancy. The [LLVM reducer example](https://llvm.org/docs/CommandGuide/llvm-reduce.html) illustrates how an external test keeps a particular diagnostic. A reducer and a history search may use opposite conventions for a successful test command. Check the interface before reusing a script.
- [Git bisect](https://git-scm.com/docs/git-bisect), especially `run`, `skip` and `--first-parent`. The [eight-commit exercise](bisect.md) tests a linear history, including a skip adjacent to the boundary. [P4 changes](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_changes.html) and [P4 file specifications](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/filespecs.html) document a different way to construct candidate states. Neither procedure recovers an unrecorded build environment.
- [NIST: Binomial distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm) supplies the fixed-probability model for [repeated trials](intermittent.md). The one-roll counterexample deliberately breaks independence. [Flaky Tests at Google and How We Mitigate Them](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) discusses reruns, quarantine and delayed discovery of real breakage in one organization. Its reported rates are not inputs to the label example.

## Conversion, review and reuse

- [Python 3.12 CSV](https://docs.python.org/3.12/library/csv.html) and [Python 3.13 CSV](https://docs.python.org/3.13/library/csv.html). Compare the reader caveat with the definition of `QUOTE_NOTNULL`. The [survey example](csv.md) checks both versions in memory. It says nothing about spreadsheet import defaults.
- [Git patch format](https://git-scm.com/docs/diff-format) and [Python string methods](https://docs.python.org/3/library/stdtypes.html). The [path example](prefix.md) tests a transformation used by [inline-plz](https://github.com/guykisel/inline-plz/blob/588d59afe7809289cdde4bd63a8a1daf142e5526/inlineplz/interfaces/github.py#L444-L462), not the full parser or a posted review. Compare [reviewdog’s filter modes](https://github.com/reviewdog/reviewdog) with [GitHub’s review comment locations](https://docs.github.com/en/rest/pulls/comments). A filter and a destination can have different limits.
- [Git attribute precedence and fallback](https://git-scm.com/docs/gitattributes) and [attribute query modes](https://git-scm.com/docs/git-check-attr). The [fixed-tree experiment](staged.md#hold-the-staged-tree-fixed-and-change-the-rule) varies working and private rules, not lock ownership.
- [Git revisions](https://git-scm.com/docs/gitrevisions) defines the index syntax. Compare a [hook that reads local sizes](https://github.com/guykisel/pre-commit-reject-large-files/blob/2c323b4ddd9fcfe5b20eb041be442d9ce4bd647a/pre_commit_reject_large_files/reject.py#L21-L25) with [Lintpile’s provider contracts](https://github.com/guykisel/lintpile/blob/cab250c7cf33a7cc212b44133568943e44802de1/docs/vcs-inputs.md). The [size experiment](staged.md) tests Git directly, not either product or a P4 server.
- [Python’s LRU cache](https://docs.python.org/3/library/functools.html) supplies the replacement rule and hit counter for the [two-rack example](eviction.md). Compare the [ARC conference abstract](https://www.usenix.org/conference/fast-03/arc-self-tuning-low-overhead-replacement-cache) on avoiding displacement during a scan with [Caffeine’s policy comparison](https://github.com/ben-manes/caffeine/wiki/Efficiency) on admission and eviction. Neither algorithm was run here. A [historical shared Python cache](https://github.com/guykisel/global_lru_cache/blob/961c90222080de650c0c3f9ac0d2c24919b95be8/global_lru_cache/global_lru_cache.py#L156-L175) orders entries by a [score](https://github.com/guykisel/global_lru_cache/blob/961c90222080de650c0c3f9ac0d2c24919b95be8/global_lru_cache/global_lru_cache.py#L328-L330), not recency alone.

## Timestamps and completeness

- [Python file comparisons](https://docs.python.org/3.12/library/filecmp.html), [CPython 3.12.9 implementation](https://github.com/python/cpython/blob/fdb81425a9ad683f8c24bf5cbedc9b96baf00cd2/Lib/filecmp.py#L53-L73) and [timestamp precision](https://docs.python.org/3/library/os.html). The [same-size edit](filecmp.md) checks both integer readback and the floating-point value. [CPython issue 62349](https://github.com/python/cpython/issues/62349) records why a cache-clearing operation was added. The Git and P4 comparisons use manuals, not a server trial.
- [SQLite row values, scrolling window queries](https://www.sqlite.org/rowvalue.html) gives the continuation pattern for [paged admissions](cursor.md). The late insert is a separate constructed example between queries, not a test of simultaneous database writers.
- [Confluent JDBC source connector](https://docs.confluent.io/kafka-connectors/jdbc/current/source-connector/overview.html) describes both lost ties in timestamp mode and a different failure under SQL Server row versioning: an earlier key can become visible after the offset advances. The [delay option](https://docs.confluent.io/kafka-connectors/jdbc/current/source-connector/source_config_options.html) allows time for earlier transactions to finish. That requires an appropriate bound. [Apache Beam, watermarks and late data](https://beam.apache.org/documentation/programming-guide/) describes triggers before and after a window ends. These are documented mechanisms, not deployments tested here.

## More examples

[Game Production Engineering](https://guykisel.github.io/game-production-engineering/) applies related questions to studio workflows. [Lintpile](https://github.com/guykisel/lintpile) is a static analysis project. These related projects are places to explore applications, not independent evaluations of this collection.
