# Testing an analogy

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/knowledge/edit/main/docs/analogies.md)</span>

A puzzle designer asks whether using a key on the wrong door can make a level impossible to finish. An equipment desk can ask the same question about lending a tool.

## Map the choices first

A workshop has two cutters. One can cut either paper or fabric. The other can cut only paper. Two customers need to borrow cutters for the same afternoon. The first asks for a paper cutter.

| First choice | Can the first customer work? | Can a later fabric customer work? |
| --- | --- | --- |
| Lend the general-purpose cutter | Yes | No |
| Lend the paper-only cutter | Yes | Yes |

Both choices satisfy the request in front of the desk. They leave different options for the next person. The useful feature shared with the puzzle is the effect of an allowed choice on later possibilities.

## Look for the difference that breaks the prediction

The designer may know exactly which doors a player must open. The workshop may never receive a fabric request. If the paper cutter is slow or unreliable, reserving the other one has a cost. Try a day with only paper customers before turning this example into a rule.

The comparison suggests **reachability** as a question: starting from a given state, is there an allowed sequence of actions that reaches the goal? For a small example, enumerate the choices. For software, [Hypothesis stateful testing](https://hypothesis.readthedocs.io/en/latest/stateful.html) can generate sequences of operations and check conditions along the way. A successful sample doesn’t exhaust the possible sequences.

A [route planner](oracles.md) provides another example. Adding an option can’t delay the earliest possible arrival, but it can change which trip is cheapest. Name the goal before borrowing a rule.

## A second application

Choose a [rollback procedure](recovery.md). Write down what it must preserve. Walk through the upgrade one step at a time and ask after each step whether that goal is still reachable. If the answer changes, identify the action that changed it. Check whether an independent recovery route was left out of the model.

[Choosing a useful observation](questions.md) · [Comparing policies without assuming they work alike](policy.md)
