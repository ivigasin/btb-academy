#!/usr/bin/env python3
"""Generate the nine BTB Academy lesson decks as Slides-type content files."""
import html
import json
import os
import sys

import importlib

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/academy/out"
LESSONS = importlib.import_module(sys.argv[2] if len(sys.argv) > 2 else "lessons").LESSONS
NOW = "2026-12-07T16:21:12Z"

CSS = """body{font-family:'Inter',Arial,sans-serif;color:#12223A;}
section{padding:128px 128px 160px;display:flex;flex-direction:column;background:#FAF8F3;color:#12223A;}
h1{font-family:'Space Grotesk',Arial,sans-serif;font-size:88px;font-weight:600;line-height:1.08;}
h2{font-family:'Space Grotesk',Arial,sans-serif;font-size:56px;font-weight:600;line-height:1.1;margin-bottom:40px;}
h3{font-family:'Space Grotesk',Arial,sans-serif;font-size:40px;font-weight:600;line-height:1.2;}
p{font-size:32px;line-height:1.35;}
.eyebrow{font-size:24px;font-weight:600;letter-spacing:2px;line-height:1.2;color:#176B5E;margin-bottom:16px;}
.foot{position:absolute;left:128px;bottom:64px;width:1664px;font-size:24px;line-height:1;color:#46536A;}
.lead{font-size:40px;line-height:1.3;color:#46536A;margin-bottom:40px;}
.note{font-size:32px;line-height:1.35;color:#46536A;margin-top:32px;}
.src{font-size:24px;line-height:1.3;color:#46536A;margin-top:24px;}
.cover{background:#12223A;padding:128px;justify-content:space-between;}
.cover .eyebrow{color:#8FD0C3;margin-bottom:32px;}
.cover h1{color:#FAF8F3;}
.cover .sub{font-size:40px;line-height:1.3;color:#C9D6E3;margin-top:40px;}
.cover .series{font-size:24px;line-height:1.2;color:#C9D6E3;}
.statement{background:#176B5E;justify-content:center;}
.statement .eyebrow{color:#D7EFEA;margin-bottom:32px;}
.statement h1{color:#FAF8F3;}
.statement .sub{font-size:40px;line-height:1.3;color:#E6F3F0;margin-top:48px;}
.statement .foot{color:#D7EFEA;}
.failure{background:#EFEBE1;}
.failure .eyebrow{color:#A4471F;}
.ask{font-family:'Space Grotesk',Arial,sans-serif;font-size:40px;font-weight:600;line-height:1.3;color:#12223A;margin-top:48px;}
.cards{display:flex;gap:32px;}
.card{flex:1;background:#FFFDF8;border:2px solid #D8D2C4;border-radius:16px;padding:36px;display:flex;flex-direction:column;gap:16px;}
.num{font-family:'Space Grotesk',Arial,sans-serif;font-size:56px;font-weight:600;line-height:1;color:#A4471F;}
.numt{font-family:'Space Grotesk',Arial,sans-serif;font-size:56px;font-weight:600;line-height:1;color:#176B5E;}
.cb{font-size:32px;line-height:1.35;color:#46536A;}
.ct{font-family:'Space Grotesk',Arial,sans-serif;font-size:40px;font-weight:600;line-height:1.25;color:#12223A;}
table{width:100%;font-size:32px;line-height:1.35;color:#12223A;}
.thead{background:#EFEBE1;}
th{text-align:left;}
.chain{display:flex;align-items:stretch;}
.node{flex:1;background:#FFFDF8;border:2px solid #D8D2C4;border-radius:16px;padding:28px;display:flex;flex-direction:column;gap:12px;}
.hot{flex:1;background:#E4F1EE;border:3px solid #176B5E;border-radius:16px;padding:28px;display:flex;flex-direction:column;gap:12px;}
.arr{align-self:center;width:56px;margin:0 6px;color:#46536A;border-width:3px;}
.cols{display:flex;gap:32px;}
.pr{align-self:flex-start;font-size:24px;font-weight:600;letter-spacing:2px;line-height:1.2;padding:8px 20px;border-radius:24px;color:#FAF8F3;background:#A4471F;}
.pt{align-self:flex-start;font-size:24px;font-weight:600;letter-spacing:2px;line-height:1.2;padding:8px 20px;border-radius:24px;color:#FAF8F3;background:#176B5E;}
.list{font-size:32px;line-height:1.35;color:#12223A;padding-left:40px;}
.list li{margin-bottom:14px;}
.exercise{background:#12223A;}
.exercise .eyebrow{color:#8FD0C3;}
.exercise h2{color:#FAF8F3;}
.exercise .foot{color:#C9D6E3;}
.main{flex:2;display:flex;flex-direction:column;}
.side{flex:1;display:flex;flex-direction:column;gap:24px;}
.case{font-size:32px;line-height:1.35;color:#C9D6E3;margin-bottom:32px;}
.steps{font-size:40px;line-height:1.3;color:#FAF8F3;padding-left:52px;}
.steps li{margin-bottom:22px;}
.stepss{font-size:32px;line-height:1.35;color:#FAF8F3;padding-left:44px;}
.stepss li{margin-bottom:16px;}
.box{background:#1C3152;border-radius:16px;padding:28px;display:flex;flex-direction:column;gap:8px;}
.bl{font-size:24px;font-weight:600;letter-spacing:2px;line-height:1.2;color:#8FD0C3;}
.bv{font-size:32px;line-height:1.35;color:#FAF8F3;}
.btb{background:#EFEBE1;}
.next{font-size:32px;line-height:1.35;color:#46536A;margin-top:40px;}
.st{position:absolute;width:320px;height:104px;box-sizing:border-box;border:2px solid #46536A;border-radius:12px;background:#FFFDF8;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:2px;}
.sth{position:absolute;width:320px;height:104px;box-sizing:border-box;border:3px solid #176B5E;border-radius:12px;background:#E4F1EE;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:2px;}
.stf{position:absolute;width:320px;height:104px;box-sizing:border-box;border:2px solid #46536A;border-radius:52px;background:#EFEBE1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:2px;}
.stn{font-size:28px;font-weight:600;line-height:1.2;color:#12223A;}
.sts{font-size:24px;line-height:1.2;color:#46536A;}
.ev{position:absolute;height:32px;font-size:24px;line-height:32px;color:#46536A;}
.cn{color:#46536A;border-width:3px;}
.fx{font-size:32px;font-weight:600;line-height:1.35;color:#176B5E;}
.tr{display:flex;align-items:center;gap:16px;margin-bottom:28px;}
.trl{width:300px;font-family:'Space Grotesk',Arial,sans-serif;font-size:40px;font-weight:600;line-height:1.2;color:#12223A;}
.d0{width:64px;height:64px;box-sizing:border-box;border:3px solid #46536A;border-radius:32px;font-size:32px;line-height:58px;text-align:center;color:#46536A;}
.dp{width:64px;height:64px;box-sizing:border-box;border:3px solid #176B5E;border-radius:32px;background:#176B5E;font-size:32px;font-weight:600;line-height:58px;text-align:center;color:#FAF8F3;}
.dq{width:64px;height:64px;box-sizing:border-box;border:3px solid #A4471F;border-radius:32px;background:#A4471F;font-size:32px;font-weight:600;line-height:58px;text-align:center;color:#FAF8F3;}
.trc{flex:1;font-size:32px;line-height:1.35;color:#46536A;margin-left:24px;}
.hotrow{background:#E4F1EE;font-weight:600;}
.cw{display:flex;gap:40px;align-items:flex-start;}
.code{flex:none;width:1080px;box-sizing:border-box;background:#12223A;border-radius:16px;padding:32px 40px;}
.cl{font-family:'Roboto Mono','Courier New',monospace;font-variant-ligatures:none;font-size:32px;line-height:1.4;color:#FAF8F3;white-space:pre;}
.cls{font-family:'Roboto Mono','Courier New',monospace;font-variant-ligatures:none;font-size:24px;line-height:1.4;color:#FAF8F3;white-space:pre;}
.cc{color:#8FD0C3;}
.cg{margin-top:0.7em;}
.i2{padding-left:1.2em;}
.i4{padding-left:2.4em;}
.i6{padding-left:3.6em;}
.i8{padding-left:4.8em;}
.cnotes{flex:1;display:flex;flex-direction:column;gap:28px;}
.cnb{display:flex;flex-direction:column;gap:6px;}
.cnl{font-size:24px;font-weight:600;letter-spacing:2px;line-height:1.2;color:#176B5E;}
.cnt{font-size:32px;line-height:1.35;color:#46536A;}
.sides{flex:1;display:flex;flex-direction:column;gap:16px;}
.boxs{background:#1C3152;border-radius:16px;padding:20px 24px;display:flex;flex-direction:column;gap:6px;}
.bvs{font-size:24px;line-height:1.3;color:#FAF8F3;}
.team{font-size:32px;line-height:1.35;color:#12223A;margin-top:40px;}
.key{position:absolute;left:128px;top:300px;width:520px;font-size:24px;line-height:1.4;color:#46536A;}
"""


def e(text):
    return html.escape(text, quote=False)


def eyebrow(text):
    return f'<p class="eyebrow">{e(text.upper())}</p>'


def cards_html(cards, big=False, numbered=None):
    out = ['<div class="cards">']
    for i, c in enumerate(cards, 1):
        out.append('<div class="card">')
        if numbered:
            out.append(f'<p class="{numbered}">{i}</p>')
        if isinstance(c, str):
            out.append(f'<p class="{"ct" if big else "cb"}">{e(c)}</p>')
        else:
            out.append(f'<h3>{e(c[0])}</h3>')
            if len(c) > 2:
                out.append(f'<p class="fx">{e(c[2])}</p>')
            out.append(f'<p class="cb">{e(c[1])}</p>')
        out.append('</div>')
    out.append('</div>')
    return "\n".join(out)


def table_html(headers, rows, widths=None, hot=None):
    out = ['<table>', '<tr class="thead">']
    for i, h in enumerate(headers):
        w = f' style="width:{widths[i]}%"' if widths else ""
        out.append(f'<th{w}>{e(h)}</th>')
    out.append('</tr>')
    for ri, r in enumerate(rows):
        tr = '<tr class="hotrow">' if ri == hot else '<tr>'
        out.append(tr + "".join(f'<td>{e(c)}</td>' for c in r) + '</tr>')
    out.append('</table>')
    return "\n".join(out)


def code_html(s):
    small = s.get("small")
    limit = 69 if small else 52
    cls = "cls" if small else "cl"
    marker = s.get("comment")
    out = ['<div class="cw">', '<div class="code">']
    gap = False
    for raw in s["code"].strip("\n").split("\n"):
        if not raw.strip():
            gap = True
            continue
        if len(raw) > limit:
            raise ValueError(f"code line too long ({len(raw)} > {limit}): {raw}")
        indent = len(raw) - len(raw.lstrip(" "))
        if indent not in (0, 2, 4, 6, 8):
            raise ValueError(f"indent {indent}: {raw}")
        text = raw.lstrip(" ")
        classes = [cls] + (["cg"] if gap else []) + ([f"i{indent}"] if indent else [])
        gap = False
        body = e(text)
        if marker:
            if text.startswith(marker):
                body = f'<span class="cc">{e(text)}</span>'
            else:
                k = text.find(" " + marker)
                if k >= 0:
                    body = f'{e(text[:k])}<span class="cc">{e(text[k:])}</span>'
        out.append(f'<p class="{" ".join(classes)}">{body}</p>')
    out.append('</div>')
    out.append('<div class="cnotes">')
    for label, text in s["points"]:
        if len(text) > 112:
            raise ValueError(f"code note too long ({len(text)}): {text}")
        out.append(f'<div class="cnb"><p class="cnl">{e(label.upper())}</p><p class="cnt">{e(text)}</p></div>')
    out.append('</div>')
    out.append('</div>')
    return "\n".join(out)


def slide_body(s, L):
    k = s["kind"]
    if k == "cover":
        return (
            '<div>\n'
            f'{eyebrow(L.get("cover_eyebrow", "BTB Academy · Lesson %d of 19" % L["n"]))}\n'
            f'<h1>{e(L["title"])}</h1>\n'
            f'<p class="sub">{e(L["question"])}</p>\n'
            '</div>\n'
            f'<p class="series">{e(L.get("series_line", "Agentic AI architecture · 90 minutes"))}</p>'
        )
    if k == "failure":
        return (
            f'{eyebrow("Opening failure")}\n<h2>{e(s["title"])}</h2>\n'
            f'{cards_html(s["steps"], numbered="num")}\n'
            f'<p class="ask">{e(s["ask"])}</p>'
        )
    if k == "statement":
        sub = f'\n<p class="sub">{e(s["sub"])}</p>' if s.get("sub") else ""
        return f'{eyebrow(s["eyebrow"])}\n<h1>{e(s["text"])}</h1>{sub}'
    if k == "cards":
        lead = f'<p class="lead">{e(s["lead"])}</p>\n' if s.get("lead") else ""
        note = f'\n<p class="note">{e(s["note"])}</p>' if s.get("note") else ""
        src = f'\n<p class="src">{e(s["src"])}</p>' if s.get("src") else ""
        return (
            f'{eyebrow(s["eyebrow"])}\n<h2>{e(s["title"])}</h2>\n{lead}'
            f'{cards_html(s["cards"])}{note}{src}'
        )
    if k == "table":
        note = f'\n<p class="note">{e(s["note"])}</p>' if s.get("note") else ""
        return (
            f'{eyebrow(s["eyebrow"])}\n<h2>{e(s["title"])}</h2>\n'
            f'{table_html(s["headers"], s["rows"], s.get("widths"), s.get("hot"))}{note}'
        )
    if k == "chain":
        parts = ['<div class="chain">']
        for i, n in enumerate(s["nodes"]):
            if i:
                parts.append('<x-connector class="arr"></x-connector>')
            cls = "hot" if i == s.get("hot", -1) else "node"
            parts.append(f'<div class="{cls}"><h3>{e(n[0])}</h3><p class="cb">{e(n[1])}</p></div>')
        parts.append('</div>')
        note = f'\n<p class="note">{e(s["note"])}</p>' if s.get("note") else ""
        return f'{eyebrow(s["eyebrow"])}\n<h2>{e(s["title"])}</h2>\n' + "\n".join(parts) + note
    if k == "props":
        def col(cls, label, items):
            lis = "".join(f'<li>{e(i)}</li>' for i in items)
            return f'<div class="card"><p class="{cls}">{label}</p><ul class="list">{lis}</ul></div>'
        return (
            f'{eyebrow("Properties")}\n<h2>{e(s["title"])}</h2>\n'
            '<div class="cols">\n'
            f'{col("pr", "NEVER", s["never"])}\n{col("pt", "EVENTUALLY", s["eventually"])}\n'
            '</div>\n'
            f'<p class="note">{e(s["enforcer"])}</p>'
        )
    if k == "exercise" and s.get("roles"):
        cls = "stepss" if s.get("small") else "steps"
        lis = "".join(f'<li>{e(i)}</li>' for i in s["steps"])
        boxes = []
        for label, text in list(s["roles"]) + [("Output", s["output"])]:
            if len(text) > (125 if label == "Output" else 84):
                raise ValueError(f"exercise box too long ({len(text)}): {text}")
            boxes.append(f'<div class="boxs"><p class="bl">{e(label.upper())}</p><p class="bvs">{e(text)}</p></div>')
        return (
            f'{eyebrow(s.get("eyebrow", "Draw it in your team · 20 minutes"))}\n<h2>{e(s["title"])}</h2>\n'
            '<div class="cols">\n<div class="main">\n'
            f'<p class="case">{e(s["case"])}</p>\n<ol class="{cls}">{lis}</ol>\n</div>\n'
            '<div class="sides">\n' + "\n".join(boxes) + '\n</div>\n</div>'
        )
    if k == "exercise":
        cls = "stepss" if s.get("small") else "steps"
        lis = "".join(f'<li>{e(i)}</li>' for i in s["steps"])
        return (
            f'{eyebrow(s.get("eyebrow", "Draw it · 20 minutes"))}\n<h2>{e(s["title"])}</h2>\n'
            '<div class="cols">\n<div class="main">\n'
            f'<p class="case">{e(s["case"])}</p>\n<ol class="{cls}">{lis}</ol>\n</div>\n'
            '<div class="side">\n'
            f'<div class="box"><p class="bl">TEAMS</p><p class="bv">{e(s.get("teams", "Three or four people. Paper in the room, the shared board for remote."))}</p></div>\n'
            f'<div class="box"><p class="bl">OUTPUT</p><p class="bv">{e(s["output"])}</p></div>\n'
            '</div>\n</div>'
        )
    if k == "takeaways":
        return f'{eyebrow("Take away")}\n<h2>{e(s["title"])}</h2>\n{cards_html(s["items"], big=True, numbered="numt")}'
    if k == "btb":
        return (
            f'{eyebrow("At BTB")}\n<h2>{e(s["title"])}</h2>\n'
            f'{cards_html(s["questions"], big=True)}\n'
            + (f'<p class="team">{e(s["team"])}</p>\n' if s.get("team") else "")
            + f'<p class="next">{e(s["next"])}</p>'
        )
    if k == "code":
        return f'{eyebrow(s["eyebrow"])}\n<h2>{e(s["title"])}</h2>\n{code_html(s)}'
    if k == "statediagram":
        return state_diagram(s)
    if k == "traces":
        rows = []
        for label, dots, caption in s["rows"]:
            cells = "".join(
                f'<p class="{ {"p": "dp", "q": "dq"}.get(d, "d0") }">{d if d in "pq" else "·"}</p>' for d in dots)
            rows.append(f'<div class="tr"><p class="trl">{e(label)}</p>{cells}<p class="trc">{e(caption)}</p></div>')
        note = f'\n<p class="note">{e(s["note"])}</p>' if s.get("note") else ""
        return f'{eyebrow(s["eyebrow"])}\n<h2>{e(s["title"])}</h2>\n' + "\n".join(rows) + note
    raise ValueError(k)


def state_diagram(s):
    X0, Y0 = 128, 272
    boxes = [
        ("st", 672, 0, "Received", "request stored"),
        ("sth", 672, 268, "Thinking", "the model is called"),
        ("st", 1344, 268, "Calling a tool", "code runs the step"),
        ("st", 672, 536, "Awaiting approval", "a human decides"),
        ("stf", 0, 268, "Done", "answer delivered"),
        ("stf", 0, 536, "Escalated", "a human takes over"),
        ("stf", 1344, 0, "Failed", "run stopped"),
    ]
    # (x1, y1, x2, y2, route) in diagram coordinates
    conns = [
        (832, 104, 832, 268, None),      # received -> thinking
        (672, 300, 320, 300, None),      # thinking -> done
        (672, 344, 320, 572, "elbow"),   # thinking -> escalated (step limit)
        (992, 300, 1344, 300, None),     # thinking -> calling
        (1344, 344, 992, 344, None),     # calling -> thinking
        (780, 372, 780, 536, None),      # thinking -> awaiting
        (884, 536, 884, 372, None),      # awaiting -> thinking (denied)
        (992, 588, 1504, 372, "hv"),     # awaiting -> calling (approved)
        (672, 604, 320, 604, None),      # awaiting -> escalated (timeout)
        (1504, 268, 1504, 104, None),    # calling -> failed
    ]
    labels = [
        (848, 168, 280, "left", "request accepted"),
        (336, 256, 320, "center", "answer proposed"),
        (512, 388, 240, "left", "step limit hit"),
        (1008, 256, 320, "center", "safe step proposed"),
        (1008, 356, 320, "center", "tool result"),
        (500, 470, 264, "right", "risky step proposed"),
        (900, 438, 140, "left", "denied"),
        (1100, 544, 240, "center", "approved"),
        (512, 560, 144, "center", "timeout"),
        (1210, 168, 278, "right", "retries exhausted"),
    ]
    out = [
        f'<p class="eyebrow" style="position:absolute;left:128px;top:128px;width:1664px">{e(s["eyebrow"].upper())}</p>',
        f'<h2 style="position:absolute;left:128px;top:172px;width:1664px">{e(s["title"])}</h2>',
        '<p class="key">Arrow labels are events.<br>Rounded boxes are final states.</p>',
    ]
    for cls, x, y, name, sub in boxes:
        out.append(
            f'<div class="{cls}" style="left:{x + X0}px;top:{y + Y0}px">'
            f'<p class="stn">{e(name)}</p><p class="sts">{e(sub)}</p></div>'
        )
    for x1, y1, x2, y2, route in conns:
        r = f' route="{route}"' if route else ""
        out.append(
            f'<x-connector class="cn" x1="{x1 + X0}" y1="{y1 + Y0}" x2="{x2 + X0}" y2="{y2 + Y0}"{r}></x-connector>'
        )
    for x, y, w, align, text in labels:
        out.append(
            f'<p class="ev" style="left:{x + X0}px;top:{y + Y0}px;width:{w}px;text-align:{align}">{e(text)}</p>'
        )
    return "\n".join(out)


DEFAULT_NOTES = {
    "cover": "Before the room settles: say the lesson in one sentence and name the question on the slide. One minute.",
    "failure": "Minutes 0 to 10. Read the three steps aloud, then ask the question at the bottom. Take one answer from each team before any theory. Do not correct them yet.",
    "statement": "Minutes 10 to 20. This is the one decision of the lesson. Link it to the failure: the failure is what happens when nobody made this decision on purpose.",
    "props": "Minutes 50 to 60. Read each statement and ask one team which component should enforce it. Write the answers next to the statements.",
    "exercise": "Minutes 60 to 80. The four teams work separately, each with its PM. One architect stays with two teams, the other architect with the other two. Remote members join their own team.",
    "takeaways": "Minutes 80 to 88. Each team presents in two minutes. The architects say what differs between the four results, then close with these three points.",
    "btb": "Minutes 88 to 90. Each team picks one question and answers it for its own domain before the next lesson. The architects collect the four answers and open the next lesson with them.",
}


def build(L):
    root = os.path.join(OUT, L.get("dir", f"L{L['n']}"), "project")
    os.makedirs(os.path.join(root, "slides"), exist_ok=True)
    slides = L["slides"]
    total = len(slides)
    order = []
    for i, s in enumerate(slides, 1):
        sid = s["id"]
        order.append(sid)
        k = s["kind"]
        cls = {"cards": "content", "table": "content", "chain": "content",
               "props": "content", "takeaways": "content", "statediagram": "content", "traces": "content", "code": "content"}.get(k, k)
        body = slide_body(s, L)
        foot = "" if k == "cover" else (
            f'\n<p class="foot">BTB Academy · {e(L.get("tag", "Lesson %d" % L["n"]))} · {e(L["title"])} · {i}/{total}</p>'
        )
        notes = s.get("notes") or DEFAULT_NOTES.get(k) or "Minutes 20 to 50. Walk through the slide in order; ask for one example from the room."
        doc = (
            f'<section id="{sid}" class="{cls}" data-transition="fade">\n'
            f'{body}{foot}\n<aside>{e(notes)}</aside>\n</section>\n'
        )
        with open(os.path.join(root, "slides", f"{sid}.html"), "w", encoding="utf-8") as f:
            f.write(doc)
    first_concept = next(s["id"] for s in slides if s["kind"] not in ("cover", "failure", "statement") and not s.get("intro"))
    index = {
        "v": 5,
        "createdOnFiles": {"v": 1, "at": NOW},
        "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]},
        "title": L["deck_title"],
        "order": order,
        "cover": "cover",
        "sections": {
            "s1": {"description": "The opening failure and the architecture question it raises.", "start": "cover"},
            "s2": {"description": "The options for the decision, with their trade-offs.", "start": first_concept},
            "s3": {"description": "The properties this part must guarantee, and the team exercise.",
                   "start": "props" if "props" in order else "exercise"},
            "s4": {"description": "Debrief: the takeaways and the questions for BTB.", "start": "takeaways"},
        },
        "faces": {
            "space-grotesk": {"family": "Space Grotesk", "href": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&display=swap"},
            "inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap"},
        },
        "designSystems": [],
    }
    for key, text in zip(("s1", "s2", "s3", "s4"), L.get("sections_desc", ())):
        index["sections"][key]["description"] = text
    if L.get("mono"):
        index["faces"]["roboto-mono"] = {"family": "Roboto Mono", "href": "https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400&display=swap"}
    with open(os.path.join(root, "deck.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
    with open(os.path.join(root, "deck.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    return total


if __name__ == "__main__":
    for L in LESSONS:
        n = build(L)
        print(f"{L.get('dir', 'L%d' % L['n'])}: {n} slides  {L['deck_title']}")
