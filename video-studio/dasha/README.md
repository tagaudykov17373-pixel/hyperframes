# Даша Севастопольская — ангел милосердия

HyperFrames 0.10.71, 35 s, 1080 × 1920, 30 fps. The composition uses seven moving source clips, seven photographs as detail inserts, an excerpt of the earlier wound-care sequence, Russian titles and a rebuilt sound mix.

The prepared media are delivered separately as a project archive; they are not published in the public GitHub fork. Place the archive's assets/ directory next to index.html. Install the official Noto Sans Regular and Noto Serif Display Regular fonts at assets/fonts/sans.ttf and assets/fonts/serif.ttf respectively. With Node.js >= 22.19 and FFmpeg installed:

```sh
npx hyperframes@0.10.71 browser ensure
npx hyperframes@0.10.71 lint
npx hyperframes@0.10.71 render --quality looks --fps 30 --output final.mp4
```

The default branch is unchanged.
