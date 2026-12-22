# Part 1 — Footage

## 1. Shot list

List every noun in the script. Each needs its own picture at the moment it is said. For each
line write: start and end time (from the voice), what is on screen, and where it comes from.

Look for footage in this order:

1. `LIBRARY.md`: 3D items and clips from earlier episodes. Then this episode's `Raw Recordings/`.
2. Screen Studio recordings: `~/Screen Studio Projects/*.screenstudio`. The raw clips are
   `recording/channel-1-display-N.m3u8`; ffmpeg reads them directly.
3. Blender, for game shots, the duck and anything that doesn't exist yet (below).
4. yt-dlp, for clips of other games. Write down the source for credit.

Recording gameplay through the Nilo MCP was tried for episode 02 and dropped. Don't go back to
it unless the user asks.

Everything ends up 1080×1920, 30 fps. When cropping editor recordings, zoom in on the part that
matters.

## 2. Blender skills needed

Working code for all of these is in `../../examples/02-exploding-duck/blender/`. Start from it.

| Skill | What to know | Where |
|---|---|---|
| Headless rendering | Run Blender from the terminal with a Python script per scene; resume by skipping frames that exist | `lib.py`: `setup`, `render` |
| EEVEE setup | 1080×1920, 30 fps, 16 samples for game shots, 32 for the duck, PNG frames | `lib.py`: `setup` |
| Low-poly modelling in code | Build trees, slimes and eggs from primitives merged into one mesh | `lib.py`: `MB`, `make_slime`, `make_egg` |
| Materials | Flat colours, emission for glow, distance fog, animated transparency | `lib.py`: `mat`, `emis`, `set_alpha` |
| Lighting | Sun and sky outdoors; coloured point lights and a mood shift indoors | `lib.py`: `sun`, `sky`, `point`; `hall.py`: `mood` |
| Animation without a rig | Set position, squash and tilt every frame from the time; ease and overshoot | `lib.py`: `place`, `back_out`, `duck_walk`, `slime_pose` |
| Camera | Follow camera, push-in, crane, shake that dies away after an impact | `lib.py`: `look`, `shake`; `meadow.py`: `shot_walk`, `shot_path` |
| VFX | Explosion, fireball, dust, light beams | `meadow.py`: `shot_explode`; `hall.py`: `shot_wizard` |
| Reusing `.blend` and `.glb` files | Append the duck, open an existing level, import a character | `lib.py`: `load_duck`; `hall.py`: `load_wizard` |
| 2D liquify | Change the duck's beak on the finished image | `assets/duck-character/liquify.py` |

Find nodes by type, not by name: names change with Blender's language.

## 3. Rendering a shot

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --disable-autoexec \
  -P meadow.py -- <shot> <scale> <step> <out_dir> [samples] [frames]
```

1. **Look first.** Scale 0.25, or a few frame numbers in `[frames]` (`hall.py` and `duck.py`
   only). Check the stills before spending time on the full shot.
2. **Render in full:** scale 1.0, step 1. Episode 02 ran three shots at once.
3. **After a change,** set `RD_FORCE=1` or use a new folder. Existing frames are skipped.
4. **Turn the frames into a clip.** Keep the bt709 tags or colours shift in the edit:

```sh
ffmpeg -framerate 30 -i <out_dir>/%04d.png \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -crf 14 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -color_range tv -movflags +faststart -an assets/footage/<shot>.mp4
```

Render a little longer than the line, so the edit has room. Keep captions, HUD and jokes out of
the render: a clean clip can be used again.

## 4. Making it look like a real game

- Follow camera behind the character; enemies come toward it.
- Red health bars over enemies, damage numbers, an objective marker.
- The HUD (HP bar, counters, buttons) is HTML on top in HyperFrames, not Blender. See
  `../../examples/02-exploding-duck/devlog-video/compositions/hud.html`.
- A browser window frame sells "web game" in the first gameplay shot.

## 5. VFX that hit

Build each impact in steps: warning (shadow or glow growing) → one or two frames of flash →
shockwave → debris and dust → something left behind (crack, splat, smoke). Shake the camera only
on the hit. A projectile needs a trail: the slime shot in episode 02 crossed the frame in two
frames and was easy to miss.

## 6. The duck (host)

The look is **locked**. Do not restyle it: front-facing, bright yellow body, orange beak, black
armour with white trim, red plume, dotted (halftone) shadows, on blue `#2E9BFF`.
Reference: `assets/duck-character/renders/duck_dotted_neutral.png`.

- Every reaction line ("Chat, I'm cooked") goes on the duck: centred, middle third of the frame,
  captions below it.
- **Stills:** `assets/duck-character/renders/duck_dotted_neutral_transparent.png` and
  `assets/duck-character/renders/expressions-2d/duck_<smile|big-smile|frown|shock|smug|tiny>.png`.
- **Animated:** `duck.py` in episode 02 renders it on a transparent background from
  `duck-character.blend` (material `Duck_Halftone`, camera and light already set). Put it on the
  blue afterwards.
- **Limits:** no rig and a solid beak. It can only bob, tilt, turn and squash, on the words.
- **Expressions** are a 2D liquify on the rendered image, never 3D:

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b \
  -P assets/duck-character/liquify.py -- <in.png> <out_dir> smile:0.5 shock
```

Presets are brush lists at the top of `liquify.py`. tiny, shock and frown read well; smile,
big-smile and smug still come out wavy and need retuning.
