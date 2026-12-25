# When file comparison misses a change

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/filecmp.md)</span>

A sensor writes a four-byte reading to a file. A collector compares the file with its last copy before deciding whether to send it again. The reading changes from `ABCD` to `WXYZ`. Can the collector report a match?

Yes. Python’s `filecmp.cmp` can accept two files on the strength of their type, size and modification time. Even `shallow=False` can reuse an earlier comparison of the same paths. These are two different shortcuts.

## Separate the first comparison from the second

Set both files to the same modification time. Hold that time fixed across an edit to simulate a copy that preserves timestamps. Use a fresh directory and keep other writers out of it.

```python
import filecmp
import os
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    a, b = (Path(folder, name) for name in ('previous', 'current'))
    t = 1_750_000_000_000_000_000
    for path in (a, b):
        path.write_bytes(b'ABCD')
        os.utime(path, ns=(t, t))
    print(filecmp.cmp(a, b, shallow=False))  # True: files agree
    b.write_bytes(b'WXYZ')
    os.utime(b, ns=(t, t))
    print(a.read_bytes() == b.read_bytes())  # False
    print(filecmp.cmp(a, b, shallow=False))  # True: previous result
    filecmp.clear_cache()
    print(filecmp.cmp(a, b))                 # True: metadata agrees
    print(filecmp.cmp(a, b, shallow=False))  # False: fresh comparison
```

Clearing the cache alone still leaves the metadata shortcut. Asking for a deep comparison alone still leaves the cache. In a second test, starting with different readings and making them equal left the deep comparison reporting a difference until the cache was cleared. A stale result can cause unnecessary work as well as missing work.

## What if the timestamp did change?

On Windows with CPython 3.12.9 and 3.13.18, the filesystem returned the requested integer times exactly. At the particular time above, advancing the second timestamp by 100 nanoseconds changed `st_mtime_ns` but not the floating-point `st_mtime` used in the comparison. The stale match survived. Advancing it by 200 nanoseconds or one second produced a different floating-point value and the comparison caught the edit.

Those intervals are examples, not a safe waiting period. Precision depends on the filesystem, the time being represented and the representation used by the reader.

## Decide what needs to match

For small, stable inputs that must match byte for byte, compare freshly read bytes. For larger files, compare in chunks. If a writer can replace a file during the check, use a stable snapshot or coordinate with the writer. Reading twice does not establish that both files belonged to the same revision.

Git’s [racy Git notes](https://git-scm.com/docs/racy-git) describe an additional content check for certain index entries whose timestamps make a quick edit hard to distinguish. Perforce P4’s [reconcile reference](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_reconcile.html) describes `-m` as an optimization that can skip digest comparisons when times match. When investigating an edit that preserved the original time, compare previews with and without that option. Neither workflow is a test of Python’s cache.

[Which copy did the check read?](staged.md) · [When the bytes change during conversion](policy.md) · [Research library](sources.md)
