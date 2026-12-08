---
id: ARCH-<NAME>
type: architecture
title: <title>
status: draft
version: 0.1
owner: <team>
reviewer: architects
date: <yyyy-mm-dd>
implements: PRD-<NAME>
prd_version: <version of the PRD this was written for>
---

# ARCH-<NAME> <title>

## 1. Context

<What this design does. What is in scope. What is out of scope.>

## 2. Events

| ID | Event | Comes from | Carries |
| --- | --- | --- | --- |
| E-1 | <event> | <sender> | <data> |

## 3. Properties

`G` means always, `F` means eventually.

### Invariants

An invariant is written `G (...)` with no `F` inside and is enforced by a guard on every state change.

### P-1 <same title as in the PRD>
- Formula: G (<bad thing> => <condition>)
- Enforced by: C-1
- How: <one or two sentences>
- Checked by: CHK-1
- Holds for any model output: yes

### Temporal properties

A temporal property is written `G (<start> => F (<end>))` and is enforced by a timer with the deadline of the PRD.

### P-2 <same title as in the PRD>
- Formula: G (<start> => F (<end>))
- Deadline: <the "Within" of the PRD>
- Enforced by: C-1
- How: <one or two sentences>
- Checked by: CHK-1
- Holds for any model output: yes

## 4. Components

### C-1 <name>
- Does: <what it does>
- Owns: <the data or decision it alone owns>
- Never: <what it must not do>

## 5. States

| ID | State | Final | The model is called | Meaning |
| --- | --- | --- | --- | --- |
| S-1 | <State> | no | no | <meaning> |
| S-2 | <State> | yes | no | <meaning> |

## 6. Transitions

Any pair of state and event that is not in this table is rejected and logged.

| ID | From | Event | Guard | To |
| --- | --- | --- | --- | --- |
| TR-1 | <State> | E-1 | <condition or none> | <State> |

## 7. Tools

| ID | Tool | Kind | Called by | In state | Acts as |
| --- | --- | --- | --- | --- | --- |
| TL-1 | <tool> | read | C-1 | <State> | <whose permissions> |

## 8. Checks

| ID | Check | Kind | Proves | Runs |
| --- | --- | --- | --- | --- |
| CHK-1 | <what is checked> | unit test | P-1, P-2, BR-1 | every pull request |

## 9. Failure cases

| ID | What fails | What the system does | Ends in |
| --- | --- | --- | --- |
| F-1 | <failure> | <reaction> | <final state> |

## 10. Decisions

### D-1 <title>
- Decision: <what was decided>
- Options: (a) <option>; (b) <option>.
- Chosen: <letter>
- Why: <reason>
- Cost: <what the choice costs>

## 11. Open questions

### Q-1 <title>
- Question: <what is not known>
- Owner: <who answers>
- Due: <yyyy-mm-dd>
- Blocks: C-1

## 12. Changes

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | <yyyy-mm-dd> | First draft. |
