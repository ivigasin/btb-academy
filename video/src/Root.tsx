import React from "react";
import { CalculateMetadataFunction, Composition } from "remotion";
import { Lesson, LessonProps, getLesson } from "./Lesson";
import { loadFonts } from "./theme";
import { FPS, lessonFrames } from "./timing";

// The length of each film follows from its slides: see timing.ts.
const calculateMetadata: CalculateMetadataFunction<LessonProps> = async ({ props }) => {
  await loadFonts();
  return {
    durationInFrames: lessonFrames(getLesson(props.lesson)),
    defaultOutName: `BTB Academy ${String(props.lesson).padStart(2, "0")} intro`,
  };
};

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Lesson01" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 1 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson02" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 2 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson03" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 3 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson04" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 4 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson05" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 5 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson06" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 6 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson07" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 7 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson08" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 8 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson09" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 9 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson10" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 10 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson11" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 11 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson12" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 12 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson13" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 13 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson14" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 14 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson15" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 15 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson16" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 16 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson17" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 17 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson18" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 18 }} calculateMetadata={calculateMetadata} />
      <Composition id="Lesson19" component={Lesson} width={1920} height={1080} fps={FPS} durationInFrames={3000} defaultProps={{ lesson: 19 }} calculateMetadata={calculateMetadata} />
    </>
  );
};
