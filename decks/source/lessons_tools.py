"""Six BTB Academy lessons on logic tools. MegaLoans is a fictional peer-to-peer lending product.

Code status when the decks were built:
  Prolog   run on SWI-Prolog 10.1.21
  Datalog  rules run in SWI-Prolog with tabling; the Souffle file itself was not run
  OPA      run on OPA 1.23.0 (Rego v1)
  Z3       run on Z3 5.5.0 (Python API)
  Alloy 6  not run
  Lean 4   not run
"""

SERIES = "Logic tools · 90 minutes"
TOOLS = ["Prolog", "Datalog", "OPA", "Z3", "Alloy 6", "Lean 4"]
SECTIONS = [
    "The opening failure and the question it raises.",
    "What the tool is, two code examples, and where it fits.",
    "The team exercise.",
    "Debrief: the takeaways and the questions for BTB.",
]
PAIRS = "Pairs, one laptop. Remote: one person shares the screen."

MAP_ROWS = [
    ["Prolog", "Can this be derived from the rules?", "Yes, with the values, found by search"],
    ["Datalog", "What follows from these facts?", "Every answer, and it always stops"],
    ["OPA", "Is this request allowed?", "A decision as JSON"],
    ["Z3", "Is there an input that breaks this rule?", "An example, or “none exists”"],
    ["Alloy 6", "Can this design reach a bad state?", "A counterexample, within a size"],
    ["Lean 4", "Is this true for every input?", "A proof the machine has checked"],
]


def meta(n, title, question):
    return {
        "n": n, "dir": f"T{n}", "title": title, "question": question,
        "deck_title": f"BTB Academy Tools {n}: {title}",
        "cover_eyebrow": f"BTB Academy · Tool lesson {n} of 6",
        "series_line": SERIES, "tag": f"Tools {n}", "mono": True, "sections_desc": SECTIONS,
    }


def tool_map(n):
    return {"id": "map", "kind": "table", "eyebrow": "Where this lesson sits", "title": "Six tools, six questions",
            "headers": ["Tool", "You ask", "It answers"], "widths": [16, 42, 42], "rows": MAP_ROWS, "hot": n - 1,
            "note": f"This lesson: {TOOLS[n - 1]}, the highlighted row.",
            "notes": "Minutes 45 to 50. One minute per row is too much: read the two columns for this lesson's tool and its neighbours, and move on."}


RAN = "Minutes 20 to 45. This code was run when the deck was built, on {v}. Type it live if you can; the output on the slide is what it printed."
NOT_RUN = "Minutes 20 to 45. This code was NOT run when the deck was built: {why}. Run it before the lesson and correct the slide if the tool disagrees."

LESSONS = [
    # ------------------------------------------------------------------ 1 Prolog
    {
        **meta(1, "Prolog: rules you can query", "Can a business rule be written once and asked in every direction?"),
        "slides": [
            {"id": "cover", "kind": "cover"},
            {"id": "failure", "kind": "failure", "title": "One rule, three copies",
             "steps": [
                 "“Who is exposed to whom” is coded in the MegaLoans backend, in a report query and in an operations spreadsheet.",
                 "The rule changes. Two of the three copies are updated.",
                 "Risk and operations now give different answers about the same lender.",
             ],
             "ask": "Where does the rule itself live?"},
            {"id": "question", "kind": "statement", "eyebrow": "The question",
             "text": "Can a business rule be written once and asked in every direction?",
             "sub": "Prolog stores the rule as data and searches for the answers."},
            {"id": "what", "kind": "cards", "eyebrow": "The tool", "title": "What Prolog is",
             "cards": [
                 ("You write", "Facts and rules. A rule says that one thing is true if other things are true."),
                 ("It does", "Searches for values that make your question true. It tries the rules in order and backtracks."),
                 ("You get", "Every answer it can derive, one at a time, with the values filled in."),
             ]},
            {"id": "code1", "kind": "code", "eyebrow": "Facts, a rule, two questions", "title": "The smallest example", "comment": "%",
             "code": """
funded(avi, loan1).
funded(noa, loan1).
funded(dana, loan2).
borrower(loan1, dana).
borrower(loan2, omer).

exposed(Lender, Who) :-
    funded(Lender, Loan),
    borrower(Loan, Who).

?- exposed(avi, Who).  % Who = dana
?- exposed(Who, dana).  % Who = avi ; Who = noa
""",
             "points": [
                 ("Facts", "Five lines of data: who funded which loan, and who borrowed it."),
                 ("Rule", "Read “:-” as “if” and the comma as “and”. Capital letters are variables."),
                 ("Both directions", "One rule answers “who is avi exposed to?” and “who is exposed to dana?”."),
             ],
             "notes": RAN.format(v="SWI-Prolog 10.1.21")},
            {"id": "code2", "kind": "code", "eyebrow": "MegaLoans", "title": "A search through a state machine", "comment": "%",
             "code": """
step(requested, approved).
step(requested, rejected).
step(approved, paid_out).
step(requested, paid_out).  % the bug

path(S, S, [S]).
path(S, T, [S|Rest]) :-
    step(S, Next), path(Next, T, Rest).

skips_approval(P) :-
    path(requested, paid_out, P),
    \\+ member(approved, P).
""",
             "points": [
                 ("The model", "Four transitions of a payout. One of them should not be there."),
                 ("The question", "?- skips_approval(P).   Read “\\+” as “it cannot be shown that”."),
                 ("The answer", "P = [requested, paid_out]. Prolog returns the path itself, as a list."),
             ],
             "notes": RAN.format(v="SWI-Prolog 10.1.21") + " The query skips_approval(P) returned exactly one path."},
            {"id": "fit", "kind": "cards", "eyebrow": "In a system", "title": "Where Prolog fits",
             "cards": [
                 ("Use it for", "Rules with many cases and exceptions: eligibility, pricing, routing. Small searches and plans."),
                 ("Do not use it for", "Large data sets, or rules where the order of the clauses must not matter."),
                 ("The trap", "The search order is part of the program. A rule that calls itself first can run for ever."),
             ]},
            tool_map(1),
            {"id": "exercise", "kind": "exercise", "eyebrow": "Try it · 20 minutes", "title": "Change the rules", "teams": PAIRS,
             "case": "Open swish.swi-prolog.org and type in the state-machine example.",
             "steps": ["Run ?- skips_approval(P). and read the answer.",
                       "Remove the bug and run it again.",
                       "Add a “cancelled” state that every other state can reach.",
                       "Ask for every path from “requested” to “cancelled”."],
             "output": "The changed program and the answers to steps 2 and 4. Two teams present.",
             "notes": "Minutes 50 to 70. Expected: step 2 answers false. Step 4 is ?- path(requested, cancelled, P). The number of paths depends on which states they connected to “cancelled”."},
            {"id": "takeaways", "kind": "takeaways", "title": "Three things to keep",
             "items": ["A rule written as data can be asked in every direction.",
                       "Prolog answers by search, and returns the values that make the question true.",
                       "The search order matters. Datalog removes that problem, and some of the power."]},
            {"id": "btb", "kind": "btb", "title": "Three questions for us",
             "questions": ["Which BTB rule exists in more than one copy today?",
                           "Which of our rule sets has more exceptions than rules?",
                           "Who would read a rule file: developers only, or product and compliance too?"],
             "next": "Next tool lesson: Datalog."},
        ],
    },
    # ------------------------------------------------------------------ 2 Datalog
    {
        **meta(2, "Datalog: recursive queries that stop", "How do you ask a recursive question of your data and know it will finish?"),
        "slides": [
            {"id": "cover", "kind": "cover"},
            {"id": "failure", "kind": "failure", "title": "The circle nobody queried",
             "steps": [
                 "Avi lends to Dana, Dana lends to Omer, Omer lends to Avi. Each loan passes the MegaLoans exposure check.",
                 "The check is one SQL join. It sees direct exposure only.",
                 "One default now hits all three. The circle was in the data the whole time.",
             ],
             "ask": "Which query would have found it?"},
            {"id": "question", "kind": "statement", "eyebrow": "The question",
             "text": "How do you ask a recursive question and know it will finish?",
             "sub": "Datalog is Prolog made smaller: facts and rules, no search order, a guaranteed end."},
            {"id": "what", "kind": "cards", "eyebrow": "The tool", "title": "What Datalog is",
             "cards": [
                 ("You write", "Facts and rules, as in Prolog, but with plain values only: no lists and no nested terms."),
                 ("It does", "Applies every rule to the facts, again and again, until nothing new appears."),
                 ("You get", "The complete set of answers. The order of the rules does not change it, and it always stops."),
             ]},
            {"id": "code1", "kind": "code", "eyebrow": "Recursion", "title": "Find the circle", "comment": "//",
             "code": """
.decl exposed(a: symbol, b: symbol)
.decl reaches(a: symbol, b: symbol)
.decl circular(a: symbol)
.output circular

exposed("avi", "dana"). exposed("dana", "omer").
exposed("omer", "avi"). exposed("noa", "dana").

reaches(A, B) :- exposed(A, B).
reaches(A, C) :- reaches(A, B), exposed(B, C).
circular(A) :- reaches(A, A).
""",
             "points": [
                 ("Dialect", "This is Soufflé. Datalog has no single standard, so every engine differs a little."),
                 ("Recursion", "reaches is defined by itself. Plain Prolog loops on this data. Datalog stops."),
                 ("Output", "circular: avi, dana, omer. Not noa: nobody lends to noa."),
             ],
             "notes": "Minutes 20 to 45. The rules and the output were checked in SWI-Prolog 10.1.21 with tabling when the deck was built. The Soufflé file itself was NOT run: run it before the lesson and correct the slide if Soufflé disagrees."},
            {"id": "code2", "kind": "code", "eyebrow": "Negation", "title": "Four eyes, checked on the audit log", "comment": "//",
             "code": """
.decl executed(p: symbol)
.decl approved(p: symbol, who: symbol)
.input executed
.input approved
.decl two_approvers(p: symbol)
.decl violation(p: symbol)
.output violation

two_approvers(P) :-
    approved(P, A), approved(P, B), A != B.
violation(P) :-
    executed(P), !two_approvers(P).
""",
             "points": [
                 ("Input", "The facts are read from files, for example an export of the audit log."),
                 ("Negation", "“!” means “cannot be derived”. Two approvals by one person do not count."),
                 ("Result", "p1 approved by two people, p2 twice by one person, p3 by nobody: p2 and p3."),
             ],
             "notes": "Minutes 20 to 45. The rules and the result were checked in SWI-Prolog 10.1.21 when the deck was built. The Soufflé file itself was NOT run: run it before the lesson."},
            {"id": "fit", "kind": "cards", "eyebrow": "In a system", "title": "Where Datalog fits",
             "cards": [
                 ("Use it for", "Questions over relations that need a chain: ownership, exposure, reachability, access paths."),
                 ("Where you meet it", "Soufflé for program analysis, the query language of Datomic, and CodeQL, whose language is based on Datalog."),
                 ("Do not use it for", "Logic that is mostly arithmetic, or anything that must build new structures while it runs."),
             ]},
            tool_map(2),
            {"id": "exercise", "kind": "exercise", "eyebrow": "Read it · 20 minutes", "title": "Predict the output",
             "case": "The exposure rules from this lesson, on paper. The presenter runs them afterwards.",
             "steps": ["Add a fact: noa lends to avi. Who is circular now?",
                       "Add one fact that makes noa circular.",
                       "Write a rule for “A and B are exposed to each other”.",
                       "Write the circular query in SQL. How long is it?"],
             "output": "Answers to steps 1 to 3 and the SQL from step 4. Two teams present.",
             "notes": "Minutes 50 to 70. Checked answers: step 1, still avi, dana and omer, because nobody lends to noa. Step 2, any fact where someone in the circle lends to noa, for example exposed(\"omer\", \"noa\"). Step 3, mutual(A, B) :- reaches(A, B), reaches(B, A). Step 4 needs a recursive common table expression."},
            {"id": "takeaways", "kind": "takeaways", "title": "Three things to keep",
             "items": ["Datalog computes every consequence of the facts, and it always stops.",
                       "Recursion is one more rule, not a special feature of the query.",
                       "It is a query language. The decision still has to be enforced somewhere."]},
            {"id": "btb", "kind": "btb", "title": "Three questions for us",
             "questions": ["Which BTB question needs a chain: ownership, exposure, permissions?",
                           "Which of our reports stops at one level because recursion was hard?",
                           "Could our audit log answer “who could have done this?”"],
             "next": "Next tool lesson: OPA."},
        ],
    },
    # ------------------------------------------------------------------ 3 OPA
    {
        **meta(3, "OPA: one place for “is this allowed?”", "Where does the decision “is this allowed?” live?"),
        "slides": [
            {"id": "cover", "kind": "cover"},
            {"id": "failure", "kind": "failure", "title": "The check was in four services",
             "steps": [
                 "“A fee waiver over the limit needs an approver” is coded in four MegaLoans services.",
                 "A fifth caller appears: an agent with a waive_fee tool. Nobody adds the check to its gateway.",
                 "The agent waives a fee that no employee could have waived.",
             ],
             "ask": "Who owned that rule?"},
            {"id": "question", "kind": "statement", "eyebrow": "The question",
             "text": "Where does the decision “is this allowed?” live?",
             "sub": "With OPA it lives in one place, in a policy that people can read."},
            {"id": "what", "kind": "cards", "eyebrow": "The tool", "title": "What OPA is",
             "lead": "OPA stands for Open Policy Agent.",
             "cards": [
                 ("You write", "Policy in Rego, a rule language inspired by Datalog, plus data such as limits and roles."),
                 ("It does", "Takes a JSON input that describes a request and evaluates the policy against it."),
                 ("You get", "A JSON decision. OPA does not act: the caller enforces what it says."),
             ]},
            {"id": "code1", "kind": "code", "eyebrow": "Rego", "title": "Allow, with a default of no", "comment": "#",
             "code": """
package megaloans.tools

default allow := false

allow if {
    input.tool == "postpone_repayment"
    input.days <= 30
}

allow if {
    input.tool == "waive_fee"
    input.amount <= data.limits.waive_fee
    input.approved_by != input.requested_by
}
""",
             "points": [
                 ("Default", "Anything that no rule allows is denied."),
                 ("Or", "Two rules with one name: either one is enough. Lines inside a rule mean “and”."),
                 ("Missing data", "A waiver with no approved_by matches no rule, so it is denied."),
             ],
             "notes": RAN.format(v="OPA 1.23.0, Rego v1 syntax") + " With the limit at 50: postpone 14 days, true; postpone 45 days, false; waive 40 with no approver, false; waive 40 approved by someone else, true; approved by the requester, false."},
            {"id": "code2", "kind": "code", "eyebrow": "Rego", "title": "Deny, with reasons", "comment": "#",
             "code": """
deny contains msg if {
    input.tool == "waive_fee"
    input.amount > data.limits.waive_fee
    msg := "fee waiver is over the limit"
}

deny contains msg if {
    input.tool == "waive_fee"
    not input.approved_by
    msg := "fee waiver needs an approver"
}
""",
             "points": [
                 ("A set", "deny collects the message of every rule that matches."),
                 ("Result", "A waiver of 80 with no approver, limit 50: both messages come back."),
                 ("Tests", "Rules named test_… run with “opa test”. Policy gets unit tests, like code."),
             ],
             "notes": RAN.format(v="OPA 1.23.0, Rego v1 syntax") + " Three tests written for these rules passed with opa test."},
            {"id": "fit", "kind": "cards", "eyebrow": "In a system", "title": "Where OPA fits",
             "cards": [
                 ("Use it for", "Authorisation and guardrails shared by many callers: APIs, pipelines, the tool gateway of an agent."),
                 ("How it runs", "As a sidecar or a service that the caller queries, or as a library inside a Go program."),
                 ("Do not use it for", "Business workflows, or decisions that need data OPA cannot be given at decision time."),
             ]},
            tool_map(3),
            {"id": "exercise", "kind": "exercise", "eyebrow": "Try it · 20 minutes", "title": "Change the policy", "teams": PAIRS, "small": True,
             "case": "Open play.openpolicyagent.org, set the Rego version to v1 and type in the allow rules. Put {\"limits\": {\"waive_fee\": 50}} in the data panel.",
             "steps": ["Send a waiver of 40 with no approver. Read the decision.",
                       "Add an approver who is also the requester. Explain the decision.",
                       "Add a rule: postponing more than 30 days is allowed with an approver.",
                       "Write one input that must be denied, and check that it is."],
             "output": "The new rule and three inputs with their decisions. Two teams present.",
             "notes": "Minutes 50 to 70. Expected: step 1 false, step 2 false because the approver equals the requester. Step 3 is a third allow rule with input.days > 30 and an approved_by check."},
            {"id": "takeaways", "kind": "takeaways", "title": "Three things to keep",
             "items": ["The decision lives in one place. Every caller asks, and nobody copies the rule.",
                       "Default deny: what no rule allows does not happen.",
                       "OPA decides and the caller enforces. An agent’s tool gateway is one more caller."]},
            {"id": "btb", "kind": "btb", "title": "Three questions for us",
             "questions": ["Which BTB rule is enforced in more than one service today?",
                           "Who should be able to read our policies: engineers, compliance, a bank partner?",
                           "What would our first agent’s tool gateway ask a policy service?"],
             "next": "Next tool lesson: Z3."},
        ],
    },
    # ------------------------------------------------------------------ 4 Z3
    {
        **meta(4, "Z3: find the input that breaks the rule", "How do you find the one input you did not think of?"),
        "slides": [
            {"id": "cover", "kind": "cover"},
            {"id": "failure", "kind": "failure", "title": "Two readings, both tested",
             "steps": [
                 "Two MegaLoans services check a withdrawal. One compares it with the balance. The other adds pending deposits.",
                 "Both have tests. Every test uses a wallet with no pending deposits.",
                 "In production the two services disagree about the same withdrawal.",
             ],
             "ask": "Which test input would have shown it?"},
            {"id": "question", "kind": "statement", "eyebrow": "The question",
             "text": "How do you find the one input you did not think of?",
             "sub": "A solver does not run your tests. It looks for an input that makes two formulas differ."},
            {"id": "what", "kind": "cards", "eyebrow": "The tool", "title": "What Z3 is",
             "lead": "Z3 is an SMT solver: it decides whether a set of constraints can be satisfied.",
             "cards": [
                 ("You write", "Unknowns and constraints over integers, reals, booleans, bit-vectors, strings and arrays."),
                 ("It does", "Searches for values that satisfy all the constraints together."),
                 ("You get", "“sat” with an example, “unsat” when no values exist, or “unknown” when it gives up."),
             ]},
            {"id": "code1", "kind": "code", "eyebrow": "Python API", "title": "Find the disagreement", "comment": "#",
             "code": """
from z3 import *

balance, pending, x = Ints("balance pending x")
allow_a = x <= balance  # reading A
allow_b = x <= balance + pending  # reading B

s = Solver()
s.add(balance >= 0, pending >= 0, x > 0)
s.add(allow_a != allow_b)  # they disagree
print(s.check())  # sat
print(s.model())
# [balance = 0, pending = 1, x = 1]
""",
             "points": [
                 ("Unknowns", "balance, pending and x are symbols, not numbers."),
                 ("The question", "Is there a wallet where the two readings give different answers?"),
                 ("The answer", "sat: balance 0, pending 1, withdraw 1. That is the missing test."),
             ],
             "notes": RAN.format(v="Z3 5.5.0 with the z3-solver Python package") + " Another Z3 version may print a different example; any example it prints is a valid missing test."},
            {"id": "code2", "kind": "code", "eyebrow": "Python API", "title": "Show that a step keeps the invariant", "comment": "#",
             "code": """
a, b, x = Ints("a b x")
a2, b2 = a - x, b + x  # the transfer
post = And(a2 >= 0, a2 + b2 == a + b)

pre = And(a >= 0, b >= 0, x > 0, x <= a)
prove(Implies(pre, post))  # proved

weak = And(a >= 0, b >= 0, x > 0)  # forgot x <= a
prove(Implies(weak, post))  # counterexample
# [b = 0, a = 0, x = 1]
""",
             "points": [
                 ("No counterexample", "prove looks for an input that breaks the claim. None exists, so it holds for all integers."),
                 ("Weaker precondition", "Without x <= a the solver finds a = 0, x = 1: a negative balance."),
                 ("Scope", "This is about the formula. It says nothing about your service code."),
             ],
             "notes": RAN.format(v="Z3 5.5.0 with the z3-solver Python package")},
            {"id": "fit", "kind": "cards", "eyebrow": "In a system", "title": "Where Z3 fits",
             "cards": [
                 ("Use it for", "Checking rule sets and configurations: contradictions, gaps, two versions that must agree."),
                 ("Where you meet it", "Inside other tools. AWS analyses access policies with SMT solvers, in an engine called Zelkova."),
                 ("Limits", "Some questions are too hard: the answer is “unknown”, or it runs for a long time. Keep formulas small."),
             ]},
            tool_map(4),
            {"id": "exercise", "kind": "exercise", "eyebrow": "Try it · 20 minutes", "title": "Find the missing test", "small": True,
             "teams": "Pairs, one laptop with Python. Install with: pip install z3-solver",
             "case": "Start from the disagreement example. Then a new rule: the fee is 2% of the amount, at least 5 and at most 50.",
             "steps": ["Run the example. Write its answer down as a test case.",
                       "Add the constraint pending == 0. What does the solver say, and why?",
                       "Write the fee rule. Ask: can the fee be larger than the amount?",
                       "Add a rule that prevents it, and ask again."],
             "output": "One new test case, and the fee rule with its fix. Two teams present.",
             "notes": "Minutes 50 to 70. Checked answers: step 2 is unsat, the readings only differ when something is pending. Step 3 is sat, for example amount 1 gives fee 5; write the fee with If(...). Step 4, for example amount >= 5, gives unsat."},
            {"id": "takeaways", "kind": "takeaways", "title": "Three things to keep",
             "items": ["A solver finds the input you did not think of, or tells you there is none.",
                       "When no counterexample exists, the claim holds for every input.",
                       "It checks formulas. Keeping them in step with the code is your job."]},
            {"id": "btb", "kind": "btb", "title": "Three questions for us",
             "questions": ["Which BTB rule set could contradict itself without anyone noticing?",
                           "Where must two implementations of one rule agree?",
                           "Which of our limits and fees would we let a solver check in CI?"],
             "next": "Next tool lesson: Alloy 6."},
        ],
    },
    # ------------------------------------------------------------------ 5 Alloy 6
    {
        **meta(5, "Alloy 6: test a design before the code", "Can you test a design before there is any code?"),
        "slides": [
            {"id": "cover", "kind": "cover"},
            {"id": "failure", "kind": "failure", "title": "Four eyes, one person",
             "steps": [
                 "The MegaLoans spec says a payout needs two approvers. The design review accepts it.",
                 "The code follows the spec exactly.",
                 "An audit finds payouts where the requester was one of the two approvers.",
             ],
             "ask": "Was that a bug in the code or in the design?"},
            {"id": "question", "kind": "statement", "eyebrow": "The question",
             "text": "Can you test a design before there is any code?",
             "sub": "Alloy checks the design itself and draws the case you missed."},
            {"id": "what", "kind": "cards", "eyebrow": "The tool", "title": "What Alloy is",
             "cards": [
                 ("You write", "A model: the things in the system, the relations between them, and the claims you believe."),
                 ("It does", "Tries every small instance of the model, up to a size you choose, looking for one that breaks a claim."),
                 ("You get", "A counterexample drawn as a diagram, or “none found” within that size."),
             ]},
            {"id": "code1", "kind": "code", "eyebrow": "Structure", "title": "A claim the design does not keep", "comment": "--",
             "code": """
sig User {}
sig Payout {
  requester: one User,
  approvers: set User
}
pred executable[p: Payout] { #p.approvers >= 2 }

assert noSelfApproval {
  all p: Payout | executable[p] implies
    p.requester not in p.approvers
}
check noSelfApproval for 4
""",
             "points": [
                 ("Model", "Users and payouts. A payout can be executed when it has two approvers."),
                 ("Claim", "The requester never approves their own payout."),
                 ("Result", "A counterexample: the requester is one of the two approvers. The spec never excluded it."),
             ],
             "notes": NOT_RUN.format(why="Alloy could not be installed in the build environment")},
            {"id": "code2", "kind": "code", "eyebrow": "Behaviour, new in Alloy 6", "title": "The same check over time", "comment": "--", "small": True,
             "code": """
sig Lender {}
sig Loan { var funders: set Lender }

pred fund[l: Loan, x: Lender] {
  funders' = funders + l -> x
}

fact behaviour {
  no funders
  always (funders' = funders or
    some l: Loan, x: Lender | fund[l, x])
}

assert fundedOnce {
  always all l: Loan | lone l.funders
}
check fundedOnce for 3
""",
             "points": [
                 ("var", "funders can change from one step to the next. funders' is its next value."),
                 ("always", "The operators of the logic lessons, as keywords: always, eventually, after."),
                 ("Result", "A loan funded twice in two steps. Add “no l.funders” to fund and the check passes."),
             ],
             "notes": NOT_RUN.format(why="Alloy could not be installed in the build environment") + " With no step count in the command, Alloy 6 explores traces of up to 10 steps."},
            {"id": "fit", "kind": "cards", "eyebrow": "In a system", "title": "Where Alloy fits",
             "cards": [
                 ("Use it for", "Data models, permission schemes and protocols, at design review, before anyone writes code."),
                 ("Next to TLA+", "TLA+ does a similar job. Alloy is strongest on data and relations, and it draws its counterexamples."),
                 ("Limits", "It checks small sizes only, and it checks the model, not the code."),
             ]},
            tool_map(5),
            {"id": "exercise", "kind": "exercise", "eyebrow": "Read it · 20 minutes", "title": "Find the counterexample by hand",
             "case": "The four-eyes model, on paper. The presenter runs Alloy afterwards.",
             "steps": ["Draw an instance that breaks noSelfApproval.",
                       "Change the model so that the claim holds.",
                       "Write one more claim about payouts, in words.",
                       "Guess: will the tool find a counterexample to it?"],
             "output": "One drawing, one fixed model and one new claim. The presenter checks them live.",
             "notes": "Minutes 50 to 70. Before the lesson, install Alloy 6 from alloytools.org (it needs Java) and run both models. One fix for step 2: count only approvers other than the requester, #(p.approvers - p.requester) >= 2."},
            {"id": "takeaways", "kind": "takeaways", "title": "Three things to keep",
             "items": ["A design can be tested before the code exists.",
                       "The tool searches small cases only. Many design mistakes already show at that size.",
                       "A counterexample is a picture you can show in a design review."]},
            {"id": "btb", "kind": "btb", "title": "Three questions for us",
             "questions": ["Which BTB design would we have modelled, looking back at its incidents?",
                           "Which of our specs says “two approvers” without saying who?",
                           "Who in a design review would read the model, and who only the picture?"],
             "next": "Next tool lesson: Lean 4."},
        ],
    },
    # ------------------------------------------------------------------ 6 Lean 4
    {
        **meta(6, "Lean 4: proofs that a machine checks", "When is “true for every input” worth the price?"),
        "slides": [
            {"id": "cover", "kind": "cover"},
            {"id": "failure", "kind": "failure", "title": "The argument on the whiteboard",
             "steps": [
                 "An engineer explains why a MegaLoans transfer can never change the total in the ledger. The room agrees.",
                 "The argument silently assumes that the amount is not larger than the balance.",
                 "The code has no such check. One transfer later the total is wrong.",
             ],
             "ask": "Who checked the argument?"},
            {"id": "question", "kind": "statement", "eyebrow": "The question",
             "text": "When is “true for every input” worth the price?",
             "sub": "Lean checks every step of a proof and rejects the step that does not follow."},
            {"id": "what", "kind": "cards", "eyebrow": "The tool", "title": "What Lean is",
             "lead": "Lean 4 is a programming language and a proof assistant in one.",
             "cards": [
                 ("You write", "Definitions, as in any programming language, and theorems about them, with proofs."),
                 ("It does", "A small kernel checks every proof step. Tactics such as omega find the routine steps for you."),
                 ("You get", "A theorem that holds for every input, or an error at the exact step that does not follow."),
             ]},
            {"id": "code1", "kind": "code", "eyebrow": "Lean 4", "title": "Two small theorems", "comment": "--",
             "code": """
theorem two_plus_two : 2 + 2 = 4 := by
  decide

-- a 1% fee is never more than the amount
theorem fee_le (amount : Nat) :
    amount / 100 <= amount := by
  omega
""",
             "points": [
                 ("Statement", "A theorem is a name, a claim and a proof. “by” starts a proof written with tactics."),
                 ("Tactics", "decide computes the answer. omega proves facts about whole-number arithmetic."),
                 ("For all", "fee_le holds for every amount, not only for the amounts somebody tried."),
             ],
             "notes": NOT_RUN.format(why="Lean could not be installed in the build environment") + " Paste it into live.lean-lang.org: no red underline means the proofs are accepted."},
            {"id": "code2", "kind": "code", "eyebrow": "MegaLoans", "title": "A transfer keeps the total", "comment": "--",
             "code": """
structure Ledger where
  a : Nat
  b : Nat

def transfer (l : Ledger) (x : Nat) : Ledger :=
  { a := l.a - x, b := l.b + x }

theorem keeps_total (l : Ledger) (x : Nat)
    (h : x <= l.a) :
    (transfer l x).a + (transfer l x).b
      = l.a + l.b := by
  simp only [transfer]
  omega
""",
             "points": [
                 ("The assumption", "h says the amount is at most the balance. It is part of the theorem."),
                 ("Remove it", "Without h the proof fails, and it should: the claim is then false."),
                 ("The point", "Lean forces the hidden assumption onto the page."),
             ],
             "notes": NOT_RUN.format(why="Lean could not be installed in the build environment") + " Nat is a whole number that cannot go below zero, so l.a - x is 0 when x is larger than l.a: that is why the claim is false without h."},
            {"id": "fit", "kind": "cards", "eyebrow": "In a system", "title": "Where Lean fits",
             "cards": [
                 ("Use it for", "The few pieces where a bug is unacceptable: a ledger core, a policy engine, a protocol."),
                 ("Where you meet it", "AWS models its Cedar policy language in Lean and proves properties of that model."),
                 ("The price", "Expert time for every theorem. And the proof is about the Lean model, so the code must be kept in step."),
             ]},
            tool_map(6),
            {"id": "exercise", "kind": "exercise", "eyebrow": "Try it · 20 minutes", "title": "Break the proof", "teams": PAIRS,
             "case": "Open live.lean-lang.org and type in the transfer example.",
             "steps": ["Check that the editor shows no errors.",
                       "Delete the assumption h. Read the error.",
                       "Make transfer add x + 1 to b. Read the error.",
                       "State one theorem you believe about fees. Try omega."],
             "output": "Two errors explained in one sentence each, and one new theorem. Two teams present.",
             "notes": "Minutes 50 to 70. Expected: in steps 2 and 3 omega fails and reports that it could not prove the goal. The examples were not run when the deck was built, so do this exercise yourself before the lesson."},
            {"id": "takeaways", "kind": "takeaways", "title": "Three things to keep",
             "items": ["A proof covers every input. A model checker covers the small ones, a test the ones you chose.",
                       "Writing the theorem forces the hidden assumptions onto the page.",
                       "The price is high. Spend it on the few pieces that must never be wrong."]},
            {"id": "btb", "kind": "btb", "title": "Three questions for us",
             "questions": ["Which piece of BTB would justify a proof: the ledger core, the limits, something else?",
                           "Which argument do we repeat in design reviews and never write down?",
                           "If an AI model writes a proof and Lean accepts it, what is left to trust?"],
             "next": "This closes the tool lessons: rules, queries, policy, solving, models, proofs."},
        ],
    },
]
