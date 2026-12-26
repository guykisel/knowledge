# Checking a staged file instead of the working copy

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/staged.md)</span>

A Git hook rejects files larger than eight bytes. Stage a twelve-byte file, then shrink it to four bytes without staging the edit. Should the check pass?

For a limit on what enters the commit, it should fail. For a limit on the size of the working file, four bytes passes. The path is the same in both cases.

## Reverse the edit

In a disposable repository, write a file named `sample.bin` containing only zero bytes. Run `git add sample.bin`, then overwrite the working file. Repeat with the two sizes reversed and include a file exactly at the limit.

| Staged bytes | Working bytes | Reject staged file? | Reject working file? |
| ---: | ---: | --- | --- |
| 12 | 4 | Yes | No |
| 4 | 12 | No | Yes |
| 8 | 8 | No | No |

These sizes were checked on Windows with Git 2.56.1, automatic line ending conversion disabled and no hooks running. Python read the output of `git show :sample.bin` as bytes and compared its length with `Path("sample.bin").stat().st_size`. The decisions apply the same strict `> 8` test. No hook framework was tested. A runner that temporarily sets aside unstaged edits can change what a local file read sees.

## Hold the staged tree fixed and change the rule

Suppose the size limit depends on whether an artist should lock the asset before editing it. Two machines can agree on every staged byte and disagree on the `lockable` attribute.

In a fresh disposable repository, stage `sample.bin` and a `.gitattributes` file containing `*.bin lockable`. Save the tree ID printed by `git write-tree`. Run these three queries after each change below, substituting that ID for `TREE`:

```text
git check-attr lockable -- sample.bin
git check-attr --cached lockable -- sample.bin
git check-attr --source=TREE lockable -- sample.bin
```

| Change without staging again | Default | `--cached` | `--source=TREE` |
| --- | --- | --- | --- |
| Leave the staged rule on disk | set | set | set |
| Remove the working `.gitattributes` | set | set | set |
| Create an empty `.gitattributes` | unspecified | set | set |
| Write `*.bin -lockable` there | unset | set | set |
| Restore the original rule | set | set | set |
| Put `*.bin -lockable` in `.git/info/attributes` | unset | unset | unset |
| Remove that local override | set | set | set |

Git for Windows 2.56.1.windows.2 returned the same tree ID throughout. Global and system attributes were disabled. This checks attribute lookup, not Git LFS or lock enforcement.

A missing file lets Git fall back to the index. An empty file supplies no rule and prevents that fallback. The last two rows show a different distinction: [selecting a tree](https://git-scm.com/docs/git-check-attr) changes where Git looks for `.gitattributes`, but the repository’s private [higher-priority rule](https://git-scm.com/docs/gitattributes) still wins.

If a build caches the result of this query by tree ID alone, try the last two rows before trusting a cache hit. For a check meant to follow only shared policy, control the local attribute sources as well as the tree. For a check meant to explain a developer’s current environment, keep those sources in the test.

## Name the state, not just the command

In Git, `:sample.bin` selects the stage-zero index entry. The example assumes an ordinary tracked entry, not an unresolved merge. [Conversion rules](policy.md) can also make the stored bytes differ from the working copy without a later edit.

In Perforce P4, opening a file for edit does not freeze its contents. A local check of opened files answers a workspace question. To review a shelf, identify the shelf version and inspect its contents, not a developer’s current copy. Check whether the shelf changed during review. [P4 shelves and pending changes](https://guykisel.github.io/game-production-engineering/terms/p4-shelves/) explains the distinction.

[When file comparison misses a change](filecmp.md) · [Finding the first affected change](bisect.md) · [Research library](sources.md)
