---
id: PRD-<NAME>
type: prd
title: <title>
status: draft
version: 0.1
owner: <pm>
date: <yyyy-mm-dd>
architecture: ARCH-<NAME>
---

# PRD-<NAME> <title>

## 1. Problem

<What hurts today, for whom, with one number.>

## 2. Goals and non-goals

### G-1 <title>
- Goal: <what will be true afterwards>
- Measured by: M-1

### NG-1 <title>
- Non-goal: <what this work will not do>

## 3. People

| Who | What they want | What they do here |
| --- | --- | --- |
| <role> | <need> | <action> |

## 4. Glossary

| ID | Term | Meaning |
| --- | --- | --- |
| T-1 | <term> | <one meaning> |

## 5. Business rules

### BR-1 <title>
- Rule: When <event>, the system shall <response>.
- Why: <reason>
- Source: <policy, law, decision>
- Checked by: AC-1

## 6. Properties

### P-1 <title>
- Kind: never
- Statement: <what must never happen>
- From: BR-1

### P-2 <title>
- Kind: eventually
- Statement: <what must eventually happen>
- Within: <deadline>
- From: BR-1

## 7. Acceptance examples

### AC-1 <title>
- Covers: BR-1
- Given: <a named person, a date, a number>
- When: <one action>
- Then: <the expected result>

## 8. Measures of success

| ID | Measure | Today | Target | Read from |
| --- | --- | --- | --- | --- |
| M-1 | <measure> | <value> | <value> | <source> |

## 9. Open questions

### Q-1 <title>
- Question: <what is not known>
- Owner: <who answers>
- Due: <yyyy-mm-dd>
- Blocks: BR-1

## 10. Changes

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | <yyyy-mm-dd> | First draft. |
