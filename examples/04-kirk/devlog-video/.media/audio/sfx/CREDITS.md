# Credits, episode 04

Everything below marked "no reuse licence" was downloaded from YouTube with yt-dlp, carries the
standard YouTube licence, and is kept out of the public repo by `.gitignore`.

## Memes (pictures)

- `assets/memes/painting.png`, `painting-blur.png`, `kirk-ironman.png` and
  `../blender/tex/painting.png`: the Kirkified Iron Man (Endgame suit) meme. One frame, at 8.0 s,
  of "Charlie Kirk Iron Man Meme (Green Screen)", posted by funny memes daily.
  https://www.youtube.com/watch?v=Hi0RFSUKPuc. No reuse licence. The green is keyed out and the
  cut-out sits on a dark backdrop made for this episode. The source clip crops the hair at the top
  in every frame, so the painting is a tight head-and-collar portrait.
- `assets/memes/kirk-head-smile.png`, `kirk-head-neutral.png`, `kirk-sticker.png`: Charlie Kirk's
  face, cut out of two frames of "Charlie Kirk Green screen", posted by Notyy.
  https://www.youtube.com/watch?v=pKrlaIhTyZ8. No reuse licence.
- `assets/memes/tnt-block.webm`, `tnt-blast.webm`: "Minecraft TNT explosion 💥 green screen",
  posted by Gamer Click. https://www.youtube.com/watch?v=NDNlapT1PFs. No reuse licence. Parts
  used: 2.4-3.2 s (the block; its frames are re-ordered so the red block shows longer before it
  blinks) and 3.2-4.7 s (the blast). Green keyed out.
- `assets/memes/painting-original-suit.png` and `../blender/tex/painting-original-suit.png`: the
  first version of the painting, the same face on an armoured suit drawn in code
  (`../blender/kirk.py`). Not in the video any more. Kept so the painting can be switched back.

Who owns what:

- Charlie Kirk is a real person and a public figure, killed in September 2025. The face is used
  the way the "Kirkification" meme uses it. The video makes no joke about his death and uses no
  audio of him.
- Iron Man and the suit are Marvel's (Disney). The frame comes from a meme edit of
  "Avengers: Endgame".
- The TNT block, its blast and its sound are from Minecraft (Mojang, Microsoft).

All three are a brand risk for a Nilo promo. To change the painting, replace `painting.png` in
both folders and render the three Blender shots again; to drop the TNT, delete the two `tnt-*`
clips and the `sfx-tnt` sound from `index.html`.

## Music

- `assets/music/runaway.mp3`: Kanye West, "Runaway" (instrumental), the channel's usual bed,
  copied from episode 03. **Copyrighted: a platform may mute or block the video.** The safe way
  is to post without it and add the song from the app's own music picker.
- `assets/music/chip-a.wav`, `chip-b.wav`: the first version's music, made in code
  (`../audio/synth.py`). Original, free to use. Not in the video any more.

## Sounds

| File | From | Posted by | Link | Licence | Part used |
|---|---|---|---|---|---|
| `tnt-explosion.wav` | "Minecraft TNT explosion 💥 green screen" | Gamer Click | https://www.youtube.com/watch?v=NDNlapT1PFs | none stated | 2.4-5.0 s (fuse, then the boom 0.75 s in) |
| `xp-error.wav` | "Windows XP Error Sound" | Legend | https://www.youtube.com/watch?v=kBNOZdXwzdg | none stated (the sound is Microsoft's) | all, 0.9 s |
| `tape-rewind.wav` | "Sound Effects - Tape Rewind Cinematic Transition [FREE]" | Sound of Music 🎵 | https://www.youtube.com/watch?v=A73SVYJ4mfs | none stated ("FREE" in the title only) | 0.55-1.75 s |
| `angel-choir.wav` | "Angelic choir sound effect" | LewisSoundeffects4uall | https://www.youtube.com/watch?v=Mn0y2K9ByYg | none stated | first 2.6 s |
| `wrong-buzzer.wav` | "EXTREMELY LOUD INCORRECT BUZZER" | EverGrown | https://www.youtube.com/watch?v=3GDr-eyhsSM | none stated | all, 0.9 s |
| `stamp.wav` | "Stamp Sound Effect" | All Sound Effects | https://www.youtube.com/watch?v=VCz_pxMAv5s | Creative Commons Attribution (reuse allowed, credit required) | 0.27-0.97 s |

- The `hf-*.mp3` files come with HyperFrames.
- The other files in `assets/sfx/` are copied from episodes 02 and 03; their `CREDITS.md` files
  cover them.
- `assets/sfx/syn-*.wav`: the first version's effects, made in code (`../audio/synth.py`).
  Original. Not in the video any more: the user asked for no retro sounds.

## Font

- `assets/fonts/LilitaOne-Regular.ttf`: Lilita One by Juan Montoreano, SIL Open Font License 1.1.

## 3D

The modern gallery, the portal, the plant, the egg sculpture and the two abstract canvases are built
in code (`../blender/kirk.py`). The crypt shots, the bosses and the duck are the channel's own, from
episodes 02 and 03; their `CREDITS.md` files cover the models.

## Brand

- `assets/img/nilo-logo-black.svg`: the user's own brand file, unchanged. The address `play.nilo.io/play/exploding-ducks` follows the real link format; the slug is a placeholder.
