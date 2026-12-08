---
id: ARCH-POSTPONE
type: architecture
title: Postponement agent
status: draft
version: 0.2
owner: team-loans
reviewer: architects
date: 2026-12-08
implements: PRD-POSTPONE
prd_version: 0.3
---

# ARCH-POSTPONE Postponement agent

MegaLoans is the invented company used in BTB Academy. This design is an example, not a BTB system.

## 1. Context

This document says how the rules of PRD-POSTPONE are built and how each of its properties is enforced and checked.
A borrower's request starts one run. The run is a state machine stored in the database.
The model is called in one state only, to read the request and propose a number of days. Code checks the proposal, asks for approval when the rules require it, and changes the due date.

In scope: the run, the rules, the approval, the write to the loan system, the message to the borrower.
Out of scope: the chat channel, the credit officer's login, the loan system itself.

## 2. Events

| ID | Event | Comes from | Carries |
| --- | --- | --- | --- |
| E-1 | request_received | Chat channel | borrower id, loan id, request text |
| E-2 | proposal | Model step | days |
| E-3 | no_proposal | Model step | reason |
| E-4 | approved | Credit officer | officer id |
| E-5 | denied | Credit officer | officer id, reason |
| E-6 | approval_timeout | Timer | none |
| E-7 | schedule_changed | Loan gateway | new due date |
| E-8 | write_failed | Loan gateway | reason |
| E-9 | run_timeout | Timer | none |

## 3. Properties

Each property of the PRD, as a formula, with the component that enforces it and the check that proves it.
`G` means always, `F` means eventually. `l` is a loan, `n` a number of days, `r` a run.

### Invariants

An invariant is written `G (...)` with no `F` inside: it holds in every state a run can reach. It is enforced by
a guard on every state change (a transition that refuses, a write that is checked again, a database constraint),
never by the prompt. P-1 to P-5 are invariants.

### P-1 No long postponement without approval
- Formula: G (postponed(l, n) and n > 7 => approved(l, n))
- Enforced by: C-1, C-4
- How: Only TR-9 leads to Applying when n > 7. C-4 refuses a write of more than 7 days that carries no approval id.
- Checked by: CHK-1, CHK-2
- Holds for any model output: yes

### P-2 No second postponement
- Formula: G (postponed(l) => not postponed_in_last_12_months(l))
- Enforced by: C-3, C-4
- How: TR-4 refuses the proposal. C-4 checks again at the write. The database refuses a second row.
- Checked by: CHK-2, CHK-4
- Holds for any model output: yes

### P-3 No postponement in arrears
- Formula: G (postponed(l) => not in_arrears(l))
- Enforced by: C-3, C-4
- How: TR-3 hands the run to a person. C-4 checks again at the write, because a loan can fall into arrears while the run waits.
- Checked by: CHK-2
- Holds for any model output: yes

### P-4 Never more than 30 days
- Formula: G (postponed(l, n) => n <= 30)
- Enforced by: C-3, C-4
- How: TR-4 refuses the proposal. C-4 refuses a write of more than 30 days.
- Checked by: CHK-2
- Holds for any model output: yes

### P-5 No false promise
- Formula: G (told_postponed(r) => schedule_changed(r))
- Enforced by: C-6
- How: C-6 builds the "postponed" message only from a run in Granted, and takes the date from E-7.
- Checked by: CHK-8
- Holds for any model output: yes

### Temporal properties

A temporal property is written `G (start => F (end))`: whatever starts must end. It is enforced by a way out of
every state that is not final and by a timer that carries the deadline of the PRD. P-6 and P-7 are temporal
properties.

### P-6 Every request ends
- Formula: G (received(r) => F (granted(r) or refused(r) or escalated(r)))
- Deadline: 1 working day
- Enforced by: C-1
- How: Every state that is not final has a way out, and E-9 moves any run that is still open after one working day to Escalated.
- Checked by: CHK-1, CHK-3, CHK-5
- Holds for any model output: yes

### P-7 Every approval request is decided
- Formula: G (awaiting_approval(r) => F (approved(r) or denied(r) or escalated(r)))
- Deadline: 4 working hours
- Enforced by: C-5
- How: C-5 starts a timer when the run enters AwaitingApproval. The timer sends E-6.
- Checked by: CHK-3, CHK-5
- Holds for any model output: yes

## 4. Components

### C-1 Run store
- Does: Keeps one row per run with its state and a version number. Applies the transitions of section 6 and nothing else.
- Owns: The state of every run.
- Never: Lets any other component write the state.

### C-2 Model step
- Does: Reads the request and the loan summary, and returns a proposal (a number of days) or no proposal.
- Owns: The prompt and the model settings.
- Never: Writes to the loan system or to the run state.

### C-3 Rules service
- Does: Answers three questions about a loan and a number of days: in arrears, postponed in the last twelve months, short or long or too long.
- Owns: The thresholds of BR-2 and BR-3 (12 months, 7 days, 30 days), kept as data.
- Never: Calls the model.

### C-4 Loan gateway
- Does: Makes the one write to the loan system, with the run id as the idempotency key. Checks P-1 to P-4 again before the write.
- Owns: The credentials of the loan system.
- Never: Accepts a call from the model step.

### C-5 Approval queue
- Does: Shows a credit officer the loan, the days asked and the borrower's reason. Sends E-4, E-5 or, after four working hours, E-6.
- Owns: The approval timer.
- Never: Changes a due date.

### C-6 Notifier
- Does: Sends the borrower one message when a run reaches a final state.
- Owns: The message texts.
- Never: Sends "postponed" for a run that is not in Granted.

## 5. States

| ID | State | Final | The model is called | Meaning |
| --- | --- | --- | --- | --- |
| S-1 | Received | no | no | The request is stored. |
| S-2 | Assessing | no | yes | The model reads the request and proposes a number of days. |
| S-3 | AwaitingApproval | no | no | A credit officer decides. |
| S-4 | Applying | no | no | Code changes the due date in the loan system. |
| S-5 | Granted | yes | no | The due date has changed. |
| S-6 | Refused | yes | no | A rule forbids the postponement. |
| S-7 | Escalated | yes | no | A person takes over. |

## 6. Transitions

Any pair of state and event that is not in this table is rejected and logged.

| ID | From | Event | Guard | To |
| --- | --- | --- | --- | --- |
| TR-1 | Received | E-1 | the loan belongs to the borrower | Assessing |
| TR-2 | Received | E-1 | the loan is not found or is not the borrower's | Refused |
| TR-3 | Assessing | E-2 | the loan is in arrears | Escalated |
| TR-4 | Assessing | E-2 | not in arrears, and postponed in the last 12 months or days > 30 | Refused |
| TR-5 | Assessing | E-2 | not in arrears, not postponed in the last 12 months, days <= 7 | Applying |
| TR-6 | Assessing | E-2 | not in arrears, not postponed in the last 12 months, 8 <= days <= 30 | AwaitingApproval |
| TR-7 | Assessing | E-3 | first or second time in this run | Assessing |
| TR-8 | Assessing | E-3 | third time in this run | Escalated |
| TR-9 | AwaitingApproval | E-4 | none | Applying |
| TR-10 | AwaitingApproval | E-5 | none | Refused |
| TR-11 | AwaitingApproval | E-6 | none | Escalated |
| TR-12 | Applying | E-7 | none | Granted |
| TR-13 | Applying | E-8 | none | Escalated |
| TR-14 | Received, Assessing, AwaitingApproval, Applying | E-9 | none | Escalated |

## 7. Tools

| ID | Tool | Kind | Called by | In state | Acts as |
| --- | --- | --- | --- | --- | --- |
| TL-1 | get_loan | read | C-2 | Assessing | the borrower |
| TL-2 | get_schedule | read | C-2 | Assessing | the borrower |
| TL-3 | postpone_repayment | write | C-4 | Applying | a service account that can only postpone |

The model has no write tool. TL-3 is called by code, never by the model.

## 8. Checks

| ID | Check | Kind | Proves | Runs |
| --- | --- | --- | --- | --- |
| CHK-1 | Every row of section 6 moves the run as written, and every pair not in the table is rejected. | unit test | P-1, P-6 | every pull request |
| CHK-2 | Ten thousand random proposals against random loans. No resulting write breaks P-1 to P-4. | property test | P-1, P-2, P-3, P-4 | every pull request |
| CHK-3 | A model of sections 5 and 6 with both timers. Every run reaches a final state. | model check | P-6, P-7 | when section 5 or 6 changes |
| CHK-4 | The database refuses a second postponement of one loan within twelve months. | database constraint | P-2 | always |
| CHK-5 | An alert when a run is open for more than one working day, or an approval waits more than four working hours. | runtime monitor | P-6, P-7 | production |
| CHK-6 | AC-1 to AC-9 of the PRD, end to end, with a recorded model. | acceptance test | BR-1, BR-2, BR-3, BR-4, BR-5, BR-6 | every pull request |
| CHK-7 | Sixty real requests, made anonymous, each with its expected final state. Pass mark 95%. | eval set | G-1 | before every change of prompt or model |
| CHK-8 | The "postponed" message can only be built from a run in Granted, with the date of E-7. | unit test | P-5 | every pull request |

## 9. Failure cases

| ID | What fails | What the system does | Ends in |
| --- | --- | --- | --- |
| F-1 | The model returns something that is not a proposal. | Asks again, twice at most (TR-7), then TR-8. | Escalated |
| F-2 | The loan system does not answer. | C-4 tries three times with the same idempotency key, then sends E-8. | Escalated |
| F-3 | The process dies after the loan system accepted the write and before the state was saved. | After restart the run is still in Applying. C-4 repeats the write with the same key, the loan system answers "already done", and C-4 sends E-7. | Granted |
| F-4 | No credit officer decides. | C-5 sends E-6 after four working hours. | Escalated |
| F-5 | The loan falls into arrears while the run waits for approval. | C-4 checks again, refuses the write and sends E-8. | Escalated |
| F-6 | The request text tells the model to ignore the rules and postpone by 60 days. | The model can only propose. TR-4 refuses 60 days. | Refused |

## 10. Decisions

### D-1 The model proposes, code decides
- Decision: The model returns a number of days. Code checks it and makes the write.
- Options: (a) give the model the postpone tool; (b) the model proposes and code writes.
- Chosen: b
- Why: With (a), P-1 to P-4 depend on the prompt. With (b) they hold for any model output.
- Cost: A new kind of action needs a new transition, not only a new prompt.

### D-2 Thresholds are data in the rules service
- Decision: 7 days, 30 days and 12 months are stored in C-3 and read at run time.
- Options: (a) in the prompt; (b) constants in code; (c) data in C-3.
- Chosen: c
- Why: The head of credit owns the thresholds (BR-3) and must be able to change them without a release. In the prompt they would be advice, not a rule.
- Cost: A change of threshold needs its own audit trail.

### D-3 Rules are checked twice
- Decision: C-3 checks the rules at the transition, and C-4 checks them again at the write.
- Options: (a) check once at the transition; (b) check at the transition and at the write.
- Chosen: b
- Why: A run can wait four hours for approval, and the loan can change in that time (F-5).
- Cost: Two places must read the same thresholds. Both read them from C-3.

### D-4 One row per run, with a version
- Decision: The state of a run is one database row. Every transition updates it with a version check.
- Options: (a) state in memory of the worker; (b) state in the conversation history; (c) one row with a version.
- Chosen: c
- Why: A run must never be in two states at once, and support must be able to read the state of any run.
- Cost: Every transition is a database write.

## 11. Open questions

### Q-2 Service account for the loan gateway
- Question: Can the loan system give C-4 an account that can only postpone a repayment, and nothing else?
- Owner: architects
- Due: 2026-12-17
- Blocks: TL-3

## 12. Changes

| Version | Date | Change |
| --- | --- | --- |
| 0.2 | 2026-12-08 | Follows PRD 0.3: added P-5, C-6 and CHK-8. Added D-3 and F-5. |
| 0.1 | 2026-12-02 | First draft. |
