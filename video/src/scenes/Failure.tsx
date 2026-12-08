import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD } from "../theme";
import { Plan } from "../timing";
import { Column, Scene, focus, prog } from "../ui";

export const Failure: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const ask = prog(frame, p.x.ask, 20);
  return (
    <Scene bg={C.paper}>
      <Column eyebrow="Opening failure" title={s.title} accent={C.rust} gap={44}>
        <div style={{ display: "flex", flexDirection: "column", gap: 30 }}>
          {s.steps.map((st: string, i: number) => {
            const f = focus(frame, [...p.at, p.x.ask], i);
            return (
              <div key={i} style={{ display: "flex", gap: 34, alignItems: "flex-start", opacity: f.opacity, translate: `${(1 - f.on) * -40}px 0px` }}>
                <div
                  style={{
                    flex: "none",
                    width: 68,
                    height: 68,
                    borderRadius: 34,
                    border: `3px solid ${C.rust}`,
                    backgroundColor: f.emph > 0.5 ? C.rust : "transparent",
                    color: f.emph > 0.5 ? C.paper : C.rust,
                    fontFamily: HEAD,
                    fontWeight: 600,
                    fontSize: 34,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    scale: `${0.6 + 0.4 * f.on}`,
                  }}
                >
                  {i + 1}
                </div>
                <div style={{ fontSize: 42, lineHeight: 1.32, color: C.ink, fontWeight: 500, paddingTop: 6 }}>{st}</div>
              </div>
            );
          })}
        </div>
        <div
          style={{
            marginTop: "auto",
            backgroundColor: C.ink,
            color: C.paper,
            borderRadius: 22,
            padding: "34px 44px",
            fontFamily: HEAD,
            fontWeight: 500,
            fontSize: 46,
            lineHeight: 1.22,
            borderLeft: `12px solid ${C.rustL}`,
            opacity: ask,
            translate: `0px ${(1 - ask) * 50}px`,
          }}
        >
          {s.ask}
        </div>
      </Column>
    </Scene>
  );
};
