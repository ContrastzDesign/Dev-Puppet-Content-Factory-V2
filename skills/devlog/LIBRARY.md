# Library — reuse this first

3D items, footage, overlays and memes made for one video are used again in the next. Check here
before building, rendering or downloading anything, and add new pieces when an episode is finished.

## 3D items

In `assets/3d/`. Picture of each, in this order: `assets/3d/preview.png`. Crypt Road has its
own picture, `assets/3d/crypt-road.png`.

| Item | File | Notes |
|---|---|---|
| Slime | `slime.blend` | Purple. Recolour the material ending in `_b`. About 1 unit wide |
| Spiky slime | `slime-spike.blend` | Red-pink |
| King slime (boss) | `slime-king.blend` | Purple, gold crown. Scale it up |
| Eye bat | `eye-bat.blend` | Wings are separate objects, so they can flap |
| Egg | `egg.blend` | Spotted, 0.4 units tall |
| Nest | `nest.blend` | Twigs and straw on a dirt patch |
| Beacon | `beacon.blend` | Yellow light beam and the diamond objective marker |
| Meadow level | `meadow.blend` | Path, trees, rocks, flowers, clouds, nest, sun and sky. Haze is included |
| Skeleton wizard | `skeleton-wizard.glb` | Rigged. Animations: Float, CardPop, turn right, angry emote |
| Dungeon hall | `dungeon-hall.blend` | Full level with torches, braziers, candles and a floor seal. Textures are inside the file |
| Crypt Road level | `crypt-road.blend` | The current Exploding Duck level: a curved red-carpet road over a pit, in the dungeon hall's style, with lanterns, crystals, banners, a gate and the nest seal. 47 MB, textures inside. Built by `crypt.py` from the dungeon hall's pieces and the crypt kit |
| Crypt kit (Forma) | `../../examples/02-exploding-duck/blender/forma/crypt_kit.forma` | Parts written as code: deck, piers, walls, glass, ribs, gate, dais, crystals, lantern, chain. Change the file, rebuild the `.glb`, load it with `forma_kit` (`parts/1-footage.md`, section 2) |
| Armoured duck | `assets/duck-character/duck-character.blend` | The host. Locked look |

**Load an item** (each small `.blend` holds one collection named after the file):

```python
with bpy.data.libraries.load(path) as (src, dst):
    dst.collections = src.collections
for c in dst.collections:
    bpy.context.scene.collection.children.link(c)
```

Open the dungeon hall or Crypt Road as the main file instead (`bpy.ops.wm.open_mainfile`),
because their lights and world matter. For the wizard, copy `load_wizard` from `hall.py`.

`crypt-road.blend` is the finished level standing still: good for a new camera angle or a new
action on the same road. The episode's own shots don't open it. They rebuild the road each time
with `build_world` in `crypt.py`, and place characters and cameras with `P(y)`, the centre line
of the road. Use that when something has to move along the road.

**Code to reuse**, in `../../examples/02-exploding-duck/blender/`: hop, flap and waddle movement
(`slime_pose`, `bat_pose`, `egg_pose`, `duck_walk`), health bars (`make_bar`, `bar`), damage
numbers (`text`, `bill`), camera and shake, the explosion (`shot_explode`) and the spell
(`shot_wizard`). Copy the `blender/` folder into the new episode and change the shots there.

Added in the second pass of episode 02:

| For | Use | In |
|---|---|---|
| Layered effects: dust, sparks, shockwave ring, glow, flash, debris | `FX` and its `puffs`, `sparks`, `ring`, `glow`, `flash`, `debris` | `vfx.py` |
| Cracks left in the floor after a hit | `make_cracks` | `vfx.py` |
| Posing a rigged leg or arm by hand, one bone at a time | `bone_pose`, `leg_ik` | `vfx.py` |
| A boss stomping the player, start to finish | `shot_stomp` | `hall.py` |
| Building a level along a curved path from a kit | `build_world`, `grab`, `inst`, `P` | `crypt.py` |
| The floating objective marker | `marker_pose` | `crypt.py` |
| A slime that glows in a dark level | `lit_slime` | `crypt.py` |
| Bloom on bright things | `bloom` | `crypt.py` |
| Loading a Forma kit as named parts | `forma_kit` | `lib.py` |
| Motion blur on fast shots | `render_mb` | `lib.py` |

## Footage

Finished clips, vertical, no captions. Copy the clip into the new project; don't link across
episodes.

**Episode 02** — `../../examples/02-exploding-duck/devlog-video/assets/footage/`

| Clip | Length | Shows | Good for |
|---|---|---|---|
| `walk` | 1.4 s | Duck and three eggs on the red carpet of Crypt Road, from behind. Slimes ahead, NEST marker far off | Any "this is my game" line |
| `explode` | 1.2 s | Explosion on the road: flash, smoke, embers, cracks, "-99" numbers | Any big hit |
| `path` | 1.2 s | High view down the road to the nest, "NEST 40m" marker | The goal, a journey |
| `nest` | 1.2 s | Nest on a glowing seal with ghost eggs, sparkles and the diamond marker | Reward, objective |
| `eggs` | 1.7 s | An egg breaks on the carpet, "-1 EGG", a "!" over the duck | Losing something |
| `horde` | 1.2 s | King slime, slimes and eye bats chase the duck and eggs toward the camera | Danger, too many enemies |
| `enter` | 1.2 s | Duck and eggs walk into the dungeon hall, from behind | New level, boss room |
| `front` | 1.6 s | Duck and eggs in the hall, camera low in front | Confidence, arrival |
| `scary` | 1.1 s | The hall turns red, the gate seal glows | Mood shift |
| `stomp` | 1.5 s | The giant skeleton steps in behind the duck in the hall (legs only in frame) and stomps it flat: dust, shockwave, "-999" | A boss that is too strong, instant death |
| `wizard` | 3.1 s | Skeleton wizard casts over the duck, seen from behind the duck | Boss fight |
| `duck-a`, `duck-j` | 2.6 s, 4.6 s | Duck talking on the blue background | Reaction lines. Movement is timed to the old words, so check it fits |

Text baked into the picture: `walk` and `path` (NEST), `explode` (-99), `eggs` (-1 EGG, "!"),
`stomp` (-999, "!"). `tutorial` is in the folder but no longer used. `old-meadow/` holds the
first versions of six clips, on the green meadow level.

**Episode 01** — `../../examples/01-card-game/devlog-video/assets/footage/`

| Clip | Length | Shows | Good for |
|---|---|---|---|
| `prompt` | 6 s | Typing a prompt in the Nilo editor | "I asked for…" |
| `concept` | 20 s | Concept image of the wizard | Design step |
| `make3d` | 12 s | Image being turned into a 3D model | Making a character |
| `model-rig` | 36 s | The wizard being rigged | Setup step |
| `animate`, `animate-close` | 43 s, 15 s | The wizard being animated, wide and close | Animation step |
| `castle-build` | 12 s | Card in the castle room | Building a level |
| `vfx-build` | 13 s | Green magic circle around the card | Adding VFX |
| `early-card` | 13 s | First version of the 3D card | "Before" shot |
| `gameplay` | 24 s | The finished card and its shop panel | "After" shot, gameplay |

Meme sounds and effects are listed in `parts/2-audio.md`.

## Overlays and memes ready to copy

Built in HTML or cut for episode 02. Copy the markup, its CSS and its timeline lines together.

| Piece | Where | Notes |
|---|---|---|
| Game HUD | `compositions/hud.html` in episode 02 | HP bar, counters, level name, joystick, action button |
| Browser window | `index.html`, `#b-chrome` | Tab with the Nilo logo and the game's name, address bar. First game shot only |
| Browser bar | `compositions/hud.html`, `#web-bar` | Thin address bar on every later game shot |
| Victory Royale banner, transparent | `assets/memes/originals/fortnite-victory-royale_keyed-alpha.webm` | 900×390, 1.1 s. Sits on top of the game. Fanfare is in the green-screen clip |
| Metal Gear "!", transparent | `assets/memes/originals/metal-gear-alert_keyed.png`, `_sound.mp3` | 320×700 with an outline. Put it over the character who has been spotted |
| Roblox "oof" | `assets/memes/originals/roblox-oof_sound.mp3` | 0.42 s. Sound only |
| YOU DIED | `assets/memes/originals/dark-souls-you-died_*` | Full screen, with its own sting |

How to place them: `parts/3-edit.md`, sections 5 and 6. Sources and licences:
`assets/memes/README.md`.

## When to reuse and when to make new

- **Reuse as it is:** background and "this is the game" shots, reactions, process shots.
- **Reuse the 3D item, render a new shot:** the line needs a different action or angle. This is
  the usual case.
- **Make new:** the thing named in the line isn't here.
- Don't make a reused clip the hook or the main joke, and don't use the same clip twice in one
  video. Crop, flip or change its speed if it was in the last episode. Never flip text.
- Ask before reusing a clip with another game's name or goal on screen. The clips with baked
  text are listed under the episode 02 table.
- Change the address and the tab name in the browser window and bar for each game.

## After each episode

1. Save every new 3D item as its own file in `assets/3d/`, with textures packed
   (`bpy.ops.file.pack_all()`), named for what it is.
2. Add a row above for each item, and for each clip that would work without its captions.
   If a clip was re-rendered, rewrite its row: the table must describe the file that is there now.
3. Copy each new meme template into `assets/memes/originals/` and add a row to
   `assets/memes/README.md` with its source and licence.
4. Add new overlays and reusable code to the tables above.
5. Keep files under 100 MB: GitHub refuses larger ones.
6. The repo is public. A `.blend`, and a PNG rendered by Blender, carry the home-folder path of
   the Mac they were made on. Check before committing, and clean any file that prints a line:
   `zstd -dc file.blend | strings | grep /Users/` and `strings file.png | grep /Users/`.
