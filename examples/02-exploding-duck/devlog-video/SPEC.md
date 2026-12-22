# SPEC — Roman Duck ep. 02 "Exploding Duck"

GOAL:    The viewer laughs at "is this too hard for a tutorial level?" and comments an answer.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps
TIME:    26.2 s x 30 = 786 frames. The voice is the clock (no beat grid). Bed: `runaway.mp3`.

LOOK:    Copied from `references/style-analysis.md` (Vedinad, "system A") and checked against
         `references/screenshots/`.
         - Explaining place: flat blue #2E9BFF, grid lines #49AAFF, 3 px, every 120 px.
         - Captions: Roboto 900, ALL CAPS, white, 118 px (shrunk per line to fit 880 px wide,
           smallest 99 px), 9 px black stroke behind the fill + soft shadow, box top 1206 px,
           centre line about 68% down. Red #E8253F = danger word, yellow #FFD21F = game name.
           1-3 words, one line, pop 0.3 -> 1 in 0.085 s, hard-replaced by the next.
           Punchline word alone at 210 px (SCARY).
         - Context label: white box, radius 16 px, Roboto 700 black 62 px, sentence case,
           top 296 px. Five states: "They called me out..." 0-4.55, "It runs in a browser..."
           4.55-10.65, "So many monsters..." 11.92-12.97, "My first boss level..." 12.97-17.5,
           "I made it worse..." 21.65-24.05. No label on the black card, the meme, the hold or
           the end card.
         - Comment card: white, 9 px black border, hard black offset shadow down-right, tilt 3-8 deg,
           avatar circle, username Roboto 400 60 px, text Roboto 700 78 px, grey action row 34 px.
         - Black card: #000, same caption face at 118 px, last word red at 172 px.
         - Game footage: Blender EEVEE renders made to read as a browser game: flat-shaded low-poly
           meadow, follow camera, red health bars over enemies, damage numbers, objective marker;
           HTML HUD on top in Lilita One with dark outlines (HP bar, egg counter, zone pill,
           joystick, EXPLODE / SPACE button), pushed 56 px down so it clears the context label.
           Boss hall = the user's "DND hallway"; boss = the user's "Wizard skelly".
         - Host: the armoured duck, locked look, rendered from `duck-character.blend`, on the same
           blue grid, middle third of the frame.

OBJECTS: comment card (reads as a YouTube comment: avatar, @name, REPLY row) - duck (yellow rubber
         duck, black armour, red plume) - eggs (white, speckled, hop behind the duck) - nest (twig
         ring + light beam) - slimes (blob, eyes, red bar above) - broken egg (two shell halves and
         a yolk) - boss hall (stone vault, red carpet, glowing pentagram gate) - skeleton wizard
         (hooded skeleton, floating, purple orbs) - browser window (tab, address pill, 3 dots).

MOTION:  Captions/labels/cards enter on back.out(1.6-2) in 2.5-4 frames; exits are hard cuts.
         Camera punch-ins power3.out, 6-8 frames. Card slam: power4.in drop, 5 frames, then 3-frame
         squash. No cross-dissolves. Once: white flash (21.60 s, gone by 21.667). No whip, glitch
         or tilt. Shake only on impacts (explosion, egg break, fireball, card slam), decaying.

SHOTS (seconds; every cut is hard unless noted):
  0.00- 2.10  HOOK   comment card on blue, @parry_god_1997; "You're just copying" then
                     "dark souls!" types on; punch-in on line 2 at about 1.0; card shrinks to the
                     top-left at 1.92. Sound: whoosh, key clicks, comment voice.
  2.10- 4.55  A      duck pops up under the card, turns to face us. WELL... / THEY MIGHT BE /
                     KINDA RIGHT. Squeak. Music enters here.
  4.55- 5.85  B      follow-cam gameplay inside a browser window (explodingduck.io) that punches to
                     full screen by 4.95. I'M BUILDING / A GAME CALLED. HUD on.
  5.85- 6.95  C      duck surrounded, explodes at 6.18, -99 on every slime. EXPLODING DUCK (yellow).
  6.95- 8.00  D1     crane up the path toward the NEST 40m marker. YOUR GOAL IS / TO MAKE IT.
  8.00- 9.07  D2     the nest, three empty egg slots, light beam. BACK TO / YOUR NEST (yellow).
  9.07-10.65  E      eggs hop behind the duck; a slime shot breaks one at 9.70. WITHOUT /
                     HARMING (red) / YOUR EGGS. "-1 EGG", counter 3 -> 2. Crack + splat + thud.
 10.65-11.92  F      black card. BUT THERE'S / GONNA BE / MONSTERS (red, 172 px). Thud, ticks, thud.
 11.92-12.97  G      horde chases the duck toward camera. YOU'RE GOING / TO ENCOUNTER. Growl.
 12.97-14.05  H1     duck walks into the boss hall. THE FIRST / BOSS LEVEL. Label and zone pill change.
 14.05-15.55  H2     front view, hall darkens, duck trembles. I WORKED ON / ENDED UP / LOOKING.
 15.55-16.50  H3     push-in on the pentagram gate, deep red. WAY TOO / SCARY (red, 210 px). Horror hit.
 16.50-17.40  H4     high wide view, duck jumps; cheerful pop-up "TUTORIAL - Press SPACE to jump!".
                     FOR THE / TUTORIAL. Chime + boing.
 17.40-18.70  MEME   Dark Souls YOU DIED, dark red on pure black as in the reference frame.
                     Its own sting. No caption, no label, no HUD. Music out from here.
 18.70-21.65  I      THE HOLD (2.95 s). Over-the-shoulder: skeleton wizard gathers orbs into a ball
                     and throws it at camera. I ADDED / A SKELETON / WITH POWERS (red). Boss bar
                     "Skeleton Wizard". Low bed 18.70-21.25; white flash at 21.60.
 21.65-24.05  J      duck on blue, shaken. Fireball tail cut at 21.78, then 0.22 s of digital
                     silence; voice in at 22.00 with nothing under it.
                     IS THIS / TOO HARD (red, punch-in) / FOR A / TUTORIAL LEVEL?
 24.05-26.20  END    comment card slams in above the duck: @skeleton_wizard (verified) "skill issue",
                     666 replies, 9.9K likes. Vine boom + music downbeat. "— BRUH" pops at 24.45.

SOUND:   Voice "Kevin" (ElevenLabs) for the narration, a second cartoon voice for the comment.
         Whoosh/pop on entering graphics, key clicks on typing, thud on the black-card cut and red
         words, one tick per card word, the game's own sting on YOU DIED, bed at 0.34 under the
         first half, silence before the last line, music back only on the end card.
         Target -14 to -17 LUFS; measured -14.4 LUFS, peak -1.7 dBFS.

BANNED:  face cam, intro, full-sentence subtitles, cross-dissolves, explaining a meme, restyling the
         duck, reference creators' footage, dark void + glow as a ground, fade-and-slide-up entrances,
         floating/breathing loops on titles, corner brackets, emoji standing in for icons.

QA:      t=0 hook card readable at phone width - a caption never covers the duck's face (it may
         cross the lower body, as in the reference talking-head frames) - every caption inside
         its word's window - label never collides with HUD - YOU DIED legible - wizard >= 30% of
         frame height - flash is one or two frames of white, not a fade - real silence before the
         last line - mix -14 to -17 LUFS.
