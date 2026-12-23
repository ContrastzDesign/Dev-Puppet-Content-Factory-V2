# Part 3 — Edit in HyperFrames

Load the `hyperframes` skill first. Preview in the browser Studio, not the desktop app.

## 1. Set up

1. Make the project at `../../examples/NN-name/devlog-video/`: 1080×1920, 30 fps. Episode 02 is
   the best one to copy from.
2. Put the clips from part 1 in `assets/footage/`, and the sounds from part 2 in `assets/voice/`,
   `assets/sfx/`, `assets/music/` and `assets/memes/`.
3. Write `SPEC.md`: every shot with its time, line, picture and sound.

## 2. Put it together, in this order

1. **Voice** on the timeline. It is the clock: everything else is timed to its words.
2. **Footage** cut to the first word of each clause.
3. **Captions** from the word timings.
4. **Cards, labels, HUD and memes.**
5. **Meme sounds and effects** on the frame of each hit.
6. **Music** last, under everything.

## 3. Cuts

- New picture every 1–1.6 s; nothing static for more than ~0.5 s (type, zoom, push, slide).
- Cut on the first word of each clause. The voice drives the edit, not the music.
- Hard cuts by default. Once each per video at most: white flash, whip blur, glitch, 3D tilt-away.
- Punch in 1.3–2× instead of cutting when one clip carries a second line.
- One 3–4 s hold, for the setup of the reversal. Nowhere else.
- Never: face cam, intro, "hey guys", full-sentence subtitles, cross-dissolves, explaining a meme.

## 4. Captions (default: system A)

Bold grotesque sans (Roboto Black style), ALL CAPS, white, thin black outline + soft shadow, ~68%
down the frame, 1–3 words, one line. Pop in: tiny to full size in 2–3 frames, hard-replaced by the
next. Red = danger word, yellow = game name / price / number. Punchline word alone at 2–3× size. A
casual context label sits ~12% from the top and changes each section.

System B and Goofi's variant are in the analysis. The channel has not formally chosen; A is the
default because it matches the duck's blue.

## 5. Recurring devices

- **Comment card (hook, 0–2.5 s):** white card, thick black border, hard black offset shadow,
  tilted 3–8°, on flat blue `#2E9BFF`. Username and avatar carry a joke. Types on with a cursor;
  camera punches in on line 2; then shrinks to make room for the reaction.
- **The thing they asked for, in the hook:** as its name is typed, the real meme pops up under the
  comment card as a cut-out standing on the bottom edge. Move the card up so it doesn't cover the
  face. On "I don't know what that is", play a second clip of it in a tilted white frame above the
  confused-reaction meme. Copy `#oa-wrap` and `#pk-wrap` from episode 03's `index.html`.
- **Black card (the turn):** pure black, white bold caps, built one or two words at a time on the
  voice, last word bigger and/or red, 0.8–1.3 s. Reuse the identical card each round.
- **Explainer graphic:** same blue background; real cover art as tiles; things slam, knock and
  crush in 6–10 frames with motion blur; the one number that matters is huge.
- **Comment avalanche:** real comment screenshots stacking faster and faster until the screen is full.
- **Browser window and browser bar (the game is a web game on nilo.io):** the first game shot
  opens inside a browser window that punches in to full screen, then a thin address bar stays
  on every game shot. Copy both from episode 02 (`#b-chrome` in `index.html`, `#web-bar` in
  `compositions/hud.html`). How to get
  the address and logo right: `parts/1-footage.md`, section 4. Hide the bar under a full-screen
  meme and under the end card.
- **End card:** about 1 s after the last word, with the vine boom, then stop. The user cut a
  longer ending in episode 02 and asked for a faster last part in episode 03 (rule 2). To tighten
  it: start the card's cursor at once, click within 0.7 s, shorten the gaps between boss attacks, and
  speed the last voice line up by about 1.15x (`atempo`). Then move its captions to match.

## 6. Memes

Start with 2–4 per video, each replacing a sentence, about one beat long. Add more when the user
asks (rule 7). Episode 02 has five: Victory Royale, Roblox oof, Metal Gear "!", YOU DIED and the
vine boom. Take templates from `assets/memes/originals/`; download new ones with yt-dlp
(`parts/2-audio.md`, section 2), only from games the audience knows.

Two ways to show one:

- **Full screen** (YOU DIED): the meme replaces the picture. Crop to vertical and drop captions,
  labels, HUD and browser bar while it is up. Use it for the biggest joke.
- **On top of the game** (Victory Royale banner, Metal Gear "!"): the game keeps playing under
  it and the caption stays. Lighter, so several fit in one video. It needs a transparent
  picture, made from a green-screen upload.

Spread them out: one per story beat, not two inside the same second. Each needs its own sound
on the same frame.

**Make a green-screen meme transparent**

```sh
# 1. Read the real green from a corner. It is rarely pure 00ff00.
ffmpeg -v error -ss 1.5 -i meme.mp4 -frames:v 1 -vf "crop=8:8:10:10,scale=1:1" -f rawvideo -pix_fmt rgb24 - | xxd -p

# 2a. A moving meme: crop to the meme, key, and write a WebM with alpha.
ffmpeg -ss 1.2 -t 1.5 -i meme.mp4 -an \
  -vf "crop=900:390:520:40,chromakey=0x00ff01:0.17:0.07,despill=type=green:mix=0.6,fps=30,format=yuva420p" \
  -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 22 -auto-alt-ref 0 meme.webm

# 2b. A still: one frame as a PNG.
ffmpeg -ss 0.5 -i meme.mp4 -frames:v 1 -vf "crop=260:640:510:40,chromakey=0x00d700:0.20:0.06,despill=type=green,format=rgba" meme.png

# 3. Look at the key on white and on black before using it.
ffmpeg -y -c:v libvpx-vp9 -i meme.webm -filter_complex "color=white:s=900x390[w];color=black:s=900x390[b];[0:v]split[a][c];[w][a]overlay=shortest=1[t];[b][c]overlay=shortest=1[u];[t][u]vstack" -ss 0.6 -frames:v 1 key-check.png
```

- `-auto-alt-ref 0` is needed, or the alpha is lost. `-c:v libvpx-vp9` **before** `-i` is needed
  to read the alpha back; the default decoder drops it.
- `ffprobe` shows a keyed WebM as `yuv420p` with `alpha_mode=1`. That is correct.
- Green fringe: raise the first chromakey number a little. Holes in the meme: lower it.
- Speed a slow meme up (`setpts=PTS/1.35`) so it fits one beat.
- No green screen? Remove the background frame by frame, then write the same kind of WebM. Check
  the edges on the blue background.
- A still on a busy game shot needs an outline to read. The Metal Gear "!" has a white and a
  black one.

In HyperFrames the WebM is a normal timed clip. Give it its own wrapper, time the video and
animate the wrapper:

```html
<div id="vr-wrap" data-layout-allow-overflow>
  <video id="meme-vr" class="clip" src="assets/memes/victory-royale.webm" data-start="8.0" data-duration="1.07" data-track-index="1" muted playsinline></video>
</div>
```

The transparent WebM renders correctly: checked in the final file of episode 02.

Learned with the Minecraft TNT in episode 04:

- **A meme that fills the frame can hide a cut.** The TNT blast is solid smoke for 0.5 s. Start it
  on the word, and cut to the next shot under it while nothing shows through.
- **Fade the tail.** If the last bits of a clip hang over something the viewer has to read (the
  browser bar, a label), fade the wrapper's opacity out over 0.3–0.4 s. Don't wait for the clip.
- **Show the readable part long enough.** If the meme is recognisable for only a few frames (the
  red TNT block before it blinks white), write the frames out as PNGs
  (`ffmpeg -c:v libvpx-vp9 -i meme.webm -pix_fmt rgba f_%02d.png`), copy them into a new order
  and encode again with the same WebM settings and `-framerate 30`.
- **Pixel art:** scale with `flags=neighbor`, or the blocks go soft.
- **Something that lands needs a landing:** a fall of about 0.13 s, a squash (wide and short for
  0.05 s), a small shake of the picture under it, and a thud on that frame.

Two GSAP traps, both hit in episode 04:

- `tl.fromTo()` shows its "from" state as soon as the timeline is built. On an element that is
  already visible earlier, add `immediateRender: false` to the "to" values.
- A shaken picture shows the background at its edges. Rest it at scale 1.04 or more.

## 7. Check, show, render

1. Run the HyperFrames `check` and fix every error. It takes over two minutes on a full episode:
   run it in the background and keep working. Note the warnings you keep and why. Expected in
   this style: `outside_safe_zone` for the browser bar and HUD, which sit at the top on purpose,
   and `line_unread` for a one-second end card.
2. Snapshot every moment you changed and look at the frames. A passing check doesn't show how
   it looks.
3. Compare frames with `references/screenshots/`, fix, and compare again (rule 4).
4. Go through `RULES.md` and the checklist in `SKILL.md`.
5. Open the preview for the user and give the link.
6. Anything new to the project (a transparent video, a new overlay, a new font): make a draft
   render first and pull frames from the file. The snapshot is not the render.
7. Render to `renders/` under a **new file name** (`-v2`, `-v3`). Never overwrite a render the
   user has seen.
8. Measure the loudness, run `scripts/mixcheck.py` (`parts/2-audio.md`, section 5), and watch
   the result as contact sheets:
   `ffmpeg -i render.mp4 -vf "fps=4,scale=180:-1,tile=13x4" sheet_%d.png`
9. Write `REVIEW.md`: what changed, what was measured, what was only looked at, what nobody checked.
