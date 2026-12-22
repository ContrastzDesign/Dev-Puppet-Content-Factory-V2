# REVIEW — Roman Duck ep. 02 "Exploding Duck"

Final file: `renders/exploding-duck-ep02-v3.mp4` — 1080 x 1920, 30 fps, 768 frames, 25.6 s,
H.264 (bt709) + AAC 48 kHz stereo, 43.6 MB. Written 2026-12-22.

Earlier renders are kept: `exploding-duck-ep02.mp4` (first cut, 26.2 s, meadow level and a
tutorial pop-up) and `exploding-duck-ep02-v2.mp4` (25.6 s, new level, stomp, short ending).
v3 adds three memes, the nilo.io browser framing and lower effect volumes.

## Creative calls

- **Footage is Blender, not Nilo captures.** The user dropped the Nilo attempt and asked for
  Blender. Every game shot and every duck shot is a headless Blender render.
- **It is shown as a web game on nilo.io.** The first game shot opens in a browser window with a
  Nilo tab and the address `play.nilo.io/play/exploding-duck`, a thin address bar stays on every
  game shot after that, and the label says "A web game on nilo.io...". The address follows the
  real play-link format, but **the name is a placeholder: there is no published game behind it.**
  The Nilo logo is the user's own brand file, unchanged. No Nilo pages or menus were invented.
- **The level was remade** as "Crypt Road", in the style of the dungeon hall the user pointed to:
  the hall's own stone, columns, banners and torches on a new curved road, with parts modelled in
  Forma (`blender/forma/crypt_kit.forma`). The first meadow clips are in
  `assets/footage/old-meadow/`.
- **"For the tutorial" is now a stomp.** The tutorial pop-up is gone. The giant skeleton steps in
  behind the duck and flattens it, with a squish, then YOU DIED. The effect is built in layers:
  warning, flash, shockwave, dust, sparks, debris, "-999", cracks left in the floor.
- **The ending is short.** The end card lands 0.1 s after the last word and the video stops 1.0 s
  later. The first cut ran 26.2 s with a longer music drop.
- **Five memes**, more than the usual 2–4, because the user asked for more: Victory Royale banner
  over the nest (8.0 s, a fake win), Roblox "oof" on the broken egg (9.6 s), Metal Gear "!" over
  the duck when the horde arrives (11.9 s), YOU DIED full screen (17.9 s), vine boom on the end
  card (24.6 s).
- **"Use the old files"** was read as: the duck from `assets/duck-character/duck-character.blend`,
  the boss from `Game X for twitter/Wizard skelly/skeleton_wizard_float.glb`, the scary level from
  `Game X for twitter/DND/dnd_hallway_20k.blend`, plus episode 1's music, sound effects and font,
  and the YOU DIED clip from `assets/memes/originals/`.
- **Script changes.** Three typos were fixed before the voice was generated: "I first boss" →
  "The first boss", "wayy to scary" → "way too scary", "for tutorial level" → "for a tutorial level".
- **Added around the script:** the hook comment is the script's first line spoken by a second
  voice ("Little Dude II - Cartoon Character"), from @parry_god_1997. The end card
  (@skeleton_wizard: "skill issue", then "— BRUH") is not in the script; it is the joke CTA the
  style template asks for.
- **YOU DIED sits on pure black**, as in the reference screenshot, brightened by 14% so its red
  matches the reference.
- Storylines not built: none were offered; the user supplied the script and the style is locked.

## Measured

- `hyperframes check --json`: ok, 0 errors. 15 layout warnings, 2 `line_unread`, 1
  `text_below_floor`, 1 info (kept, see below). It was run before the last change, which only
  lowered four volume numbers; `lint` was run again after that change: 0 errors, 0 warnings.
- Container: 768 frames, 25.6 s, 30 fps, bt709.
- Loudness: −14.2 LUFS integrated, range 3.0 LU, true peak −1.0 dBFS.
- Voice against everything else, in 0.1 s steps (`skills/devlog/scripts/mixcheck.py`): in 35 of
  256 steps the rest comes within 3 dB of the voice. Most are gaps between words or hits meant to
  be felt: explosion 5.9–6.6 s, black-card thud 10.7–10.9, stomp build-up 16.4–17.3, the wizard's
  charge 19.6–20.9. Two places sit under spoken words:
  - the egg hit, 9.7–10.0 s: the voice is only 0.6–2.7 dB above the crack, the oof and the low
    thud, and level with them at 10.0 s;
  - the horde, 11.8–12.2 s: the voice is 1–2.5 dB above the alert and the growl, after both were
    lowered.
- The Victory Royale fanfare (8.0–8.9 s) stays 8–11 dB under the words it plays beneath.
- 22.3–22.5 s is digital silence; the last line (22.5–24.5 s) is the voice alone; the end card
  hits at −11 to −13 dBFS.
- Freeze detection: the hook typing (0.17–1.03 s, letters too small to register) and YOU DIED
  (18.0–19.2 s). Black detection: the black card (10.67–11.07 s) and YOU DIED. All intended.
- Shot lengths: 16 pictures plus the end card, average 1.6 s; longest is the wizard hold, 2.95 s.

## Looked at

- The whole final render as two contact sheets at 4 frames a second: every shot, caption, label,
  HUD state, the browser bar, the three new memes, the black card, YOU DIED and the end card are
  present and in order; no black, torn or repeated frames.
- Full-size frames pulled from a draft render of the same edit at 4.8, 5.25, 8.07, 8.3, 8.7,
  9.76, 11.96, 12.1, 17.5, 18.3 and 19.4 s: the browser window with the Nilo tab and address, the
  address bar and logo, the Victory Royale banner transparent over the nest, the "!" over the
  duck, the stomp with "-999", YOU DIED with no bar on it, the wizard shot.
- From the first cut, unchanged since: full-size frames against `references/screenshots/` for the
  hook card, talking head, black card, YOU DIED and caption position.

## Not checked

- **Nobody has heard it.** All sound was measured, never listened to: the two voices, the word
  timings the captions are cut to, whether each meme sound suits its moment and lands on its
  picture, and how the music sits.
- Not watched at full speed in a player or on a phone; only stills and contact sheets.
- No platform upload was tested. The browser bar sits in the top 7% of the frame, where Shorts,
  Reels and TikTok draw their own buttons.
- The full `check` was not repeated after the last volume change.

## Against the channel checklist

- Length 25–50 s: yes (25.6 s). Pace is about 2.8 words a second.
- Hook comment in the first frame: yes.
- Average shot 1.1–1.6 s: yes, at the top of the range (1.6 s). One long hold: yes, 2.95 s, a
  touch under the 3–4 s rule.
- Every named thing shown when named: game, nest, eggs, monsters, boss level, skeleton — yes.
  "For the tutorial" is shown as the stomp and YOU DIED, not as a tutorial screen.
- Game shots read as a web game on nilo.io: yes (browser window, address bar, HUD, label).
- Silence before the reversal: 0.2 s of clean silence. The style asks for 0.3–0.5 s.
- At most one music drop: yes, about 1 s on the end card. The style describes 4–6 s; the user
  asked for a short ending.
- Memes: five. Over the usual 2–4, at the user's request.
- Duck unchanged: yes, rendered from the locked `.blend` with its own material and light.
- No reference creators' footage, captions or voices: yes.
- Every downloaded meme and sound credited with its licence: yes, `.media/audio/sfx/CREDITS.md`.

## Weakest points

1. **Three "!" in one video:** one in the egg shot, the Metal Gear one on the horde, one in the
   stomp. The first and last are part of the rendered clips. Drop the Metal Gear one if it feels
   repeated.
2. **8.0–12.5 s is dense:** three memes in 4.5 s, two of them under spoken words. Only a listen
   can say whether the words still come through.
3. **Duck shots (2.10–4.55 and 22.15–24.35 s).** The duck can only bob, tilt and turn (no rig,
   solid beak), so the two host shots lean on captions and the punch-in for life.
4. **Hook card after it shrinks.** Its small text falls under the size floor; it is only a
   reminder at that point, but it is not readable.
5. **Game footage** is convincing in motion, but it is a render: the HUD never reacts to input,
   and the address in the bar leads nowhere yet.

## Warnings kept on purpose

- 15 × `outside_safe_zone`: the hook card's punch-in and REPLY row, the captions' bottom edge at
  68%, the HUD's top and bottom items, the browser bar at the very top, the boss name, BRUH's
  right edge. The reference layouts run to the edges the same way, and a browser bar belongs at
  the top.
- 2 × `line_unread`: the end card (1.07 s) and "— BRUH" (0.70 s). The short ending was asked for.
- 1 × `text_below_floor`: the small action text on the shrunk hook card (decoration).
- 1 info, `text_occluded`: a hook-card element (`#hk-b10`) at 4.27 s, there since the first cut.

## Feedback given during this episode

Where each one went, following "Adding a rule" in `skills/devlog/RULES.md`:

| The user said | Result |
|---|---|
| Remove the pop-up on "for the tutorial"; the boss stomps the duck; add a squish | Done in the cut. Rule 7 notes the squish |
| "actual really good VFX" | Rule 5 (asked before); the layer recipe is in `parts/1-footage.md`, section 5 |
| "The ending of the video is way too long" | Rule 2: stop about a second after the last joke |
| "The map should look way better", in the theme of the Blender file; "Remake the map" | Rule 5: one clear theme, built from the scene the user likes |
| Use Forma for 3D modelling in headless Blender | Asked once: `parts/1-footage.md`, section 2. Not a rule |
| Always use yt-dlp to download the needed memes | Rule 10 |
| "we can add more memes here" | Rule 7: don't stop at four |
| "show that this is a web game", "inside nilo.io" | Rule 5; how to do it is in `parts/1-footage.md`, section 4 |
| Blender for footage, no more Nilo MCP | Rule 10 |

## Other things to know

- Music is the same "Runaway" instrumental as episode 1. It is copyrighted; a platform may claim it.
- Sounds and memes: sources and licences are in `.media/audio/sfx/CREDITS.md`.
  - `squish.mp3` is CC BY: it has to be credited wherever the video is posted.
  - No stated reuse licence: `giant-step.mp3`, `stomp-boom.mp3`, `mgs-alert.mp3`,
    `roblox-oof.mp3`, and the Victory Royale, Metal Gear and YOU DIED pictures and stings, which
    are other games' own assets. They are kept out of the public repo by `.gitignore`. Swap them
    if the video is monetised or a claim comes in.
- The ElevenLabs key was read from its file for the two voices only and is not stored in the project.
- Left over and safe to delete if not wanted: `renders/draft1.mp4`–`draft4.mp4`, the two earlier
  renders, `assets/footage/old-meadow/`, `assets/footage/tutorial.mp4` (no longer used) and
  `blender/meadow.py`.
- A private, empty Nilo world named "Exploding Duck" was created during the abandoned Nilo attempt.
