import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD, MONO } from "../theme";
import { Plan } from "../timing";
import { Column, Note, Scene, focus, rise } from "../ui";

export const Cards: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const long = Math.max(...s.cards.map((c: string[]) => c[1].length)) > 112;
  return (
    <Scene bg={C.paper}>
      <Column eyebrow={s.eyebrow} title={s.title} gap={34}>
        {s.lead ? <div style={{ fontSize: 38, lineHeight: 1.34, color: C.soft, maxWidth: 1500, ...rise(frame, p.x.lead, 24) }}>{s.lead}</div> : null}
        <div style={{ display: "flex", gap: 30, alignItems: "stretch" }}>
          {s.cards.map((c: string[], i: number) => {
            const f = focus(frame, p.at, i, p.x.all);
            return (
              <div
                key={i}
                style={{
                  flex: 1,
                  backgroundColor: C.white,
                  borderRadius: 22,
                  padding: "34px 34px 38px",
                  border: `3px solid ${f.emph > 0.5 ? C.teal : C.line}`,
                  boxShadow: `0 ${18 * f.emph}px ${44 * f.emph}px rgba(18,34,58,${0.12 * f.emph})`,
                  opacity: f.opacity,
                  translate: `0px ${(1 - f.on) * 50 - 8 * f.emph}px`,
                }}
              >
                <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 38, lineHeight: 1.16, color: C.ink }}>{c[0]}</div>
                <div style={{ fontSize: long ? 30 : 32, lineHeight: 1.4, color: C.soft, marginTop: 18 }}>{c[1]}</div>
                {c[2] ? (
                  <div style={{ fontFamily: MONO, fontSize: 25, lineHeight: 1.4, color: C.teal, backgroundColor: C.sand, borderRadius: 12, padding: "14px 18px", marginTop: 22, fontVariantLigatures: "none" }}>
                    {c[2]}
                  </div>
                ) : null}
              </div>
            );
          })}
        </div>
        {s.note ? <Note at={p.x.note}>{s.note}</Note> : null}
      </Column>
    </Scene>
  );
};
