# BTB Academy, Appendix A: PRD and architecture documents

Files that go with the appendix.

| Path | What |
| --- | --- |
| `docs/postponement/prd.md` | Example PRD: postponing a repayment at MegaLoans, the invented company of the course. |
| `docs/postponement/architecture.md` | Example architecture document that implements that PRD. |
| `templates/prd.md`, `templates/architecture.md` | Empty documents with every section and field. Copy them to `docs/<feature>/`. They fail the check until the placeholders are filled. |
| `tools/check_docs.py` | The machine check. Python 3, standard library only. |

## Use

```
python3 tools/check_docs.py docs/postponement              # check both documents
python3 tools/check_docs.py docs/postponement --trace P-1  # everything tied to one item
python3 tools/check_docs.py docs/postponement --json       # all items as data, for a script or an agent
```

The check exits with code 1 when it finds an error, so it can run in a pull request.

## What the check looks for

In both documents: the header fields, a valid status, no ID used twice, every field of every item filled,
every ID that is named exists, no "TBD" or "TODO" in the text, and no open question in an approved document.

In the PRD: every rule says what the system "shall" do, every rule has an acceptance example and the example
points back, every property comes from a rule and is one of two kinds (see below).

## Invariants and temporal properties

Section "Properties" of both documents has two parts, the two kinds of statement from lesson 2:

| Part | Kind | Says | In the PRD | In the architecture document | Enforced by |
| --- | --- | --- | --- | --- | --- |
| `### Invariants` | `invariant` | what never happens, in any state the system can reach | "never" or "always", no deadline | `G (...)` with no `F` inside, no deadline | a guard on every state change: a transition that refuses, a write checked again, a database constraint |
| `### Temporal properties` | `temporal` | what eventually happens, and by when | "eventually", with `Within` | `G (start => F (end))`, `Deadline` repeats `Within` | a way out of every state that is not final, and a timer |

In the example, P-1 to P-5 are invariants (no long postponement without approval, no second postponement, none
in arrears, never more than 30 days, no false promise). P-6 and P-7 are temporal properties (every request ends,
every approval request is decided). The check fails when a property sits under the wrong part, or when its
statement, formula or deadline does not fit its kind.

## What else the check looks for

In the architecture document: it names the PRD and the PRD version it was written for; every property of the
PRD is there with a formula, a component and a check; the check says it proves that property; every deadline
repeats the PRD; every property holds for any model output; every business rule is covered by a check.
In the state machine: every state and event of a transition exists, every event is used, no final state is
left, every other state has a way out, every state can be reached and can reach a final state.
In the tools: no write tool is open in a state where the model is called.

The check cannot tell whether a rule is right, whether a formula says what the sentence says, or whether a
guard is complete. Those are for the review by people.
