import React from "react";
import { useCurrentFrame } from "remotion";
import { C, MONO } from "../theme";
import { Plan } from "../timing";
import { Column, Scene, focus, label, lin } from "../ui";

const splitComment = (line: string, mark: string): [string, string] => {
  let from = 0;
  for (;;) {
    const i = line.indexOf(mark, from);
    if (i < 0) return [line, ""];
    if (i === 0 || line[i - 1] === " " || line.slice(0, i).trim() === "") return [line.slice(0, i), line.slice(i)];
    from = i + 1;
  }
};

export const Code: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const lines: string[] = String(s.code).replace(/^\n+|\n+$/g, "").split("\n");
  const longest = Math.max(...lines.map((l) => l.length));
  const PANEL = 1030;
  const size = Math.floor(Math.min(31, (PANEL - 84) / (0.602 * longest), 600 / (1.5 * lines.length)));
  return (
    <Scene bg={C.paper}>
      <Column eyebrow={s.eyebrow} title={s.title} gap={34}>
        <div style={{ display: "flex", gap: 50, alignItems: "flex-start" }}>
          <div style={{ flex: "none", width: PANEL, boxSizing: "border-box", backgroundColor: C.ink, borderRadius: 22, padding: "34px 42px 38px", fontFamily: MONO, fontSize: size, lineHeight: 1.5, color: C.paper, fontVariantLigatures: "none", opacity: lin(frame, 14, 10) }}>
            {lines.map((l, i) => {
              const t = lin(frame, p.x.type + i * 4, 9);
              const [code, com] = splitComment(l, s.comment);
              return (
                <div key={i} style={{ whiteSpace: "pre", height: l.trim() === "" ? size * 0.75 : undefined, clipPath: `inset(0 ${(1 - t) * 100}% 0 0)` }}>
                  {code}
                  <span style={{ color: C.tealL }}>{com}</span>
                </div>
              );
            })}
          </div>
          <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 30 }}>
            {s.points.map((pt: string[], i: number) => {
              const f = focus(frame, p.at, i, p.x.all);
              return (
                <div key={i} style={{ borderLeft: `8px solid ${f.emph > 0.5 ? C.teal : C.line}`, paddingLeft: 26, opacity: f.opacity, translate: `${(1 - f.on) * 50}px 0px` }}>
                  <div style={{ ...label(false), fontSize: 23 }}>{pt[0]}</div>
                  <div style={{ fontSize: 31, lineHeight: 1.36, color: C.ink, marginTop: 8, fontWeight: 500 }}>{pt[1]}</div>
                </div>
              );
            })}
          </div>
        </div>
      </Column>
    </Scene>
  );
};
