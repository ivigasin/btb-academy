import React from "react";
import { useCurrentFrame } from "remotion";
import { C } from "../theme";
import { Plan } from "../timing";
import { Column, Note, Scene, focus, label, prog } from "../ui";

const Never = ({ color }: { color: string }) => (
  <svg width={48} height={48} viewBox="0 0 48 48" style={{ flex: "none", marginTop: 4 }}>
    <circle cx={24} cy={24} r={19} fill="none" stroke={color} strokeWidth={5} />
    <line x1={11} y1={37} x2={37} y2={11} stroke={color} strokeWidth={5} strokeLinecap="round" />
  </svg>
);
const Eventually = ({ color }: { color: string }) => (
  <svg width={48} height={48} viewBox="0 0 48 48" style={{ flex: "none", marginTop: 4 }}>
    <line x1={4} y1={24} x2={28} y2={24} stroke={color} strokeWidth={5} strokeLinecap="round" />
    <path d="M20 14 L30 24 L20 34" fill="none" stroke={color} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
    <circle cx={40} cy={24} r={6} fill={color} />
  </svg>
);

export const Props: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const all = [...p.at, p.x.enf];
  const groups = [
    { name: "Never", items: s.never, color: C.rust, offset: 0, Icon: Never },
    { name: "Eventually", items: s.eventually, color: C.teal, offset: s.never.length, Icon: Eventually },
  ];
  return (
    <Scene bg={C.paper}>
      <Column eyebrow="Properties" title={s.title} gap={34}>
        <div style={{ display: "flex", gap: 34 }}>
          {groups.map((g) => {
            const on = prog(frame, p.at[g.offset] - 8, 18);
            return (
              <div key={g.name} style={{ flex: 1, backgroundColor: C.white, border: `3px solid ${C.line}`, borderTop: `10px solid ${g.color}`, borderRadius: 22, padding: "30px 36px 36px", opacity: on, translate: `0px ${(1 - on) * 40}px` }}>
                <div style={{ ...label(false, g.color) }}>{g.name}</div>
                <div style={{ display: "flex", flexDirection: "column", gap: 28, marginTop: 24 }}>
                  {g.items.map((it: string, i: number) => {
                    const f = focus(frame, all, g.offset + i, p.x.enf);
                    return (
                      <div key={i} style={{ display: "flex", gap: 22, opacity: f.opacity, translate: `${(1 - f.on) * 30}px 0px` }}>
                        <g.Icon color={g.color} />
                        <div style={{ fontSize: 37, lineHeight: 1.32, color: C.ink, fontWeight: 500 }}>{it}</div>
                      </div>
                    );
                  })}
                </div>
              </div>
            );
          })}
        </div>
        <Note at={p.x.enf}>{s.enforcer}</Note>
      </Column>
    </Scene>
  );
};
