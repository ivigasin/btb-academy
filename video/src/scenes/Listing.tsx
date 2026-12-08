import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD } from "../theme";
import { Plan } from "../timing";
import { Column, Note, Scene, focus, label, prog } from "../ui";

// Three takeaways: big numbers, one in focus at a time.
export const Takeaways: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  return (
    <Scene bg={C.ink}>
      <Column eyebrow="Take away" title={s.title} dark gap={50}>
        <div style={{ display: "flex", flexDirection: "column", gap: 44 }}>
          {s.items.map((it: string, i: number) => {
            const f = focus(frame, p.at, i, p.x.all);
            return (
              <div key={i} style={{ display: "flex", gap: 44, alignItems: "center", opacity: f.opacity, translate: `0px ${(1 - f.on) * 40}px` }}>
                <div style={{ flex: "none", width: 96, fontFamily: HEAD, fontWeight: 600, fontSize: 120, lineHeight: 0.9, color: C.tealL, scale: `${0.7 + 0.3 * f.on}`, transformOrigin: "left center" }}>{i + 1}</div>
                <div style={{ fontSize: 46, lineHeight: 1.28, color: C.paper, fontWeight: 500, maxWidth: 1400 }}>{it}</div>
              </div>
            );
          })}
        </div>
      </Column>
    </Scene>
  );
};

// The closing questions for BTB and the line about the next lesson.
export const Btb: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const all = [...p.at, p.x.next];
  const nx = prog(frame, p.x.next, 18);
  return (
    <Scene bg={C.sand}>
      <Column eyebrow="At BTB" title={s.title} gap={36}>
        <div style={{ display: "flex", flexDirection: "column", gap: 24 }}>
          {s.questions.map((q: string, i: number) => {
            const f = focus(frame, all, i, p.x.next);
            return (
              <div key={i} style={{ display: "flex", gap: 30, alignItems: "center", backgroundColor: C.white, borderRadius: 20, padding: "24px 34px", border: `3px solid ${f.emph > 0.5 && nx < 0.5 ? C.teal : C.line}`, opacity: f.opacity, translate: `${(1 - f.on) * -50}px 0px` }}>
                <div style={{ flex: "none", width: 60, height: 60, borderRadius: 30, backgroundColor: C.teal, color: C.paper, fontFamily: HEAD, fontWeight: 600, fontSize: 38, display: "flex", alignItems: "center", justifyContent: "center" }}>?</div>
                <div style={{ fontSize: 40, lineHeight: 1.28, color: C.ink, fontWeight: 500 }}>{q}</div>
              </div>
            );
          })}
        </div>
        <div style={{ fontSize: 28, lineHeight: 1.36, color: C.soft, opacity: prog(frame, p.at[p.at.length - 1] + 20, 18), maxWidth: 1500 }}>{s.team}</div>
        <div style={{ marginTop: "auto", opacity: nx, translate: `0px ${(1 - nx) * 30}px` }}>
          <div style={{ ...label(false, C.rust) }}>Next</div>
          <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 40, lineHeight: 1.24, color: C.ink, marginTop: 8, maxWidth: 1560 }}>{s.next.replace(/^Next lesson, number /, "Lesson ")}</div>
        </div>
      </Column>
    </Scene>
  );
};

export { Note };
