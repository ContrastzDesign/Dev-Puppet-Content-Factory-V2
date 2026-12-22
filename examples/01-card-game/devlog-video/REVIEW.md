# REVIEW: Card game dev log, Day 1 (v6)

## What changed in v6
- **Music: the "Runaway" instrumental (user: "this background sound is so bad").** Kanye West, "Runaway" (Instrumental),
  from YouTube (yeezus0exc upload). It is cut from 35.90 s: the famous solo piano notes play under the hook (lifted 8 dB
  so they're heard), and the beat drops on the cut to the card games (measured at 2.79 s). It is in the ledger as
  bgm_003 at assets/music/runaway.mp3. The old track (make-me-happy.mp3) is still in assets but nothing uses it.
- **Title caption (user: "Day 1 Building My Dream Card Game").** It is in the caption style, on screen from frame 0
  to the first cut, so it is also on the cover. It replaces the three caption groups that said the same words.
- **Slow footage removed (user: "remove the slow parts of the footage").** Measured how much each shot moves, then:
  - the prompt is cut to the paste (1.5 s, was 2.8 s), and the concept image lands on "wizard";
  - the concept gets a snap zoom on "Mister" instead of a long hold;
  - the 3D montage starts a second earlier and gets the busy parts: the particles forming, a camera orbit round the
    model (it was the static 99% loading screen), then the animation;
  - the card push (H) starts 0.6 s earlier, skipping a frozen close-up at its end;
  - the empty-card shot (I) skips its first still second;
  - the castle (K) starts on the wall drop, and the gothic window now lands on "castle".
  - Not changed: the ending (one take, user), the VFX shot (its slow start is the "boring" line), the flat card clips.
- Backups of the v5 HTML and caption generator: /private/tmp/claude-501/s/162382762278/scratchpad/v6/

## Earlier (v5)
- **Silent parts removed (user: "remove the silent parts, keep it simple and concise").**
  - Every pause between sentences in the voice-over is cut from 0.14-0.23 s to 0.07 s.
  - The 0.96 s silence after "now!" is cut to 0.15 s. Pauses inside a sentence are untouched.
  - The splices are in silence, with 5 ms crossfades.
  - Length is 31.5 s (was 33.55 s).
  - Every clip, push, sticker, caption and the vine boom moved with the voice.
  - The concept shot runs 0.05 s further into its footage so the Make 3D press still shows before the cut.
  - The ending take starts at 14.5 s in the gameplay: the buy on "This is what", Inspect on "What do you think",
    and the close-up holds from 30.6 s.
  - The music was re-cut (79.27-110.77 s): the drop still lands on the cut to the card games, and it ends with
    the song's high-energy section (0.4 s fade).
  - Backups of the v4 voice, words and HTML: /private/tmp/claude-501/s/162382762278/scratchpad/v5/

## Earlier (v4)
- **Shorter cut (user: "keep it simple and short").** The two black shots and their voice lines are gone:
  "a 3D interactive card" (C) and "I figured I'd make a store" (J). The store recording was not used (user call).
  - The VO was cut in silence with 5 ms crossfades, keeping ~0.2 s pauses at the joins.
  - Captions and stickers were retimed. There is no black anywhere now.
- **The video ends with the audio (user call).**
- **The ending is one uncut take (user: "don't cut it, it's lagging").**
  - gameplay.mp4 from 13.9 s, which plays straight through with no cut in the recording (12.8-21.7 s).
  - The store, the buy right after "now!", the Inspect press, the card comes forward, then the close-up from 32.4 s.
- **Music (user: happy, exciting, from YouTube).** "Make Me Happy" by Infraction, from the Infraction channel.
  - The channel says it's free on Instagram, including commercial use, with credit.
  - 128 BPM. Cut from 79.24 s so the riser plays under the intro, the drop lands on the cut to the card games (2.81),
    and the song's own outro ends with the video.
  - Volume 0.13. The game's own audio (the sad music) is muted in the intro and the ending.
- **Vine boom on "most card games" (user request).**
  - It hits at 3.99 s on "card", with a hard snap zoom 1 -> 1.18 on the Slay the Spire shot, held to the cut.
  - It replaces the old whoosh there.
  - The sound is the classic vine boom from YouTube ("Vine boom sound effect", Business Goose), trimmed to
    1.3 s with a 0.55 s fade so its tail doesn't sit under "just have 2D-looking cards".
  - It is in the ledger as sfx_002 and in the project at assets/sfx/vine-boom.mp3.
- **No sound effects except the vine boom (user: "I don't like the background sound effects").** All 13 whooshes,
  pops, clicks and sparkles are gone. The sound is the voice, the music and the vine boom.

## Measured vs. only looked at
- `check` passes. The only warnings are TikTok/YouTube Shorts safe edges (the target is Instagram).
- Measured: VO -16.7 LUFS / -1.6 dBTP; music cut -20.6 LUFS (beat) / -23.2 (piano) x 0.54 = about -26 / -29 LUFS; vine boom about -17 LUFS over its hit.
- Frames I looked at:
  - the review sheets (every shot's start and middle)
  - v6: the title at 0 / 2.7, and every retimed shot at 8.5-24.3
  - the boom snap at 3.98, the Make 3D press at 14.1, the VFX landing at 26.95
  - the uncut ending at 30.45 / 30.85 / 31.25 / 31.45 (the last frame)
- **Nobody has heard the mix yet.** The music and boom levels were set from numbers, not by ear.

## Weakest part
- The YouTube clips and the vine boom come from other people's videos. Whether to credit them before posting is
  the user's call. The "Runaway" instrumental is a copyrighted song: Instagram may mute or flag the reel. Adding the song from
  Instagram's own music picker instead avoids that.
- The YouTube clips are 1080p cropped to 9:16, so they are upscaled 1.78x and a little soft next to the editor footage.
