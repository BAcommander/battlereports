# Sawyer · Cut 22 script review

**John chose Sawyer in Grimdark mode. This editor preserves the earlier Cut 22 draft.** This version includes the 13-second Sawyer audition. Keep Cut 22 intact. No new speech is authorised by opening, editing, downloading or importing a review.

[Review and edit all dialogue](Review.html) · [Read the original timed script](../PLAN.md) · [Existing film](../review/Review.html)

## Current film

John's script review is in [Cut 23](../../cut23/README.md). The [Cut 26 film](../../cut26/README.md) completes the Sawyer recording and includes the approved N024 correction. Use its [final timeline](../../cut26/full-timeline.json) for revisions. The editor and draft counts below describe Cut 22.

## Review

Open the editor locally. Click a timestamp to hear the corresponding passage from Cut 22. Edit the narrator wording directly. Use **Note** for pronunciation, delivery, omissions or anything about an existing radio or table clip. **Preserved** identifies earlier manual wording and VOX requests. Leave these intact unless John changes them. **Recorded** marks each reusable part of the chosen opening.

Use **Mark reviewed** to keep your place. Search by unit or line ID. **Save review** downloads a complete JSON copy with original text, proposed lines, notes and reviewed scenes. Give this file to Codex or use **Copy changes** for short feedback. Browser storage is local to the page and browser. Keep the exported file when changing machines.

The review contains all 193 timed cues in 54 scenes. Only the 144 narrator entries can become speech requests. The 22 unit radio and 27 table captions retain their audio. Treat written notes as edit instructions, never as spoken text.

## What the audition established

[Switch between voices](audition/Compare.html) · [Watch the three reads](audition/Voice-Audition.mp4) · [Play the chosen opening](audition/Sawyer-Dark.mp4) · [Hear the Cut 22 baseline](audition/Cut22-Voice-Baseline.mp4)

Open the comparison locally and press 1–4 to switch between Sawyer, Eldrin, Wyatt and the existing Cut 22 narrator. The controls offer the standard mix, the darker treatment and isolated narration. The baseline contains four example scenes. Only the first 13 seconds were sent for the voice audition.

- Eldrin, Sawyer and Wyatt read the same text. The key could synthesise speech with a known voice ID despite lacking voice-list access. Callum returned a missing-voice error. John selected Sawyer for the darker delivery.
- The selected voice ID is `8dEUmyPMdDdK91vboYih`. The recording used Eleven v4, English and 44.1 kHz MP3 at 192 kbps with character timing. The exact input and voice settings live in [opening.json](opening.json). Each 142-character opening returned 62 in the API character-cost header. Treat that as an observation for this test. Estimate the next run from the actual planned text and confirm charges separately.
- **Grimdark** is local audio processing. The clean capture stays reusable. [grimdark.py](grimdark.py) splits at silence, filters below 70 Hz, interprets 48 kHz audio at 44.9 kHz before resampling, adds parallel saturation, adjusts EQ and matches the existing narrator's loudness. It preserves the score, effects, radio and table stems. Rebuilding from the original take and Cut 22 stems reproduced the selected PCM exactly.
- Leave credentials outside Git. Use the Windows-encrypted local connection for authorised requests only. Keep the key out of the browser, command line, exported reviews, logs and code. The review page and planner require no credentials.

## Plan changes offline

Run from the repository root. The second example uses an exported review. The output path must be new.

```powershell
.venv/Scripts/python.exe cut22/narration/plan.py
.venv/Scripts/python.exe cut22/narration/plan.py "$HOME/Downloads/BA-Cut22-Script-Review.json" --output work/review-plan.json
.venv/Scripts/python.exe cut22/narration/test_plan.py
node cut22/narration/check.cjs
```

The browser check needs Playwright and Chrome. The opening rebuild needs the local Cut 22 stems, project Python and FFmpeg. The planner checks the saved MP3 hash. When the file is missing it reserves the four existing regions for restoration. Restore the source from the audition archive or the local `work/voice-test/opening/Sawyer.mp3` before mixing.

John chose “Even the sons of Sanguinius… must one day face Death.” for N001–N002. Keep the two halves connected with a pause after “Sanguinius”. The existing recording still contains the previous opening. In the pre-review draft N003 and N004 matched the take between 5.12, 7.42 and 11.20 seconds. That draft left 142 lines and 6,184 characters across 52 scene batches. Each batch contains at most four separate takes. A cue can contain two short sentences that belong together. If John changes one, re-record just that cue.

## Rebuild the audition locally

The archive includes the clean [Sawyer](audition/Sawyer.mp3), [Eldrin](audition/Eldrin.mp3) and [Wyatt](audition/Wyatt.mp3) MP3s with timing and checksum files. The interactive comparison works offline on its own. Rebuilding uses the original local Cut 22 audio stems, the project Python environment, FFmpeg and the film. The video builder uses the 720p review if the local master is unavailable.

```powershell
.venv/Scripts/python.exe cut22/narration/audition/audition_mix.py
.venv/Scripts/python.exe cut22/narration/audition/video.py
.venv/Scripts/python.exe cut22/narration/audition/player.py
node cut22/narration/audition/check.cjs
```

The three Python scripts write to `work/sawyer/audition/`. The browser test checks the committed player. No key is needed. The PowerShell connection and opening request scripts are retained for reference. The opening request script skips archived voices, defaults to a dry run and is scoped to the original opening.

## After John reviews and authorises generation

1. Check his export against the source revision. Resolve delivery notes and spoken pronunciation with him where needed. Preserve his display text separately if a spoken spelling changes. Rerun the offline plan with the precise speech input, including any changes to model settings. Confirm the intended scope and character total before spending credits.
2. Work through one short scene at a time. Listen to the first batch in context, including names and acronyms. Short lines can sound detached. Check the connection between N127 and N128 particularly carefully. If a longer continuous performance is needed, agree the affected cues first and retain the old takes.
3. Use the ElevenLabs [speech endpoint with timing](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps) with the known ID. Send only the intended spoken text and synthesis settings. Record usage and alignment privately. After verifying the audio, call `plan.save_take(text, audio_bytes)` for each independent response. It stores the dry MP3 and a checksum under ignored `work/sawyer/takes/`. Stop on ambiguous responses and check history before retries. Never overwrite a good take.
4. Replan after a change. Exact text and speech settings select the cached recording. Editing notes, cue positions, music, level or the local Grimdark treatment does not invalidate it. The plan has no network code. Keep local audio between runs and back it up privately.
5. Mix the revised narration against the latest cut's separate stems and revised timings. Leave the radio, dice calls and live exchanges intact. Recheck every cue boundary, subtitle, timing change and final fade. Render to a new cut.
