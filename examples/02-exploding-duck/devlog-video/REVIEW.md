# REVIEW — Roman Duck ep. 02 "Exploding Duck"

Final file: `renders/exploding-duck-ep02.mp4` — 1080 x 1920, 30 fps, 786 frames, 26.2 s,
H.264 (bt709) + AAC 48 kHz stereo, 38 MB. Written 2026-12-22.

## Creative calls

- **Footage is Blender, not Nilo captures.** After the Nilo attempt was dropped, every game shot
  and every duck shot was rendered in Blender and dressed with an HTML HUD so it reads as a
  browser game (browser window with `explodingduck.io`, HP bar, egg counter, zone pill, joystick,
  EXPLODE / SPACE button, damage numbers, health bars, objective marker). There is no playable
  game behind it.
- **"Use the old files"** was read as: the duck from `assets/duck-character/duck-character.blend`,
  the boss from `Game X for twitter/Wizard skelly/skeleton_wizard_float.glb`, the scary level from
  `Game X for twitter/DND/dnd_hallway_20k.blend`, plus episode 1's music, sound effects and font,
  and the YOU DIED clip from `assets/memes/originals/`. The meadow, slimes, eggs and nest were
  built new by script (`blender/meadow.py`, `hall.py`, `duck.py`, `lib.py`).
- **Script changes.** Three typos were fixed before the voice was generated: "I first boss" →
  "The first boss", "wayy to scary" → "way too scary", "for tutorial level" → "for a tutorial level".
- **Added around the script:** the hook comment is the script's first line spoken by a second
  voice ("Little Dude II - Cartoon Character"), from @parry_god_1997. The end card
  (@skeleton_wizard: "skill issue", then "— BRUH") is not in the script; it is the joke CTA the
  style template asks for.
- **YOU DIED sits on pure black**, as in the reference screenshot, and was brightened by 14% so its
  red matches the reference (render: max 141 / median 118; reference: 147 / 113).
- **Captions cross the duck's lower body** in the two talking-head shots. The reference
  talking-head frames do the same, so the layout was kept.
- **The last line was moved 0.3 s later** (video grew 25.9 → 26.2 s) to get real silence before it.
- Storylines not built: none were offered; the user supplied the script and the style is locked.

## Measured

- `hyperframes check --json` (after the last edit): ok, 0 errors. Lint 0/0, runtime 0, motion 0,
  contrast 0 warnings, audio 0. Layout 14 warnings, craft 2 warnings (kept, see below).
- Container: 786 frames, 26.2 s, 30 fps, bt709 tags on every clip and on the render.
- Loudness: −14.4 LUFS integrated, range 3.0 LU, peak −1.7 dBFS.
- Voice against everything else, in 0.1 s steps: effects sit 1–5 dB under the words except brief
  thuds; 21.8–22.0 s is digital silence; 22.0–24.0 s is the voice alone; the end card hits at
  −11 to −13.6 dBFS and the music fades to −43 dBFS by 26.1 s.
- Freeze detection: only the hook typing (letters too small to register), the black card (0.4 s)
  and YOU DIED (1.2 s) — all intended.
- Shot lengths: 17 pictures, average 1.54 s; longest is the wizard hold at 2.95 s.

## Looked at

- The whole final render as five contact sheets at 6 frames a second: every shot, caption, label,
  HUD state, the black card, the meme, the flash, the silent beat, the end card and BRUH are
  present and in order; no black, torn or repeated frames.
- Full-size frames against `references/screenshots/`: hook card, talking head, black card,
  YOU DIED, caption position and weight.
- Full-size frames of the egg hit, the boss bar under the captions, and the last 4.7 s frame by frame.

## Not checked

- **Nobody has heard it.** All sound was measured, never listened to: the two voices, the word
  timings the captions are cut to, whether each effect suits its moment, and how the music sits.
- Not watched at full speed in a player or on a phone; only stills and contact sheets.
- No platform upload was tested (safe areas under Shorts / Reels / TikTok buttons).

## Against the channel checklist

- Length 25–50 s: yes (26.2 s). Pace is about 2.6 words a second, under the 3 the style aims for.
- Hook comment in the first frame: yes.
- Average shot 1.1–1.6 s: yes (1.54 s). One long hold: yes, but 2.95 s, a touch under the 3–4 s rule.
- Every named thing shown when named: game, nest, eggs, monsters, boss level, tutorial, skeleton — yes.
- Silence before the reversal: yes (0.22 s clean, about 0.35 s to the first word). The style asks
  for 0.3–0.5 s.
- At most one music drop: yes, but it is only 2.15 s on the end card, not the 4–6 s the style describes.
- Duck unchanged: yes, rendered from the locked `.blend` with its own material and light.
- No reference creators' footage, captions or voices: yes.

## Weakest shots, and what I would change with more time

1. **9.07–10.65 egg hit.** The slime shot is a flat pink disc that crosses the frame in two frames;
   it reads on a slow look but is easy to miss at speed. Give it a trail and one more frame.
2. **2.10–4.55 and 21.65–24.05 duck shots.** The duck can only bob, tilt and turn (no rig, solid
   beak), so the two host shots lean on captions and the punch-in for life.
3. **Hook card after it shrinks.** It rests on the duck's helmet and its small text falls under the
   size floor; it is only a reminder at that point, but it is not readable.
4. **End card.** BRUH is on screen 1.74 s and near the right edge.
5. **Game footage** is convincing as a low-poly browser game in motion, but it is a render: the HUD
   never reacts to input, and a viewer who pauses will not find a cursor or frame-rate hitching.

## Warnings kept on purpose

- Layout, 14 × `outside_safe_zone`: the hook card's punch-in and REPLY row, captions' bottom edge
  at 68%, the game HUD's top and bottom items, the boss name, BRUH's right edge. All copy the
  reference layouts, which run to the edges the same way.
- Craft: REPLY text is 19 px on the shrunk card (decoration, not meant to be read); BRUH holds
  1.74 s, under the 2 s read floor (one word).

## Other things to know

- Music is the same "Runaway" instrumental as episode 1. It is copyrighted; a platform may claim it.
- Sound effects: free CC0 sounds (listed in `.media/audio/sfx/CREDITS.md`), HyperFrames' bundled
  library and episode 1's effects. `sfx_004` (CC BY 3.0) was downloaded and is not used.
- The ElevenLabs key was read from its file for the two voices only and is not stored in the project.
- `renders/draft1.mp4` and `draft2.mp4` are earlier drafts and can be deleted.
- A private, empty Nilo world named "Exploding Duck" was created during the abandoned Nilo attempt.
