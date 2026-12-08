import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";

export const C = {
  ink: "#12223A",
  ink2: "#1C3152",
  paper: "#FAF8F3",
  sand: "#EFEBE1",
  white: "#FFFFFF",
  soft: "#46536A",
  mist: "#C9D2E0",
  line: "#DDD6C6",
  teal: "#176B5E",
  tealL: "#86D2C2",
  rust: "#A4471F",
  rustL: "#F0A27E",
  chrome: "#8792A6",
};

export const HEAD = "Space Grotesk";
export const BODY = "Inter";
export const MONO = "Roboto Mono";

export const W = 1920;
export const H = 1080;
export const PADX = 140;

let started: Promise<unknown> | null = null;
export const loadFonts = () => {
  if (!started) {
    started = Promise.all([
      loadFont({ family: HEAD, url: staticFile("fonts/space-grotesk-latin-wght-normal.woff2"), weight: "300 700" }),
      loadFont({ family: MONO, url: staticFile("fonts/roboto-mono-latin-wght-normal.woff2"), weight: "100 700" }),
      loadFont({ family: BODY, url: staticFile("fonts/Inter-Regular.otf"), weight: "400" }),
      loadFont({ family: BODY, url: staticFile("fonts/Inter-Medium.otf"), weight: "500" }),
      loadFont({ family: BODY, url: staticFile("fonts/Inter-SemiBold.otf"), weight: "600" }),
    ]);
  }
  return started;
};
