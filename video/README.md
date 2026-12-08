# BTB Academy: lesson intro films

One film per lesson, shown before the first slide. Each film walks through every slide of
the lesson in order: the failure, the question, the content, the properties, the team
exercise, the takeaways and the questions for BTB. The films are silent; all text is on screen.

Built with [Remotion](https://www.remotion.dev) 4. 1920x1080, 30 fps, 2.5 to 4 minutes each.

## Where things are

| Path | What |
| --- | --- |
| `src/data/course.json` | The 19 lessons and their slides. Exported from the deck generator. |
| `src/timing.ts` | How long each slide and each item stays on screen. Driven by word count. |
| `src/scenes/` | One animated scene per kind of slide (cover, failure, cards, table, code and so on). |
| `src/Lesson.tsx` | Puts the scenes of one lesson in a row with a cross-fade, and draws the progress line. |
| `src/Root.tsx` | Registers `Lesson01` to `Lesson19`. |
| `tools/` | The faster build: see below. |

## Look at a film

```
npm i
npm run dev          # Remotion Studio: pick Lesson01 ... Lesson19
```

## Render

The plain way, every frame drawn by Remotion (about 10 frames a second on two cores):

```
npx remotion render Lesson07
```

The fast way. In three frames out of four nothing moves, because the viewer is reading.
`npm run probe` finds those frames; `npm run film` lets Remotion draw only the frames that
change and lets ffmpeg hold the rest. The result is the same picture, frame for frame.

```
npm run probe        # writes out/plan/lessonNN.json
npm run film -- 7    # writes "out/video/BTB Academy 07 intro.mp4"
npm run films        # all 19
```

On this machine both ways need `--browser-executable=/usr/bin/google-chrome --chrome-mode=chrome-for-testing`;
`tools/build.mjs` passes them already. ffmpeg must be installed for the fast way.

## Change the pace or the text

- Reading speed: `rt()` in `src/timing.ts` (now 4 words a second, at least 1.4 seconds per item).
- Text: change the decks, export `course.json` again, render again. The films follow the data.

## Licence

Remotion is free for individuals and for companies of up to three people. A larger company
needs a Remotion company licence: https://www.remotion.dev/docs/license/pricing
