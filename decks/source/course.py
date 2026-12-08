"""BTB Academy as one course of 19 lessons for four product teams and two architects.

Takes the three lesson sources and rebuilds them as a single course:
numbering, parts, role-based team exercises, team follow-up, and next-lesson links.
Run: python3 gen.py <out dir> course
"""
import copy

from lessons import LESSONS as ARCH
from lessons_logic import LESSONS as LOGIC
from lessons_tools import LESSONS as TOOLS

TOTAL = 19
PARTS = [
    ("Part 1 of 3 · Agentic AI architecture · 90 minutes", ARCH, "L"),
    ("Part 2 of 3 · Formal and temporal logic · 90 minutes", LOGIC, "G"),
    ("Part 3 of 3 · Logic tools · 90 minutes", TOOLS, "T"),
]

# Who does what in the team exercise, by kind of exercise.
ROLES = {
    "draw": [
        ("PM", "States the business rule and says what “done” means for the customer."),
        ("Developers", "Draw the design. Name the component that enforces each rule."),
        ("Architects", "One with every two teams. They ask what happens when a step fails."),
    ],
    "write": [
        ("PM", "Says each rule in plain words and chooses the reading that was meant."),
        ("Developers", "Write the formula and look for a second reading of it."),
        ("Architects", "Check that the formula and the sentence say the same thing."),
    ],
    "decide": [
        ("PM", "Says what each property costs the business when it breaks."),
        ("Developers", "Choose the check for each property and say what it would miss."),
        ("Architects", "Challenge each choice: which run would this check never see?"),
    ],
    "try": [
        ("PM", "Reads the output aloud and says whether it matches the intent."),
        ("Developers", "One laptop per team. One types, the others predict each result first."),
        ("Architects", "Help with the tool, not with the answer."),
    ],
    "read": [
        ("PM", "Predicts the result in business terms before the tool runs."),
        ("Developers", "Trace the rules by hand and write the changed rule."),
        ("Architects", "Run the tool at the end and show each team its result."),
    ],
    "state": [
        ("PM", "Says which outcomes the business must never see, and which must always come."),
        ("Developers", "Write each statement so that a test could check it."),
        ("Architects", "Reject any statement that one run could never show to be false."),
    ],
    "place": [
        ("PM", "Says what each job is worth and what a wrong answer costs."),
        ("Developers", "Place each job and name the simplest design that does it."),
        ("Architects", "Push every placement one step simpler and ask what breaks."),
    ],
    "crash": [
        ("PM", "Says what the customer may see twice, and what never twice."),
        ("Developers", "Mark each save point and replay the run after each crash."),
        ("Architects", "Ask what happens when the same step runs a second time."),
    ],
    "risk": [
        ("PM", "Says what a wrong action costs the customer and the company."),
        ("Developers", "Set the tier and the limit for each action. Name where it is enforced."),
        ("Architects", "Ask what the approver sees, and what happens when nobody answers."),
    ],
    "cases": [
        ("PM", "Says the right outcome for each case, as support would judge it."),
        ("Developers", "Write each case: input, expected path, expected final state."),
        ("Architects", "Ask which property each case defends, and which has no case."),
    ],
}
VERB = {"draw": "Draw it", "write": "Write it", "decide": "Decide it", "try": "Try it", "read": "Read it",
        "state": "Write it", "place": "Decide it", "crash": "Draw it", "risk": "Decide it", "cases": "Write it"}
MODE = {"L2": "state", "L3": "place", "L4": "crash", "L7": "risk", "L8": "cases",
        "G1": "write", "G2": "write", "G3": "decide", "G4": "write",
        "T1": "try", "T2": "read", "T3": "try", "T4": "try", "T5": "read", "T6": "try"}

TEAM_LINE = "Each team answers one of these for its own domain before the next lesson. The architects collect the four answers."

REPLACE = [
    ("One drawing per team. Two teams present it in two minutes each.", "One drawing per team. Each team presents it in two minutes."),
    ("Two teams read theirs out.", "Each team reads theirs out."),
    ("Two teams defend their hardest one.", "Each team defends its hardest one."),
    ("Two teams present.", "Each team presents in two minutes."),
    ("The presenter checks them live.", "The architects check them live."),
    ("The presenter runs them afterwards.", "The architects run them afterwards."),
    ("The presenter runs Alloy afterwards.", "The architects run Alloy afterwards."),
    ("Start from the disagreement example.", "Start from the disagreement example (pip install z3-solver)."),
]

COURSE_SLIDE = {
    "id": "course", "kind": "cards", "intro": True, "eyebrow": "BTB Academy", "title": "How this course works",
    "lead": "Four product teams, each with its PM and developers. Two architects for the whole organisation.",
    "cards": [
        ("The teams", "Each team sits and works together. Every exercise is done by the real team, on the same MegaLoans case."),
        ("PM and developers", "The PM owns the rule in words and the final choice. The developers own the model, the formula and the code."),
        ("The architects", "They teach the lesson, coach two teams each in the exercise, and take cross-team decisions away."),
    ],
    "note": "19 lessons, one every two weeks: architecture (1 to 9), logic (10 to 13), tools (14 to 19).",
    "notes": "Two minutes, first lesson only. Name the two architects and say which architect coaches which two teams: that stays fixed for the whole course. MegaLoans is an invented lending product used as the case in every lesson.",
}


def swap(value):
    if isinstance(value, str):
        for old, new in REPLACE:
            value = value.replace(old, new)
        return value
    if isinstance(value, list):
        return [swap(v) for v in value]
    if isinstance(value, tuple):
        return tuple(swap(v) for v in value)
    if isinstance(value, dict):
        return {k: swap(v) for k, v in value.items()}
    return value


def short(title):
    return title.split(":")[0]


LESSONS = []
n = 0
for series_line, source, prefix in PARTS:
    for i, src in enumerate(source, 1):
        n += 1
        L = swap(copy.deepcopy(src))
        key = f"{prefix}{i}"
        L.update({
            "n": n, "dir": key, "tag": f"Lesson {n}",
            "cover_eyebrow": f"BTB Academy · Lesson {n} of {TOTAL}",
            "series_line": series_line,
            "deck_title": f"BTB Academy {n:02d}: {L['title']}",
        })
        if prefix == "L":
            L["sections_desc"] = [
                "The opening failure and the architecture question it raises.",
                "The options for the decision, with their trade-offs.",
                "The properties this part must guarantee, and the team exercise.",
                "Debrief: the four teams present, the takeaways, the questions for BTB.",
            ]
        else:
            L["sections_desc"] = [
                "The opening failure and the question it raises.",
                "The concepts, the notation or the code, with MegaLoans examples.",
                "The team exercise.",
                "Debrief: the four teams present, the takeaways, the questions for BTB.",
            ]
        mode = MODE.get(key, "draw")
        for s in L["slides"]:
            if s["kind"] == "exercise":
                s["roles"] = ROLES[mode]
                s["eyebrow"] = f"{VERB[mode]} in your team · 20 minutes"
                s.pop("teams", None)
            if s["kind"] == "btb":
                s["team"] = TEAM_LINE
        LESSONS.append(L)

# The first lesson explains how the course runs.
LESSONS[0]["slides"].insert(1, COURSE_SLIDE)

# Next-lesson links across the whole course.
for idx, L in enumerate(LESSONS):
    last = L["slides"][-1]
    assert last["kind"] == "btb"
    if idx + 1 == len(LESSONS):
        last["next"] = "This closes the course: architecture, logic, tools."
        continue
    nxt = LESSONS[idx + 1]
    line = f"Next lesson, number {nxt['n']}: {short(nxt['title'])}."
    if idx + 1 == len(ARCH):
        line = f"This closes Part 1. Next lesson, number {nxt['n']}: {short(nxt['title'])}, the start of Part 2."
    elif idx + 1 == len(ARCH) + len(LOGIC):
        line = f"This closes Part 2. Next lesson, number {nxt['n']}: {short(nxt['title'])}, the start of Part 3."
    elif idx == 0:
        line += " Bring the state machine your team drew today."
    last["next"] = line
