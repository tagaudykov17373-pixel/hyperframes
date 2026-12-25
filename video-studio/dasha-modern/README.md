# Даша Севастопольская — современная редакция

HyperFrames 0.10.71. 35 seconds, vertical 720 × 1280, native 24 fps. Seven distinct source clips, each used once for five seconds. No previous finished montage, no still photographs. Whole-phrase text blocks enter together with 0.52 s easing and remain fixed for 4.34 s; final title fades over the final 0.45 s. `Не оставлять` stays together on one line. The design uses a high-contrast modern documentary layout, restrained terracotta accents, contextual vector graphics and chapter progress.

Media assets are retained locally and are not published to this public fork. Place graded native-24fps video files `siege.mp4`, `portrait.mp4`, `market.mp4`, `supplies.mp4`, `field.mp4`, `recognition.mp4`, `medal.mp4`, original `score.wav`, GSAP 3.14.2 as `gsap.min.js` under `assets/`. Fonts: Noto Sans Display Bold (`assets/fonts/title.ttf`), Noto Sans Display Medium (`body.ttf`), PT Mono (`mono.ttf`), Noto Serif Display Bold (`serif.ttf`).

```sh
npx hyperframes@0.10.71 browser ensure
npx hyperframes@0.10.71 lint
npx hyperframes@0.10.71 render --fps 24 --quality looks --output raw.mp4
ffmpeg -i raw.mp4 -c:v libx264 -profile:v baseline -level:v 3.1 -pix_fmt yuv420p -crf 21 -maxrate 2400k -bufsize 4800k -g 48 -bf 0 -c:a aac -b:a 128k -ar 48000 -movflags +faststart final.mp4
```

Source clips were 464 × 832 at 24 fps; 720 × 1280 delivery avoids unnecessary bandwidth while retaining sharp typography. `main` and earlier revisions are untouched.
