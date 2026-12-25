# Даша Севастопольская — Сила милосердия

HyperFrames 0.10.71 · 35 s · 720 × 1280 · 30 fps.

Seven distinct stabilized source clips, each used once, plus one schematic animated map. Varied shot lengths from 3.7 to 5 seconds; no chapter counter, progress bar, still photographs, or animated scaling of source video. Stationary whole phrases fade in with restrained graphic accents. Two paper-mask wipes, an independent original chamber-score arrangement and synthesized location Foley. Color grade moves gently from cooler opening to warmer resolution.

The original video clips, prepared audio and fonts are not published to this public fork. Reuse the preprocessed media and font layout described in `video-studio/dasha-smooth/README.md`, with new `assets/cinema_mix.wav` and `assets/grain.png`. The map is a stylized schematic, not an archival map. No recorded professional voice-over is included.

```sh
npx hyperframes@0.10.71 browser ensure
npx hyperframes@0.10.71 lint
npx hyperframes@0.10.71 render --fps 30 --quality looks --strict --output raw.mp4
ffmpeg -i raw.mp4 -c:v libx264 -profile:v baseline -level:v 3.1 -pix_fmt yuv420p -crf 21 -maxrate 2400k -bufsize 4800k -g 30 -bf 0 -c:a aac -b:a 128k -ar 48000 -movflags +faststart final.mp4
```

The main branch and earlier edits are unchanged. This branch contains the editable composition; media are retained outside GitHub.
