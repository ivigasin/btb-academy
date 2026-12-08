# BTB Academy

A course of 19 lessons for the R&D teams of BTB: agentic AI architecture, formal and temporal logic, and logic tools.
It is taught to four product teams, each a PM and developers, by the two architects. One lesson every two weeks, 90 minutes each.
Every exercise uses the same invented company, MegaLoans.

## What is here

| Folder | What |
| --- | --- |
| `decks/pdf/` | The 19 lesson decks as PDF, one page per slide. Speaker notes are not in the PDFs. |
| `decks/built/` | The same decks as HTML slides with speaker notes, one folder per lesson (`L1`-`L9`, `G1`-`G4`, `T1`-`T6`). |
| `decks/source/` | The generator. `lessons*.py` hold the text, `course.py` builds the team course, `gen.py` writes the slides. |
| `films/` | One silent intro film per lesson (MP4, 1080p, 2.5 to 4 minutes). Play it before the first slide. |
| `video/` | The Remotion project that renders the films. See `video/README.md`. |
| `docs/` | The course plan, the index of decks, and the first nine-lesson plan (superseded, old names). |
| `appendix/` | Appendix A: structure and example of a PRD and of an architecture document, templates, and a check script. |
| `code/` | The code shown on the slides of lessons 14 to 17, as it was run. |

## The lessons

| No. | Part | Lesson | Deck folder |
| --- | --- | --- | --- |
| 1 | Architecture | An agent is a state machine | L1 |
| 2 | Architecture | Properties before architecture | L2 |
| 3 | Architecture | Do you need an agent at all? | L3 |
| 4 | Architecture | Where the run lives | L4 |
| 5 | Architecture | Context architecture | L5 |
| 6 | Architecture | The tool layer | L6 |
| 7 | Architecture | The control layer | L7 |
| 8 | Architecture | Quality and evidence | L8 |
| 9 | Architecture | Multi-agent topologies | L9 |
| 10 | Logic | Formal logic: one sentence, one reading | G1 |
| 11 | Logic | Temporal logic: properties over time | G2 |
| 12 | Logic | Checking properties | G3 |
| 13 | Logic | Logic for agents | G4 |
| 14 | Tools | Prolog: rules you can query | T1 |
| 15 | Tools | Datalog: recursive queries that stop | T2 |
| 16 | Tools | OPA: one place for "is this allowed?" | T3 |
| 17 | Tools | Z3: find the input that breaks the rule | T4 |
| 18 | Tools | Alloy 6: test a design before the code | T5 |
| 19 | Tools | Lean 4: proofs that a machine checks | T6 |

## Rebuild

```
cd decks/source && python3 gen.py ../built course      # the slides, from the lesson text
python3 appendix/tools/check_docs.py appendix/docs/postponement   # the appendix examples
cd video && npm i && npm run films                     # the films (needs Chrome and ffmpeg)
```

## Not verified

- The Alloy 6 code (lesson 18) and the Lean 4 code (lesson 19) were written from the documentation and not run.
- The Datalog rules of lesson 15 were run in SWI-Prolog with tabling, not in Souffle.
- The design in the appendix example was not built or run.
- The films were checked from sampled frames, not watched end to end.
- MegaLoans and all its rules and numbers are invented. They are not BTB policy.

## Licence note

The films are rendered with Remotion. Remotion is free for individuals and for companies of up to three people;
a larger company needs a Remotion company licence: https://www.remotion.dev/docs/license/pricing
