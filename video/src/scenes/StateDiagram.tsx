import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD } from "../theme";
import { Column, Scene, lin, prog } from "../ui";

// Same geometry as the slide: seven states, ten transitions.
const X0 = 128;
const Y0 = 318;
const BW = 320;
const BH = 104;
type Kind = "st" | "sth" | "stf";
const BOXES: [Kind, number, number, string, string][] = [
  ["st", 672, 0, "Received", "request stored"],
  ["sth", 672, 268, "Thinking", "the model is called"],
  ["st", 1344, 268, "Calling a tool", "code runs the step"],
  ["st", 672, 536, "Awaiting approval", "a human decides"],
  ["stf", 0, 268, "Done", "answer delivered"],
  ["stf", 0, 536, "Escalated", "a human takes over"],
  ["stf", 1344, 0, "Failed", "run stopped"],
];
type Pt = [number, number];
const CONNS: Pt[][] = [
  [[832, 104], [832, 268]],
  [[672, 300], [320, 300]],
  [[672, 344], [496, 344], [496, 572], [320, 572]],
  [[992, 300], [1344, 300]],
  [[1344, 344], [992, 344]],
  [[780, 372], [780, 536]],
  [[884, 536], [884, 372]],
  [[992, 588], [1504, 588], [1504, 372]],
  [[672, 604], [320, 604]],
  [[1504, 268], [1504, 104]],
];
const LABELS: [number, number, number, "left" | "center" | "right", string][] = [
  [848, 168, 280, "left", "request accepted"],
  [336, 256, 320, "center", "answer proposed"],
  [512, 388, 240, "left", "step limit hit"],
  [1008, 256, 320, "center", "safe step proposed"],
  [1008, 356, 320, "center", "tool result"],
  [500, 470, 264, "right", "risky step proposed"],
  [900, 438, 140, "left", "denied"],
  [1100, 544, 240, "center", "approved"],
  [512, 560, 144, "center", "timeout"],
  [1210, 168, 278, "right", "retries exhausted"],
];
// One run, walked by the token: [transition, state it arrives in]
const WALK: [number, number][] = [
  [0, 1],
  [3, 2],
  [4, 1],
  [5, 3],
  [7, 2],
  [4, 1],
  [1, 4],
];
const LEG = 26;
const REST = 14;
const WALK_FROM = 156;

const len = (pts: Pt[]) => pts.slice(1).reduce((a, q, i) => a + Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]), 0);
const along = (pts: Pt[], t: number): Pt => {
  let d = len(pts) * t;
  for (let i = 1; i < pts.length; i++) {
    const seg = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    if (d <= seg) return [pts[i - 1][0] + ((pts[i][0] - pts[i - 1][0]) * d) / seg, pts[i - 1][1] + ((pts[i][1] - pts[i - 1][1]) * d) / seg];
    d -= seg;
  }
  return pts[pts.length - 1];
};
const head = (pts: Pt[]) => {
  const a = pts[pts.length - 2];
  const b = pts[pts.length - 1];
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
  const s = 14;
  const p1: Pt = [b[0] - s * Math.cos(ang - 0.5), b[1] - s * Math.sin(ang - 0.5)];
  const p2: Pt = [b[0] - s * Math.cos(ang + 0.5), b[1] - s * Math.sin(ang + 0.5)];
  return `M${p1[0]} ${p1[1]} L${b[0]} ${b[1]} L${p2[0]} ${p2[1]}`;
};

export const StateDiagram: React.FC<{ s: any }> = ({ s }) => {
  const frame = useCurrentFrame();
  // where the token is
  const step = Math.floor((frame - WALK_FROM) / (LEG + REST));
  const inStep = frame - WALK_FROM - step * (LEG + REST);
  const walking = frame >= WALK_FROM && step < WALK.length;
  const finished = frame >= WALK_FROM && step >= WALK.length;
  let token: Pt | null = null;
  let activeBox = frame >= WALK_FROM - 34 && frame < WALK_FROM ? 0 : -1;
  let activeConn = -1;
  if (walking) {
    const [ci, to] = WALK[step];
    if (inStep < LEG) {
      token = along(CONNS[ci], prog(inStep, 0, LEG));
      activeConn = ci;
    } else {
      activeBox = to;
    }
  }
  if (finished) activeBox = 4;
  return (
    <Scene bg={C.paper}>
      <Column eyebrow={s.eyebrow} title={s.title}>
        <div />
      </Column>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        {CONNS.map((pts, i) => {
          const t = lin(frame, 74 + i * 6, 20);
          const L = len(pts);
          const act = activeConn === i;
          const d = "M" + pts.map((q) => `${q[0] + X0} ${q[1] + Y0}`).join(" L");
          const shifted = pts.map((q) => [q[0] + X0, q[1] + Y0] as Pt);
          return (
            <g key={i} stroke={act ? C.teal : C.soft} strokeWidth={act ? 6 : 3.5} fill="none" strokeLinecap="round" strokeLinejoin="round">
              <path d={d} strokeDasharray={`${L * t} ${L}`} />
              <path d={head(shifted)} opacity={lin(frame, 74 + i * 6 + 16, 6)} />
            </g>
          );
        })}
        {token ? <circle cx={token[0] + X0} cy={token[1] + Y0} r={15} fill={C.teal} stroke={C.paper} strokeWidth={5} /> : null}
      </svg>
      {BOXES.map(([kind, x, y, name, sub], i) => {
        const on = prog(frame, 22 + i * 6, 18);
        const act = activeBox === i;
        const model = kind === "sth";
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x + X0,
              top: y + Y0,
              width: BW,
              height: BH,
              boxSizing: "border-box",
              borderRadius: kind === "stf" ? 52 : 14,
              backgroundColor: act ? C.teal : model ? C.ink : C.white,
              border: `3px solid ${act ? C.teal : model ? C.ink : C.soft}`,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              opacity: on,
              scale: `${0.8 + 0.2 * on + (act ? 0.06 : 0)}`,
            }}
          >
            <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 30, color: act || model ? C.paper : C.ink }}>{name}</div>
            <div style={{ fontSize: 22, color: act || model ? C.mist : C.soft, marginTop: 2 }}>{sub}</div>
          </div>
        );
      })}
      {LABELS.map(([x, y, w, align, text], i) => {
        const act = activeConn === i;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x + X0,
              top: y + Y0,
              width: w,
              textAlign: align,
              fontSize: 24,
              fontWeight: act ? 600 : 500,
              color: act ? C.teal : C.soft,
              opacity: lin(frame, 74 + i * 6 + 10, 10),
            }}
          >
            {text}
          </div>
        );
      })}
    </Scene>
  );
};
