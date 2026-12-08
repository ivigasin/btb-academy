import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD, PADX } from "../theme";
import { Plan } from "../timing";
import { Scene, label, prog, rise } from "../ui";

export const Statement: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const ws: string[] = s.text.split(" ");
  const bar = prog(frame, 6, 30);
  return (
    <Scene bg={C.ink}>
      <div style={{ position: "absolute", left: PADX, right: PADX, top: 0, bottom: 60, display: "flex", flexDirection: "column", justifyContent: "center" }}>
        <div style={{ ...label(true), ...rise(frame, 2) }}>{s.eyebrow}</div>
        <div style={{ display: "flex", gap: 44, marginTop: 36 }}>
          <div style={{ flex: "none", width: 12, borderRadius: 6, backgroundColor: C.tealL, scale: `1 ${bar}`, transformOrigin: "top" }} />
          <div>
            <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: s.text.length > 56 ? 88 : 100, lineHeight: 1.1, letterSpacing: "-0.02em", color: C.paper, maxWidth: 1500 }}>
              {ws.map((w, i) => (
                <span key={i} style={{ display: "inline-block", marginRight: "0.26em", ...rise(frame, 10 + i * 3, 46, 20) }}>
                  {w}
                </span>
              ))}
            </div>
            <div style={{ fontSize: 46, lineHeight: 1.32, color: C.tealL, marginTop: 48, maxWidth: 1400, fontWeight: 500, ...rise(frame, p.x.sub, 30, 22) }}>{s.sub}</div>
          </div>
        </div>
      </div>
    </Scene>
  );
};
