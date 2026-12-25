# Removing a path prefix without changing the filename

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/prefix.md)</span>

A code review shows changes to `icon.txt` and `b/icon.txt`. One warning belongs to each file. Suppose a report groups both warnings under `icon.txt`. Check how it removed the path prefix.

The [Git patch format](https://git-scm.com/docs/diff-format) normally uses `a/` and `b/` for the two sides. In Python, `path.lstrip("b/")` removes leading **characters** drawn from the set `b` and `/`. It keeps going after the prefix ends.

| Destination in the patch | `lstrip("b/")` | `removeprefix("b/")` |
| --- | --- | --- |
| `b/art/icon.txt` | `art/icon.txt` | `art/icon.txt` |
| `b/build/icon.txt` | `uild/icon.txt` | `build/icon.txt` |
| `b/bb.txt` | `.txt` | `bb.txt` |
| `b/b/icon.txt` | `icon.txt` | `b/icon.txt` |
| `b/icon.txt` | `icon.txt` | `icon.txt` |

The table uses five added files in a disposable repository, Git 2.56.1 on Windows and Python 3.12.9. Run `git diff --cached --src-prefix=a/ --dst-prefix=b/` after staging the files. Compare the two operations on the paths after `+++ `. These simple examples avoid quoted names, renames and deletions.

## Can you reverse the mapping?

For any supported path `p`, adding the known marker and removing it once should give back `p`. Include a name that starts with the marker itself. That [test of a relationship](metamorphic.md) catches the collision even if no warning was lost from the total.

First check what the diff parser returns. If it already removed the prefix, a second `removeprefix` corrupts a genuine `b/` directory. The string `b/icon.txt` alone cannot tell you which representation you have.

## Follow the warning into review

Compare the [list of locations](counts.md) from the analyzer with the locations passed to the review tool. Then check what the tool intentionally displays. A warning about an unchanged function declaration might disappear under an added-lines filter even when every path is correct. Moving it to the nearest added line invents a location.

[Research library](sources.md) · [Which file did the check read?](staged.md)
