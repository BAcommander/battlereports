# Battle Reports

## The Empty Corner · review cut 01

Download [the five-minute MP4](review/Replay.mp4) or clone the repo and open [the review page](review/Review.html) locally with the MP4 in the same directory. The player includes 26 scene links, source timestamps and a notes download. Save notes before closing the page. The 1080p24 MP4 has visible captions, embedded chapters and a stereo mix. Use the [SRT](review/Replay.srt) for editing.

[Draft 1 notes](draft1/NOTES.md) record the scoring checks, map alignment, visual decisions, assumptions and things to check in the next edit.

**Draft 2 terrain** — Use [Andrew’s terrain artwork](references/layout-c-terrain.png) as the board background. It already matches the overhead orientation. Use the [Layout C diagram](references/layout-c.png) to check the six objective positions.

The [stream](https://www.youtube.com/watch?v=OsyarzuMzEA), [John's list](https://pastebin.com/hc5RXvmD), [Andrew's list](https://pastebin.com/v3nM41vb) and the [end card](https://www.youtube.com/watch?v=OsyarzuMzEA&t=12988s) inform the reconstruction. Layout C is rotated clockwise to match the overhead. Markers represent selected groups. Positions, paths and event timing are interpretive. The final moves from 04:32 are projected. The scores include 10 starting points per player. The supplied Dawn of War IV Blood Ravens screenshot provides illustrative red portrait cards.

## Rebuild on Windows

Edit [timeline.tsv](timeline.tsv) for the narration, source seconds and scene copy. It uses a vertical bar as its delimiter. Edit [battle.py](battle.py) for unit poses, score changes and effects. Times are in seconds. Keep the scene count aligned with the focus list and card selection.

Run these PowerShell commands in the repo root with uv and Python 3.12. The renderer uses Windows fonts including Constantia, Bahnschrift and Consolas. This rebuild uses the saved narration. It needs no YouTube access or model downloads. Rendering replaces the files in `review/`.

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
New-Item -ItemType Directory -Force -Path work
Copy-Item -Path draft1/voice/*.wav -Destination work
.venv/Scripts/python.exe art.py
.venv/Scripts/python.exe sound.py
.venv/Scripts/python.exe replay.py render
.venv/Scripts/python.exe review.py
```

For a quick visual edit, copy `draft1/board.png` and `draft1/subs.json` into `work/`, then run `.venv/Scripts/python.exe replay.py 63 108 275`. Look for `work/test*.jpg`. After a full render, `.venv/Scripts/python.exe replay.py render 5 9` rebuilds just those scenes and assembles the full video from the cache. Scene indices start at zero.

## Change the narration

Download the Kokoro [int8 model](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx) as `work/kokoro.onnx` and [voices](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin) as `work/voices.bin`. After a script or timing change, run `.venv/Scripts/python.exe voice.py` before `sound.py` and re-render. Each line prints the start time, spoken length and fraction of the available slot. Check any fraction over 1 for overlap. Voice clips are keyed to scene start seconds.
