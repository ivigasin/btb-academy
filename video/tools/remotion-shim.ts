// Stand-in for "remotion" when the scenes run in Node (tools/probe.tsx), outside a browser.
import React from "react";
// @ts-ignore
import * as real from "../node_modules/remotion/dist/cjs/index.js";
export const interpolate = (real as any).interpolate;
export const Easing = (real as any).Easing;
let FRAME = 0;
export const setFrame = (f: number) => { FRAME = f; };
export const useCurrentFrame = () => FRAME;
export const useVideoConfig = () => ({ fps: 30, width: 1920, height: 1080, durationInFrames: 1 });
export const AbsoluteFill = ({ style, children }: any) => React.createElement("div", { style }, children);
export const staticFile = (s: string) => s;
