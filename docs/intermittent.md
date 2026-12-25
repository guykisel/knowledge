# Intermittent failures: what a passing rerun tells you

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/intermittent.md)</span>

An **intermittent failure** appears on some attempts but not others under apparently similar conditions. A label printer cuts off the last line of an address once, then prints the same order correctly. The good label gets the parcel out the door. It doesn’t explain the bad one.

## Ten chances to miss a failure

Suppose each print has a 10% chance of showing the defect, independently of every other print. This is a hypothetical model. The chance of missing the defect on every one of ten prints is `0.9` multiplied by itself ten times, about **35%**.

| Independent attempts | Probability of seeing the defect at least once |
| ---: | ---: |
| 1 | 10% |
| 5 | 41% |
| 10 | 65% |
| 29 | 95% |

For a fixed per-attempt probability `p`, the calculation is `1 − (1 − p)ⁿ` for `n` independent attempts. It doesn’t let you infer a particular failure rate from a single bad label. Twenty-nine is an example, not a retry policy.

## Change the unit of repetition

Now suppose one in ten rolls of paper is too narrow, and every print on a narrow roll clips the address. Ten labels from one randomly chosen roll give only a 10% chance of encountering a narrow roll. Ten independently chosen rolls give about 65%. The number of labels is identical.

In the pure roll-width model, a bad label followed by a good one on the same roll under identical conditions contradicts the model. That observation is useful. Check what actually changed: template, printer, paper feed or the text sent to the device.

## Apply it to a test suite

Ten reruns on a worker that keeps its cache explore different conditions from ten fresh starts. If the failure requires a specific test to run first, retrying the failing test alone may eliminate the triggering condition altogether.

Save the original order, seed, versions and relevant state before resetting anything. Reproduce the original sequence, then vary one suspected condition. Separate a successful recovery from evidence that a correction worked. If the next step is [bisection](bisect.md), decide what counts as an inconclusive result before you start classifying revisions.

[Choosing what to repeat](questions.md) · [Retries and duplicate effects](retries.md) · [Probability model and practitioner account](sources.md)
