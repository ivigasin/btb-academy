import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD, PADX } from "../theme";
import { Scene, label, prog, rise } from "../ui";

const PARTS = [
  { name: "Architecture", from: 1, to: 9 },
  { name: "Logic", from: 10, to: 13 },
  { name: "Tools", from: 14, to: 19 },
];

export const Cover: React.FC<{ lesson: any }> = ({ lesson }) => {
  const frame = useCurrentFrame();
  const titleWords: string[] = lesson.title.split(" ");
  const big = lesson.title.length <= 28;
  return (
    <Scene bg={C.ink}>
      <div style={{ position: "absolute", left: PADX, right: PADX, top: 250 }}>
        <div style={{ ...label(true), ...rise(frame, 2) }}>BTB Academy · Lesson {lesson.n} of 19</div>
        <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: big ? 124 : 100, lineHeight: 1.06, letterSpacing: "-0.02em", color: C.paper, marginTop: 30, maxWidth: 1560 }}>
          {titleWords.map((w, i) => (
            <span key={i} style={{ display: "inline-block", marginRight: "0.26em", ...rise(frame, 8 + i * 4, 60, 22) }}>
              {w}
            </span>
          ))}
        </div>
        <div style={{ fontSize: 46, lineHeight: 1.3, color: C.mist, marginTop: 44, maxWidth: 1400, ...rise(frame, 16 + titleWords.length * 4, 30, 22) }}>
          {lesson.question}
        </div>
      </div>
      {/* where this lesson sits in the course */}
      <div style={{ position: "absolute", left: PADX, bottom: 150, display: "flex", gap: 56 }}>
        {PARTS.map((p) => (
          <div key={p.name} style={{ ...rise(frame, 48, 20) }}>
            <div style={{ display: "flex", gap: 14, alignItems: "center", height: 40 }}>
              {Array.from({ length: p.to - p.from + 1 }, (_, k) => {
                const n = p.from + k;
                const cur = n === lesson.n;
                const pop = prog(frame, 58 + n * 2, 16);
                const pulse = cur ? prog(frame, 80, 24) : 0;
                return (
                  <div
                    key={n}
                    style={{
                      width: 18,
                      height: 18,
                      borderRadius: 9,
                      opacity: pop,
                      scale: `${cur ? 1 + pulse : 1}`,
                      backgroundColor: cur ? C.tealL : n < lesson.n ? C.mist : "transparent",
                      border: `2px solid ${cur ? C.tealL : C.mist}`,
                      boxSizing: "border-box",
                    }}
                  />
                );
              })}
            </div>
            <div style={{ fontSize: 24, marginTop: 10, color: lesson.n >= p.from && lesson.n <= p.to ? C.tealL : C.chrome, fontWeight: 500 }}>{p.name}</div>
          </div>
        ))}
      </div>
    </Scene>
  );
};
