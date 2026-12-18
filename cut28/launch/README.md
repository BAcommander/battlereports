# 40K in 10 · Blood Angels vs Necrons

Open [Kit.html](Kit.html) locally for copy buttons and both covers. The files below are also plain text for YouTube Studio.

**[Blood Angels vs Necrons | Warhammer 40K in 10 Minutes](title.txt)**

[Main description with chapters](description.txt) · [Short description](short-description.txt) · [Tags](tags.txt) · [Pinned comment](pinned-comment.txt) · [Community post](community-post.txt) · [Playlist](playlist.txt)

Use the main description for the episode. It opens with “How many Blood Angels does it take to kill Death?” and brings the viewer back to the players' disagreement at 09:04. It keeps the winner out of the title, cover and chapter names. Publish the community post with the video attached.

| Miniatures | Dice |
| --- | --- |
| [![Sanguinary Guard and Royal Warden](Thumbnail.jpg)](Thumbnail.jpg) | [![Red and green dice](Dice.jpg)](Dice.jpg) |
| First choice if both photos are cleared. The two faces identify the matchup. | Alternate with original dice artwork and no third-party miniature photographs. |

Both covers are 3840 × 2160 JPEGs. Compare them with the same title to isolate the effect of the image. The compact series mark follows John's reference to the [40k in 40m playlist](https://www.youtube.com/playlist?list=PLOikTOPO5iDfH-Lvh32jJ2DxoyCqOPkSX). The dial marks ten minutes out of an hour.

If testing a different title, change only that variable. A story-led alternative is **Can the Blood Angels Kill Death? | Necrons vs Blood Angels in 10 Minutes**. Keep the matchup-first title as the default for new viewers.

## Before publication

- Upload the 1080p MP4 from `work/cut28/final` and its SRT. Confirm the processed picture at 00:14, 00:44, 00:49 and 01:45, the last word and the final scoring sequence. The public description uses 16 chapter starts. The offline review retains all 33. See [YouTube's encoding guidance](https://support.google.com/youtube/answer/1722171?hl=en), [chapter guidance](https://support.google.com/youtube/answer/9884579?hl=en) and [thumbnail guidance](https://support.google.com/youtube/answer/72431?hl=en).
- The [photo inventory](../../cut26/vox/Photo-checklist.csv) records no permission evidence for its 25 entries. Check the actual uses in the film, including the closing Outriders image. The miniature cover reuses the Guard photo from [Warhammer Community](https://www.warhammer-community.com/en-gb/articles/vUJHzBD6/blood-angels-reveals-angelic-visions-descend-to-rout-the-enemies-of-baal/) and the Warden photo from [ThriftHammer](https://thrifthammer.com/products/necron-royal-warden/). Confirm a basis for thumbnail use separately. See [Warhammer Community's terms](https://www.warhammer-community.com/en-gb/terms-of-use/). Using the dice cover changes the cover only.
- Keep evidence of commercial use terms for all Sawyer batches at generation, including the earlier audition. See [ElevenLabs' guidance](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform). Check the [remaining permissions and wording](../../cut26/vox/RIGHTS.md) for the original broadcast, contributions, branding, unit profiles and 18 retained phrases. The mix contains no Dawn of War recordings. Include any required credits.
- The description identifies generated narration, dramatised voices, estimates and the agreed finish. Review the [YouTube disclosure setting](https://support.google.com/youtube/answer/14328491?hl=en) separately. I recommend disclosing the realistic synthetic narration. This handoff does not upload or publish anything.

## Reuse for a future game

Use the actual models and the new matchup's mission incentives. Pick a tactical question answered by the film. Write fresh copy and public chapters against the locked picture. Keep the episode length honest. Check the timestamp badge at phone scale. For an internal rehearsal use `python cut28/delivery.py --pack` and `node cut28/browser.cjs` from the root. If the text files change, update the corresponding copy in Kit.html. The browser test compares all seven fields.

The [editable layout](layout.cjs) uses Chrome canvas, Impact and the exact portrait layers from the film. To regenerate, use the original plates from `cut04/plates.py`, run the following from the root and check the small proofs in `work/cut28`. Review the images before replacing an approved design.

```powershell
.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'cut28');import matte;from pathlib import Path;p=Path('work/cut28');p.mkdir(exist_ok=True,parents=True);matte.replacement('warden').save(str(p/'warden.png'),matte.sk.kPNG)"
node cut28/launch/layout.cjs
```

The built-in ImageGen tool supplied the skyline and the illustrated dice plate. The photographed miniatures and paint colours come from the film. [Generation prompts](ART.md) document the backgrounds.
