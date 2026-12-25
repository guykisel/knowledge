# When a CSV loses the difference between blank and missing

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/csv.md)</span>

A survey distinguishes two answers. A participant saw a question and left it blank. Another never saw the question. The export stores the first as an empty string and the second as `None`. Can the analyst still count how many people saw the question?

With Python’s default CSV writer, both values produce the same field. Once that file is the only evidence left, a better reader cannot recover the distinction.

## Test the writer and reader separately

Write two rows. The second column keeps each record visible even when the first field is empty. Try the same round trip with and without `QUOTE_NOTNULL`, a setting that asks the writer to quote every field except `None`.

```python
import csv
import io

for mode in (csv.QUOTE_MINIMAL, csv.QUOTE_NOTNULL):
    f = io.StringIO(newline="")
    csv.writer(f, quoting=mode).writerows([[None, "a"], ["", "a"]])
    print(repr(f.getvalue()))
    f.seek(0)
    print([row[0] for row in csv.reader(f, quoting=mode)])
```

| Setting | First two records, without line endings | Python 3.12.9 reads | Python 3.13.18 reads |
| --- | --- | --- | --- |
| Default minimal quoting | `,a` and `,a` | `['', '']` | `['', '']` |
| `QUOTE_NOTNULL` | `,"a"` and `"","a"` | `['', '']` | `[None, '']` |

Both Python versions wrote the same text for each setting in this Windows test. With `QUOTE_NOTNULL`, the writer preserved the difference in both versions. The [3.12 documentation](https://docs.python.org/3.12/library/csv.html) records a reader bug fixed in 3.13. Checking the output file alone would miss it.

## Specify the distinctions that matter

The same check with integer `7` and string `"7"` still returned two strings in both versions, even with `QUOTE_NOTNULL`. The setting handles one distinction. It does not carry a column schema.

If survey exposure matters, store it explicitly alongside the answer. Check the pair after import into the actual analysis tool. A blank answer by itself cannot tell you [whether the question appeared](selection.md). If the survey never recorded exposure, changing the export cannot supply it.

[Comparing rows and counts](counts.md) · [When two paths become one](prefix.md) · [Research library](sources.md)
