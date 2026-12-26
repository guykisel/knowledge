# When an automatic fix skips a check

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/repair.md)</span>

An animation preview needs the first frame. An importer needs the first frame **and** a guarantee that the rest of the clip can be read. Both can start with the same Python function:

```python
def first(frames):
    return list(frames)[0]
```

If `frames` is a generator, building the list reads the whole clip. Ruff’s [RUF015](https://docs.astral.sh/ruff/rules/unnecessary-iterable-allocation-for-first-element/) suggests `next(iter(frames))`. For a preview, that saves reading the rest. For the importer, it removes the only check on the rest of the clip.

## Put the error second

Use a fresh generator on each call. This stand-in for a decoder raises an error when it reaches a broken frame:

```python
def decode(names):
    for name in names:
        if name == "bad":
            raise ValueError("invalid frame")
        yield name


print(first(decode(["idle", "bad"])))
```

Save just the `first` function in `clip.py`. To see the proposed change without writing it back, run these commands with a disposable copy:

```console
ruff check --isolated --no-cache --select RUF015 --fix --no-unsafe-fixes - < clip.py
ruff check --isolated --no-cache --select RUF015 --fix --unsafe-fixes - < clip.py
```

These commands use shell input redirection. In PowerShell, pipe `Get-Content -Raw clip.py` into each command instead of using `< clip.py`.

On Windows, Ruff 0.17.8 left the original alone in the first run and reported an outstanding finding. The second run returned the replacement and exited successfully. A further fix pass left that replacement unchanged. Ruff explicitly marks this fix **unsafe** because it changes iteration and can change the exception on empty input.

Here’s what happened when the two expressions ran on CPython 3.12.9:

| Frames | Build the list | Read one item |
| --- | --- | --- |
| `idle`, `jump` | `idle` | `idle` |
| `bad`, `jump` | `ValueError` | `ValueError` |
| `idle`, `bad` | `ValueError` | `idle` |
| `idle` | `idle` | `idle` |
| Empty | `IndexError` | `StopIteration` |

A valid clip and a broken first frame both make reasonable tests. Neither distinguishes the two implementations by result. Moving the error one position does.

## Keep validation without keeping the list

For the importer, make the second job explicit. Remember the first frame and finish reading the iterator:

```python
def first_checked(frames):
    it = iter(frames)
    try:
        head = next(it)
    except StopIteration:
        raise IndexError("empty clip") from None
    for _ in it:
        pass
    return head
```

This version matched the original return value or exception type on all five inputs. It still pays for decoding every valid frame. It changes the empty-input error message and assumes a finite clip. If another stage already validates the entire clip, test that handoff before requiring a second full read.

## When should a coding agent try again?

Run the required checks. Before asking for another edit, decide what a new check would establish. In this example, a clean lint run shows that the pattern is gone. A second identical run cannot tell the agent whether it is editing a preview or an importer. A [test oracle](oracles.md) for the importer can: the broken second frame must prevent import.

To compare repair strategies, give them the same starting edit. Count broken cases repaired, working cases damaged and the work spent checking. Keep a no-edit comparison. An extra verification step can be useful even if its best result is to reject a proposed change.

The [verification-loop study](sources.md#checking-answers-without-a-complete-reference-result) compares checking and repair in agent workflows. The clip example uses a real linter and a synthetic decoder, without a game engine or a language model. It demonstrates a difference in behavior, not how often coding agents make this mistake.
