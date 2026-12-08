#!/usr/bin/env python3
"""Machine check for a PRD and its architecture document.

    python3 tools/check_docs.py docs/postponement            # check both files
    python3 tools/check_docs.py docs/postponement --trace P-1 # follow one item
    python3 tools/check_docs.py docs/postponement --json      # everything as data

The folder holds prd.md and, once it is written, architecture.md (without it only the PRD is checked).
Exit code 1 means at least one error.
Only the Python standard library is used.
"""
import json
import re
import sys
from pathlib import Path

ID = r"(?:PRD|ARCH)-[A-Z]+|(?:NG|BR|AC|CHK|TR|TL|G|T|P|M|Q|E|S|C|D|F)-\d+"
ID_RE = re.compile(rf"\b({ID})\b")
STATUSES = {"draft", "in-review", "approved", "retired"}
FIELDS = {
    "G": ["Goal", "Measured by"],
    "NG": ["Non-goal"],
    "BR": ["Rule", "Why", "Source", "Checked by"],
    "AC": ["Covers", "Given", "When", "Then"],
    "Q": ["Question", "Owner", "Due", "Blocks"],
    "C": ["Does", "Owns", "Never"],
    "D": ["Decision", "Options", "Chosen", "Why", "Cost"],
}
PRD_P = ["Kind", "Statement", "From"]
# The two kinds of property, and the part of section "Properties" each one is written under.
PARTS = {"invariant": "Invariants", "temporal": "Temporal properties"}
ARCH_P = ["Formula", "Enforced by", "How", "Checked by", "Holds for any model output"]


def parse(path):
    """Return the header, the items and the table rows of one document, or None if it does not exist."""
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    head = dict(re.findall(r"^(\w+):\s*(.*?)\s*$", m.group(1), re.M)) if m else {}
    items, order, dup, cur, table, part = {}, [], [], None, None, ""
    for line in text.splitlines():
        h = re.match(rf"###\s+({ID})\s+(.+)", line)
        if h:
            cur = {"id": h.group(1), "title": h.group(2).strip(), "fields": {}, "part": part}
            (dup if cur["id"] in items else order).append(cur["id"])
            items[cur["id"]] = cur
            table = None
            continue
        if line.startswith("#"):
            cur, table = None, None
            part = line.lstrip("#").strip() if line.startswith("### ") else ""
            continue
        f = re.match(r"-\s+([A-Z][\w -]*?):\s*(.*)", line)
        if f and cur:
            cur["fields"][f.group(1)] = f.group(2).strip()
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if table is None:
                table = cells
            elif not set(line) <= set("|-: "):
                if re.fullmatch(ID, cells[0]):
                    row = {"id": cells[0], "title": cells[1] if len(cells) > 1 else "",
                           "fields": dict(zip(table, cells))}
                    (dup if row["id"] in items else order).append(row["id"])
                    items[row["id"]] = row
        else:
            table = None
    return {"path": str(path), "head": head, "items": items, "order": order, "dup": dup, "text": text}


def refs(value):
    return ID_RE.findall(value or "")


def kind(item_id):
    return item_id.rsplit("-", 1)[0]


def of_kind(doc, k):
    return [doc["items"][i] for i in doc["order"] if kind(i) == k]


def check(prd, arch):
    errors = []

    def err(doc, where, msg):
        errors.append(f"{Path(doc['path']).name}: {where}: {msg}")

    # --- both documents -------------------------------------------------
    docs = [d for d in ((prd, "prd"), (arch, "architecture")) if d[0]]
    for doc, typ in docs:
        for key in ("id", "type", "title", "status", "version", "owner", "date"):
            if not doc["head"].get(key):
                err(doc, "header", f"'{key}' is missing")
        if doc["head"].get("type") != typ:
            err(doc, "header", f"type must be '{typ}'")
        if doc["head"].get("status") not in STATUSES:
            err(doc, "header", f"status must be one of {sorted(STATUSES)}")
        for d in doc["dup"]:
            err(doc, d, "the ID is used twice")
        for word in ("TBD", "TODO", "to be decided", "to be defined"):
            if re.search(rf"\b{word}\b", doc["text"], re.I):
                err(doc, "text", f"'{word}' in the text: make it an open question (Q-n) with an owner and a date")
        for it in doc["items"].values():
            for f in FIELDS.get(kind(it["id"]), []):
                if not it["fields"].get(f):
                    err(doc, it["id"], f"field '{f}' is missing or empty")
        if doc["head"].get("status") == "approved" and of_kind(doc, "Q"):
            err(doc, "header", "status is 'approved' but open questions remain")

    P, A = prd["items"], (arch["items"] if arch else {})
    known = set(P) | set(A) | {prd["head"].get("id"), prd["head"].get("architecture")}
    if arch:
        known.add(arch["head"].get("id"))
    for doc, _ in docs:
        for it in doc["items"].values():
            for f, v in it["fields"].items():
                for r in refs(v):
                    if r not in known:
                        err(doc, it["id"], f"'{f}' names {r}, which does not exist")

    # --- PRD ------------------------------------------------------------
    for br in of_kind(prd, "BR"):
        if "shall" not in br["fields"].get("Rule", ""):
            err(prd, br["id"], "the rule must say what the system 'shall' do")
        acs = [r for r in refs(br["fields"].get("Checked by")) if kind(r) == "AC"]
        if not acs:
            err(prd, br["id"], "no acceptance example checks this rule")
        for ac in acs:
            if ac in P and br["id"] not in refs(P[ac]["fields"].get("Covers")):
                err(prd, br["id"], f"names {ac}, but {ac} does not cover it")
    for ac in of_kind(prd, "AC"):
        for br in refs(ac["fields"].get("Covers")):
            if br in P and ac["id"] not in refs(P[br]["fields"].get("Checked by")):
                err(prd, ac["id"], f"covers {br}, but {br} does not name it")
    for p in of_kind(prd, "P"):
        for f in PRD_P:
            if not p["fields"].get(f):
                err(prd, p["id"], f"field '{f}' is missing or empty")
        k = p["fields"].get("Kind")
        if k not in PARTS:
            err(prd, p["id"], "Kind must be 'invariant' or 'temporal'")
        elif p["part"] != PARTS[k]:
            err(prd, p["id"], f"{'an' if k == 'invariant' else 'a'} {k} property belongs under '### {PARTS[k]}'")
        st = p["fields"].get("Statement", "")
        if k == "invariant":
            if not re.search(r"\b(never|always)\b", st):
                err(prd, p["id"], "an invariant says what 'never' (or 'always') holds")
            if p["fields"].get("Within"):
                err(prd, p["id"], "an invariant holds in every state and has no deadline: remove 'Within'")
        if k == "temporal":
            if not re.search(r"\beventually\b", st):
                err(prd, p["id"], "a temporal property says what 'eventually' happens")
            if not p["fields"].get("Within"):
                err(prd, p["id"], "a temporal property needs 'Within': a deadline")
        if not [r for r in refs(p["fields"].get("From")) if kind(r) == "BR"]:
            err(prd, p["id"], "'From' must name a business rule")

    # --- architecture document -----------------------------------------
    if arch is None:
        return errors
    if arch["head"].get("implements") != prd["head"].get("id"):
        err(arch, "header", "'implements' must be the id of the PRD")
    if arch["head"].get("prd_version") != prd["head"].get("version"):
        err(arch, "header", f"written for PRD {arch['head'].get('prd_version')}, the PRD is now {prd['head'].get('version')}")

    prd_p = {p["id"] for p in of_kind(prd, "P")}
    arch_p = {p["id"] for p in of_kind(arch, "P")}
    for missing in sorted(prd_p - arch_p):
        err(arch, missing, "a property of the PRD that the architecture does not enforce")
    for extra in sorted(arch_p - prd_p):
        err(arch, extra, "a property that is not in the PRD")
    for p in of_kind(arch, "P"):
        for f in ARCH_P:
            if not p["fields"].get(f):
                err(arch, p["id"], f"field '{f}' is missing or empty")
        if not [r for r in refs(p["fields"].get("Enforced by")) if kind(r) == "C"]:
            err(arch, p["id"], "no component enforces it")
        chks = [r for r in refs(p["fields"].get("Checked by")) if kind(r) == "CHK"]
        if not chks:
            err(arch, p["id"], "no check proves it")
        for c in chks:
            if c in A and p["id"] not in refs(A[c]["fields"].get("Proves")):
                err(arch, p["id"], f"names {c}, but {c} does not say it proves {p['id']}")
        k = P[p["id"]]["fields"].get("Kind") if p["id"] in P else None
        if k in PARTS and p["part"] != PARTS[k]:
            err(arch, p["id"], f"{'an' if k == 'invariant' else 'a'} {k} property of the PRD belongs under '### {PARTS[k]}'")
        formula = p["fields"].get("Formula", "")
        if k == "invariant":
            if not formula.startswith("G ") or re.search(r"\bF\s*\(", formula):
                err(arch, p["id"], "an invariant is written 'G (...)' with no 'F' inside")
            if p["fields"].get("Deadline"):
                err(arch, p["id"], "an invariant has no deadline: remove 'Deadline'")
        if k == "temporal":
            if not re.search(r"\bF\s*\(", formula):
                err(arch, p["id"], "a temporal property is written with 'F (...)': eventually")
            if p["fields"].get("Deadline") != P[p["id"]]["fields"].get("Within"):
                err(arch, p["id"], "'Deadline' must repeat the 'Within' of the PRD")
        if p["fields"].get("Holds for any model output") != "yes":
            err(arch, p["id"], "the property depends on what the model says: move the enforcement into code")
    for chk in of_kind(arch, "CHK"):
        for r in refs(chk["fields"].get("Proves")):
            if kind(r) == "P" and r in A and chk["id"] not in refs(A[r]["fields"].get("Checked by")):
                err(arch, chk["id"], f"says it proves {r}, but {r} does not name it")
    proved = {r for chk in of_kind(arch, "CHK") for r in refs(chk["fields"].get("Proves"))}
    for br in of_kind(prd, "BR"):
        if br["id"] not in proved:
            err(arch, br["id"], "no check covers this business rule")

    # the state machine
    states = {s["fields"]["State"]: s for s in of_kind(arch, "S")}
    events = {e["id"] for e in of_kind(arch, "E")}
    final = {n for n, s in states.items() if s["fields"].get("Final") == "yes"}
    out = {n: set() for n in states}
    used = set()
    for tr in of_kind(arch, "TR"):
        to = tr["fields"].get("To", "")
        ev = tr["fields"].get("Event", "")
        used.add(ev)
        if ev not in events:
            err(arch, tr["id"], f"event {ev} is not in the list of events")
        if to not in states:
            err(arch, tr["id"], f"state '{to}' is not in the list of states")
        for frm in [x.strip() for x in tr["fields"].get("From", "").split(",")]:
            if frm not in states:
                err(arch, tr["id"], f"state '{frm}' is not in the list of states")
            elif frm in final:
                err(arch, tr["id"], f"'{frm}' is final and cannot be left")
            else:
                out[frm].add(to)
    for e in sorted(events - used):
        err(arch, e, "no transition uses this event")
    for n in states:
        if n not in final and not out[n]:
            err(arch, states[n]["id"], f"'{n}' is not final and has no way out")
    if states:
        first = next(iter(states))
        seen, todo = {first}, [first]
        while todo:
            for nxt in out.get(todo.pop(), ()):
                if nxt in states and nxt not in seen:
                    seen.add(nxt)
                    todo.append(nxt)
        for n in states:
            if n not in seen:
                err(arch, states[n]["id"], f"'{n}' cannot be reached from '{first}'")
        ends = set(final)
        changed = True
        while changed:
            changed = False
            for n in states:
                if n not in ends and out[n] & ends:
                    ends.add(n)
                    changed = True
        for n in states:
            if n not in ends:
                err(arch, states[n]["id"], f"no final state can be reached from '{n}'")

    # tools
    model_states = {n for n, s in states.items() if s["fields"].get("The model is called") == "yes"}
    for tl in of_kind(arch, "TL"):
        if tl["fields"].get("Kind") not in ("read", "write"):
            err(arch, tl["id"], "Kind must be 'read' or 'write'")
        st = tl["fields"].get("In state", "")
        if st not in states:
            err(arch, tl["id"], f"state '{st}' is not in the list of states")
        if tl["fields"].get("Kind") == "write" and st in model_states:
            err(arch, tl["id"], "a write tool is open in a state where the model is called")
        if not [r for r in refs(tl["fields"].get("Called by")) if kind(r) == "C"]:
            err(arch, tl["id"], "'Called by' must name a component")
    return errors


def trace(prd, arch, start):
    """Everything one item names, and everything that names it, in both documents."""
    docs = [d for d in ((prd, "PRD"), (arch, "ARCH")) if d[0]]
    if not any(start in d["items"] for d, _ in docs):
        return [f"{start} does not exist"]
    names = {r for d, _ in docs if start in d["items"] for v in d["items"][start]["fields"].values() for r in refs(v)}
    lines = []
    for doc, label in docs:
        for i in doc["order"]:
            it = doc["items"][i]
            named = {r for v in it["fields"].values() for r in refs(v)}
            if i == start:
                lines.append(f"* {label:4} {i:7} {it['title']}")
            elif i in names:
                lines.append(f"> {label:4} {i:7} {it['title']}")
            elif start in named:
                lines.append(f"< {label:4} {i:7} {it['title']}")
    return lines


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    folder = Path(args[0])
    prd, arch = parse(folder / "prd.md"), parse(folder / "architecture.md")
    if prd is None:
        sys.exit(f"{folder / 'prd.md'} does not exist")
    if "--trace" in sys.argv:
        print("\n".join(trace(prd, arch, sys.argv[sys.argv.index("--trace") + 1])))
        return
    if "--json" in sys.argv:
        json.dump([{k: d[k] for k in ("path", "head", "items")} for d in (prd, arch) if d], sys.stdout, indent=1)
        return
    errors = check(prd, arch)
    if arch is None:
        print("architecture.md: not written yet, so only the PRD is checked")
    for doc in (d for d in (prd, arch) if d):
        counts = {}
        for i in doc["order"]:
            counts[kind(i)] = counts.get(kind(i), 0) + 1
        print(f"{Path(doc['path']).name}: {doc['head'].get('id')} {doc['head'].get('version')} ({doc['head'].get('status')}): "
              + ", ".join(f"{n} {k}" for k, n in counts.items()))
    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} error(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
