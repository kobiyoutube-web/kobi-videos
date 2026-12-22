# Kobi studio
Draws and voices Kobi the Chameleon videos.

Setup: `pip install kokoro-onnx soundfile cairocffi scipy fonttools brotli`, the Baloo 2 ExtraBold font (npm `@fontsource/baloo-2`),
and the voice files `kokoro-v1.0.int8.onnx` and `voices-v1.0.bin` from the thewh1teagle/kokoro-onnx release `model-files-v1.0`
(audio.py expects them at /home/claude/voice/kokoro.onnx and voices.bin).

1. Write `epN/episode.json` (see ep1).
2. `python3 audio.py epN`, then ffmpeg loudnorm I=-15 TP=-1.5 to `epN/mix.wav`.
3. `python3 scene.py epN stills 2 10 30` to preview, then `python3 scene.py epN START END out.mp4` for frames.
4. Join with mix.wav.

ep1 is the "guess the colour" format. Every video needs its own story or idea: do not just swap the fruit.
