import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD, PADX } from "../theme";
import { CASE_MAX, Plan } from "../timing";
import { Column, Scene, focus, label, prog } from "../ui";

export const Exercise: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const showCase = s.case.length <= CASE_MAX;
  const boxes: string[][] = [...s.roles, ["Output", s.output]];
  const sweep = prog(frame, 10, 50);
  const R = 46;
  const LEN = 2 * Math.PI * R;
  return (
    <Scene bg={C.ink}>
      {/* the twenty minutes */}
      <div style={{ position: "absolute", right: PADX, top: 84, width: 120, height: 120, opacity: prog(frame, 6) }}>
        <svg width={120} height={120} viewBox="0 0 120 120">
          <circle cx={60} cy={60} r={R} fill="none" stroke={C.ink2} strokeWidth={10} />
          <circle cx={60} cy={60} r={R} fill="none" stroke={C.tealL} strokeWidth={10} strokeLinecap="round" strokeDasharray={`${LEN * sweep} ${LEN}`} transform="rotate(-90 60 60)" />
        </svg>
        <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", color: C.paper }}>
          <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 36, lineHeight: 1 }}>20</div>
          <div style={{ fontSize: 17, letterSpacing: "0.1em", color: C.mist }}>MIN</div>
        </div>
      </div>
      <Column eyebrow={s.eyebrow} title={s.title} dark gap={30}>
        <div style={{ display: "flex", gap: 60, flex: 1 }}>
          <div style={{ flex: 1 }}>
            {showCase ? <div style={{ fontSize: 34, lineHeight: 1.36, color: C.mist, marginBottom: 30, opacity: prog(frame, 24, 18) }}>{s.case}</div> : null}
            <div style={{ display: "flex", flexDirection: "column", gap: 24 }}>
              {s.steps.map((st: string, i: number) => {
                const on = prog(frame, p.x.steps + i * 10, 18);
                return (
                  <div key={i} style={{ display: "flex", gap: 24, alignItems: "flex-start", opacity: on, translate: `${(1 - on) * -36}px 0px` }}>
                    <div style={{ flex: "none", width: 54, height: 54, borderRadius: 14, backgroundColor: C.tealL, color: C.ink, fontFamily: HEAD, fontWeight: 600, fontSize: 30, display: "flex", alignItems: "center", justifyContent: "center" }}>{i + 1}</div>
                    <div style={{ fontSize: 38, lineHeight: 1.3, color: C.paper, fontWeight: 500, paddingTop: 2 }}>{st}</div>
                  </div>
                );
              })}
            </div>
          </div>
          <div style={{ flex: "none", width: 600, display: "flex", flexDirection: "column", gap: 18 }}>
            {boxes.map((b, i) => {
              const f = focus(frame, p.at, i, p.at[p.at.length - 1] + 40);
              const out = i === boxes.length - 1;
              return (
                <div
                  key={i}
                  style={{
                    backgroundColor: C.ink2,
                    borderRadius: 18,
                    padding: "20px 26px 24px",
                    borderLeft: `8px solid ${out ? C.rustL : C.tealL}`,
                    opacity: f.opacity,
                    translate: `${(1 - f.on) * 60}px 0px`,
                  }}
                >
                  <div style={{ ...label(true, out ? C.rustL : C.tealL), fontSize: 22 }}>{b[0]}</div>
                  <div style={{ fontSize: 28, lineHeight: 1.34, color: C.paper, marginTop: 8 }}>{b[1]}</div>
                </div>
              );
            })}
          </div>
        </div>
      </Column>
    </Scene>
  );
};
