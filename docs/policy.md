# When the file stays the same and the policy changes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/policy.md)</span>

A different copy of a file can appear on disk even if nobody edited its contents in version control. Check when the tool applies the policy: on adding the file, checking it out, or consuming it.

## Git attributes and Perforce P4 file types

Suppose a packaging tool uses a text file containing two lines, each terminated by a newline. The letters occupy six bytes. With one LF byte per line ending the file takes eight bytes. With CRLF endings it takes ten. A byte-for-byte comparison will report a difference.

| System | What to inspect | What the policy change alone tells you |
| --- | --- | --- |
| Git | Effective `text` and `eol` attributes, the stored content and a fresh checkout | Checkout conversion can change line endings. The rule alone doesn’t establish what is on an existing disk. |
| Perforce P4 | The file type recorded for the revision and the workspace line-ending setting | A typemap sets defaults for newly added files. Editing it doesn’t retype an existing revision. |

See [Git attributes](https://git-scm.com/docs/gitattributes), [P4 typemaps](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_typemap.html) and [P4 workspace line endings](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html). Git and P4 don’t apply their rules at interchangeable points.

## Testing a build shortcut

If a build skips work whenever the source file revision is unchanged, ask whether the consuming tool reads the repository representation or the working copy. Use separate disposable workspaces. Hold the stored content fixed, vary the effective conversion, then compare both the input bytes and the output the consumer produced.

A parser that normalizes both line endings may produce the same output. A tool that embeds the file verbatim may not. Rebuilding everything whenever any policy changes can be expensive; ignoring a relevant conversion can return stale results.

[Staged and working files](staged.md) · [Finding the first affected revision](bisect.md) · [Selection rules](selection.md) · [Testing an analogy](analogies.md) · [Build invalidation](https://guykisel.github.io/game-production-engineering/terms/invalidation/)
