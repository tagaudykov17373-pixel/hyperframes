# Даша Севастопольская — режиссёрская версия

35 seconds · vertical 1080 × 1920 · 30 fps · HyperFrames 0.10.71.

New editorial motion design, eleven moving shots cut exclusively from the seven original source clips, animated typography and line illustration, original orchestral-style score and foley. No static photograph inserts or previous finished video.

Design references (adapted, not reused as stock footage): `registry/examples/kinetic-type`, `registry/examples/warm-grain`, `registry/examples/vignelli`. The visual system uses parchment, ink and burgundy, moving paper masks, type choreography, and chapter-specific layouts.

Media, music and locally installed fonts are not committed to this public fork. Recreate the assets folder with the prepared seven clips named `siege.mp4`, `portrait.mp4`, `market.mp4`, `supplies.mp4`, `field.mp4`, `recognition.mp4`, `medal.mp4`, `score.wav`, `grain.png`, GSAP 3.14.2 as `gsap.min.js`, and fonts under `assets/fonts/`: Noto Serif Display Bold (`display.ttf`), PT Sans Narrow Bold (`condensed.ttf`), PT Mono (`mono.ttf`), Noto Serif Display Italic (`italic.ttf`).

```sh
npx hyperframes@0.10.71 browser ensure
npx hyperframes@0.10.71 lint
npx hyperframes@0.10.71 render --quality looks --fps 30 --output final.mp4
```

This isolated branch does not modify `main`.
