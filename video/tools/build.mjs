// Renders one lesson film: node tools/build.mjs 7
// Remotion draws only the frames in which something moves (see tools/probe.tsx);
// ffmpeg holds each still for as long as the plan says and encodes the film.
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, readdirSync, renameSync, rmSync, symlinkSync } from "node:fs";
import path from "node:path";

const n = Number(process.argv[2]);
const id = String(n).padStart(2, "0");
const plan = JSON.parse(readFileSync(`out/plan/lesson${id}.json`, "utf8"));
const seq = path.resolve(`out/seq/${id}`);
const link = path.resolve(`out/link/${id}`);
rmSync(seq, { recursive: true, force: true });
rmSync(link, { recursive: true, force: true });
mkdirSync(link, { recursive: true });
mkdirSync("out/video", { recursive: true });

const t0 = Date.now();
execFileSync("npx", ["remotion", "render", `Lesson${id}`, seq, `--frames=${plan.need.join(",")}`,
  "--image-format=jpeg", "--jpeg-quality=95", "--concurrency=2",
  "--browser-executable=/usr/bin/google-chrome", "--chrome-mode=chrome-for-testing", "--log=error"], { stdio: ["ignore", "ignore", "inherit"] });

const byFrame = new Map();
for (const f of readdirSync(seq)) { const m = f.match(/(\d+)\.jpeg$/); if (m) byFrame.set(Number(m[1]), path.join(seq, f)); }
if (byFrame.size !== plan.need.length) throw new Error(`lesson ${n}: ${byFrame.size} pictures, expected ${plan.need.length}`);
plan.src.forEach((s, g) => symlinkSync(byFrame.get(s), path.join(link, String(g).padStart(5, "0") + ".jpeg")));

const out = `out/video/BTB Academy ${id} intro.mp4`;
const tmp = `out/video/.tmp-${id}.mp4`;
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", "30", "-i", path.join(link, "%05d.jpeg"),
  "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
  "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
  "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", tmp], { stdio: "inherit" });
renameSync(tmp, out);
rmSync(link, { recursive: true, force: true });
console.log(`lesson ${n}: ${plan.total} frames (${plan.need.length} drawn) in ${Math.round((Date.now() - t0) / 1000)} s -> ${out}`);
