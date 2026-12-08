import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD } from "../theme";
import { Plan } from "../timing";
import { Column, Note, Scene, prog } from "../ui";

export const Chain: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const n = s.nodes.length;
  const done = prog(frame, p.x.note, 16);
  return (
    <Scene bg={C.paper}>
      <Column eyebrow={s.eyebrow} title={s.title} gap={40}>
        <div style={{ display: "flex", alignItems: "stretch", marginTop: 30 }}>
          {s.nodes.map((nd: string[], i: number) => {
            const on = prog(frame, p.at[i], 18);
            const off = i + 1 < n ? prog(frame, p.at[i + 1], 14) : done;
            const act = on * (1 - off);
            const hot = s.hot === i ? done : 0;
            const dark = act > 0.5;
            return (
              <React.Fragment key={i}>
                {i > 0 ? (
                  <div style={{ flex: "none", width: 76, display: "flex", alignItems: "center" }}>
                    <svg width={76} height={40} viewBox="0 0 76 40">
                      <line x1={6} y1={20} x2={6 + 52 * on} y2={20} stroke={C.teal} strokeWidth={5} strokeLinecap="round" />
                      <path d="M52 8 L68 20 L52 32" fill="none" stroke={C.teal} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" opacity={prog(frame, p.at[i] + 6, 10)} />
                    </svg>
                  </div>
                ) : null}
                <div
                  style={{
                    flex: 1,
                    borderRadius: 22,
                    padding: "34px 30px 38px",
                    backgroundColor: dark ? C.ink : C.white,
                    border: `3px solid ${dark ? C.ink : hot > 0.5 ? C.teal : C.line}`,
                    boxShadow: hot > 0.5 ? `inset 0 -10px 0 ${C.teal}` : "none",
                    opacity: on,
                    scale: `${0.9 + 0.1 * on + 0.03 * act}`,
                  }}
                >
                  <div style={{ fontSize: 24, fontWeight: 600, letterSpacing: "0.12em", color: dark ? C.tealL : C.teal }}>STEP {i + 1}</div>
                  <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 42, lineHeight: 1.12, color: dark ? C.paper : C.ink, marginTop: 12 }}>{nd[0]}</div>
                  <div style={{ fontSize: 30, lineHeight: 1.36, color: dark ? C.mist : C.soft, marginTop: 16 }}>{nd[1]}</div>
                </div>
              </React.Fragment>
            );
          })}
        </div>
        <Note at={p.x.note}>{s.note}</Note>
      </Column>
    </Scene>
  );
};
