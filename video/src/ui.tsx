import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";
import { BODY, C, HEAD, PADX } from "./theme";

export const EASE = Easing.bezier(0.16, 1, 0.3, 1);
const CL = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// 0 -> 1 from `start`, eased
export const prog = (frame: number, start: number, dur = 16) =>
  interpolate(frame, [start, start + dur], [0, 1], { ...CL, easing: EASE });
export const lin = (frame: number, start: number, dur: number) =>
  interpolate(frame, [start, start + dur], [0, 1], CL);

// fade in while moving up
export const rise = (frame: number, start: number, dist = 34, dur = 18): React.CSSProperties => {
  const p = prog(frame, start, dur);
  return { opacity: p, translate: `0px ${(1 - p) * dist}px` };
};

// One item is "in focus" from its start until the next item starts.
// Earlier items stay on screen, dimmed. After `all`, everything is bright again.
export const focus = (frame: number, at: number[], i: number, all = 1e9) => {
  const on = prog(frame, at[i], 14);
  const off = i + 1 < at.length ? prog(frame, at[i + 1], 14) : 0;
  const back = prog(frame, all, 14);
  const emph = Math.max(on * (1 - off), back);
  return { on, emph, opacity: on * (0.5 + 0.5 * emph) };
};

export const label = (dark: boolean, color?: string): React.CSSProperties => ({
  fontFamily: BODY,
  fontWeight: 600,
  fontSize: 27,
  letterSpacing: "0.14em",
  textTransform: "uppercase",
  color: color ?? (dark ? C.tealL : C.teal),
});

export const Scene: React.FC<{ bg: string; children: React.ReactNode }> = ({ bg, children }) => (
  <AbsoluteFill style={{ backgroundColor: bg, fontFamily: BODY, fontFeatureSettings: '"calt" 0' }}>{children}</AbsoluteFill>
);

// Header + body in one column, so a two-line title pushes the body down.
export const Column: React.FC<{
  eyebrow: string;
  title: string;
  dark?: boolean;
  accent?: string;
  children: React.ReactNode;
  gap?: number;
}> = ({ eyebrow, title, dark = false, accent, children, gap = 38 }) => {
  const frame = useCurrentFrame();
  return (
    <div style={{ position: "absolute", left: PADX, right: PADX, top: 92, bottom: 104, display: "flex", flexDirection: "column", gap }}>
      <div>
        <div style={{ ...label(dark, accent), ...rise(frame, 2, 18) }}>{eyebrow}</div>
        <div
          style={{
            fontFamily: HEAD,
            fontWeight: 600,
            fontSize: 64,
            lineHeight: 1.12,
            letterSpacing: "-0.01em",
            color: dark ? C.paper : C.ink,
            marginTop: 14,
            maxWidth: 1560,
            ...rise(frame, 6, 30, 20),
          }}
        >
          {title}
        </div>
      </div>
      {children}
    </div>
  );
};

// A sentence at the bottom of a slide, with a coloured bar on its left.
export const Note: React.FC<{ at: number; dark?: boolean; children: React.ReactNode; color?: string }> = ({ at, dark = false, children, color }) => {
  const frame = useCurrentFrame();
  const p = prog(frame, at, 18);
  return (
    <div style={{ display: "flex", gap: 22, alignItems: "stretch", opacity: p, translate: `0px ${(1 - p) * 26}px`, marginTop: "auto" }}>
      <div style={{ width: 8, borderRadius: 4, backgroundColor: color ?? (dark ? C.tealL : C.teal), scale: `1 ${p}`, transformOrigin: "top" }} />
      <div style={{ fontSize: 34, lineHeight: 1.35, fontWeight: 500, color: dark ? C.paper : C.ink, maxWidth: 1500 }}>{children}</div>
    </div>
  );
};
