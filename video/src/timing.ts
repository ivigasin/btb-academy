// One place decides how long every slide is on screen.
// A block of text stays for as long as it takes to read it.
export const FPS = 30;
export const TRANS = 12; // cross-fade between two slides, in frames

export const words = (t?: unknown) => (t ? String(t).trim().split(/\s+/).length : 0);
export const rt = (w: number) => Math.round(FPS * Math.max(1.4, 0.5 + w / 4.0));

export type Plan = { dur: number; at: number[]; x: Record<string, number> };

const TAIL = 24;
export const CASE_MAX = 170; // an exercise case longer than this stays on the slide, not in the film

export const plan = (s: any): Plan => {
  const at: number[] = [];
  const x: Record<string, number> = {};
  let t = 30;
  switch (s.kind) {
    case "cover":
      return { dur: 138, at, x };
    case "failure":
      t = 36;
      for (const st of s.steps) { at.push(t); t += rt(words(st)); }
      x.ask = t; t += rt(words(s.ask));
      break;
    case "statement": {
      const n = words(s.text);
      x.sub = 10 + n * 3 + 10 + Math.round(rt(n) * 0.55);
      t = x.sub + rt(words(s.sub));
      break;
    }
    case "cards":
      x.lead = s.lead ? 22 : -1;
      t = s.lead ? 22 + rt(words(s.lead)) : 30;
      for (const c of s.cards) { at.push(t); t += rt(words(c[0]) + words(c[1]) + (c[2] ? 3 : 0)); }
      x.note = s.note ? t : -1;
      if (s.note) t += rt(words(s.note));
      x.all = t - 6;
      break;
    case "table":
      if (s.hot !== undefined && s.hot !== null) {
        x.hot = 30 + 8 * s.rows.length + 18;
        t = x.hot + rt(s.rows[s.hot].reduce((a: number, c: string) => a + words(c), 0) + words(s.note));
      } else {
        for (const r of s.rows) { at.push(t); t += rt(r.reduce((a: number, c: string) => a + words(c), 0)); }
        x.note = s.note ? t : -1;
        if (s.note) t += rt(words(s.note));
      }
      break;
    case "chain":
      for (const n of s.nodes) { at.push(t); t += rt(words(n[0]) + words(n[1])); }
      x.note = t; t += rt(words(s.note));
      break;
    case "props":
      t = 36;
      for (const p of [...s.never, ...s.eventually]) { at.push(t); t += rt(words(p)); }
      x.enf = t; t += rt(words(s.enforcer));
      break;
    case "exercise": {
      const showCase = s.case.length <= CASE_MAX;
      x.steps = 40;
      t = 40 + 10 * s.steps.length + rt(s.steps.reduce((a: number, c: string) => a + words(c), 0) + (showCase ? words(s.case) : 0));
      for (const r of s.roles) { at.push(t); t += rt(words(r[1]) + 1); }
      at.push(t); t += rt(words(s.output) + 1);
      break;
    }
    case "takeaways":
      for (const i of s.items) { at.push(t); t += rt(words(i)); }
      x.all = t - 6;
      break;
    case "btb":
      for (const q of s.questions) { at.push(t); t += rt(words(q)); }
      x.next = t; t += rt(words(s.next));
      break;
    case "code": {
      const n = String(s.code).replace(/^\n+|\n+$/g, "").split("\n").length;
      x.type = 24;
      t = 24 + 4 * n + 18;
      for (const p of s.points) { at.push(t); t += rt(words(p[0]) + words(p[1])); }
      x.all = t - 6;
      break;
    }
    case "statediagram":
      return { dur: 456, at, x };
    case "traces":
      for (const _ of s.rows) { at.push(t); t += 84; }
      x.note = t; t += rt(words(s.note));
      break;
    default:
      t = 90;
  }
  return { dur: t + TAIL, at, x };
};

export const lessonFrames = (lesson: any) => {
  const durs = lesson.slides.map((s: any) => plan(s).dur);
  return durs.reduce((a: number, b: number) => a + b, 0) - TRANS * (durs.length - 1);
};
