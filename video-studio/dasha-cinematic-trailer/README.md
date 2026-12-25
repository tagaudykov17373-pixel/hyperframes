# Dasha — Cinematic Trailer

29 s, 720×1280, 30 fps. Fifteen edited plans from seven previously supplied generated video sources, not a new Wan generation. Source frames are trimmed, graded and reframed; no previous finished video is reused. Six Chatterbox Russian voice segments, original synthesized music at 120 BPM and transition sound design. Final title only.

## Edit decision list
timeline.json contains [source basename, in frame, exclusive out frame, zoom, normalized center offset X, normalized center offset Y, incoming transition]. All prepared source clips are 30 fps. The edit has 870 frames and fourteen cuts; nonoverlapping frame intervals. Five-frame outgoing and incoming directionally blurred zoom envelopes at whip transitions. Soft transition at two narrative turns. Final title fade at 25.55 s; end fade 0.55 s.

## Render and QC
The complete local Python/OpenCV/FFmpeg renderer, source assets and voice segments are provided separately in the downloadable project ZIP, rather than published to this public fork. Complete FFmpeg decode succeeded: H.264 / AAC, 870 frames, 29.0 s, -16.2 LUFS, -2.5 dBFS true peak. No device or subjective listening test. The supplied clips have inconsistencies in character appearance; no new generative synthesis was performed.

## Historical reference
Museum of Taurida, “Легенда Крымской войны”: https://tavrida-museum.ru/legenda-krymskoj-vojny/
