# Library — reuse this first

3D items and footage made for one video are used again in the next. Check here before building,
rendering or downloading anything, and add new pieces when an episode is finished.

## 3D items

In `assets/3d/`. Picture of each, in this order: `assets/3d/preview.png`.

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
| Armoured duck | `assets/duck-character/duck-character.blend` | The host. Locked look |

**Load an item** (each small `.blend` holds one collection named after the file):

```python
with bpy.data.libraries.load(path) as (src, dst):
    dst.collections = src.collections
for c in dst.collections:
    bpy.context.scene.collection.children.link(c)
```

Open the dungeon hall as the main file instead (`bpy.ops.wm.open_mainfile`), because its lights
and world matter. For the wizard, copy `load_wizard` from `hall.py`.

**Code to reuse**, in `../../examples/02-exploding-duck/blender/`: hop, flap and waddle movement
(`slime_pose`, `bat_pose`, `egg_pose`, `duck_walk`), health bars (`make_bar`, `bar`), damage
numbers (`text`, `bill`), camera and shake, the explosion (`shot_explode`) and the spell
(`shot_wizard`). Copy the `blender/` folder into the new episode and change the shots there.

## Footage

Finished clips, vertical, no captions. Copy the clip into the new project; don't link across
episodes.

**Episode 02** — `../../examples/02-exploding-duck/devlog-video/assets/footage/`

| Clip | Length | Shows | Good for |
|---|---|---|---|
| `walk` | 1.4 s | Duck and three eggs on the meadow path, from behind | Any "this is my game" line |
| `path` | 1.2 s | High view of the path, NEST 40m marker | The goal, a journey |
| `nest` | 1.2 s | Glowing nest with ghost eggs | Reward, objective |
| `eggs` | 1.7 s | An egg is lost, "-1 EGG" | Losing something |
| `horde` | 1.2 s | King slime, slimes and bats chase the duck | Danger, too many enemies |
| `explode` | 1.2 s | Explosion with -99 damage numbers | Any big hit |
| `enter` | 1.2 s | Duck walks into the dungeon hall | New level, boss room |
| `front` | 1.6 s | Duck and eggs walk toward the camera in the hall | Confidence, arrival |
| `scary` | 1.1 s | Hall turns red | Mood shift |
| `tutorial` | 1.0 s | Duck on the floor seal in the hall | Before a boss |
| `wizard` | 3.1 s | Skeleton wizard casts over the duck | Boss fight |
| `duck-a`, `duck-j` | 2.6 s, 4.6 s | Duck talking on the blue background | Reaction lines. Movement is timed to the old words, so check it fits |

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

## When to reuse and when to make new

- **Reuse as it is:** background and "this is the game" shots, reactions, process shots.
- **Reuse the 3D item, render a new shot:** the line needs a different action or angle. This is
  the usual case.
- **Make new:** the thing named in the line isn't here.
- Don't make a reused clip the hook or the main joke, and don't use the same clip twice in one
  video. Crop, flip or change its speed if it was in the last episode. Never flip text.
- Ask before reusing a clip with another game's name or goal on screen (`path` says NEST).

## After each episode

1. Save every new 3D item as its own file in `assets/3d/`, with textures packed
   (`bpy.ops.file.pack_all()`), named for what it is.
2. Add a row above for each item, and for each clip that would work without its captions.
3. Keep files under 100 MB: GitHub refuses larger ones.
