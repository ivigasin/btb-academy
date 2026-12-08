# BTB Academy, Appendix A: PRD and architecture documents

Files that go with the appendix.

| Path | What |
| --- | --- |
| `docs/postponement/prd.md` | Example PRD: postponing a repayment at MegaLoans, the invented company of the course. |
| `docs/postponement/architecture.md` | Example architecture document that implements that PRD. |
| `templates/prd.md`, `templates/architecture.md` | Empty documents with every section and field. Copy them to `docs/<feature>/`. They fail the check until the placeholders are filled. |
| `tools/check_docs.py` | The machine check. Python 3, standard library only. |
| `tools/prompt-builder.html` | The prompt builder as a page: open it in a browser. No server, nothing leaves the page. |
| `tools/prompts.py` | The same prompts on the command line, and the script that builds the page. |

## Use

```
python3 tools/check_docs.py docs/postponement              # check both documents
python3 tools/check_docs.py docs/postponement --trace P-1  # everything tied to one item
python3 tools/check_docs.py docs/postponement --json       # all items as data, for a script or an agent
```

The check exits with code 1 when it finds an error, so it can run in a pull request. A folder with only prd.md is checked
as a PRD alone, so the product manager can run the check before the architecture document exists.

## Prompts for the PM and the architect

The documents are usually drafted by an AI agent. The prompt builder asks what you know and writes the prompt:
the task, your answers, how to write the document, the template, and the rules of the check. What you leave
empty becomes an open question in the document, not a guess.

| Tab or command | Who | Makes a prompt for |
| --- | --- | --- |
| PRD, `prd` | Product manager | `prd.md`, with the invariants and temporal properties from your rules, and the ones you did not list |
| Architecture, `architecture` | Architect | `architecture.md` from the PRD: every invariant enforced in code and proved by a check |
| Review, `review` | Either | A list of findings for the review meeting: what the check cannot see |

Open `tools/prompt-builder.html`, choose the tab, and press "Fill in the example" to see the postponement case.
Answers stay in your browser between visits. On the command line:

```
python3 tools/prompts.py prd                              # asks the questions, prints the prompt
python3 tools/prompts.py architecture --out prompt.md     # writes the prompt to a file
python3 tools/prompts.py review --example --copy          # the example, copied to the clipboard
python3 tools/prompts.py html                             # rebuild the page after a template or this README changes
```

Then give the prompt to Claude or to an agent that works in this repository, save its answer as
`docs/<feature>/prd.md` or `architecture.md`, and run the check.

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
