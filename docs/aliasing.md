# Confounding: when two explanations fit every run

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/aliasing.md)</span>

In a four-run test of a texture importer, both slow runs use mipmaps. Would disabling mipmaps save four seconds?

## Two predictions, one pattern

Use the [pairwise settings](pairwise.md) with all eight combinations allowed. These times are invented to make two explanations agree exactly.

| Resize | Compress | Mipmaps | Seconds |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 6 |
| 0 | 1 | 1 | 10 |
| 1 | 0 | 1 | 10 |
| 1 | 1 | 0 | 6 |

One explanation charges four seconds for mipmaps. Another charges four seconds for a conversion needed when exactly one of resize and compress is on. With neither or both enabled, the second explanation predicts no conversion.

Every time the first explanation predicts a delay, the second does too. Repeating these four rows can tell you how much the times vary. It cannot separate the predictions.

This is **aliasing** in experimental design. The design makes the apparent effect of one factor inseparable from an interaction between two others. An **interaction** means that the effect of changing one setting depends on the level of another. Under the conversion explanation, enabling resize adds four seconds when compression is off and saves four when it’s on.

## Spend the next run where they disagree

Keep resize and compress off. Turn only mipmaps on.

| New run | Mipmap explanation | Conversion explanation |
| --- | ---: | ---: |
| `001` | 10 seconds | 6 seconds |

A reliable result near six would challenge the mipmap-only explanation. It wouldn’t prove the conversion exists. Inspect the operations the importer performed. A result near eight might contradict both simple models.

## From a factory experiment to a build machine

The [NIST engineering statistics handbook](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3343.htm) describes the same ambiguity in a half-sized experiment with three two-level factors. In this small design, flipping every switch in each row supplies the other four rows. Together they give the full table. For larger designs, a [foldover](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3381.htm) can separate some effects without resolving every ambiguity.

Actual timings vary. Keep the input fixed, compare equivalent cache states and vary run order within comparable groups. If every run with mipmaps happens on the second machine, adding more rows may leave you measuring the machines instead.

[Choosing the next observation](questions.md) · [Elapsed time and clocks](time.md) · [Research library](sources.md)
