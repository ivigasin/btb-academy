// Finds the frames in which nothing moves.
// Every animation is an inline style computed from the frame number, so two frames
// with the same markup are the same picture. Those frames are rendered once and held.
import React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { mkdirSync, writeFileSync } from "node:fs";
import course from "../src/data/course.json";
import { SlideScene } from "../src/SlideScene";
import { TRANS, plan } from "../src/timing";
// @ts-ignore
import { setFrame } from "remotion";

mkdirSync("out/plan", { recursive: true });
let all = 0;
let needAll = 0;
for (const lesson of course as any[]) {
  const durs: number[] = lesson.slides.map((s: any) => plan(s).dur);
  const starts: number[] = [];
  let t = 0;
  for (const d of durs) { starts.push(t); t += d - TRANS; }
  const total = t + TRANS;
  const inZone = new Uint8Array(total + 1);
  for (let i = 1; i < starts.length; i++) for (let g = starts[i]; g < starts[i] + TRANS; g++) inZone[g] = 1;
  const changed = new Uint8Array(total);
  lesson.slides.forEach((s: any, i: number) => {
    let prev = "";
    for (let f = 0; f < durs[i]; f++) {
      setFrame(f);
      const html = renderToStaticMarkup(<SlideScene lesson={lesson} s={s} />);
      if (html !== prev) changed[starts[i] + f] = 1;
      prev = html;
    }
  });
  // src[g] = the frame whose picture frame g shows
  const src: number[] = [];
  const need: number[] = [];
  for (let g = 0; g < total; g++) {
    if (g === 0 || changed[g] || inZone[g] || inZone[g - 1]) { need.push(g); src.push(g); } else src.push(src[g - 1]);
  }
  writeFileSync(`out/plan/lesson${String(lesson.n).padStart(2, "0")}.json`, JSON.stringify({ lesson: lesson.n, total, need, src }));
  all += total; needAll += need.length;
  console.log(`lesson ${lesson.n}: ${total} frames, ${need.length} to render (${Math.round((100 * need.length) / total)}%)`);
}
console.log(`all: ${all} frames, ${needAll} to render (${Math.round((100 * needAll) / all)}%)`);
