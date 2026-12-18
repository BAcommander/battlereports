# Cut 23 · Blood Angels vs Necrons

> Historical edit. Playback instructions require [archived local media](../docs/media-retention.md). The [full Cut 26 player](../cut26/review/Full.html) is included in the checkout.

[Open the review player](review/Review.html) · [Full HD film](review/Blood-Angels-vs-Necrons-Cut23.mp4) · 720p film (local `review/Review-720p.mp4`) · One-minute preview (local `review/Highlights.mp4`) · [Cue sheet](PLAN.md)

This 9:59 cut checks John's revised script against the full battle. The player starts with the local male Grimdark mix. The second voice is a local female read. Both use Kokoro. The score button plays the standalone arrangement of The Sixth Point. The film uses its own dialogue mix of that original score. No Dawn of War music or ElevenLabs performance was included. The hero shots, two profile cards, deployment, live rolls, turn scores and projected finish follow Cut 22.

## Review history

- [John's exported review](John-review.json) preserves the earlier editor export. The two approved opening lines take precedence over the earlier draft. [The agreed charge correction](corrections.json) supersedes the wording of N037. Use [the resolved timeline](timeline.json) for subsequent reads and [the protected lines](protected-lines.json) when revising. Do not use the earlier export alone to order new takes.
- The opening gives the two halves of the sentence a pause and a low impact on “Death”. N037 now accompanies the nine-inch Destroyer charge. N062 says the Immortals are back to almost full strength. Both the map and the following tactical pause reflect that change.
- All 144 narration lines use the reviewed text, including 60 changes from Cut 22. The 22 unit calls have independent timings. The 27 table captions retain their live timing. The timeline fields in23 and out23 give seconds in this edit. The start and end fields are the previous timings.
- The player stores Cut 23 notes separately. Keep the exported notes with this cut. For another review, use the cue IDs together with the text and the active voice when identifying a retake. No paid generation is part of these scripts.
- This is a private review. [Credits](review/Credits.txt) document the isolated unit radio, images and source material. Check those rights before publishing.

## After a fresh pull

The repository includes the complete 720p film, both listening options, standalone score, captions, highlights and offline player. Open [Review.html](review/Review.html) from disk. The player uses 720p when the local master is absent. Use **Pause & add note** and export the notes for the next revision.

To make a fresh portable ZIP, run `python cut23/player23.py` from the repository root with Python 3.10 or later. Extract the ZIP before opening Review.html. With FFmpeg on PATH, run `python cut23/check23.py --review-only` to check the archived media, script and voice plan. Neither step requires a speech key or the render cache.

## Next recording pass

The original editor export predates the selected opening. It also contains a superseded version of the charge line. Run `python cut23/script23.py --plan` for the resolved offline plan. It checks the export against the Cut 22 source, applies the approved wording, compares the result with the cut and reads any cached dry takes. The fields filmStart and filmEnd locate the cue in Cut 23. For a reused audition region, start and end locate the audio within the original MP3.

With the archived audition alone, only N003, “Blood Angels versus Necrons.”, matches. N004 now names both missions. The remaining 143 lines contain 6,952 characters in 53 scene batches before any pronunciation changes. These are text counts. No credits were used to make Cut 23. Await John's approval before using the [recording workflow](../cut22/narration/README.md#after-john-reviews-and-authorises-generation).

## Local rebuild

Use the existing repo workspace with the Cut 21 picture segments, Cut 22 isolated stems and album, the Kokoro model cache, the repo Python environment, FFmpeg with NVENC and the installed Windows fonts. Run the following from the repo root. Generated intermediates stay in work/cut23. The 1080p file and portable ZIP are local outputs.

```powershell
.venv/Scripts/python.exe cut23/script23.py
.venv/Scripts/python.exe cut23/takes.py voice
.venv/Scripts/python.exe cut23/takes.py alternate
.venv/Scripts/python.exe cut23/clock23.py
.venv/Scripts/python.exe cut23/scenes23.py
.venv/Scripts/python.exe cut23/picture23.py
.venv/Scripts/python.exe cut23/audio23.py
.venv/Scripts/python.exe cut23/release23.py
.venv/Scripts/python.exe cut23/player23.py
.venv/Scripts/python.exe cut23/check23.py
$env:NODE_PATH="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules"
node cut23/browser23.cjs cut23/review 23
node cut23/browser23.cjs work/cut23/portable 23 --portable
```

## Checks

Both full films decoded to 14,376 frames at 24 fps. All 23 chapters matched. The three 599-second HD tracks measured −15.0, −14.7 and −18.2 LUFS integrated, with true peaks of −2.5, −2.8 and −2.7 dBTP respectively. The third track keeps score, effects, radio and table speech without the narrator. The 720p version measured −15.0 LUFS and −2.1 dBTP. The separate reel decoded to 1,440 frames.

Both local and extracted players passed the Chrome checks for caption changes, voice and score switching, source links, chapter navigation, frame stepping, phone layout, independent notes and text export.
