# Meme folder

- `from-reference/` — every meme moment cut straight out of the four reference shorts (h264 + aac, 608×1080, creator's captions and voice still on them). File name = `<video>_<start time>s_<meme>.mp4`.
- `originals/` — clean standalone versions found on YouTube, without the creator's captions. Only 4 memes in these videos are stock templates; everything else was built by the creators, so there is nothing clean to download for it.

Videos: v1 = ohTkYnuunXc (parry), v2 = kGZHvxYwfLM (Among Us), v3 = QehSvrRwvPY (launch), v4 = x4_RVFb7EPM (cooked), v5 = HimdNSSN6X0 (flirting, by Loafy 33).

Identifications were made by eye from frames. Nothing was checked by ear.

## Originals (clean)

| File in `originals/` | Meme | Used in | Source | How sure |
|---|---|---|---|---|
| `dark-souls-you-died_black-bg.mp4` (9.7 s) | Dark Souls "YOU DIED" death screen, with sound | v1 4.9 s | https://www.youtube.com/watch?v=-ZGlaAxB7nI | High. The short shows thinner red text on pure black with no dark band, so the creator probably retyped it rather than using this clip |
| `dark-souls-you-died_green-screen.mp4` (7.2 s) | Same, on green for keying | v1 4.9 s | https://www.youtube.com/watch?v=sKJ5XI7SK9c | High |
| `oscars-slap_wide-shot.mp4` (7.9 s) | 2022 Oscars slap, wide stage shot (same camera angle the short uses) | v2 4.0 s | https://www.youtube.com/watch?v=myjEoDypUD8 (trimmed 36.1–44.0 s) | High. Has a "Clip courtesy A.M.P.A.S." line and a channel logo burned in |
| `among-us-impostor-reveal_caps-style.mp4` (4.2 s) | Among Us role reveal, all-caps "IMPOSTOR" with red glow — the style the short copies | v2 24.8 s | https://www.youtube.com/watch?v=m24Yir3WCSc (trimmed 24.4–28.6 s) | High on the meme. The clip is a fan-made template, not a game capture |
| `among-us-impostor-reveal_alt-style.mp4` (5.9 s) | Same reveal, older lower-case "Impostor" style | v2 24.8 s | https://www.youtube.com/watch?v=AOeab2D0axU | High on the meme; this style is not the one in the short |
| `among-us-role-reveal_sound-only.mp4` (4.5 s) | The role-reveal sound (picture is just a speaker icon) | v2 24.8 s | https://www.youtube.com/watch?v=ekL881PJMjI | Medium — not confirmed by ear that the short uses this sound |
| `fortnite-victory-royale_green-screen.mp4` (4.5 s) | Fortnite "#1 Victory Royale" banner on green | v2 32.7 s | https://www.youtube.com/watch?v=mX7QXdRk7iI | High |
| `crazy-cattle-3d_gameplay-NOT-same-footage.mp4` (14.2 s) | Crazy Cattle 3D gameplay. **Same game, different footage** from the short, landscape not vertical | v2 18.6–22.9 s | https://www.youtube.com/watch?v=Q141PhG166o | High that it is the same game; it is a stand-in, not the original clip |

## Added for episode 02 (Exploding Duck)

Downloaded with yt-dlp or cut from the clips above. Ready to drop into an edit. None of them has
a stated reuse licence (standard YouTube licence, and each is another game's own picture or
sound), so they stay out of the public repo like the rest of this folder. The loudest moments
were measured with `scripts/loudest.py`. Nothing was checked by ear.

| File in `originals/` | What it is | Made from | Notes |
|---|---|---|---|
| `fortnite-victory-royale_keyed-alpha.webm` (1.1 s, 900×390) | The "#1 Victory Royale" banner with the green removed. VP9 with alpha, sits on top of a game shot | `fortnite-victory-royale_green-screen.mp4`, 1.2–2.7 s, cropped, keyed, sped up 1.35× | The fanfare is in the green-screen clip: it starts at 0.45 s and is loudest at 1.75 s. Episode 02 plays it from 1.08 s |
| `metal-gear-alert_green-screen.mp4` (2.1 s, 1280×720) | Metal Gear Solid "!" alert on green, with the alert sound | https://www.youtube.com/watch?v=WQ-8AmuImYE ("Metal Gear "Exclamation Mark" \| Green Screen" by Foruku) | High. Its green is `00d700`, not pure green |
| `metal-gear-alert_keyed.png` (320×700) | The "!" alone, transparent, with a white and a black outline added so it reads on a busy shot | One frame of the clip above | The outline is ours, not part of the original |
| `metal-gear-alert_sound.mp3` (1.25 s) | The alert sound | The clip above, 0.32–1.57 s | Loudest 0.20 s in |
| `roblox-oof_sound.mp3` (0.42 s) | Roblox death sound, "oof" | https://www.youtube.com/watch?v=3w-2gUSus34 ("Roblox Death Sound (Oof) - Sound Effect (HD)" by Gaming Sound FX), 0.55–0.97 s, lowered 3 dB | Loudest 0.15 s in. Roblox replaced this sound in the game in 2022; the old one is still the meme |

How the green was removed: `parts/3-edit.md`, section 6.

## Added for episode 03 (O ALGO)

Downloaded with yt-dlp. No reuse licence on any of them, so they stay out of the public repo. Nothing was checked by ear.

| File in `originals/` | What it is | Source | Part used |
|---|---|---|---|
| `confused-travolta_keyed-alpha.webm` | John Travolta looking around, Pulp Fiction, background removed | https://www.youtube.com/watch?v=Z9El4sPoMt0 | 5.35–6.7 s |
| `emotional-damage_source.webm` | Steven He, "Emotional Damage" | https://www.youtube.com/watch?v=RUG1fY7aZ88 | 0.14–1.98 s |
| `emotional-damage_keyed-alpha.webm`, `_sound.wav` | The same, cut out, at 1.25× | The clip above | |
| `thanos-fine-ill-do-it-myself.mp4` | Avengers: Age of Ultron end scene | https://www.youtube.com/watch?v=EzWNBmjyv7Y | 11.2–13.0 s |
| `o-algo_keyed-alpha.webm` | The O ALGO guy crossing his arms (AI-made meme), background removed | https://www.youtube.com/watch?v=aaHvFaJJ8sg | 0–1.5 s |
| `o-algo-park-run.mp4` | The O ALGO guy chased by golden keys (AI-made meme) | https://www.youtube.com/watch?v=b43BTr9GKjA | 6.4–7.8 s |
| `metal-pipe_sound.mp3` | The falling metal pipe | https://www.youtube.com/watch?v=iDLmYZ5HqgM | |

## Added for episode 04 (Kirk)

Downloaded with yt-dlp. No reuse licence unless the row says so, so they stay out of the public
repo. Loudest moments measured with `scripts/loudest.py`. Nothing was checked by ear.

| File in `originals/` | What it is | Source | Part used |
|---|---|---|---|
| `kirk-ironman_green-screen.mp4` (10.4 s, 1920×1080) | The Kirkified Iron Man meme: Charlie Kirk's face on Tony Stark in the Endgame team suit, on green. A tight head-and-collar shot; the hair is cut by the top edge in every frame | https://www.youtube.com/watch?v=Hi0RFSUKPuc ("Charlie Kirk Iron Man Meme (Green Screen)" by funny memes daily) | Whole clip. Its green is `00ff1a` |
| `kirk-ironman_keyed.png` (1400×1080) | One frame of it, transparent | The clip above, 8.0 s | Key `0x00ff1a:0.22:0.06`. A real person and Marvel's character: say so to the user |
| `kirk-head-smile_keyed.png`, `kirk-head-neutral_keyed.png` | Charlie Kirk's face alone, transparent, two expressions | https://www.youtube.com/watch?v=pKrlaIhTyZ8 ("Charlie Kirk Green screen" by Notyy) | Two frames |
| `minecraft-tnt_green-screen.mp4` (5.8 s, 1920×1080) | A Minecraft TNT block blinks, swells and explodes into smoke, on green, with the fuse and the boom | https://www.youtube.com/watch?v=NDNlapT1PFs ("Minecraft TNT explosion 💥 green screen" by Gamer Click) | Whole clip. Its green is `00ff01`. Block 2.4–3.2 s, blast from 3.2 s |
| `minecraft-tnt-block_keyed-alpha.webm` (0.8 s, 600×600) | The block alone, transparent: red, white blink, red, white swell | The clip above, 2.4–3.2 s, `crop=800:800:487:148` | In the clip's own timing the red block shows for only 6 frames. Episode 04 re-ordered the frames (10 red frames first); that version is in its `assets/memes/tnt-block.webm` |
| `minecraft-tnt-blast_keyed-alpha.webm` (1.5 s, 1080×1920) | The blast alone, transparent, already vertical: smoke blocks fill the whole frame for 0.5 s, then break up | The clip above, 3.2–4.7 s, `crop=608:1080:656:0`, scaled with `flags=neighbor` to keep the pixels square | Smoke hangs in the top third to the end: fade the wrapper out over the last part |
| `minecraft-tnt_sound.wav` (2.6 s) | The TNT sound | The clip above, from 2.4 s | The boom is 0.74 s in. The fuse before it is too quiet to hear |
| `windows-xp-error_sound.wav` (0.9 s) | The Windows XP error sound | https://www.youtube.com/watch?v=kBNOZdXwzdg ("Windows XP Error Sound" by Legend) | All. Loudest 0.08 s in. The sound is Microsoft's |
| `tape-rewind_sound.wav` (1.2 s) | A tape rewinding fast | https://www.youtube.com/watch?v=A73SVYJ4mfs ("Sound Effects - Tape Rewind Cinematic Transition [FREE]" by Sound of Music 🎵) | 0.55–1.75 s. "FREE" is in the title only; no licence is stated |
| `angel-choir_sound.wav` (2.6 s) | A choir singing "aaah": something holy is revealed | https://www.youtube.com/watch?v=Mn0y2K9ByYg ("Angelic choir sound effect" by LewisSoundeffects4uall) | First 2.6 s. Full level from 0.08 s |
| `wrong-buzzer_sound.wav` (0.9 s) | A game-show wrong-answer buzzer | https://www.youtube.com/watch?v=3GDr-eyhsSM ("EXTREMELY LOUD INCORRECT BUZZER" by EverGrown) | All. One flat, very loud buzz: play 0.2–0.35 s of it at volume 0.1–0.2 |
| `stamp_sound.wav` (0.7 s) | A rubber stamp hitting paper | https://www.youtube.com/watch?v=VCz_pxMAv5s ("Stamp Sound Effect" by All Sound Effects). **Creative Commons Attribution: reuse allowed, credit required** | 0.27–0.97 s. The hit is 0.05 s in |

## Clips from the reference videos

| File in `from-reference/` | What it is | Stock meme? | Clean original |
|---|---|---|---|
| `v1_parry_0.0s_fake-comment-hook.mp4` | Fake YouTube comment "PLEASEEEE add parrying!" | No, creator-made | none |
| `v1_parry_4.92s_you-died-dark-souls.mp4` | "YOU DIED" on black | Yes | `dark-souls-you-died_*` |
| `v1_parry_7.375s_nerd-stuff-code-flash.mp4` | Code close-up, "NERD STUFF" | No, creator's own screen | none |
| `v1_parry_8.083s_datamosh-glitch-transition.mp4` | Half-second pixel-smear glitch between shots (not in style-analysis.md) | Effect, not a template | none |
| `v1_parry_9.0s_baby-caption.mp4` | "BABY" caption | No | none |
| `v1_parry_14.4s_juice-escalation.mp4` | Needs juice → more juice → too much juice | No, gameplay | none |
| `v1_parry_25.42s_outro-comment.mp4` | Comment card returns | No | none |
| `v2_amongus_0.0s_fake-comment-hook.mp4` | Fake comment with crewmate avatar | No | none |
| `v2_amongus_1.75s_chat-sheep-stare.mp4` | Sheep stares, "CHAT" | No, own game | none |
| `v2_amongus_4.0s_oscars-slap.mp4` | Oscars slap with farm photo and crewmate pasted on | Yes | `oscars-slap_wide-shot.mp4` |
| `v2_amongus_8.3s_goat-simulator-ragdoll.mp4` | Goat Simulator footage | Game footage | not fetched — could not tell which Goat Simulator game it is |
| `v2_amongus_9.33s_but-it-gets-worse-card.mp4` | Black card, red "WORSE" | No, plain text card | none |
| `v2_amongus_13.3s_comment-avalanche.mp4` | Pile of "Crazy cattle 3d" comments | No, real comments | none |
| `v2_amongus_17.4s_search-bar-typing.mp4` | Typing "crazy cattle 3d", game title screen | No, screen recording | none |
| `v2_amongus_18.63s_crazy-cattle-3d-distracted.mp4` | Playing Crazy Cattle 3D | Game footage | stand-in only |
| `v2_amongus_21.6s_crazy-cattle-explosion-you-are-dead.mp4` | Sheep explodes, "you are dead" | Game footage (see corrections) | stand-in only |
| `v2_amongus_24.77s_among-us-impostor-reveal.mp4` | "IMPOSTOR" reveal with sheep | Yes | `among-us-impostor-reveal_*` |
| `v2_amongus_32.7s_fortnite-victory-royale.mp4` | "#1 Victory Royale" over podium | Yes | `fortnite-victory-royale_green-screen.mp4` |
| `v2_amongus_34.1s_right-click-delete.mp4` | Right-click menu deletes the banner | No, screen recording | none |
| `v3_launch_0.0s_fake-comment-hook.mp4` | Fake comment "do NOT release your game today!" | No | none |
| `v3_launch_8.67s_on-steroids-pitch.mp4` | "Kinda like Vampire Survivors on steroids" | No, gameplay | none |
| `v3_launch_10.85s_but-big-problem-black-card.mp4` | Black card "BUT WE HAVE A BIG PROBLEM…" | No | none |
| `v3_launch_12.15s_comment-avalanche.mp4` | Pile of real warning comments | No | none |
| `v3_launch_14.93s_cover-art-stack.mp4` | Game covers stack up | No, motion graphic | none |
| `v3_launch_18.08s_censored-fake-out.mp4` | Knight sits down, "…if I was a little b—" | No | none |
| `v3_launch_23.5s_release-button-boom.mp4` | Steam "Release Now" click, "BOOM!" | No, screen recording | none |
| `v3_launch_26.11s_special-price-my-friend.mp4` | "Special price for you, my friend… $8.50" | Unsure — a spoken bit; could not check by ear whether it is a sampled sound | none |
| `v4_cooked_0.0s_fake-comment-hook.mp4` | Fake comment from "calcium" | No | none |
| `v4_cooked_8.72s_on-crack-pitch.mp4` | "Vampire Survivors but in 3D on crack" | No, gameplay | none |
| `v4_cooked_11.6s_but-heres-the-problem-black-card.mp4` | Black card "BUT HERE'S THE PROBLEM.." | No | none |
| `v4_cooked_14.37s_timeline-okay-fine-tilt.mp4` | Silksong lands on the timeline, "OKAY FINE" tilt | No, motion graphic | none |
| `v4_cooked_17.92s_gets-worse-card.mp4` | Black card "GETS WORSE…" | No | none |
| `v4_cooked_18.85s_sandwiched-timeline.mp4` | Sandwiched between Borderlands 4 and Dying Light | No | none |
| `v4_cooked_22.46s_but-it-gets-worse-card.mp4` | Black card "BUT IT GETS WORSE…" | No | none |
| `v4_cooked_23.7s_cover-crush.mp4` | Dying Light cover crushes the game's cover | No | none |
| `v4_cooked_26.98s_chat-im-cooked.mp4` | Skeleton in sunglasses, "CHAT.. IM COOKED" | No, the game's own character | none |
| `v4_cooked_28.55s_wishlist-4000000-vs-80k.mp4` | Steam top wishlists, 4 000 000 then scroll to 80K | No, screen recording | none |
| `v4_cooked_36.0s_but-im-stupid.mp4` | "BUT I'M STUPID" into "I'm not delaying anything!" | No | none |
| `v4_cooked_47.0s_brand-commenters-end-card.mp4` | End card with Dying Light / Borderlands 4 as commenters (0.55 s) | No | none |

## v5 memes (HimdNSSN6X0)

Each is a 1080×1220 `.mp4` (about 0.3 s, with the short's sound and white-flash fades) plus a `.png` still, with the white header cropped off. The still is the one to use in edits. No clean original was found on YouTube for any of them. The short may have stretched the images to fit its frame.

| File in `from-reference/` (.mp4 + .png) | What it is |
|---|---|
| `v5_flirting_2.2s_bald-man-side-eye` | Bald man in glasses looks up and away |
| `v5_flirting_11.13s_reading-paper-question-marks` | Man in a suit squints at a sheet of paper, "???" (probably the "Jimmy Butler reading" meme) |
| `v5_flirting_14.82s_why-is-he-still-talking` | "WHY IS HE STILL TALKING?" with empty-brain diagram; TikTok watermark in the corner |
| `v5_flirting_22.25s_spongebob-fish-family-squidward` | SpongeBob: fish family horrified by a grinning Squidward |
| `v5_flirting_32.45s_son-yellow-face-scream` | "Son 😭", screaming man in yellow head covering |

## Corrections to style-analysis.md

- **v2 22.0 s "low-res explosion + you are dead"** — this is Crazy Cattle 3D's own death (the sheep explodes in that game and the "has been eliminated / remain." text is its HUD), continuing the gameplay shot. It is not a separate stock explosion meme. Fairly sure.
- **v2 34.4 s "Paint-style context menu"** — it is the Paint 3D right-click menu (Make sticker, Magic select, Make 3D). Sure.
- **v1 8.1 s** — there is a half-second datamosh glitch transition the analysis does not list.
- **Timings** — v4 "4 000 000" appears at about 30.5 s and "80K" at 32.0 s (analysis says 31.8); v4 "BUT" lands at 36.5 s and "STUPID" at 37.25 s (analysis says 37.1); v3 "ON STEROIDS" caption is at 10.0 s (analysis says 9.6).

## Not found / not fetched

- Goat Simulator footage — not fetched; which game in the series is unclear.
- "Special price for you, my friend" — no original; unclear whether it is a stock sound.
- Everything marked "none" above is creator-made and has no template.
