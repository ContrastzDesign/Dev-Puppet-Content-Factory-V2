# SPEC — Roman Duck ep. 02 "Exploding Duck"

GOAL:    The viewer laughs at "is this too hard for a tutorial level?" and comments an answer.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps
TIME:    25.6 s x 30 = 768 frames. The voice is the clock (no beat grid). Bed: `runaway.mp3`.

LOOK:    Copied from `references/style-analysis.md` (Vedinad, "system A") and checked against
         `references/screenshots/`.
         - Explaining place: flat blue #2E9BFF, grid lines #49AAFF, 3 px, every 120 px.
         - Captions: Roboto 900, ALL CAPS, white, 118 px (shrunk per line to fit 880 px wide,
           smallest 99 px), 9 px black stroke behind the fill + soft shadow, box top 1206 px,
           centre line about 68% down. Red #E8253F = danger word, yellow #FFD21F = game name.
           1-3 words, one line, pop 0.3 -> 1 in 0.085 s, hard-replaced by the next.
           Punchline word alone at 210 px (SCARY).
         - Context label: white box, radius 16 px, Roboto 700 black 62 px, sentence case,
           top 296 px. Five states: "They called me out..." 0-4.55, "A web game on nilo.io..."
           4.55-10.65, "So many monsters..." 11.92-12.97, "My first boss level..." 12.97-16.5,
           "I made it worse..." 22.15-24.55. No label on the black card, the stomp (the raised
           foot fills that part of the frame), the meme, the hold or the end card.
         - Comment card: white, 9 px black border, hard black offset shadow down-right, tilt 3-8 deg,
           avatar circle, username Roboto 400 60 px, text Roboto 700 78 px, grey action row 34 px.
         - Black card: #000, same caption face at 118 px, last word red at 172 px.
         - Game footage: Blender EEVEE renders made to read as a browser game. The level is
           "Crypt Road", a dungeon in the theme of the user's hall file (`dungeon-hall.blend`):
           grey-violet stone, red carpet with gold trim, purple banners, hanging lanterns, braziers,
           glowing sigils and crystals. Its stonework (walls, pillars, arches, parapets, rubble) is
           modelled in Forma (`blender/forma/crypt_kit.forma` -> `.glb`) and textured, lit and
           animated in headless Blender (`blender/crypt.py`). Follow camera, red health bars over
           enemies, damage numbers, objective marker; HTML HUD on top in Lilita One with dark
           outlines (HP bar, egg counter, zone pill "CRYPT 1-1" / "BOSS ROOM", joystick,
           EXPLODE / SPACE button), pushed 70 px down so it sits between the browser bar and
           the context label.
         - "It is a web game on nilo.io": the first gameplay shot opens inside a browser window
           (light chrome #E9EBF0, 10 px black outline, hard offset shadow, like the comment card):
           a tab strip with three dots and a tab carrying the Nilo logo and "Exploding Duck", and an
           address row with a lock and `play.nilo.io/play/exploding-duck` (domain black, path grey
           #7A808A, Roboto 700 56 px). When the window fills the frame the same chrome stays as a
           132 px bar across the top of every gameplay shot (dots, address pill at 44 px, Nilo logo
           on the right) from 5.10 to 22.10; the black card and YOU DIED cover it. The link format
           is the real one from nilo.io's public home page; the slug is a placeholder until the
           game is published. The logo is the user's own brand file. No Nilo page UI is invented.
           Boss hall = the user's `dungeon-hall.blend`; boss = the user's `skeleton-wizard.glb`.
         - VFX (`blender/vfx.py`): impacts are layered: a one-frame core flash, a star burst,
           two expanding shock rings, radial dust puffs, sparks with trails, tumbling debris, floor
           cracks that stay, a camera shake that decays, and real motion blur on every moving thing.
         - Host: the armoured duck, locked look, rendered from `duck-character.blend`, on the same
           blue grid, middle third of the frame.

OBJECTS: comment card (reads as a YouTube comment: avatar, @name, REPLY row) - duck (yellow rubber
         duck, black armour, red plume) - eggs (white, speckled, hop behind the duck) - nest (twig
         ring on a glowing sigil, gold marker above) - slimes (blob, eyes, red bar above) - broken egg (two shell halves and
         a yolk) - boss hall (stone vault, red carpet, glowing pentagram gate) - skeleton wizard
         (hooded skeleton, floating, purple orbs) - the boss's leg (skeletal foot and robe hem,
         8x the duck, only the leg in frame so the wizard reveal still lands later) - browser
         window (3 dots, a tab with the Nilo logo, address pill with the play link) - Victory Royale
         banner (blue slanted plate, white "VICTORY ROYALE", orange "#1") - Metal Gear alert (red
         "!" with a white and black outline).

MOTION:  Captions/labels/cards enter on back.out(1.6-2) in 2.5-4 frames; exits are hard cuts.
         Camera punch-ins power3.out, 6-8 frames. Card slam: power4.in drop, 5 frames, then 3-frame
         squash. No cross-dissolves. Once: white flash (22.10 s, gone by 22.167). No whip, glitch
         or tilt. Shake only on impacts (explosion, egg break, stomp, fireball, card slam), decaying.

SHOTS (seconds; every cut is hard unless noted):
  0.00- 2.10  HOOK   comment card on blue, @parry_god_1997; "You're just copying" then
                     "dark souls!" types on; punch-in on line 2 at about 1.0; card shrinks to the
                     top-left at 1.92. Sound: whoosh, key clicks, comment voice.
  2.10- 4.55  A      duck pops up under the card, turns to face us. WELL... / THEY MIGHT BE /
                     KINDA RIGHT. Squeak. Music enters here.
  4.55- 5.85  B      follow-cam gameplay inside a browser window (Nilo tab,
                     play.nilo.io/play/exploding-duck) that punches to full screen by 5.15; the
                     browser bar drops in across the top at 5.10 and stays. I'M BUILDING /
                     A GAME CALLED. HUD on.
  5.85- 6.95  C      duck surrounded, explodes at 6.18, -99 on every slime. EXPLODING DUCK (yellow).
  6.95- 8.00  D1     crane up the path toward the NEST 40m marker. YOUR GOAL IS / TO MAKE IT.
  8.00- 9.07  D2     the nest on its sigil, three empty egg slots, gold marker and sparkles. BACK TO / YOUR NEST (yellow).
                     MEME: the Fortnite "#1 Victory Royale" banner assembles over the nest (keyed,
                     990 x 429 px, top 430) and its "#1" lands at 8.67 with the fanfare's loudest hit:
                     a fake win one beat before the egg breaks.
  9.07-10.65  E      eggs hop behind the duck; a magic bolt breaks one at 9.72 (yolk splat). WITHOUT /
                     HARMING (red) / YOUR EGGS. "-1 EGG", counter 3 -> 2. Crack + thud, and
                     MEME: the Roblox "oof" on the break.
 10.65-11.92  F      black card. BUT THERE'S / GONNA BE / MONSTERS (red, 172 px). Thud, ticks, thud.
 11.92-12.97  G      horde chases the duck toward camera. YOU'RE GOING / TO ENCOUNTER. Growl.
                     MEME: the Metal Gear Solid red "!" pops over the duck's head on the cut
                     (11.92-12.50) with the alert sound.
 12.97-14.05  H1     duck walks into the boss hall. THE FIRST / BOSS LEVEL. Label and zone pill change.
 14.05-15.55  H2     front view, hall darkens, duck trembles. I WORKED ON / ENDED UP / LOOKING.
 15.55-16.50  H3     push-in on the pentagram gate, deep red. WAY TOO / SCARY (red, 210 px). Horror hit.
 16.50-17.90  H4     THE STOMP (1.4 s shown). Low side view of the duck and its eggs; the boss's
                     robe sweeps in, first step at 16.70 (floor ring), the skeletal foot rises over
                     the duck ("!" alert), comes down from 17.26 and lands at 17.43, just after the
                     word. Burst, two rings, dust, sparks, debris, floor cracks, "-999", eggs thrown;
                     the duck is a pancake under the foot. HP bar drops to zero. FOR THE / TUTORIAL.
                     Sound: giant step, short whoosh, low boom, then the squish in the clear.
                     Music is cut dead by the hit.
 17.90-19.20  MEME   Dark Souls YOU DIED, dark red on pure black as in the reference frame.
                     Its own sting. No caption, no label, no HUD.
 19.20-22.15  I      THE HOLD (2.95 s). Over-the-shoulder: skeleton wizard gathers orbs into a ball
                     and throws it at camera. I ADDED / A SKELETON / WITH POWERS (red). Boss bar
                     "Skeleton Wizard", HP bar full again (retry). Low bed 19.20-21.75; white flash
                     at 22.10.
 22.15-24.55  J      duck on blue, shaken. Fireball tail cut at 22.28, then 0.22 s of digital
                     silence; voice in at 22.50 with nothing under it.
                     IS THIS / TOO HARD (red, punch-in) / FOR A / TUTORIAL LEVEL?
 24.55-25.60  END    comment card slams in above the duck: @skeleton_wizard (verified) "skill issue",
                     666 replies, 9.9K likes. Vine boom + music downbeat. "— BRUH" pops at 24.90.
                     Held 1.05 s after landing (was 2.15 s), then out.

SOUND:   Voice "Kevin" (ElevenLabs) for the narration, a second cartoon voice for the comment.
         Whoosh/pop on entering graphics, key clicks on typing, thud on the black-card cut and red
         words, one tick per card word, the game's own sting on YOU DIED, bed at 0.34 under the
         first half and killed by the stomp, silence before the last line, music back only on the
         end card. Stomp sounds (squish, boom, step) downloaded from YouTube with yt-dlp.
         Five meme moments, each one beat with its own game's sound: Victory Royale fanfare (8.00,
         volume 0.32, under the voice), Roblox oof (peak on 9.72), Metal Gear alert (11.92),
         YOU DIED sting (17.90), vine boom + BRUH (24.58). No meme sound is used twice.
         Target -14 to -17 LUFS; measured value in REVIEW.md.

BANNED:  face cam, intro, full-sentence subtitles, cross-dissolves, explaining a meme, restyling the
         duck, reference creators' footage, dark void + glow as a ground, fade-and-slide-up entrances,
         floating/breathing loops on titles, corner brackets, emoji standing in for icons.

QA:      t=0 hook card readable at phone width - a caption never covers the duck's face (it may
         cross the lower body, as in the reference talking-head frames) - every caption inside
         its word's window - label never collides with HUD - the stomp foot touches the duck, nothing
         covers the contact - "-999" clear of the HUD row - YOU DIED legible - wizard >= 30% of
         frame height - flash is one or two frames of white, not a fade - real silence before the
         last line - mix -14 to -17 LUFS - the address in the browser window and in the bar reads
         "play.nilo.io" at phone width - the Victory Royale banner has no green fringe and no box
         around it - the "!" sits above the duck's head, not on a monster - "NEST 40m" is not
         covered by the zone pill or the bar.
