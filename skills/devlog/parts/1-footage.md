# Part 1 — Footage

## 1. Shot list

List every noun in the script. Each needs its own picture at the moment it is said. For each
line write: start and end time (from the voice), what is on screen, and where it comes from.

Look for footage in this order:

1. `LIBRARY.md`: 3D items and clips from earlier episodes. Then this episode's `Raw Recordings/`.
2. Screen Studio recordings: `~/Screen Studio Projects/*.screenstudio`. The raw clips are
   `recording/channel-1-display-N.m3u8`; ffmpeg reads them directly.
3. Blender, for game shots, the duck and anything that doesn't exist yet (below).
4. yt-dlp, for clips of other games and for memes. Write down the source for credit.

A meme or character named in the script must be the real one (rule 3). Look it up first: find the
version people know now, and check what it means. Get a clip of it for the edit, and if it also
appears in the game, model that same character.

Recording gameplay through the Nilo MCP was tried for episode 02 and dropped. Don't go back to
it unless the user asks. The game is still shown as a web game on nilo.io: the footage comes from
Blender, and the browser around it is drawn in the edit (section 4).

Everything ends up 1080×1920, 30 fps. When cropping editor recordings, zoom in on the part that
matters.

## 2. Blender skills needed

Working code for all of these is in `../../examples/02-exploding-duck/blender/`. Start from it.

| Skill | What to know | Where |
|---|---|---|
| Headless rendering | Run Blender from the terminal with a Python script per scene; resume by skipping frames that exist | `lib.py`: `setup`, `render` |
| EEVEE setup | 1080×1920, 30 fps, 16 samples for game shots, 32 for the duck, PNG frames | `lib.py`: `setup` |
| Low-poly modelling in code | Build trees, slimes and eggs from primitives merged into one mesh | `lib.py`: `MB`, `make_slime`, `make_egg` |
| Modelling with Forma | Write hard shapes as text (boxes, cuts, bevels, arches), build them to a `.glb`, load each part as a mesh. See below | `forma/crypt_kit.forma`; `lib.py`: `forma_kit` |
| Building a level from a kit | Place kit parts along a path, and take props and materials from an existing `.blend` so the theme matches | `crypt.py`: `grab`, `build_world` |
| Materials | Flat colours, emission for glow, distance fog, animated transparency | `lib.py`: `mat`, `emis`, `set_alpha` |
| Lighting | Sun and sky outdoors; coloured point lights and a mood shift indoors. In a dark level, give characters a little glow and a light that follows the duck | `lib.py`: `sun`, `sky`, `point`; `hall.py`: `mood`; `crypt.py`: `lit_slime`, `party` |
| Modelling a character in code | Sculpt a head from a formula, add a shape key for the open mouth, move arms and legs with IK. Compare test stills with pictures of the real one | `../../examples/03-o-algo/blender/boss.py`: `Boss` |
| A level built only in code | Start from an empty file; one `mood` number goes from calm to boss fight | `../../examples/03-o-algo/blender/sewer.py`: `sewer` |
| Animation without a rig | Set position, squash and tilt every frame from the time; ease and overshoot | `lib.py`: `place`, `back_out`, `duck_walk`, `slime_pose` |
| Posing a rigged character by hand | Place a foot with two-bone leg IK when no animation clip fits (the boss's stomp) | `vfx.py`: `leg_ik`, `bone_pose` |
| Camera | Follow camera, push-in, crane, shake that dies away after an impact | `lib.py`: `look`, `shake`; `crypt.py`: `shot_walk`, `shot_path` |
| Motion blur | Real blur from EEVEE. It only works when the shot is posed from the time, not from keyframes | `lib.py`: `render_mb` |
| VFX | Explosion, stomp, fireball, dust, light beams, built from layers (section 5) | `vfx.py`: `FX`; `crypt.py`: `shot_explode`; `hall.py`: `shot_stomp`, `shot_wizard` |
| Reusing `.blend` and `.glb` files | Append the duck, open an existing level, import a character | `lib.py`: `load_duck`; `hall.py`: `load_wizard` |
| 2D liquify | Change the duck's beak on the finished image | `assets/duck-character/liquify.py` |

Find nodes by type, not by name: names change with Blender's language.

**Forma** is a modeller you write as text. It runs from the terminal, with no Blender window:

```sh
npx -y forma-3d@0.4.6 eval --scene --out kit.glb kit.forma
```

- `forma_kit` in `lib.py` runs this when the `.glb` is missing or older than the `.forma`, then
  imports it and gives back each named part as a mesh. Set the part's material name in Forma and
  map it to a Blender material afterwards.
- Use it for stonework and other hard shapes with cuts and bevels. Keep using `lib.py` for soft,
  round things like slimes.
- It needs Node.js, and the internet the first time. The version is pinned on purpose.
- Forma's licence is GPL-3.0-or-later. Run it; don't copy its code into this repo.

**A level that matches a file the user already likes.** For episode 02 the user asked for the map
to be remade in the theme of the dungeon hall. `crypt.py` opens `dungeon-hall.blend`, copies out
its stone materials, columns, banners, torches and glows (`grab`), and builds the new map from the
Forma kit with those on it. Same textures and props, new layout.

**A mystery line-up ("there will be monsters").** Not flat cut-outs dropping in. The user asked for
3D models in a row, all black, with a question mark on each, and a camera that dollies past and
reveals them one by one. Shot `lineup` in episode 03's `algo.py` does this:

- Five monsters, about 0.47 s each. The camera slides fast, then slows at each one.
- As it arrives, a coloured light snaps on behind the monster and its yellow "?" pops. Thud and pop
  on the same frame, a bigger hit on the last one.
- Give each monster its own light colour, and a clear outline: turn it until the shape reads.
- Keep the "?" small enough to see the animal around it. Put the caption below and the label above.

## 3. Rendering a shot

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --disable-autoexec \
  -P crypt.py -- <shot> <scale> <step> <out_dir> [samples] [frames]
```

One script per place: `crypt.py` (the road), `hall.py` (the boss room), `duck.py` (the host on a
transparent background). `meadow.py` is the first, outdoor version of the road.

1. **Look first.** Scale 0.25, or a few frame numbers in `[frames]`. `RD_MB=0` turns motion blur
   off for fast stills. Check the stills before spending time on the full shot.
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

## 4. Making it look like a real web game

The user has asked for this more than once (rule 5). A viewer should see a game running in a
browser on nilo.io, not a Blender render.

**In the shot (Blender)**

- Follow camera behind the character; enemies come toward it.
- Red health bars over enemies, damage numbers, an objective marker.
- Keep text made in Blender in the middle of the frame, away from the edges and the HUD. In
  episode 02 a "-999" was cut off by the edge, and "NEST 40m" sat under a HUD label, until both
  were moved.

**On top (HTML in HyperFrames).** Copy these from
`../../examples/02-exploding-duck/devlog-video/`:

- **HUD:** HP bar, counters, level name, joystick, and an action button with its key ("SPACE").
  `compositions/hud.html`.
- **Browser window, first gameplay shot:** the game sits in a small tilted browser window, then
  zooms to full screen. The window has a tab with the Nilo logo and the game's name, and an
  address bar. `index.html`, `#b-chrome`.
- **Browser bar, every gameplay shot after that:** a thin bar across the top with the address
  and the Nilo logo. The HUD moves down to make room. `compositions/hud.html`, `#web-bar`. Turn
  it off under full-screen memes and cards.
- **Label:** say it once in words. Episode 02: "A web game on nilo.io...".

**Getting Nilo right**

- Address: `play.nilo.io/play/<game-name>`. That is how real play links are written. Ask the user
  for the real link. Until the game is published the name is a placeholder: tell the user.
- Logo: copy `nilo-logo-black.svg` from the user's Nilo brand folder. Don't redraw it.
- Show only the browser around the game. Don't invent Nilo's own pages, menus or buttons.
- The bar sits in the top 7% of the frame, where apps put their own buttons, and the check will
  warn about it. That is fine for a browser bar. The label carries the message inside the safe area.

## 5. VFX that hit

Build each impact in steps: warning (shadow or glow growing) → one or two frames of flash →
shockwave → debris and dust → something left behind (crack, splat, smoke). Shake the camera only
on the hit. A projectile needs a trail: the slime shot in episode 02 crossed the frame in two
frames and was easy to miss.

The user asked for "actual really good VFX" in episode 02. `vfx.py` has the layers ready, and the
stomp (`hall.py`: `shot_stomp`) uses all of them:

| Step | Layer in `vfx.py` | In the stomp |
|---|---|---|
| Warning | — | A first heavy step behind the duck, a shadow under the raised foot, a red "!" |
| Flash | `FX.flash`, `FX.glow` (star) | A light and a star burst for two or three frames |
| Shockwave | `FX.ring` | Two rings on the floor and one facing the camera |
| Dust | `FX.puffs` | Soft lit smoke rolling out low, a little rising |
| Sparks | `FX.sparks` | Fast streaks that fall and bounce |
| Debris | `FX.debris` | Stone chips with shadows, plus feathers and yolk |
| Number | `lib.py`: `text`, `bill` | "-999" pops and fades |
| Left behind | `make_cracks` | Cracks in the floor that glow, then cool; a flat duck |

What made the difference:

- Smoke is soft, lit and see-through, never a flat disc.
- Glows add light on top of the picture, and the scene has bloom.
- Real motion blur (`render_mb`). Every layer is worked out from the time, so it blurs correctly.
- The shake is hard for three frames and gone by 0.25 s, so the result can be read.
- The colour of the flash matches the scene's light.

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
