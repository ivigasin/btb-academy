import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import course from "./data/course.json";
import { BODY, C, PADX, W, loadFonts } from "./theme";
import { TRANS, plan } from "./timing";
import { SlideScene } from "./SlideScene";

// Fonts are loaded in every tab that renders frames, not only where the metadata is computed.
loadFonts();

export type LessonProps = { readonly lesson: number };

export const getLesson = (n: number) => (course as any[]).find((l) => l.n === n);

// The thin line at the bottom: which slide of the lesson the film is on.
const Chrome: React.FC<{ lesson: any; durs: number[] }> = ({ lesson, durs }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const starts: number[] = [];
  let t = 0;
  for (const d of durs) { starts.push(t); t += d - TRANS; }
  let cur = 0;
  for (let i = 0; i < starts.length; i++) if (frame >= starts[i]) cur = i;
  const track = W - 2 * PADX;
  return (
    <AbsoluteFill style={{ fontFamily: BODY }}>
      <div style={{ position: "absolute", left: PADX, right: PADX, bottom: 56, display: "flex", justifyContent: "space-between", fontSize: 22, fontWeight: 500, color: C.chrome }}>
        <div>BTB Academy · Lesson {lesson.n} · {lesson.title}</div>
        <div>{cur + 1} / {durs.length}</div>
      </div>
      <div style={{ position: "absolute", left: PADX, bottom: 38, width: track, height: 6 }}>
        {starts.map((st, i) => {
          const x = (st / durationInFrames) * track;
          const w = ((i + 1 < starts.length ? starts[i + 1] : durationInFrames) - st) / durationInFrames * track - 6;
          return (
            <div key={i} style={{ position: "absolute", left: x, width: w, height: 6, borderRadius: 3, backgroundColor: i <= cur ? C.chrome : "rgba(135,146,166,0.32)" }} />
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

export const Lesson: React.FC<LessonProps> = ({ lesson: n }) => {
  const lesson = getLesson(n);
  const durs: number[] = lesson.slides.map((s: any) => plan(s).dur);
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink }}>
      <TransitionSeries>
        {lesson.slides.map((s: any, i: number) => (
          <React.Fragment key={s.id}>
            {i > 0 ? <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: TRANS })} /> : null}
            <TransitionSeries.Sequence name={`${i + 1} ${s.id}`} durationInFrames={durs[i]} premountFor={30}>
              <SlideScene lesson={lesson} s={s} />
            </TransitionSeries.Sequence>
          </React.Fragment>
        ))}
      </TransitionSeries>
      <Chrome lesson={lesson} durs={durs} />
    </AbsoluteFill>
  );
};
