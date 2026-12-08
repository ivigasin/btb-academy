// Prints, for one lesson, the frame near the end of every slide (everything on screen).
import { plan, TRANS } from "./src/timing.ts";
import { readFileSync } from "node:fs";
const course = JSON.parse(readFileSync("./src/data/course.json", "utf8"));
const n = Number(process.argv[2]);
const where = process.argv[3] || "end";
const L = course.find((l) => l.n === n);
let t = 0; const out = [];
for (const s of L.slides) { const d = plan(s).dur; out.push(where === "mid" ? t + Math.round(d * 0.45) : t + d - TRANS - 8); t += d - TRANS; }
console.log(out.join(","));
