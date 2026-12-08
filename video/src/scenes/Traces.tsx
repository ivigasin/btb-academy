import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD, MONO } from "../theme";
import { Plan } from "../timing";
import { Column, Note, Scene, focus, prog } from "../ui";

// Each row is one behaviour. The states fill in from left to right, like time passing.
export const Traces: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  return (
    <Scene bg={C.paper}>
      <Column eyebrow={s.eyebrow} title={s.title} gap={36}>
        <div style={{ display: "flex", flexDirection: "column", gap: 26, marginTop: 10 }}>
          {s.rows.map((r: string[], i: number) => {
            const f = focus(frame, [...p.at, p.x.note], i, p.x.note);
            return (
              <div key={i} style={{ display: "flex", alignItems: "center", gap: 18, opacity: f.opacity }}>
                <div style={{ flex: "none", width: 230, fontFamily: MONO, fontSize: 50, fontWeight: 500, color: C.ink, fontVariantLigatures: "none" }}>{r[0]}</div>
                {r[1].split("").map((d, k) => {
                  const on = prog(frame, p.at[i] + 8 + k * 5, 12);
                  const fill = d === "p" ? C.teal : d === "q" ? C.rust : "transparent";
                  return (
                    <div
                      key={k}
                      style={{
                        flex: "none",
                        width: 78,
                        height: 78,
                        borderRadius: 39,
                        boxSizing: "border-box",
                        border: `4px solid ${d === "p" ? C.teal : d === "q" ? C.rust : C.line}`,
                        backgroundColor: fill,
                        color: C.paper,
                        fontFamily: HEAD,
                        fontWeight: 600,
                        fontSize: 38,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                        opacity: on,
                        scale: `${0.4 + 0.6 * on}`,
                      }}
                    >
                      {d === "p" || d === "q" ? d : ""}
                    </div>
                  );
                })}
                <div style={{ fontSize: 34, lineHeight: 1.28, color: C.ink, fontWeight: 500, marginLeft: 26, opacity: prog(frame, p.at[i] + 8 + 8 * 5, 16) }}>{r[2]}</div>
              </div>
            );
          })}
        </div>
        <Note at={p.x.note}>{s.note}</Note>
      </Column>
    </Scene>
  );
};
