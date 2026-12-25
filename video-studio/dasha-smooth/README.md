# Даша Севастопольская — плавная редакция

35 s, 720 × 1280, 30 fps. HyperFrames 0.10.71. Same seven distinct original shots; no repeated clips. The 24 fps footage is converted to 30 fps using motion-compensated interpolation before rendering graphics. Light high-frequency translation stabilization is applied to portrait, market and medal scenes. Removed animated video scaling and exposure flashes. Text fades in as a single stationary block.

Media and fonts are delivered separately and are not published to this public fork. Reuse the assets and fonts described in `video-studio/dasha-modern/README.md`, with the seven MP4s preprocessed to 150 frames at 30 fps, keyframes every 30 frames. Render using:

```sh
npx hyperframes@0.10.71 lint
npx hyperframes@0.10.71 render --fps 30 --quality looks --output raw.mp4
ffmpeg -i raw.mp4 -c:v libx264 -profile:v baseline -level:v 3.1 -pix_fmt yuv420p -crf 21 -maxrate 2400k -bufsize 4800k -g 30 -bf 0 -c:a aac -b:a 128k -ar 48000 -movflags +faststart final.mp4
```

The main branch and previous revisions are untouched. Motion interpolation cannot guarantee removal of all source-generated motion anomalies or device-specific playback judder.
