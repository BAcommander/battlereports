# Cut 28 · Three title and thumbnail options

These story-led options are archived. John chose [F](../quick/README.md) for the [launch kit](../Kit.html). Open [Compare.html](Compare.html) locally with the three JPEGs beside it to review the original variants. The time badge is a preview.

1. **[Turn 2](Breach.jpg)** — I Left ONE Gap. He Dropped a GOD. | Blood Angels vs Necrons
2. **[Still alive?!](Undying.jpg)** — I Threw Everything at the Nightbringer. Then It Hit Back.
3. **[Game over?](Score.jpg)** — My Blood Angels Were 22 Points Down. Then It Was My Turn.

The first pair asks how a gap let the Nightbringer in. The game opens on the threat, shows why the landing worked around 01:37, and returns to the decision at 08:41. The second covers the Nightbringer surviving on three wounds out of sixteen at 03:19. The third shows John trailing 34–56 at 05:19. Keep the six-point final margin out of the cover.

The first cover uses the top-down shot at 01:37.208 with enlarged unit markers, a circle, an arrow and an accent on the arrival effect. The second has a three-segment health bar. All model subjects are the photographic layers already in the replay. The original skyline from the first launch kit is still in the background. Review the [photo checklist](../../../cut26/vox/Photo-checklist.csv) for the Nightbringer, Dreadnought, Invader ATV, Royal Warden and Sanguinary Guard before publishing. The cover concepts have no measured click-through data.

## Rebuild on the render PC

Use the native picture, the original film plates and the same Playwright and Chrome setup as the first covers. The layout uses Impact.

```powershell
ffmpeg -v error -y -ss 97.208333 -i work/cut28/final/Blood-Angels-vs-Necrons-Cut28-1080p.mp4 -vf "crop=1212:938:32:32" -frames:v 1 work/cut28/dropzone.png
.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'cut28');import matte;[matte.replacement(k).save('work/cut28/'+k+'.png',matte.sk.kPNG) for k in ['night','warden']]"
node cut28/launch/alternatives/layout.cjs
```

Use the small proofs under `work/cut28` to check legibility. For new matches, replace the board, subjects and story details together.
