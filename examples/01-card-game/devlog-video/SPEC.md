# SPEC: Card game dev log, Day 1 (Instagram reel)

GOAL:    The viewer sees a 3D skeleton wizard pop out of a trading card, follows how it was made,
         and comments on what to add next.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, Instagram Reels.
TIME:    31.5 s x 30 = 945 frames. The voice-over (Kevin, ElevenLabs v4) is the clock: 0.15 to 31.40 s; the video
         ends 0.1 s after the last word. Sentence pauses are cut to 0.07 s and the pause after "now!" to 0.15 s
         (user: "remove the silent parts"). The "3D interactive card" and "store" lines are cut.
         RULE (user): the finished game shows only in the intro (A) and the ending reveal (R).
         MUSIC (user: a "Runaway" instrumental): Kanye West, "Runaway" (Instrumental), 87 BPM, cut 35.90-67.40 s.
         The solo piano plays under the hook (lifted 8 dB) and the beat drops on the cut at 2.78. 0.5 s fade at the end.
         Volume 0.54: the beat at about -26 LUFS, the piano about -29, the voice at -16.7. The game's own audio is muted.

LOOK:    Full-bleed footage on every frame, no frames or borders, no black.
         TITLE (user): "Day 1 / Building My Dream / Card Game" in the caption style, 0-2.78 s, on from frame 0
         (the cover), no entrance. "Day 1" 136 px in #FFD92E, the other lines 82 px white. It replaces the
         first sentence's caption groups, which said the same words.
         Captions: Lilita One, fit to <= 900 px (base 100 px), white #FFFFFF, 14 px #0B0B0B stroke,
         a 0 7 px 0 rgba(0,0,0,.55) hard shadow, and one accent word per sentence in #FFD92E.
         The caption band is centred at y = 1160 (inside the 168-1330 safe band).
         Stickers: white #FFFFFF box, 16 px radius, 16/26 px padding, Lilita One 46 px #111 text,
         a 0 8 px 0 rgba(0,0,0,.35) shadow, tilted -3 deg, left edge x = 72, top y = 250.
         "DEV LOG" is 84 px.
OBJECTS: The game (Emerald Arcana store, Wizard Skeleton card, the wizard stepping out of the card),
         the Nilo editor (Idea Forge prompt, concept image, Make 3D particles, model, animation,
         the early card in an empty scene, the castle wall build, the VFX stage drop),
         other studios' flat card games (Slay the Spire, Balatro, Wildfrost) from the YouTube video
         "20 BEST Mobile Card Games" (Escanor Gaming), cropped 608x1080 -> 1080x1920.
MOTION:  Caption groups: 2-4 words; scale 0.82 -> 1 in 0.16 s back.out(3); opacity hard-on;
         hard kill at the next group.
         Stickers: scale 0.5 -> 1 in 0.24 s back.out(2.2); they leave on their shot's cut.
         Punch-ins (on the wrapper, never the video): snap 0.25 s power3.out; vine-boom snap 1 -> 1.18
         in 0.1 s; pushes 0.6 s power2.inOut; settle-ins 1.08 -> 1 in 0.3 s expo.out on montage cuts.

SHOTS (root seconds):
  A  0.00-2.78   gameplay @9.6, wizard close-up. DEV LOG sticker on frame 0. Snap 1 -> 1.12 on "dream" (1.75).
  B  2.78-8.28   flat 2D card montage, each cut settles 1.08 -> 1: B1 Slay the Spire; VINE BOOM on "card games"
                 (3.94) with a snap 1 -> 1.18 held to the cut | B2 Balatro 4.51 | B3 Wildfrost 6.60.
  D  8.28-9.80   prompt.mp4 @1.0: the paste and send only, push onto the prompt box at 8.42, sticker "prompt:".
  F  9.80-13.15  concept.mp4 @14.09 x0.5 (a still image): lands on "wizard", sticker "name: Mr. Wiz Skilly" from
                 11.12, snap 1.12 -> 1.24 on "Mister" (11.82).
  G 13.15-16.47  montage: make3d @5.4 x2 (particles) | model-rig @19.6 x1.8, camera orbit (14.40) |
                 animate-close @11.0, the animation (15.60).
  H 16.47-19.74  early-card.mp4 @5.4: the wizard leans out of the card; slow push 1 -> 1.08 from 18.03.
  I 19.74-22.71  early-card.mp4 @1.0: the card alone in an empty scene, push 1 -> 1.06.
  K 22.71-24.52  castle-build.mp4 @2.3 x2.5: the wall drop, the gothic window on "castle", the camera pulls back.
  L 24.52-28.70  vfx-build.mp4 @0.05 x0.9: plain pedestal on "boring", the VFX stage lands on "added" (punch 26.91).
  R 28.70-31.50  ONE uncut take (user: no cuts), gameplay @14.5, settle 1.15 -> 1: Buy on "This is what" (28.98),
                 "The Wizard Skeleton is yours", Inspect on "What do you think" (30.10), close-up from 30.6 to the end.

BANNED:  a black void with small floating elements,
         glow, neon or particle decoration added by us, centred everything (stickers sit left),
         titles drifting after they land, a logo in a corner, CSS filters on footage,
         sound effects other than the vine boom (user), footage stretches where nothing moves (user), captions under the right-hand rail or below y = 1330.
QA:      0.0 (thumbnail: wizard + DEV LOG), 1.9 (punch), 3.98 (vine boom snap), 5.6 (Balatro), 8.9 (prompt paste),
         10.4 (concept), 12.2 (name snap), 13.6 / 14.9 / 16.0 (montage), 18.1 (wizard out of card), 23.6 (castle),
         26.95 (VFX lands), 29.0 (buy), 30.85 (close-up), 31.45 (final caption, last frame).
