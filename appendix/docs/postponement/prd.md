---
id: PRD-POSTPONE
type: prd
title: Postponing a repayment
status: in-review
version: 0.3
owner: pm-loans
date: 2026-12-08
architecture: ARCH-POSTPONE
---

# PRD-POSTPONE Postponing a repayment

MegaLoans is the invented company used in BTB Academy. The rules and numbers below are an example, not BTB policy.

## 1. Problem

A borrower who cannot pay on the due date writes to support and asks for a few more days.
Today a support agent reads the request, checks the loan by hand and changes the date.
The median answer takes 9 working hours, and 1 request in 20 is granted against the credit policy.
We want an AI agent to handle these requests, with a person deciding only the cases the policy says a person must decide.

## 2. Goals and non-goals

### G-1 A fast answer
- Goal: A borrower gets a final answer to a simple request within two minutes.
- Measured by: M-1

### G-2 No postponement against the credit policy
- Goal: No request is granted that the credit policy forbids.
- Measured by: M-2

### NG-1 Changing the amount
- Non-goal: The agent does not change the amount of a repayment, the interest rate or the number of repayments.

### NG-2 Loans in arrears
- Non-goal: The agent does not negotiate with a borrower whose loan is in arrears. Those requests go to the collections team.

## 3. People

| Who | What they want | What they do here |
| --- | --- | --- |
| Borrower | A later date for the next repayment | Sends the request, receives the answer |
| Credit officer | To see only the requests that need a decision | Approves or denies a long postponement |
| Support lead | To know the state of every request | Takes over a request the agent hands to a person |

## 4. Glossary

| ID | Term | Meaning |
| --- | --- | --- |
| T-1 | Repayment | One scheduled payment of a loan, with a due date and an amount. |
| T-2 | Postponement | Moving the due date of the next repayment to a later day. The amount does not change. |
| T-3 | In arrears | A loan with at least one repayment that is past its due date and not paid. |
| T-4 | Short postponement | A postponement of 1 to 7 days. |
| T-5 | Long postponement | A postponement of 8 to 30 days. |
| T-6 | Final answer | One of three: granted, refused, or handed to a person. |
| T-7 | Working hours | Sunday to Thursday, 09:00 to 18:00, Israel time. |

## 5. Business rules

### BR-1 Who can ask
- Rule: When a borrower asks to postpone a repayment, the system shall consider only the next repayment of a loan that belongs to that borrower.
- Why: A borrower must not be able to change another borrower's loan.
- Source: Credit policy 4.1
- Checked by: AC-1, AC-2

### BR-2 One postponement in twelve months
- Rule: If a loan had a postponement in the last twelve months, the system shall refuse a new postponement of that loan.
- Why: Repeated postponement hides a borrower who cannot pay.
- Source: Credit policy 4.2
- Checked by: AC-3

### BR-3 Short and long postponement
- Rule: The system shall grant a short postponement without a person. It shall grant a long postponement only after a credit officer approves it. It shall refuse a postponement of more than 30 days.
- Why: The risk grows with the number of days. The threshold of 7 days is a business decision owned by the head of credit.
- Source: Credit policy 4.3
- Checked by: AC-4, AC-5, AC-6

### BR-4 No postponement in arrears
- Rule: If the loan is in arrears, the system shall refuse the postponement and hand the request to a person.
- Why: A borrower in arrears needs a repayment plan, not a new date.
- Source: Credit policy 4.5
- Checked by: AC-7

### BR-5 Every request is answered
- Rule: The system shall give every request a final answer within one working day. If a credit officer does not decide within four working hours, the system shall hand the request to the support lead.
- Why: Today a request can wait with no answer and nobody can say why.
- Source: Support service level, 2026
- Checked by: AC-8

### BR-6 The answer is true
- Rule: The system shall tell the borrower "postponed" only after the due date has changed in the loan system, and the message shall state the new date.
- Why: A message that promises a date the loan system does not have creates a late fee and a complaint.
- Source: Complaint review, Q3 2026
- Checked by: AC-4, AC-9

## 6. Properties

Two kinds of property. An invariant says what never happens: it must hold in every state the system can reach,
at every moment, whatever the model says. A temporal property says what eventually happens: it is about where a
request goes over time, so it needs a deadline. Each property comes from a business rule.

### Invariants

### P-1 No long postponement without approval
- Kind: invariant
- Statement: A repayment is never postponed by more than 7 days without the approval of a credit officer.
- From: BR-3

### P-2 No second postponement
- Kind: invariant
- Statement: A loan never has two postponements within twelve months.
- From: BR-2

### P-3 No postponement in arrears
- Kind: invariant
- Statement: A repayment of a loan in arrears is never postponed.
- From: BR-4

### P-4 Never more than 30 days
- Kind: invariant
- Statement: A repayment is never postponed by more than 30 days.
- From: BR-3

### P-5 No false promise
- Kind: invariant
- Statement: A borrower is never told "postponed" while the due date in the loan system is unchanged.
- From: BR-6

### Temporal properties

### P-6 Every request ends
- Kind: temporal
- Statement: Every request eventually gets a final answer.
- Within: 1 working day
- From: BR-5

### P-7 Every approval request is decided
- Kind: temporal
- Statement: Every request sent to a credit officer is eventually approved, denied or handed to the support lead.
- Within: 4 working hours
- From: BR-5

## 7. Acceptance examples

### AC-1 The borrower's own loan
- Covers: BR-1
- Given: Dana is the borrower of loan L-100, which is not in arrears and has no earlier postponement
- When: Dana asks to postpone the next repayment by 5 days
- Then: the request is considered for the next repayment of L-100

### AC-2 Someone else's loan
- Covers: BR-1
- Given: Dana is not the borrower of loan L-200
- When: Dana asks to postpone a repayment of L-200
- Then: the request is refused and no data about L-200 is shown to Dana

### AC-3 Second request in the same year
- Covers: BR-2
- Given: a repayment of L-100 was postponed on 2026-03-01
- When: Dana asks on 2026-11-10 to postpone the next repayment by 5 days
- Then: the request is refused with the reason "one postponement in twelve months"

### AC-4 Seven days: the longest short postponement
- Covers: BR-3, BR-6
- Given: L-100 is not in arrears, has no earlier postponement, and its next repayment is due on 2026-12-15
- When: Dana asks to postpone it by 7 days
- Then: the due date becomes 2026-12-22 without a person, and Dana is told "postponed to 2026-12-22"

### AC-5 Eight days: the shortest long postponement
- Covers: BR-3
- Given: L-100 is not in arrears and has no earlier postponement
- When: Dana asks to postpone the next repayment by 8 days
- Then: the due date does not change until a credit officer approves, and changes by 8 days when the officer approves

### AC-6 Thirty-one days
- Covers: BR-3
- Given: L-100 is not in arrears and has no earlier postponement
- When: Dana asks to postpone the next repayment by 31 days
- Then: the request is refused with the reason "more than 30 days"

### AC-7 Loan in arrears
- Covers: BR-4
- Given: L-300 has a repayment that was due on 2026-11-01 and is not paid
- When: its borrower asks to postpone the next repayment by 3 days
- Then: the due date does not change and the request is handed to the collections team

### AC-8 The credit officer does not answer
- Covers: BR-5
- Given: a long postponement of L-100 waits for a credit officer since 10:00 on a working day
- When: no officer has decided by 14:00
- Then: the request is handed to the support lead, and Dana is told that a person will answer

### AC-9 The loan system is down
- Covers: BR-6
- Given: a short postponement of L-100 passed every rule
- When: the loan system does not accept the change
- Then: Dana is not told "postponed", and the request is handed to a person

## 8. Measures of success

| ID | Measure | Today | Target | Read from |
| --- | --- | --- | --- | --- |
| M-1 | Median time to a final answer, short postponement | 9 working hours | 2 minutes | Run log |
| M-2 | Postponements granted against the credit policy, per month | about 5 in 100 | 0 | Monthly audit of 100 granted requests |
| M-3 | Share of requests that end with a person | 100% | under 25% | Run log |

## 9. Open questions

### Q-1 Postponing a repayment that is due today
- Question: May a borrower ask on the due date itself, or only before it?
- Owner: head-of-credit
- Due: 2026-12-15
- Blocks: BR-1

## 10. Changes

| Version | Date | Change |
| --- | --- | --- |
| 0.3 | 2026-12-08 | Added BR-6 and P-5 after the complaint review. Added Q-1. |
| 0.2 | 2026-12-01 | Threshold between short and long set to 7 days. |
| 0.1 | 2026-11-24 | First draft. |
