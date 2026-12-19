# Cut 28 · Blood Angels vs Necrons

[Watch the checkout film](review/Blood-Angels-vs-Necrons-Cut28-720p.mp4) · [Offline review](review/Review.html) · [Four frame comparisons](review/Portrait-check.png) · [YouTube kit](launch/README.md) · [Credits](review/Credits.txt)

**[Warhammer 40K on Your Coffee Break | Blood Angels vs Necrons](launch/title.txt)** · [Selected cover F](launch/Thumbnail.jpg) · [Design notes](launch/README.md#why-this-pairing)

This pass repairs the portraits in the 09:59 native picture. The Git checkout includes one 720p player with four restored portrait jumps. The 1080p upload file is `work/cut28/final/Blood-Angels-vs-Necrons-Cut28-1080p.mp4`. Use its matching SRT. Keep the entire `final` folder for the native player. Cut 27 remains available.

## Review on another computer

From the checkout, run `python cut28/delivery.py --pack` with FFmpeg and FFprobe installed. Use `node cut28/browser.cjs` with Playwright and Chrome to check playback and the launch kit. The portable `work/cut28/Cut28-Review.zip` includes the earlier shared references. Extract it before opening Review.html. The smaller `work/cut28/40K-in-10-YouTube.zip` contains the selected F title and thumbnail, channel copy and captions. Transfer the native MP4 separately.

Both films decoded to 14,376 frames at 24 fps with 33 chapter intervals, 193 subtitle cues and one stereo soundtrack at 48 kHz. The encoded audio SHA-256 matches Cut 27. The level measured −14.6 LUFS and −3.0 dBTP. See [delivery.py](delivery.py) for the approved file hashes and [the production notes](../skills/ba-battle-report/references/finishing.md#protect-painted-details) for repeatable checks.

## What went wrong

The white key in `cut04/plates.py` treated every light pixel as potential background. This let the dark animated background show through skin, painted armour, bright gold trim and the white unit insignia. It was visible in the 1080p picture before the last audio remux.

The old plates still contain the original RGB beneath their alpha. Decode them as straight RGBA before Skia multiplies by opacity. Find connected areas of the studio background, including real gaps between limbs and weapons. Use the old alpha for the narrow edge at those boundaries. Keep paint opaque inside the silhouette and explicitly protect white surfaces touching the studio background. The tight cockpit has no white studio sweep in the visible crop.

## Review notes

| Time | Check |
| --- | --- |
| 00:14 | Royal Warden forehead, jaw, chest and weapon. Check both title and mission shots. |
| 00:44 | Illuminor Szeras face, blade, staff and small openings between arms. |
| 00:49 and 06:37 | Jump Captain skin, halo, wing, pistol and gold trim. |
| 01:45, 02:20, 06:16 and 06:51 | Ophydian Destroyers face and shoulder plates. The source crop is 202 × 272. |
| 03:24 and 04:20 | Check the smaller Nightbringer and Immortal portraits during the tactical pauses. |

An audit of the 23 roster entries found 12 that went through a white key. Also check the Immortal, Jump Chaplain, Vanguard Veterans, Nekrosor, Catacomb Command Barge, Nightbringer and the two Speeders. The other 11 entries use their existing photographs or native transparency. The original film supplies the small moving battlefield markers, dice and tabletop shots.

The cut keeps the original camera movement, captions, VOX timing and 33 chapters. The repair uses the old and corrected Skia renders on the same frame clock to locate changes. FFmpeg overlays those pixels and copies the video between affected groups of pictures. The AAC is copied directly from the approved 1080p master. No new sounds or model art are introduced.

## Rebuild on the render PC

The 720p review cannot restore the native picture. If the Cut 27 source is missing, restore the original silent `work/cut26/full-picture.mp4` and the separate-track `work/cut27/Blood-Angels-vs-Necrons-Cut27.wav`. See the [audio rebuild](../cut27/README.md#rebuild-on-another-pc). The original Windows fonts and FFmpeg version affect exact hashes. Preserve the approved outputs before trying a different encoder. Inspect a changed print before adopting new hashes.

Use the repository Python environment with Skia, NumPy and SciPy, plus FFmpeg and FFprobe. The earlier render imports and their local inputs must be present. Keep the old straight-alpha PNGs in `work/cut04/plates`. The source is `work/cut27/final/Blood-Angels-vs-Necrons-Cut27-1080p.mp4` and its accompanying review folder. The browser check also uses Chrome and Playwright.

```powershell
.venv/Scripts/python.exe cut28/source27.py
.venv/Scripts/python.exe cut28/layers.py
.venv/Scripts/python.exe cut28/finish.py
.venv/Scripts/python.exe cut28/verify.py
node work/cut28/test1080.cjs
.venv/Scripts/python.exe cut28/review28.py
.venv/Scripts/python.exe cut28/delivery.py --native --pack
node cut28/browser.cjs
```

For future reports, use `matte.corrected()` to update the renderer’s photo dictionary before creating any tokens. Clear `film.token.cache_clear()` if previews have already been drawn. The masks in `matte.py` belong to the current crops. Recheck the bounds when changing a source photo. Inspect a portrait over a dark background at its largest displayed size and in motion. Preview white paint, metallic glints, skin and negative space before approving the full export. A transparent checkerboard alone can hide these defects.
