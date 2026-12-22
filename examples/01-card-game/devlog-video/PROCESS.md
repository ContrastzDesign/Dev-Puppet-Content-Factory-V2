# How we made the card game dev log reel

A record of everything done on the "Day 1, building my dream card game" Instagram reel, from the first brief
to the current version (v6). Work ran Dec 4 to Dec 5, 2026.

**Where it stands:** built and checked, 31.5 s, open in the HyperFrames web Studio at
http://localhost:3002/#project/devlog-video. **Rendered Dec 8, 2026:** `renders/day1-dream-card-game.mp4` (next to
`devlog-video/`), 1080 x 1920, 30 fps, 31.5 s, about -13 LUFS.

---

## 1. The brief

- **What:** a short dev log reel for the 3D card game made in Nilo.
- **Format:** vertical for Instagram Reels, 1080 x 1920, 30 fps.
- **Edited in:** HyperFrames, in the web Studio in the browser (not the desktop app).
- **Voice-over:** your script (`Card Game.docx`), voiced by ElevenLabs with your own key. Voice: **Kevin**, model
  v4, as you suggested. The key stays in its own file; it was never copied into the project.
- **Footage:** the finished-game recording, plus the Screen Studio recordings of the process in the Nilo editor.
  There is no Screen Studio MCP, so the recordings were read straight from the Screen Studio project folders.
- **Style to match:** https://www.instagram.com/reel/DfSJhM1J7VT/. Fast 1-2 s cuts, footage filling the frame,
  short bold white captions with a dark outline, small white "sticker" labels.

## 2. The first build

1. **Read the material.** Went through the script, the finished-game recording and every Screen Studio clip, and
   made contact sheets to learn what happens when (the prompt being typed, the concept image, Make 3D, the model,
   rigging, animation).
2. **Voice-over.** Generated the script with Kevin, with word-level timings, so captions land on the words.
   - Two typos were fixed in the read: "miss opportunity" became "missed", "animatio" became "animation".
   - Pauses were tightened for reel pacing, and the result checked against a transcript.
3. **Footage.** Every source was cropped to 9:16 and converted to 1080 x 1920, 30 fps. The editor footage is small
   at that size, so each shot zooms in on the part that matters.
4. **Mapping lines to shots.** We went through which lines had footage and which didn't. You said to make the
   missing shots **black** for now, so four labelled black placeholders went in.
5. **Look.**
   - Captions: Lilita One font, white with a thick black outline, 2-4 words at a time, one yellow accent word per
     sentence, popping in on the first word.
   - Stickers: white rounded boxes, a little tilted: "DEV LOG", "prompt: dark souls skeleton wizard",
     "name: Mr. Wiz Skilly".
   - Zooms: snap zooms on key words, slow pushes on held shots.
6. **Sound:** whooshes, pops and clicks on the visible actions (all removed later, see round 9).
7. **Checks:** `check`, a frame-by-frame review sheet, `SPEC.md` (the plan in numbers) and `REVIEW.md` (what was
   checked). Then the web Studio preview.

## 3. Revision rounds, in order

| # | You asked | What changed |
|---|---|---|
| 1 | Drop the "drew him on paper" line, say the character was made from scratch. Show the finished game only in the intro and at the end. | New line, "I came up with this skeleton wizard from scratch", spliced into the same Kevin take. The finished game was taken out of the middle (those spots went black for now). |
| 2 | Use the three new editor recordings (Dec 4, 11.31-11.34 PM). | Learned what each shows and fitted them: **VFX build** (the card lowered onto the glowing pedestal), **castle build** (the castle wall going in), **early card** (the card alone in an empty scene, the wizard stepping out). |
| 3 | Grab "boring card games" footage from YouTube with yt-dlp. | Clips of Slay the Spire, Balatro and Wildfrost, from Escanor Gaming's "20 BEST Mobile Card Games", cropped to vertical for "most card games just have 2D-looking cards". |
| 4 | "Keep it simple and short", remove unneeded shots, keep the ending. | Cut the two remaining black shots and their lines ("a 3D interactive card", "I figured I'd make a store"). No black left anywhere. |
| 5 | The store recording (11.57 PM): first show it, then "don't show the store part anymore". | Not used. |
| 6 | End the video when the audio ends. | Video now ends 0.1 s after the last word. |
| 7 | Vine boom when the other card games are mentioned. | A real vine boom (from YouTube) on "card games", with a hard snap zoom on the Slay the Spire shot. |
| 8 | Ending: one shot, no cuts ("it's lagging"). | The ending is one uncut take of the finished game: Buy on "This is what", Inspect on "What do you think", then the close-up to the end. |
| 9 | Happier, exciting music from YouTube; "I don't like the background sound effects". | Music: "Make Me Happy" by Infraction. All 13 sound effects removed; only the vine boom kept. The game's own (sad) audio muted. |
| 10 | Remove the silent parts. | Every pause between sentences cut to 0.07 s, the long pause after "now!" to 0.15 s. 33.55 s → **31.5 s**. Everything moved with the voice. |
| 11 | A "Runaway" instrumental instead ("this background sound is so bad"). | Kanye West, "Runaway" (Instrumental). Cut so the solo piano plays under the hook (lifted 8 dB) and the beat drops on the cut to the card games. |
| 12 | Caption "Day 1 Building My Dream Card Game". | A three-line title in the caption style ("Day 1" in yellow), on screen from the first frame (so it's on the cover) until the first cut. |
| 13 | Remove the slow parts of the footage. | Measured how much each shot moves, then cut the still stretches (details below). |

**Round 13, shot by shot:**
- The prompt shot now shows only the paste and send (1.5 s, was 2.8 s).
- The concept image lands on "wizard" and snap-zooms on "Mister".
- The 3D montage starts a second earlier and shows the busy parts: particles forming, a camera orbit round the
  model (it used to be the static 99% loading screen), then the animation.
- The card push starts 0.6 s earlier, skipping a frozen close-up.
- The empty-card shot skips its first still second.
- The castle shot starts on the wall drop, so the gothic window lands on "castle".
- Left alone: the ending (one take, your call), the VFX shot (its slow start is the "boring" line), the card-game clips.

## 4. The reel now (v6)

| Time (s) | Line | Shot |
|---|---|---|
| 0.00-2.78 | "Day one of building my dream card game" | Finished game: the wizard out of the card. DEV LOG sticker + title. Snap zoom on "dream". |
| 2.78-8.28 | "I didn't like how most card games just have 2D-looking cards. It's such a missed opportunity." | Slay the Spire (vine boom on "card games") → Balatro → Wildfrost. |
| 8.28-9.80 | "I came up with this skeleton…" | Idea Forge prompt pasted and sent. "prompt:" sticker. |
| 9.80-13.15 | "…wizard from scratch. I called him Mister Wiz Skilly." | The concept image. "name: Mr. Wiz Skilly" sticker, snap zoom on "Mister". |
| 13.15-16.47 | "I turned him into a 3D model and gave him a simple animation." | Particles forming → camera orbit round the model → the animation. |
| 16.47-19.74 | "Then I came up with this design to make him go out of the card." | Editor: the wizard leans out of the card, slow push. |
| 19.74-22.71 | "I put it together and realized it was missing something." | The card alone in an empty scene. |
| 22.71-24.52 | "I designed a castle for the background." | The castle wall dropping in. |
| 24.52-28.70 | "And I didn't want this to look boring, so I added some cool VFX." | Plain pedestal, then the VFX stage lands on "added". |
| 28.70-31.50 | "This is what I have now! What do you think I should add next?" | One uncut take of the finished game: buy, inspect, close-up. |

**Sound:** voice-over (-16.7 LUFS), "Runaway" instrumental at volume 0.54 (beat about -26 LUFS, piano about -29),
vine boom at 3.94 s. No other effects.

## 5. Files

In `devlog-video/`:

| File | What it is |
|---|---|
| `index.html` | The main video: every shot, the zooms, the audio. |
| `compositions/captions.html` | The title and all captions (generated from the word timings). |
| `compositions/stickers.html` | DEV LOG, prompt and name stickers. |
| `assets/voice/` | `vo.wav` (the final voice-over), `words.json` (word timings), `vo_raw.mp3` (the first raw take). |
| `assets/footage/` | All shots, already 1080 x 1920. |
| `assets/music/runaway.mp3` | The music in use. |
| `assets/sfx/vine-boom.mp3` | The only sound effect in use. |
| `SPEC.md` | The plan in numbers: look, motion, shot times, what's banned. |
| `REVIEW.md` | What changed each version and what was checked. |
| `PROCESS.md` | This file. |

**Not used any more** (safe to delete if you want): `assets/music/make-me-happy.mp3`, the old effects in
`assets/sfx/` (click, pop, sparkle, whoosh, whoosh-low), `assets/footage/animate.mp4`, and
`assets/footage/.mp4`, an empty 0-byte file left by a failed conversion.

**Temporary files** (backups of earlier versions, the caption generator, downloaded sources) are in
`/private/tmp/claude-501/s/162382762278/scratchpad/`. A restart can clear that folder.

**Undo:** every change is in the HyperFrames project history (`hyperframes history`), so any round can be rolled back.

## 6. Tools used

- **HyperFrames** (CLI and web Studio): `check` (errors, safe zones, readability), `snapshot` (frames to look
  at), `preview` (the web Studio), `history` (undo), `media-use` (the music and sound ledger), `beats` (song tempo).
- **ElevenLabs:** the Kevin voice with word timings.
- **yt-dlp:** the card-game clips, the vine boom and the music.
- **ffmpeg:** cropping, conversion, voice splices and pause cuts, the music cut, loudness checks.
- **Small Python scripts:** caption generator, font measurement, motion scan (to find the still stretches).

## 7. Still open

- **Nobody has heard the mix.** Music and boom levels were set from measurements. Listen in the Studio before
  approving.
- **"Runaway" is copyrighted.** Instagram may mute or flag the reel. The safe way is to post without the music
  baked in and add "Runaway" from Instagram's own music picker.
- **Credits.** The card-game clips and the vine boom come from other people's YouTube videos. Crediting them is
  your call.
- **Platform edges.** The `check` warnings left are for TikTok and YouTube Shorts edges only. Instagram is clear.
