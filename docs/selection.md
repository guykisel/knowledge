# What a passing check leaves out

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/selection.md)</span>

A successful check tells you about [the inputs it examined](distinctions.md "Even a complete list of inputs may leave out a relationship the test should check."). To find an omission, start with a list that didn’t come from the checker.

## A translation that never reaches review

Suppose an automatic review runs when a translation file changes. A developer adds a new menu label to the source language. No translation files have changed yet. Will anyone be asked to translate the label?

| Change | A filter watching translations alone | What a completeness check needs |
| --- | --- | --- |
| Edit a translation | Runs | Check the edited text against the source. |
| Add a source label only | Skips | Identify languages missing the new label. |
| Add that label and edit an unrelated translation | Runs | Check whether the new label is included in the review. |

The third case can hide the second. Test the source-only change separately. When the review runs, inspect which labels it actually compares. Starting the job and choosing the right inputs are two separate decisions.

[GitHub Actions path filters](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) are one way to choose which changes launch a workflow. A project might already have a separate full check. Find out where it runs and whether it finishes [before the release decision](time.md).

For configuration checks, a different omission is possible: each setting was tested, but [a critical combination was missing](pairwise.md).

## Another place to look

Suppose a safety inspection covers every machine in a service log. A newly installed machine that has never been serviced may be absent. Compare the log with an independently maintained equipment inventory, then investigate discrepancies. A retired machine can legitimately appear on one list only.

Both examples depend on the quality of the second list. [Comparing identities](counts.md) exposes disagreements, but doesn’t tell you which list is right.
