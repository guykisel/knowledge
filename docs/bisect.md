# Regression bisection in Git and Perforce P4

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/bisect.md)</span>

If an older version works and a newer version fails, test an intermediate version. A useful test cuts down the list of candidates. An unrelated failure can send the search in the wrong direction.

## One wrong answer changes the result

In a synthetic Git history of eight linear commits, each revision stores its own number. A test deliberately reports the target failure from revision 6 onward. Revision 1 is known good and 8 known bad. What happens if a tool needed for the test is unavailable at revision 4?

| How the runner classifies revisions | Revisions tried, in order | Result |
| --- | --- | --- |
| Normal control, tool available | 4, 6, 5 | First bad: 6 |
| Calls the unrelated problem at 4 bad | 4, 3 | First bad: 4 |
| Skips 4 as untestable | 4, 5, 7, 6 | First bad: 6 |
| Tool works at 4 but is missing at 5; skip 5 | 4, 6, 5 | Could be 5 or 6 |

These are results from a disposable repository with Git 2.56.1 for Windows. The missing tool was represented by a deliberate exit status. The final control illustrates a useful outcome: knowing the boundary is unresolved. The order is an observation, not a promised search order for other histories or Git versions.

## Reproducing the distinction

In a disposable history, let commits 1 through 8 each write the corresponding integer to a file named `step`. Use a separate test outside the tracked files. For `git bisect run`, return `0` below six and `1` otherwise. In separate trials, override the result at four with `1`, then `125`. Finally remove that override and return `125` only at five.

Start each trial with the eighth commit marked bad and the first good. Record `git bisect log` before `git bisect reset`. The [Git manual](https://git-scm.com/docs/git-bisect) reserves `125` for untestable revisions. Many ordinary command failures fall in the range Git interprets as bad, including a shell’s “command not found” exit code of `127`. Check that your test reached the observation you intended. Stop if the harness itself is broken across revisions.

## Choosing candidates in Perforce P4

For a P4 line of development, list submitted changes affecting the relevant paths. In this hypothetical example, the history is bounded by two submitted changes:

```text
p4 changes -s submitted -r //project/main/...@120,@180
```

Pick the middle entry of the candidate list rather than assuming the numerical midpoint is a change to this project. For each trial, reconstruct the relevant tree at the chosen submitted change in an isolated workspace. `@150` selects file revisions as of that change. `@=150` selects revisions in the change itself, which can leave out most of the tree. Check imports, tools and generated inputs outside the path before narrowing the list.

This is a search procedure based on the [P4 changes](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_changes.html) and [revision selector](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/filespecs.html) manuals. The Git exercise did not test a P4 server.

## Check the boundary

Repeat the last passing and first failing cases with the same [reduced input](reduction.md). Check which changes actually reached that line. A merge may introduce a behavior that already existed elsewhere. If the failure disappeared and came back, one boundary doesn’t describe the whole history. For [intermittent behavior](intermittent.md), one passing attempt is particularly weak evidence.
