# Даша Севастопольская — художественная финальная редакция

MLT 7.30.0, 35 s, 30 fps. Seven distinct moving clips; no titles, still photographs, graphics, or old finished montage. Per-shot Lift/Gamma/Gain, contrast and saturation filters. Additional bounded stabilization and luminance correction in OpenCV/FFmpeg before MLT; no additional frame interpolation. Newly composed instrumental music and synthesized location sound.

Place the prepared `assets/` directory from the delivered project ZIP next to `film.mlt`. The original media and audio are not published to this public fork.

Render: `melt film.mlt -consumer avformat:master_raw.mp4 vcodec=libx264 acodec=aac pix_fmt=yuv420p crf=18 preset=veryfast threads=3 ab=192k ar=48000 ac=2 real_time=-2 progressive=1 movflags=+faststart`.

Final delivery was verified at 1080 × 1920 and 720 × 1280: 1050 frames each, 30 fps, H.264/AAC, faststart, successful full decoding. Mobile scan found no identical consecutive downsampled frames and no unexpected black frames; the six largest image changes match the six intended edits. Measured mobile integrated loudness −15.1 LUFS, true peak −3.7 dBFS. Full HD is an upscale of lower-resolution source material. No new video scenes were generated; no separate moving wound-care source was found. Device playback and removal of every source motion anomaly are not guaranteed. Main branch remains unchanged.
