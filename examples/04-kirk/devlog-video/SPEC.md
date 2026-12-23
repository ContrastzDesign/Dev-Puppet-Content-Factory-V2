# SPEC: Roman Duck ep. 04 "Kirk"

GOAL: the viewer laughs at the hidden painting and wishlists the game.
OUTPUT: HyperFrames, 1080 x 1920, 30 fps, 27.7 s. The voice is the clock.
LOOK: the same system as episode 02 (`../../02-exploding-duck/devlog-video/SPEC.md`).

| Time (s) | Picture | Sound |
|---|---|---|
| 0-2.25 | Comment card from @kirkify_everything types itself; Kirk's face rises behind it at 0.77 | Second voice reads it |
| 2.25-3.77 | Duck stares, the comment shrunk into the corner | Music stops |
| 3.77-5.52 | Thirteen more Kirk comments bury the duck. A Minecraft TNT block drops on the pile at 4.36, blinks, and goes off on "FAR" at 5.03; "TOO FAR!" in red | A pop on each, a thud, the TNT fuse and boom |
| 5.52-8.28 | The TNT smoke covers the cut and clears by 6.15. `front` in a browser window, then `explode`, blast at 7.32 | Explosion |
| 8.28-11.34 | `enter` with "LEVEL UP!" at 8.70, `path`, `nest` | |
| 11.34-12.94 | Three bosses, one each: `horde`, `wizard`, `stomp` (slam at 12.70) | A hit on each |
| 12.94-14.12 | `eggs`, breaks at 13.54 | Egg crack |
| 14.12-15.70 | The run rewinds with a REWIND tag; black card "ATTEMPT #47" at 15.22 | Tape rewind (a real one), thud, music stops |
| 15.70-18.00 | Duck, then kirk.png is dragged into the game and three error dialogs stack up | Three Windows XP error sounds |
| 18.00-19.94 | The comment lands on a heap of comments; APPROVED stamp at 19.38 | Riser, stamp |
| 19.94-21.70 | A portal in the crypt, a mystery picture with a "?"; the duck goes through | Magic charge, whoosh, the music drop |
| 21.70-24.10 | A modern gallery. Quest "FIND KIRK 0/1". A magnifier checks an egg sculpture, a black canvas and a pink canvas ("NOT KIRK" on each), then jumps to the plant at 23.86 | A wrong-answer buzzer on each, pop |
| 24.10-25.43 | The one long hold: the painting behind the plant, "SECRET FOUND!", quest 1/1 | Angel choir and a sparkle, no music |
| 25.43-27.70 | Nilo card: Wishlist clicked at 26.08, the painting lands on it at 26.78 | Click, chime, boom |

Version 2 (the user's changes, 2026-12-23):

- PAINTING: the real Kirkified Iron Man (Endgame suit) meme, one keyed frame of a YouTube
  green-screen clip. Version 1 had the face on an original suit; that image is kept as
  `painting-original-suit.png`.
- SOUNDS: no retro or chiptune effects. Every effect is a real sound: Windows XP error, tape
  rewind, rubber stamp, wrong-answer buzzer, angel choir, the Minecraft TNT fuse and boom.
- MUSIC: "Runaway" (instrumental), the channel's usual bed, in five cuts: 0-2.24, 3.77-13.54,
  15.70-17.41, 19.94-23.50 (the drop lands on the portal cut), 25.43-26.78. Voice 0.99, music
  0.33-0.37 (the final mix, `renders/kirk-ep04-v4.mp4`: -14.9 LUFS, peak -1.5 dBFS). This
  swap is Claude's reading of "no retro sounds", not something the user asked for by name.
  Copyrighted; the chip tunes of version 1 are still in `assets/music/`.
- TNT: `tnt-block.webm` 600 x 600 at (240, 660), `tnt-blast.webm` full frame, both above the
  comment pile and under the captions. Green keyed out with ffmpeg `chromakey` + `despill`.

Sources and licences: `.media/audio/sfx/CREDITS.md`.
