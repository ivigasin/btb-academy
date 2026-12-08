#!/usr/bin/env python3
"""Build a prompt that asks an AI agent to write or review a PRD or an architecture document.

    python3 tools/prompts.py prd                    # the PM answers questions, gets a prompt for prd.md
    python3 tools/prompts.py architecture           # the architect, for architecture.md
    python3 tools/prompts.py review                 # a review of both, before the review meeting
    python3 tools/prompts.py prd --example          # see the prompt for the postponement example
    python3 tools/prompts.py prd --answers a.json   # answers from a file instead of questions
    python3 tools/prompts.py prd --out prompt.md    # write the prompt to a file (default: print it)
    python3 tools/prompts.py prd --copy             # also copy it to the clipboard (macOS pbcopy)
    python3 tools/prompts.py html                   # rebuild tools/prompt-builder.html

The prompt carries the template and the rules of tools/check_docs.py, read from this folder when the prompt
is built, so it always matches the current documents. Rebuild the page after a template or the README changes.
Only the Python standard library is used.
"""
import datetime
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # the appendix folder
PAGE = ROOT / "tools" / "prompt-builder.html"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def check_rules():
    """The part of the README that says what the machine check looks for."""
    text = read("README.md")
    return text[text.index("## What the check looks for"):].strip()


# ---------------------------------------------------------------------------------------------------------
# The three prompts. Each field is a question; its answer goes under "What I know".
# kind: line (one line), text (several lines), file (a whole document, pasted or read from a path).

PRD_HOW = [
    "Copy the structure of the template exactly: the header fields, the section numbers and titles, the ID of every "
    "item (G-n, NG-n, T-n, BR-n, P-n, AC-n, M-n, Q-n) and every field name. Fill every field. In the header: id "
    "PRD-{NAME}, type prd, status draft, version 0.1, date {today}, architecture ARCH-{NAME}.",
    "Do not invent facts. When a number, a threshold, a role or a policy is not given, or can be read two ways, write "
    "an open question (Q-n) with an owner, a due date and what it blocks. The owner is the person named as able to "
    "answer it, otherwise the product manager; the due date is the one given, otherwise one week after {today}. "
    "Never write TBD or TODO.",
    "Write each business rule as \"When <event>, the system shall <response>.\" Give its reason and its source. Name "
    "at least one acceptance example in \"Checked by\", and make that example name the rule back in \"Covers\".",
    "Section 6, Properties, has two parts. Under \"### Invariants\" goes what must never happen: Kind invariant, a "
    "statement with \"never\" (or \"always\"), no \"Within\". An invariant holds in every state the system can reach, "
    "at every moment, whatever the model says. Under \"### Temporal properties\" goes what must eventually happen: "
    "Kind temporal, a statement with \"eventually\", and \"Within\" with a deadline. Every property names the business "
    "rule it comes from in \"From\".",
    "Look for invariants the product manager did not list. A rule that limits an amount, a count, a duration or who "
    "may act usually hides a \"never\". Add each one you find, and list it in your notes so the product manager can "
    "confirm it. Do the same for every request, approval or wait that must end: it is a temporal property. A "
    "non-goal can hide a \"never\" as well; when no rule exists for it, do not invent one: suggest it in your notes.",
    "Write acceptance examples as Given, When, Then, with real values. Cover both edges of every threshold: the last "
    "value allowed and the first one refused. Include a case where a system the feature depends on is down.",
    "Keep sentences short. A term means one thing; put each term that matters in the glossary.",
]

ARCH_HOW = [
    "Copy the structure of the template exactly: the header fields, the section numbers and titles, the ID of every "
    "item and every field name. Fill every field. In the header: id ARCH-{NAME}, type architecture, status draft, "
    "version 0.1, date {today}, implements = the id of the PRD, prd_version = the version of the PRD.",
    "The PRD is the contract. Do not change a rule, a property or a deadline. If the PRD is wrong or unclear, write an "
    "open question for the product manager.",
    "Section 3, Properties, repeats every property of the PRD with the same ID and title, under the same part. Under "
    "\"### Invariants\": a formula `G (...)` with no `F` inside and no deadline, enforced by a guard on every state "
    "change (a transition that refuses, a write that is checked again, a database constraint). Under \"### Temporal "
    "properties\": a formula `G (start => F (end))` and a \"Deadline\" that repeats the \"Within\" of the PRD word for "
    "word, enforced by a way out of every state that is not final and by a timer.",
    "Every property names the components that enforce it (C-n), says how in one or two sentences, and names the "
    "checks (CHK-n) that prove it; each of those checks lists the property in \"Proves\".",
    "\"Holds for any model output\" must be yes, and it must be true: the property holds whatever the model returns. "
    "The model may read and propose. Code decides, and code makes every write. Never enforce a property in the "
    "prompt. If a property cannot hold for any model output with the systems given, write an open question instead "
    "of yes.",
    "The run is a state machine. List every state (final or not, and whether the model is called in it) and every "
    "transition with its event and guard. Every event is used. A final state is never left. Every other state has a "
    "way out, every state can be reached from the first one, and every state can reach a final state. Every deadline "
    "of a temporal property has a timer event.",
    "A write tool is never open in a state where the model is called. Say whose permissions each tool acts with, and "
    "prefer an account that can do only this one thing.",
    "Every business rule of the PRD is covered by a check, usually an acceptance test that runs the examples of the "
    "PRD. Prove invariants with unit tests on the transitions, property tests and database constraints. Prove "
    "temporal properties with a model check of the state machine and a runtime monitor.",
    "Failure cases: the model returns nonsense, a system is down, the process dies between a write and saving the "
    "state, a person never answers, the data changes while the run waits, the request text gives the model orders. "
    "Each one ends in a named state.",
    "For each real choice, write a decision with the options, the one chosen, why, and what it costs. Use only the "
    "systems named here. Anything not known becomes an open question with an owner and a date. Never write TBD or "
    "TODO.",
]

REVIEW_HOW = [
    "Business rules: is each rule right and complete? Find a case it does not decide. When a sentence can be read "
    "two ways, write both readings.",
    "Invariants: is a \"never\" missing, about money, a limit, a count or who may act? Is each invariant true in every "
    "state, also while a run waits and after the data has changed?",
    "Temporal properties: does everything that starts also end? Is every deadline realistic, and who acts when it "
    "passes?",
    "Formulas: does each formula say exactly what its sentence says? Give a state in which they disagree.",
    "Guards: does each guard enforce its invariant, also when the data changes after the guard ran, when a write is "
    "repeated, and whatever the model returns?",
    "Checks: would each check fail if its property were broken? Name a check that proves less than it claims.",
    "State machine and tools: a state with no way out, a deadline with no timer, a write the model can reach.",
]

MODES = {
    "prd": {
        "label": "PRD",
        "who": "Product manager",
        "lead": "Answer what you know. Leave the rest empty: the agent turns it into open questions instead of guessing.",
        "template": "templates/prd.md",
        "steps": ["Copy the prompt into Claude, or into an agent that works in this repository.",
                  "Save its answer as docs/{slug}/prd.md.",
                  "Run `python3 tools/check_docs.py docs/{slug}` and fix what it reports.",
                  "Read the invariants the agent added, and confirm or remove each one."],
        "task": "You are helping a product manager write a PRD (product requirements document). Write the file "
                "prd.md for PRD-{NAME}, \"{title}\". It must follow the template below and pass the machine check "
                "`python3 tools/check_docs.py docs/{slug}`. Use only what the product manager wrote under \"What I "
                "know\". Product, engineering and compliance must each read every sentence the same way.",
        "how": PRD_HOW,
        "give": "1. The complete prd.md in one markdown block.\n"
                "2. Under it, a short list: the invariants and temporal properties you added that were not listed, "
                "every assumption you made, and every open question.\n\n"
                "If you can run commands, save the file as docs/{slug}/prd.md in the appendix folder, run "
                "`python3 tools/check_docs.py docs/{slug}` and fix every error before you answer. Without "
                "architecture.md the check covers the PRD only.",
        "fields": [
            {"key": "name", "label": "Short name", "kind": "line", "required": True,
             "help": "One word in capitals, used in the IDs PRD-<NAME> and ARCH-<NAME>."},
            {"key": "title", "label": "Title", "kind": "line", "required": True,
             "help": "What the feature is, in a few words."},
            {"key": "folder", "label": "Folder", "kind": "line",
             "help": "The folder under docs/ that holds prd.md and architecture.md. Empty: the short name in lower case."},
            {"key": "owner", "label": "Owner", "kind": "line", "help": "The product manager or the product team."},
            {"key": "problem", "label": "Problem", "kind": "text",
             "help": "What hurts today, for whom, with one number."},
            {"key": "goals", "label": "Goals", "kind": "text",
             "help": "What will be true afterwards, and how you will measure it."},
            {"key": "nongoals", "label": "Non-goals", "kind": "text", "help": "What this work will not do."},
            {"key": "people", "label": "People", "kind": "text",
             "help": "Who is involved, what each one wants, and what each one does here."},
            {"key": "rules", "label": "Business rules", "kind": "text",
             "help": "Each rule in your own words: when something happens, what the system must do. Say why, and "
                     "where the rule comes from (a policy, a law, a decision)."},
            {"key": "invariants", "label": "Invariants: what must never happen", "kind": "text",
             "help": "What must not be true in any state, at any moment, whatever the AI says. "
                     "For example: a repayment is never postponed by more than 30 days."},
            {"key": "temporal", "label": "Temporal properties: what must eventually happen, and by when",
             "kind": "text",
             "help": "Everything that starts must end, with a deadline. For example: every request gets a final "
                     "answer within 1 working day."},
            {"key": "examples", "label": "Examples and edge cases", "kind": "text",
             "help": "Concrete cases with the answer you expect. Give both edges of every limit: the last value "
                     "allowed and the first one refused."},
            {"key": "terms", "label": "Words", "kind": "text",
             "help": "Words that teams might read differently, and what each one means here."},
            {"key": "measures", "label": "Measures of success", "kind": "text",
             "help": "The numbers you will watch, today's value and the target."},
            {"key": "sources", "label": "Other material", "kind": "text",
             "help": "Paste policy text, tickets or notes the agent should read."},
            {"key": "questions", "label": "What you do not know yet", "kind": "text",
             "help": "Open questions, who can answer each one, and by when."},
        ],
    },
    "architecture": {
        "label": "Architecture",
        "who": "Architect",
        "lead": "Start from the PRD. The prompt keeps every rule, invariant and deadline of the PRD as written.",
        "template": "templates/architecture.md",
        "steps": ["Copy the prompt into Claude, or into an agent that works in this repository.",
                  "Save its answer as docs/{slug}/architecture.md, next to prd.md.",
                  "Run `python3 tools/check_docs.py docs/{slug}` and fix what it reports.",
                  "Take what it says looks wrong in the PRD to the product manager."],
        "task": "You are helping an architect write the architecture document that implements the PRD below. Write "
                "the file architecture.md for ARCH-{NAME}. It must follow the template below and pass the machine "
                "check `python3 tools/check_docs.py docs/{slug}` together with the PRD.",
        "how": ARCH_HOW,
        "give": "1. The complete architecture.md in one markdown block.\n"
                "2. Under it, a short list: one line per property saying how it is enforced, every assumption you "
                "made, every open question, and anything in the PRD that looks wrong.\n\n"
                "If you can run commands, save the file as docs/{slug}/architecture.md next to prd.md, run "
                "`python3 tools/check_docs.py docs/{slug}` and fix every error before you answer.",
        "fields": [
            {"key": "prd", "label": "The PRD", "kind": "file", "required": True,
             "help": "Paste prd.md, or choose the file. The short name is taken from its id."},
            {"key": "folder", "label": "Folder", "kind": "line",
             "help": "The folder under docs/ that holds prd.md and architecture.md. Empty: the short name in lower case."},
            {"key": "owner", "label": "Owner", "kind": "line", "help": "The team that builds it."},
            {"key": "context", "label": "Context and scope", "kind": "text",
             "help": "What this design covers, and what it leaves out."},
            {"key": "systems", "label": "Systems and components", "kind": "text",
             "help": "The systems it talks to, and the components you have in mind, with what each one owns."},
            {"key": "model", "label": "What the model does", "kind": "text",
             "help": "In which steps the model is called and what it returns. The model proposes; code decides "
                     "and writes."},
            {"key": "tools", "label": "Tools and permissions", "kind": "text",
             "help": "The APIs available, whether each one reads or writes, and whose permissions it acts with."},
            {"key": "states", "label": "States and events, if you have a draft", "kind": "text",
             "help": "The steps a run goes through, and what moves it from one to the next."},
            {"key": "constraints", "label": "Constraints", "kind": "text",
             "help": "Latency, audit, data, cost, availability."},
            {"key": "decisions", "label": "Decisions already taken", "kind": "text",
             "help": "With the options you considered and what the choice costs."},
            {"key": "failures", "label": "Failures you worry about", "kind": "text",
             "help": "What can go wrong, and what should happen then."},
            {"key": "questions", "label": "What you do not know yet", "kind": "text",
             "help": "Open questions, who can answer each one, and by when."},
        ],
    },
    "review": {
        "label": "Review",
        "who": "Architect or product manager",
        "lead": "Before the review meeting: the machine check covers structure and links, this prompt looks for the rest.",
        "template": None,
        "steps": ["Run `python3 tools/check_docs.py docs/{slug}` first, and paste what it prints.",
                  "Copy the prompt into Claude, or into an agent that works in this repository.",
                  "Bring its table of findings to the review meeting. People decide each one."],
        "task": "You are reviewing a PRD and its architecture document for PRD-{NAME} before the review meeting. The "
                "machine check already covers the structure and the links between items; its rules are below. Look "
                "for what it cannot see: whether a rule is right, whether a formula says what its sentence says, and "
                "whether a guard is complete. Do not rewrite the documents.",
        "how": REVIEW_HOW,
        "give": "1. A table of findings, most severe first, with the columns: ID, problem, a state or example that "
                "shows it, a proposed fix, who decides (product manager or architect).\n"
                "2. Under it, at most three lines on what looks right.",
        "fields": [
            {"key": "prd", "label": "The PRD", "kind": "file", "required": True, "help": "Paste prd.md, or choose the file."},
            {"key": "folder", "label": "Folder", "kind": "line",
             "help": "The folder under docs/ that holds prd.md and architecture.md. Empty: the short name in lower case."},
            {"key": "arch", "label": "The architecture document", "kind": "file",
             "help": "Paste architecture.md, or choose the file. Leave it empty to review the PRD alone."},
            {"key": "check", "label": "Output of the machine check", "kind": "text",
             "help": "What `python3 tools/check_docs.py docs/<feature>` printed."},
            {"key": "focus", "label": "What to look at first", "kind": "text",
             "help": "A worry, a section, or a question from the last meeting."},
        ],
    },
}

EXAMPLES = {
    "prd": {
        "name": "POSTPONE",
        "title": "Postponing a repayment",
        "folder": "postponement",
        "owner": "pm-loans",
        "problem": "A borrower who cannot pay on the due date writes to support and asks for a few more days. A support "
                   "agent checks the loan by hand. The median answer takes 9 working hours, and 1 request in 20 is "
                   "granted against the credit policy.",
        "goals": "A simple request gets a final answer within two minutes.\nNothing is granted that the credit policy "
                 "forbids.",
        "nongoals": "Changing the amount of a repayment.\nLoans in arrears: those stay with collections.",
        "people": "Borrower: wants a few more days, and a clear yes or no.\nCredit officer: approves the long "
                  "postponements.\nSupport lead: takes every case the agent cannot finish.",
        "rules": "Only the borrower can ask, and only about their own loan.\nOne postponement per loan in twelve "
                 "months.\nUp to 7 days the agent can grant it. From 8 to 30 days a credit officer must approve. More "
                 "than 30 days is refused.\nNo postponement for a loan in arrears.\nEvery request gets an answer.\nWe "
                 "say \"postponed\" only when the loan system really has the new date.\nSource: the credit policy, "
                 "owned by the head of credit.",
        "invariants": "Never more than 30 days.\nNever a long postponement without a credit officer's approval.",
        "temporal": "Every request gets a final answer within 1 working day.\nA credit officer decides within 4 working "
                    "hours, otherwise the case goes to the support lead.",
        "examples": "7 days: granted at once.\n8 days: goes to a credit officer.\n31 days: refused.\nSecond request in "
                    "the same year: refused.\nThe loan system is down: the borrower is told we will come back to them.",
        "terms": "Postponement: moving the due date of one repayment. Not a change of the amount.\nIn arrears: a "
                 "repayment is more than 1 day late.",
        "measures": "Median time to a final answer: today 9 working hours, target 2 minutes.\nRequests granted against "
                    "the policy: today 5%, target 0.",
        "sources": "",
        "questions": "Can a repayment that is due today be postponed? The head of credit answers by 2026-12-15.",
    },
    "architecture": {
        "prd": "docs/postponement/prd.md",
        "folder": "postponement",
        "owner": "team-loans",
        "context": "One run per request. In scope: the run, the rules, the approval, the write to the loan system, the "
                   "message to the borrower. Out of scope: the chat channel, the officer's login, the loan system.",
        "systems": "Chat channel (sends the request). Loan system (read the loan and the schedule; postpone a "
                   "repayment). An approval queue for credit officers. A notifier that writes to the borrower.",
        "model": "Called once: reads the request text and proposes a number of days. Nothing else.",
        "tools": "get_loan and get_schedule: read, as the borrower. postpone_repayment: write.",
        "states": "",
        "constraints": "The state of a run must survive a restart. Support must be able to see where any run is.",
        "decisions": "The model proposes, code writes.",
        "failures": "The loan system is down. No credit officer answers. The request text asks the model for 60 days.",
        "questions": "",
    },
    "review": {
        "prd": "docs/postponement/prd.md",
        "folder": "postponement",
        "arch": "docs/postponement/architecture.md",
        "check": "",
        "focus": "P-3: the loan can fall into arrears while the run waits for approval.",
    },
}


# ---------------------------------------------------------------------------------------------------------
# Building the prompt. The page does the same in JavaScript: keep render() and render in PAGE_JS in step.

def name_from_prd(text):
    m = re.search(r"^id:\s*PRD-(\S+)", text or "", re.M)
    return m.group(1) if m else ""


def render(mode_id, answers, today):
    mode = MODES[mode_id]
    a = {k: (v or "").strip() for k, v in answers.items()}
    name = (a.get("name") or name_from_prd(a.get("prd")) or "").upper()
    folder = a.get("folder") or name.lower() or "<feature>"
    subs = {"{NAME}": name or "<NAME>", "{slug}": folder, "{today}": today, "{title}": a.get("title") or "<title>"}

    def fill(s):
        for k, v in subs.items():
            s = s.replace(k, v)
        return s

    out = ["# Task", fill(mode["task"]), "# What I know"]
    for f in mode["fields"]:
        v = a.get(f["key"], "")
        body = ("~~~~markdown\n" + v + "\n~~~~") if (v and f["kind"] == "file") else (v or "Not known yet.")
        out.append(f"## {f['label']}\n\n{body}")
    out += ["# How to write it", "\n".join(f"{i}. {fill(s)}" for i, s in enumerate(mode["how"], 1))]
    if mode["template"]:
        out += [f"# The template ({mode['template']})", "~~~~markdown\n" + read(mode["template"]).strip() + "\n~~~~"]
    out += ["# What the machine check looks for", check_rules(), "# What to give back", fill(mode["give"])]
    return "\n\n".join(out) + "\n"


def missing(mode_id, answers):
    return [f["label"] for f in MODES[mode_id]["fields"] if f.get("required") and not (answers.get(f["key"]) or "").strip()]


# ---------------------------------------------------------------------------------------------------------
# Command line

def ask(field):
    say = lambda s="": print(s, file=sys.stderr)
    say()
    say(f"{field['label']}{' (required)' if field.get('required') else ''}")
    say(f"  {field['help']}")
    if field["kind"] == "line":
        say("  One line. Press Enter to skip.")
        return input("> ").strip()
    if field["kind"] == "file":
        while True:
            path = input("  Path to the file (Enter to skip): ").strip().strip("'\"")
            if not path:
                return ""
            p = Path(path).expanduser()
            if p.is_file():
                return p.read_text(encoding="utf-8")
            say(f"  {p} is not a file.")
    say("  Several lines. Finish with an empty line. Press Enter at once to skip.")
    lines = []
    while True:
        line = input("> ")
        if not line.strip():
            return "\n".join(lines)
        lines.append(line)


def example(mode_id):
    ans = dict(EXAMPLES[mode_id])
    for f in MODES[mode_id]["fields"]:
        if f["kind"] == "file" and ans.get(f["key"]):
            ans[f["key"]] = read(ans[f["key"]])
    return ans


def cli(mode_id, argv):
    if "--example" in argv:
        answers = example(mode_id)
    elif "--answers" in argv:
        answers = json.loads(Path(argv[argv.index("--answers") + 1]).read_text(encoding="utf-8"))
        for f in MODES[mode_id]["fields"]:  # a file field may give a path instead of the text
            v = answers.get(f["key"]) or ""
            if f["kind"] == "file" and v and "\n" not in v and Path(v).expanduser().is_file():
                answers[f["key"]] = Path(v).expanduser().read_text(encoding="utf-8")
    else:
        m = MODES[mode_id]
        print(f"{m['label']} prompt, for the {m['who'].lower()}. {m['lead']}", file=sys.stderr)
        try:
            answers = {f["key"]: ask(f) for f in m["fields"]}
        except (EOFError, KeyboardInterrupt):
            sys.exit("\nStopped. Nothing was written.")
    gaps = missing(mode_id, answers)
    if gaps:
        sys.exit(f"Missing: {', '.join(gaps)}. Nothing was written.")
    prompt = render(mode_id, answers, datetime.date.today().isoformat())
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
        out.write_text(prompt, encoding="utf-8")
        print(f"Wrote {out} ({len(prompt)} characters).", file=sys.stderr)
    else:
        sys.stdout.write(prompt)
    folder = (answers.get("folder") or "").strip() or (answers.get("name") or name_from_prd(answers.get("prd"))).strip().lower() or "<feature>"
    print("\nNext:", file=sys.stderr)
    for i, s in enumerate(MODES[mode_id]["steps"], 1):
        print(f"  {i}. {s.replace('{slug}', folder).replace('`', '')}", file=sys.stderr)
    if "--copy" in argv:
        if shutil.which("pbcopy"):
            subprocess.run(["pbcopy"], input=prompt.encode("utf-8"), check=True)
            print("Copied to the clipboard.", file=sys.stderr)
        else:
            print("No pbcopy here: use --out and copy the file.", file=sys.stderr)


# ---------------------------------------------------------------------------------------------------------
# The page: one file, no server, no network. Open it in a browser.

PAGE_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BTB Academy · Prompt builder for PRD and architecture documents</title>
<!-- Built by tools/prompts.py html. Do not edit by hand: change prompts.py, a template or the README, then rebuild. -->
<style>
  :root { --ink:#1b1f24; --muted:#5b6470; --line:#d9dde3; --bg:#f6f7f9; --card:#fff; --accent:#1f5eff; --warn:#a14a00; }
  * { box-sizing:border-box; }
  body { margin:0; font:15px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color:var(--ink); background:var(--bg); }
  header { padding:20px 28px 12px; border-bottom:1px solid var(--line); background:var(--card); }
  header h1 { margin:0 0 4px; font-size:20px; }
  header p { margin:0; color:var(--muted); }
  nav { display:flex; gap:8px; margin-top:14px; flex-wrap:wrap; }
  nav button { border:1px solid var(--line); background:var(--bg); padding:8px 14px; border-radius:8px; cursor:pointer; font:inherit; text-align:left; }
  nav button small { display:block; color:var(--muted); font-size:12px; }
  nav button[aria-selected="true"] { border-color:var(--accent); background:#eef3ff; }
  main { display:grid; grid-template-columns:minmax(340px, 1fr) minmax(380px, 1.1fr); gap:20px; padding:20px 28px; }
  @media (max-width:900px) { main { grid-template-columns:1fr; } }
  section { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:18px 20px; }
  .lead { margin:0 0 14px; color:var(--muted); }
  .bar { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px; }
  .bar button, .bar label.btn { border:1px solid var(--line); background:var(--card); padding:6px 12px; border-radius:7px; cursor:pointer; font:inherit; font-size:14px; }
  .bar .primary { background:var(--accent); border-color:var(--accent); color:#fff; }
  .field { margin-bottom:16px; }
  .field label.name { display:block; font-weight:600; }
  .field .req { color:var(--warn); font-weight:400; font-size:13px; }
  .field .help { color:var(--muted); font-size:13px; margin:2px 0 6px; }
  input[type=text], textarea { width:100%; border:1px solid var(--line); border-radius:7px; padding:8px 10px; font:inherit; background:#fff; }
  textarea { min-height:70px; resize:vertical; }
  textarea.doc { min-height:140px; font:13px/1.45 ui-monospace, SFMono-Regular, Menlo, monospace; }
  input:focus, textarea:focus, button:focus-visible { outline:2px solid var(--accent); outline-offset:1px; }
  .out { position:sticky; top:12px; align-self:start; display:flex; flex-direction:column; max-height:calc(100vh - 24px); }
  .out h2 { margin:0 0 6px; font-size:16px; }
  .status { font-size:13px; color:var(--muted); margin-bottom:10px; min-height:20px; }
  .status.warn { color:var(--warn); }
  pre { margin:0; flex:1; overflow:auto; white-space:pre-wrap; word-break:break-word; background:var(--bg); border:1px solid var(--line); border-radius:8px; padding:12px 14px; font:12.5px/1.5 ui-monospace, SFMono-Regular, Menlo, monospace; }
  .how { margin:0 0 12px; padding-left:18px; color:var(--muted); font-size:13px; }
</style>
</head>
<body>
<header>
  <h1>Prompt builder for PRD and architecture documents</h1>
  <p>BTB Academy, Appendix A. Answer what you know. The page writes a prompt for an AI agent with the template and the rules of the machine check. Nothing leaves this page.</p>
  <nav id="modes" role="tablist"></nav>
</header>
<main>
  <section>
    <p class="lead" id="lead"></p>
    <div class="bar">
      <button type="button" id="example">Fill in the example</button>
      <button type="button" id="clear">Clear</button>
    </div>
    <form id="form" onsubmit="return false"></form>
  </section>
  <section class="out">
    <h2>The prompt</h2>
    <ol class="how" id="steps"></ol>
    <div class="bar">
      <button type="button" class="primary" id="copy">Copy the prompt</button>
      <button type="button" id="download">Download as .md</button>
    </div>
    <div class="status" id="status" role="status"></div>
    <pre id="prompt"></pre>
  </section>
</main>
<script>
const DATA = __DATA__;
const $ = (id) => document.getElementById(id);
let mode = localStorage.getItem("btb-prompt-mode") || "prd";
if (!DATA.modes[mode]) mode = "prd";
const store = (m) => "btb-prompt-" + m;
const load = (m) => { try { return JSON.parse(localStorage.getItem(store(m))) || {}; } catch (e) { return {}; } };
let answers = load(mode);

function nameFromPrd(text) { const m = /^id:\s*PRD-(\S+)/m.exec(text || ""); return m ? m[1] : ""; }

// The same as render() in tools/prompts.py.
function render(modeId, raw, today) {
  const m = DATA.modes[modeId];
  const a = {}; for (const k in raw) a[k] = (raw[k] || "").trim();
  const name = (a.name || nameFromPrd(a.prd) || "").toUpperCase();
  const folder = a.folder || name.toLowerCase() || "<feature>";
  const subs = { "{NAME}": name || "<NAME>", "{slug}": folder, "{today}": today, "{title}": a.title || "<title>" };
  const fill = (s) => { for (const k in subs) s = s.split(k).join(subs[k]); return s; };
  const out = ["# Task", fill(m.task), "# What I know"];
  for (const f of m.fields) {
    const v = a[f.key] || "";
    const body = (v && f.kind === "file") ? "~~~~markdown\n" + v + "\n~~~~" : (v || "Not known yet.");
    out.push("## " + f.label + "\n\n" + body);
  }
  out.push("# How to write it", m.how.map((s, i) => (i + 1) + ". " + fill(s)).join("\n"));
  if (m.template) out.push("# The template (" + m.template + ")", "~~~~markdown\n" + DATA.templates[m.template] + "\n~~~~");
  out.push("# What the machine check looks for", DATA.rules, "# What to give back", fill(m.give));
  return out.join("\n\n") + "\n";
}

function today() { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10); }
function slug() { return (answers.folder || "").trim() || (answers.name || nameFromPrd(answers.prd) || "").trim().toLowerCase() || "<feature>"; }

function drawModes() {
  const nav = $("modes"); nav.innerHTML = "";
  for (const [id, m] of Object.entries(DATA.modes)) {
    const b = document.createElement("button");
    b.type = "button"; b.setAttribute("role", "tab"); b.setAttribute("aria-selected", id === mode);
    b.innerHTML = "<span></span><small></small>";
    b.firstChild.textContent = m.label; b.lastChild.textContent = m.who;
    b.onclick = () => { mode = id; localStorage.setItem("btb-prompt-mode", id); answers = load(id); drawModes(); drawForm(); update(); };
    nav.appendChild(b);
  }
}

function drawForm() {
  const m = DATA.modes[mode];
  $("lead").textContent = m.lead;
  const form = $("form"); form.innerHTML = "";
  m.fields.forEach((f, i) => {
    const wrap = document.createElement("div"); wrap.className = "field";
    const id = "f-" + f.key;
    const label = document.createElement("label"); label.className = "name"; label.htmlFor = id; label.textContent = f.label + " ";
    if (f.required) { const r = document.createElement("span"); r.className = "req"; r.textContent = "required"; label.appendChild(r); }
    const help = document.createElement("div"); help.className = "help"; help.textContent = f.help;
    const input = document.createElement(f.kind === "line" ? "input" : "textarea");
    if (f.kind === "line") input.type = "text";
    if (f.kind === "file") input.className = "doc";
    input.id = id; input.value = answers[f.key] || "";
    input.oninput = () => { answers[f.key] = input.value; localStorage.setItem(store(mode), JSON.stringify(answers)); update(); };
    wrap.append(label, help, input);
    if (f.kind === "file") {
      const bar = document.createElement("div"); bar.className = "bar"; bar.style.margin = "6px 0 0";
      const pick = document.createElement("label"); pick.className = "btn"; pick.textContent = "Choose a file…";
      const file = document.createElement("input"); file.type = "file"; file.accept = ".md,.txt,text/markdown,text/plain"; file.hidden = true;
      file.onchange = () => { const r = new FileReader(); r.onload = () => { input.value = r.result; input.oninput(); }; if (file.files[0]) r.readAsText(file.files[0]); };
      pick.appendChild(file); bar.appendChild(pick); wrap.appendChild(bar);
    }
    form.appendChild(wrap);
  });
}

function missing() { return DATA.modes[mode].fields.filter((f) => f.required && !(answers[f.key] || "").trim()).map((f) => f.label); }

function update() {
  const text = render(mode, answers, today());
  $("prompt").textContent = text;
  const steps = $("steps"); steps.innerHTML = "";
  for (const s of DATA.modes[mode].steps) {
    const li = document.createElement("li");
    s.split("{slug}").join(slug()).split("`").forEach((part, i) => {
      if (i % 2) { const c = document.createElement("code"); c.textContent = part; li.appendChild(c); }
      else li.appendChild(document.createTextNode(part));
    });
    steps.appendChild(li);
  }
  const gaps = missing(), s = $("status");
  s.className = "status" + (gaps.length ? " warn" : "");
  s.textContent = gaps.length ? "Still missing: " + gaps.join(", ") + "." : text.length.toLocaleString() + " characters." + (mode === "review" ? "" : " Empty fields become open questions.");
}

$("example").onclick = () => { answers = Object.assign({}, DATA.examples[mode]); localStorage.setItem(store(mode), JSON.stringify(answers)); drawForm(); update(); };
$("clear").onclick = () => { answers = {}; localStorage.removeItem(store(mode)); drawForm(); update(); };
$("copy").onclick = async () => {
  const text = $("prompt").textContent;
  try { await navigator.clipboard.writeText(text); }
  catch (e) { const t = document.createElement("textarea"); t.value = text; document.body.appendChild(t); t.select(); document.execCommand("copy"); t.remove(); }
  $("status").className = "status"; $("status").textContent = "Copied. Paste it into Claude or your agent.";
};
$("download").onclick = () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([$("prompt").textContent], { type: "text/markdown" }));
  a.download = "prompt-" + mode + "-" + slug() + ".md"; a.click(); URL.revokeObjectURL(a.href);
};

drawModes(); drawForm(); update();
</script>
</body>
</html>
"""


def build_page():
    templates = {m["template"]: read(m["template"]).strip() for m in MODES.values() if m["template"]}
    data = {"modes": MODES, "templates": templates, "rules": check_rules(),
            "examples": {k: example(k) for k in MODES}}
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    PAGE.write_text(PAGE_HTML.replace("__DATA__", blob), encoding="utf-8")
    print(f"Wrote {PAGE.relative_to(ROOT)}. Open it in a browser.", file=sys.stderr)


def main():
    argv = sys.argv[1:]
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    if argv[0] == "html":
        return build_page()
    if argv[0] not in MODES:
        sys.exit(f"Unknown kind '{argv[0]}'. Use one of: {', '.join(MODES)}, html.")
    cli(argv[0], argv[1:])


if __name__ == "__main__":
    main()
