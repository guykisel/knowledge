# Pairwise testing: what four runs cover

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/pairwise.md)</span>

A texture importer has three switches: resize, compress and generate smaller copies for distance viewing (mipmaps). Each switch is either off or on. All eight configurations are supported. Which ones should you run first?

## Every pair, but not every triple

**Pairwise testing** exercises every allowed pair of values for every pair of settings. Try these four runs. Zero means off and one means on.

| Run | Resize | Compress | Mipmaps |
| --- | ---: | ---: | ---: |
| A | 0 | 0 | 0 |
| B | 0 | 1 | 1 |
| C | 1 | 0 | 1 |
| D | 1 | 1 | 0 |

Pick any two columns of switches and read down. You’ll find `00`, `01`, `10` and `11` once each. There are three column pairs with four settings apiece. Each run covers one setting for each pair, so four runs cover all twelve. You couldn’t do it in three: the resize and compress columns alone require four distinct rows.

A table with this property is a **covering array** of strength two. The strength counts how many columns you can choose while retaining every combination of values. It says nothing about how many faults you’ll find.

[What counts as 100% coverage?](denominator.md#the-same-question-in-testing "Every pair is present, but half of the complete configurations are missing.")

## Two defects to try

- A crash occurs whenever resizing and compression are both enabled, regardless of mipmaps. Run D exercises that condition.
- The smallest image turns black only when all three switches are on. None of the four runs exercises that condition. If all three are on in the shipping preset, test that preset explicitly.

Even the right row won’t reveal a black image if the check only looks for a crash. Record the effective settings and inspect the result that matters. The [test oracle](oracles.md) is what tells you whether that result is acceptable.

## When a row is impossible

Suppose compression now requires mipmaps. Run D is invalid. Deleting it loses the legal pair resize on and compression on. Replacing it with `111` restores that pair, but now resize on and mipmaps off is absent. Add `100` to cover that case. Check legal pairs against the revised rules rather than quoting the original coverage.

For three cheap switches you might simply run every supported configuration. The table becomes useful when each row consumes scarce device time or when you need a small first pass before a larger run.

[Why the same four rows can mislead a performance investigation](aliasing.md) · [Choosing one more run](questions.md) · [NIST: Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final)
