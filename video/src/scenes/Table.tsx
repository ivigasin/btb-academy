import React from "react";
import { useCurrentFrame } from "remotion";
import { C, HEAD } from "../theme";
import { Plan } from "../timing";
import { Column, Note, Scene, label, prog } from "../ui";

// A table with a highlighted row: all rows come in as a list, then the row lights up.
const HotTable: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const hot = prog(frame, p.x.hot, 18);
  const cols = s.headers.length;
  const grid = `260px ${Array.from({ length: cols - 1 }, () => "1fr").join(" ")}`;
  return (
    <Scene bg={C.paper}>
      <Column eyebrow={s.eyebrow} title={s.title} gap={30}>
        <div>
          <div style={{ display: "grid", gridTemplateColumns: grid, columnGap: 30, padding: "0 26px 10px", opacity: prog(frame, 22) }}>
            {s.headers.map((h: string, j: number) => (
              <div key={j} style={{ ...label(false), fontSize: 23 }}>{h}</div>
            ))}
          </div>
          {s.rows.map((r: string[], i: number) => {
            const on = prog(frame, 30 + i * 8, 16);
            const isHot = i === s.hot;
            return (
              <div
                key={i}
                style={{
                  display: "grid",
                  gridTemplateColumns: grid,
                  columnGap: 30,
                  alignItems: "center",
                  padding: "17px 26px",
                  borderRadius: 16,
                  borderTop: `2px solid ${C.line}`,
                  backgroundColor: isHot ? `rgba(23,107,94,${0.13 * hot})` : "transparent",
                  boxShadow: isHot ? `inset ${10 * hot}px 0 0 ${C.teal}` : "none",
                  opacity: on * (isHot ? 1 : 1 - 0.58 * hot),
                  translate: `${(1 - on) * -40 + (isHot ? 14 * hot : 0)}px 0px`,
                }}
              >
                <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 36, color: isHot ? C.teal : C.ink }}>{r[0]}</div>
                {r.slice(1).map((c, j) => (
                  <div key={j} style={{ fontSize: 30, lineHeight: 1.3, color: C.ink }}>{c}</div>
                ))}
              </div>
            );
          })}
        </div>
        {s.note ? <Note at={p.x.hot + 10}>{s.note}</Note> : null}
      </Column>
    </Scene>
  );
};

// An ordinary table: one row at a time, large, with the list of rows below.
const RowTable: React.FC<{ s: any; p: Plan }> = ({ s, p }) => {
  const frame = useCurrentFrame();
  const n = s.rows.length;
  const cols = s.headers.length;
  const cellSize = cols >= 4 ? 34 : 40;
  const noteOn = p.x.note > 0 ? prog(frame, p.x.note, 18) : 0;
  return (
    <Scene bg={C.paper}>
      <Column eyebrow={s.eyebrow} title={s.title} gap={30}>
        <div style={{ position: "relative", flex: 1 }}>
          {s.rows.map((r: string[], i: number) => {
            const on = prog(frame, p.at[i], 18);
            const off = i + 1 < n ? prog(frame, p.at[i + 1], 14) : 0;
            const big = r[0].length <= 12 ? 84 : r[0].length <= 22 ? 62 : 48;
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  inset: 0,
                  display: "flex",
                  gap: 70,
                  opacity: on * (1 - off) * (1 - 0.6 * noteOn),
                  translate: `0px ${(1 - on) * 60 - off * 60}px`,
                }}
              >
                <div style={{ flex: "none", width: 520 }}>
                  <div style={{ ...label(false), fontSize: 24 }}>{s.headers[0]} · {i + 1} of {n}</div>
                  <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: big, lineHeight: 1.08, letterSpacing: "-0.01em", color: C.teal, marginTop: 16 }}>{r[0]}</div>
                </div>
                <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: cols >= 4 ? 22 : 34, borderLeft: `3px solid ${C.line}`, paddingLeft: 56 }}>
                  {r.slice(1).map((c, j) => {
                    const cp = prog(frame, p.at[i] + 6 + j * 7, 18);
                    return (
                      <div key={j} style={{ opacity: cp, translate: `${(1 - cp) * 40}px 0px` }}>
                        <div style={{ ...label(false, C.soft), fontSize: 22 }}>{s.headers[j + 1]}</div>
                        <div style={{ fontSize: cellSize, lineHeight: 1.3, color: C.ink, fontWeight: 500, marginTop: 6 }}>{c}</div>
                      </div>
                    );
                  })}
                </div>
              </div>
            );
          })}
        </div>
        {/* which row we are on */}
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, opacity: prog(frame, 24) * (1 - noteOn), height: noteOn > 0.99 ? 0 : undefined }}>
          {s.rows.map((r: string[], i: number) => {
            const on = prog(frame, p.at[i], 12);
            const off = i + 1 < n ? prog(frame, p.at[i + 1], 12) : 0;
            const a = on * (1 - off);
            return (
              <div
                key={i}
                style={{
                  fontSize: 23,
                  fontWeight: 600,
                  padding: "9px 20px",
                  borderRadius: 30,
                  color: a > 0.5 ? C.paper : on > 0.5 ? C.ink : C.chrome,
                  backgroundColor: a > 0.5 ? C.teal : "transparent",
                  border: `2px solid ${a > 0.5 ? C.teal : C.line}`,
                }}
              >
                {r[0]}
              </div>
            );
          })}
        </div>
        {s.note ? <Note at={p.x.note}>{s.note}</Note> : null}
      </Column>
    </Scene>
  );
};

export const Table: React.FC<{ s: any; p: Plan }> = ({ s, p }) =>
  s.hot !== undefined && s.hot !== null ? <HotTable s={s} p={p} /> : <RowTable s={s} p={p} />;
